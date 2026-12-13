"""Cooperative single-writer store; immutable snapshots and explicit recovery.

The commit point is the atomic rename into .ofis-store/committed. Public files
are a compatibility projection. Readers must call read_guard: a committed but
unapplied snapshot blocks reads until recover completes it. Uncommitted staging
is retained under abandoned by recovery, never silently published. fsync is used
for files and, where supported, directories; power-loss guarantees still depend
on the filesystem. This is NOT an OS sandbox: a process with raw filesystem write
access can bypass Python gates, alter config, or race path checks. Use OS ACLs for
an actual security boundary. No automatic stale-lock removal is performed.
"""
from __future__ import annotations

from contextlib import contextmanager
from contextvars import ContextVar
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import re
import stat
import uuid

_ACTIVE = ContextVar("ofis_writer", default=None)
_CONTENT = {"case_processing", "init", "ingest", "plan", "review", "verify",
            "extract", "intake", "render", "package", "analysis"}
_INVENTORY = {"inventory", "scan", "scan_archive"}
_RESERVED = re.compile(r"(?i)^(CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\..*)?$")


def _now():
    return datetime.now(timezone.utc).isoformat()


def linked(path):
    path = Path(path)
    if path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction()):
        return True
    try:
        info = path.lstat()
    except (FileNotFoundError, NotADirectoryError):  # POSIX: parent is a file
        return False
    return bool(getattr(info, "st_file_attributes", 0) & 0x400)


def no_links(path):
    for part in (Path(path), *Path(path).parents):
        if linked(part):
            raise ValueError(f"Sembolik bag/junction/reparse point izlenmez: {part}")
        try:
            info = part.lstat()
        except (FileNotFoundError, NotADirectoryError):
            continue
        if stat.S_ISREG(info.st_mode) and info.st_nlink != 1:
            raise ValueError(f"Hardlink izlenmez: {part}")
        if not (stat.S_ISREG(info.st_mode) or stat.S_ISDIR(info.st_mode)):
            raise ValueError(f"Normal dosya/klasor gerekli: {part}")


def relative_path(value):
    text = str(value)
    # Require a portable spelling, reject Windows drive-relative paths and ADS.
    if not text or "\\" in text or ":" in text or "\x00" in text:
        raise ValueError("Gecersiz goreli yol.")
    p = Path(text)
    if p.is_absolute() or PureWindowsPath(text).drive:
        raise ValueError("Mutlak cikti yolu kullanilamaz.")
    if any(x in {"", ".", ".."} or x.endswith((".", " ")) or _RESERVED.fullmatch(x)
           or any(ord(c) < 32 for c in x) for x in text.split("/")):
        raise ValueError("Cikti yolu kacisi/ayrilmis ad reddedildi.")
    return p


def safe_path(root, relative):
    root = Path(root).absolute()
    target = root / relative_path(relative)
    no_links(target)
    if not target.resolve().is_relative_to(root.resolve()):
        raise ValueError("Cikti ofis kokunun disinda.")
    return target


def _config(root):
    root = Path(root).absolute()
    no_links(root)
    path = root / "00_SISTEM/TERCIHLER.json"
    no_links(path)
    if not path.is_file():
        return {}
    value = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(value, dict):
        raise ValueError("TERCIHLER JSON nesnesi olmali.")
    return value


def processing_config(root, source=None, operation="case_processing", case_id=None):
    """Authorize BEFORE reading a source or making directories/locks."""
    root = Path(root).absolute()
    config = _config(root)
    archive = config.get("archive_root")
    if archive:
        archive = Path(archive).absolute()
        # Lexical check first: never resolve/read a forbidden nested office.
        if root.is_relative_to(archive):
            raise ValueError("Ofis veya cikti kaynak arsivin icinde olamaz.")
    if operation not in _CONTENT | _INVENTORY | {"system_update"}:
        raise ValueError("Bilinmeyen islem; yetki varsayilmaz: " + str(operation))
    phase = config.get("current_phase_gate", {})
    if operation == "system_update":
        if config and (config.get("system_update_approval", {}).get("status") != "approved"
                       or phase.get("technical_update_allowed") is not True):
            raise ValueError("SYSTEM_UPDATE_ONAYI_GEREKLI")
        if source is not None:
            raise ValueError("SYSTEM_UPDATE kaynak icerigi isleyemez.")
        return config
    approval = config.get("processing_approval", {})
    if approval.get("required") and approval.get("status") != "approved":
        raise ValueError("BASLANGIC_ONAYI_BEKLENIYOR: arsiv/evrak isleme kapali.")
    if operation in _CONTENT and phase and phase.get("case_processing_allowed") is not True:
        raise ValueError("FAZ_KAPISI_KAPALI: case_processing_allowed=true gerekli.")
    if operation in _INVENTORY and phase:
        allowed = phase.get("archive_allowed_actions", [])
        if not any(x in allowed for x in ("read_only_hash_inventory_comparison", "read_only_hash_inventory", "archive_scan", "read_only_inventory")):
            raise ValueError("FAZ_KAPISI_KAPALI: hash envanteri bu fazda yetkili degil.")
    if archive:
        no_links(archive)
        if root.resolve().is_relative_to(archive.resolve()):
            raise ValueError("Ofis kaynak arsivin icinde olamaz.")
    if source is not None:
        source = Path(source).absolute()
        no_links(source)
        if archive and not source.resolve().is_relative_to(archive.resolve()):
            raise ValueError("Kaynak, kayitli arsiv kokunun disinda.")
        if source.resolve().is_relative_to(root.resolve()):
            raise ValueError("Ofis turevleri kaynak olamaz.")
    pilot = config.get("pilot_selection")
    if operation in _CONTENT and pilot is not None:
        exact = pilot.get("case_folder_exact_name")
        selected_id = pilot.get("case_id")
        if not exact or not selected_id or pilot.get("status") not in {"SELECTED", "selected", "approved", "USER_SELECTED", "USER_SELECTED_EXACT_FOLDER", "SELECTED_USER_CONFIRMED"}:
            raise ValueError("PILOT_SECIMI_BEKLENIYOR: kullanici tam dava klasorunu secmeli.")
        if case_id != selected_id:
            raise ValueError("PILOT_KAPSAMI_DISINDA: yalniz secili case_id islenebilir.")
        if source is not None:
            if not archive:
                raise ValueError("Pilot icin archive_root gerekli.")
            exact_path = relative_path(exact)
            # Explicit UYAP/name or just the exact child folder name.
            scope = archive / exact_path if len(exact_path.parts) > 1 else archive / "UYAP" / exact_path
            no_links(scope)
            if not source.resolve().is_relative_to(scope.resolve()):
                raise ValueError("PILOT_KAPSAMI_DISINDA: kaynak secili tam dava klasorunde degil.")
    return config


def _data(value):
    if isinstance(value, bytes):
        return value
    if isinstance(value, str):
        return value.encode("utf-8")
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def _sha(value):
    return hashlib.sha256(value).hexdigest()


def _sync_dir(path):
    if os.name == "nt":
        return  # Directory fsync is not exposed by Python on Windows.
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def _write(path, data):
    no_links(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    _sync_dir(path.parent)


@contextmanager
def _lock(path):
    no_links(path)
    try:
        path.mkdir()
    except FileExistsError:
        raise ValueError(f"Yazici kilitli: {path}. Sahibi bittigi dogrulanmadan stale lock silinmez.")
    token = uuid.uuid4().hex
    try:
        _write(path / "owner.json", _data({"pid": os.getpid(), "token": token, "time": _now()}))
        yield
    finally:
        owner = path / "owner.json"
        try:
            no_links(owner)
            owned = owner.is_file() and json.loads(owner.read_text(encoding="utf-8")).get("token") == token
        except (OSError, ValueError):
            owned = False  # Preserve malformed/replaced ownership evidence; never guess.
        if owned:
            owner.unlink()
            path.rmdir()


def _pending(root):
    base = root / ".ofis-store"
    no_links(base)
    staging = base / "staging"
    committed = base / "committed"
    no_links(staging)
    no_links(committed)
    pending = list(staging.iterdir()) if staging.exists() else []
    for path in committed.iterdir() if committed.exists() else []:
        no_links(path)
        if not (path / "APPLIED.json").is_file():
            pending.append(path)
    return pending


def read_guard(root):
    root = Path(root).absolute()
    no_links(root)
    if (root / ".ofis.lock").exists():
        raise ValueError("OFIS_YAZICI_KILIDI: tutarli okuma icin yaziciyi bekleyin.")
    if _pending(root):
        raise ValueError("RECOVERY_REQUIRED: tamamlanmamis transaction var.")


def _checkpoint(name):
    """Fault-injection seam used only by synthetic tests."""


def _validate_destination(root, name, operation, case_id):
    if operation not in _CONTENT | _INVENTORY | {"system_update"}:
        raise ValueError("Bilinmeyen snapshot islemi.")
    target = safe_path(root, name)
    for parent in target.parents:
        if parent.exists() and not parent.is_dir():
            raise ValueError("Cikti ust yolu klasor degil.")
        if parent == Path(root).absolute():
            break
    parts = relative_path(name).parts
    if parts[0].startswith(".") or any(x in {".ofis.lock", ".dava.lock", ".ofis-store"} for x in parts):
        raise ValueError("Store/lock ic alanina publish yasak.")
    if operation == "system_update" and not (parts[:2] == ("00_SISTEM", "RUNS") or
                                            (parts[0] == "01_PORTFOY" and len(parts) > 1 and parts[1].startswith("SISTEM-"))):
        raise ValueError("SYSTEM_UPDATE yalniz 00_SISTEM/RUNS veya 01_PORTFOY/SISTEM-* raporlarina yazabilir.")
    if operation in _CONTENT:
        if not case_id or parts[:2] != ("cases", case_id):
            raise ValueError("Icerik ciktisi kilitlenen dava kapsaminda olmali.")
    if operation in _INVENTORY and parts[0] != "01_PORTFOY":
        raise ValueError("Envanter ciktisi 01_PORTFOY altinda olmali.")
    return target


def _read_snapshot(root, snapshot):
    no_links(snapshot / "COMMITTED.json")
    no_links(snapshot / "MANIFEST.json")
    marker = json.loads((snapshot / "COMMITTED.json").read_text(encoding="utf-8"))
    manifest_bytes = (snapshot / "MANIFEST.json").read_bytes()
    if marker.get("manifest_sha256") != _sha(manifest_bytes) or snapshot.name != _sha(manifest_bytes):
        raise ValueError("Snapshot manifesto hash uyusmazligi.")
    manifest = json.loads(manifest_bytes)
    for entry in manifest["files"]:
        _validate_destination(root, entry["path"], manifest["operation"], manifest.get("case_id"))
        payload = safe_path(snapshot, entry["blob"])
        if _sha(payload.read_bytes()) != entry["sha256"]:
            raise ValueError("Snapshot blob hash uyusmazligi.")
    return manifest


def _apply(root, snapshot):
    manifest = _read_snapshot(root, snapshot)
    # Check every conflict before making a projection.
    for entry in manifest["files"]:
        target = safe_path(root, entry["path"])
        if target.exists() and (not target.is_file() or _sha(target.read_bytes()) != entry["sha256"]):
            raise ValueError("IMMUTABLE_CONFLICT: " + entry["path"])
    for name in manifest.get("directories", []):
        _validate_destination(root, name, manifest["operation"], manifest.get("case_id")).mkdir(parents=True, exist_ok=True)
    for entry in manifest["files"]:
        target = safe_path(root, entry["path"])
        if target.exists():
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        temp = target.parent / (".publish-" + uuid.uuid4().hex)
        _write(temp, safe_path(snapshot, entry["blob"]).read_bytes())
        try:
            no_links(target)
            if target.exists():
                raise ValueError("Projection yarisi; dis yazici tespit edildi.")
            os.rename(temp, target)
            _sync_dir(target.parent)
        finally:
            temp.unlink(missing_ok=True)
        _checkpoint("after_projection")
    if not (snapshot / "APPLIED.json").exists():
        _write(snapshot / "APPLIED.json", _data({"snapshot": snapshot.name, "applied_at": _now()}))


class Writer:
    def __init__(self, root, operation, case_id, source):
        self.root, self.operation, self.case_id, self.source = root, operation, case_id, source

    def publish_many(self, files, directories=()):
        processing_config(self.root, self.source, self.operation, self.case_id)
        if not isinstance(files, dict) or not files:
            raise ValueError("En az bir cikti dosyasi gerekli.")
        entries, payloads = [], []
        for name, value in sorted(files.items(), key=lambda item: str(item[0])):
            name = str(name)
            target = _validate_destination(self.root, name, self.operation, self.case_id)
            data = _data(value)
            if target.exists() and (not target.is_file() or target.read_bytes() != data):
                raise ValueError("IMMUTABLE_CONFLICT: " + name)
            entries.append({"path": name, "blob": f"blobs/{len(entries):08d}", "sha256": _sha(data), "bytes": len(data)})
            payloads.append(data)
        directories = sorted(set(map(str, directories)))
        for name in directories:
            target = _validate_destination(self.root, name, self.operation, self.case_id)
            if target.exists() and not target.is_dir():
                raise ValueError("Cikti klasoru normal dosyayla cakisti.")
        # Reject an internally impossible projection before its commit point.
        file_paths = {Path(e["path"]) for e in entries}
        for path in file_paths | {Path(x) for x in directories}:
            if any(parent in file_paths for parent in path.parents) or (str(path).replace("\\", "/") in directories and path in file_paths):
                raise ValueError("Dosya/klasor cikti cakismasi.")
        manifest = {"schema": 1, "operation": self.operation, "case_id": self.case_id,
                    "files": entries, "directories": directories}
        encoded = _data(manifest)
        txid = _sha(encoded)
        base = self.root / ".ofis-store"
        snapshot = safe_path(base, "committed/" + txid)
        if snapshot.exists():
            _apply(self.root, snapshot)
            return {"snapshot_id": txid, "status": "ALREADY_PUBLISHED", "paths": [e["path"] for e in entries]}
        stage = safe_path(base, "staging/" + uuid.uuid4().hex)
        stage.mkdir(parents=True)
        _checkpoint("after_stage_created")
        for entry, payload in zip(entries, payloads):
            _write(stage / entry["blob"], payload)
        _write(stage / "MANIFEST.json", encoded)
        _write(stage / "COMMITTED.json", _data({"manifest_sha256": txid, "created_at": _now()}))
        _checkpoint("before_commit")
        snapshot.parent.mkdir(parents=True, exist_ok=True)
        os.rename(stage, snapshot)
        _sync_dir(snapshot.parent)
        _checkpoint("after_commit")
        _apply(self.root, snapshot)
        return {"snapshot_id": txid, "status": "PUBLISHED", "paths": [e["path"] for e in entries]}


@contextmanager
def writer(root, operation="case_processing", case_id=None, source=None, _recovery=False):
    root = Path(root).absolute()
    processing_config(root, source, operation, case_id)
    root.mkdir(parents=True, exist_ok=True)
    with _lock(root / ".ofis.lock"):
        if not _recovery and _pending(root):
            raise ValueError("RECOVERY_REQUIRED: once recover calistirin.")
        instance = Writer(root, operation, case_id, source)
        token = _ACTIVE.set(instance)
        try:
            if case_id is not None:
                if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{0,79}", case_id) or _RESERVED.fullmatch(case_id):
                    raise ValueError("Gecersiz case_id.")
                # Case lock lives outside a not-yet-created case, preserving atomic init.
                locks = safe_path(root, ".ofis-store/case-locks")
                locks.mkdir(parents=True, exist_ok=True)
                case = safe_path(root, f"cases/{case_id}")
                if (case / ".dava.lock").exists():
                    raise ValueError("Dava kilitli.")
                with _lock(locks / (case_id + ".lock")):
                    yield instance
            else:
                yield instance
        finally:
            _ACTIVE.reset(token)


def publish_many(root, files, *, operation="case_processing", case_id=None, source=None, directories=()):
    active = _ACTIVE.get()
    if active is not None:
        if (active.root != Path(root).absolute() or active.operation != operation or active.case_id != case_id
                or (source is not None and active.source != source)):
            raise ValueError("Ic ice farkli writer kapsamiyla publish yasak.")
        return active.publish_many(files, directories)
    with writer(root, operation, case_id, source) as session:
        return session.publish_many(files, directories)


def publish(root, relative_path, data, *, operation="case_processing", case_id=None, source=None):
    return publish_many(root, {str(relative_path): data}, operation=operation, case_id=case_id, source=source)


def recover(root, *, operation="system_update"):
    """Explicit repair, retaining abandoned stages. Locks must already be released.

    Technical authorization repairs only already-committed bytes; it never reads
    source archive content or creates a new content transaction.
    """
    root = Path(root).absolute()
    result = {"recovered": [], "abandoned": []}
    with writer(root, operation=operation, _recovery=True):
        for path in _pending(root):
            no_links(path)
            if path.parent.name == "staging":
                dest = safe_path(root, ".ofis-store/abandoned/" + path.name)
                dest.parent.mkdir(parents=True, exist_ok=True)
                os.rename(path, dest)
                result["abandoned"].append(path.name)
            else:
                _apply(root, path)
                result["recovered"].append(path.name)
    return result
