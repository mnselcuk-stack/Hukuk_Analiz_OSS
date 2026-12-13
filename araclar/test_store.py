"""Synthetic failure, concurrency and authorization tests; no real archives."""
from pathlib import Path
import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import ofis_store as store


class StoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="ofis-store-test-")
        self.base = Path(self.temp.name)
        self.root = self.base / "office"
        self.root.mkdir()

    def tearDown(self):
        self.temp.cleanup()

    def publish(self, files=None):
        return store.publish_many(self.root, files or {"cases/T-1/a.txt": "one", "cases/T-1/b.txt": "two"}, case_id="T-1")

    def config(self, **changes):
        value = {"archive_root": str(self.base / "archive"),
                 "processing_approval": {"required": True, "status": "approved"},
                 "current_phase_gate": {"case_processing_allowed": True, "technical_update_allowed": True,
                     "archive_allowed_actions": ["read_only_inventory"]},
                 "system_update_approval": {"status": "approved"},
                 "pilot_selection": {"status": "SELECTED_USER_CONFIRMED", "case_id": "T-1", "case_folder_exact_name": "Pilot"}}
        value.update(changes)
        folder = self.root / "00_SISTEM"
        folder.mkdir(exist_ok=True)
        (folder / "TERCIHLER.json").write_text(json.dumps(value), encoding="utf-8")
        return value

    def test_idempotent_publication_preserves_snapshot(self):
        first = self.publish(); second = self.publish()
        self.assertEqual(first["snapshot_id"], second["snapshot_id"])
        self.assertEqual(second["status"], "ALREADY_PUBLISHED")
        self.assertEqual(len(list((self.root / ".ofis-store/committed").iterdir())), 1)
        store.read_guard(self.root)

    def test_conflicting_existing_file_never_overwritten(self):
        self.publish()
        with self.assertRaisesRegex(ValueError, "IMMUTABLE_CONFLICT"):
            self.publish({"cases/T-1/a.txt": "changed"})
        self.assertEqual((self.root / "cases/T-1/a.txt").read_text(), "one")
        store.read_guard(self.root)

    def test_precommit_failure_is_abandoned_not_published(self):
        def fault(name):
            if name == "before_commit": raise RuntimeError("injected")
        with patch.object(store, "_checkpoint", side_effect=fault), self.assertRaises(RuntimeError):
            self.publish()
        self.assertFalse((self.root / "cases/T-1/a.txt").exists())
        with self.assertRaisesRegex(ValueError, "RECOVERY_REQUIRED"): store.read_guard(self.root)
        recovered = store.recover(self.root)
        self.assertEqual(len(recovered["abandoned"]), 1)
        self.assertEqual(recovered["recovered"], [])
        self.assertFalse((self.root / "cases/T-1/a.txt").exists())
        store.read_guard(self.root)

    def test_after_commit_failure_recovers_all_bytes(self):
        def fault(name):
            if name == "after_commit": raise RuntimeError("injected")
        with patch.object(store, "_checkpoint", side_effect=fault), self.assertRaises(RuntimeError): self.publish()
        self.assertFalse((self.root / "cases/T-1/a.txt").exists())
        with self.assertRaisesRegex(ValueError, "RECOVERY_REQUIRED"): self.publish()
        recovered = store.recover(self.root)
        self.assertEqual(len(recovered["recovered"]), 1)
        self.assertEqual((self.root / "cases/T-1/b.txt").read_text(), "two")
        self.assertEqual(store.recover(self.root), {"recovered": [], "abandoned": []})

    def test_mid_projection_failure_blocks_read_until_recovery(self):
        def fault(name):
            if name == "after_projection": raise RuntimeError("injected")
        with patch.object(store, "_checkpoint", side_effect=fault), self.assertRaises(RuntimeError): self.publish()
        self.assertTrue((self.root / "cases/T-1/a.txt").exists())
        self.assertFalse((self.root / "cases/T-1/b.txt").exists())
        with self.assertRaisesRegex(ValueError, "RECOVERY_REQUIRED"): store.read_guard(self.root)
        store.recover(self.root)
        self.assertEqual((self.root / "cases/T-1/b.txt").read_text(), "two")

    def test_blob_corruption_stops_recovery(self):
        def fault(name):
            if name == "after_commit": raise RuntimeError("injected")
        with patch.object(store, "_checkpoint", side_effect=fault), self.assertRaises(RuntimeError): self.publish()
        snapshot = next((self.root / ".ofis-store/committed").iterdir())
        (snapshot / "blobs/00000000").write_bytes(b"tampered")
        with self.assertRaisesRegex(ValueError, "blob hash"): store.recover(self.root)
        self.assertFalse((self.root / "cases/T-1/a.txt").exists())

    def test_manifest_corruption_stops_recovery(self):
        def fault(name):
            if name == "after_commit": raise RuntimeError("injected")
        with patch.object(store, "_checkpoint", side_effect=fault), self.assertRaises(RuntimeError): self.publish()
        snapshot = next((self.root / ".ofis-store/committed").iterdir())
        (snapshot / "MANIFEST.json").write_bytes(b"{}")
        with self.assertRaisesRegex(ValueError, "manifesto hash"): store.recover(self.root)

    def test_real_second_process_writer_is_excluded(self):
        code = "import sys;sys.path.insert(0,sys.argv[1]);import ofis_store as s\ntry:\n s.publish(sys.argv[2],'cases/T-1/child.txt','child',case_id='T-1')\nexcept ValueError as e:\n print(str(e));sys.exit(7)\n"
        with store.writer(self.root, case_id="T-1"):
            child = subprocess.run([sys.executable, "-B", "-c", code, str(Path(store.__file__).parent), str(self.root)], capture_output=True, text=True, timeout=20)
            self.assertEqual(child.returncode, 7, child.stderr)
            self.assertIn("kilitli", child.stdout)
            with self.assertRaisesRegex(ValueError, "KILIDI"): store.read_guard(self.root)
        self.assertFalse((self.root / "cases/T-1/child.txt").exists())
        self.publish()

    def test_stale_lock_is_not_automatically_removed(self):
        lock = self.root / ".ofis.lock"; lock.mkdir()
        (lock / "owner.json").write_text('{"pid": 999999999, "token": "unverified"}')
        with self.assertRaisesRegex(ValueError, "kilitli"): store.recover(self.root)
        self.assertTrue(lock.exists())

    def test_real_process_crash_retains_locks_and_requires_explicit_recovery(self):
        for point in ("before_commit", "after_commit"):
            with self.subTest(point=point):
                crash_root = self.base / point
                code = "import sys,os;sys.path.insert(0,sys.argv[1]);import ofis_store as s\ns._checkpoint=lambda name: os._exit(91) if name==sys.argv[3] else None\ns.publish(sys.argv[2],'cases/T-1/crash.txt','committed bytes',case_id='T-1')\n"
                child = subprocess.Popen([sys.executable, "-B", "-c", code, str(Path(store.__file__).parent), str(crash_root), point], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                _, stderr = child.communicate(timeout=20)
                self.assertEqual(child.returncode, 91, stderr.decode(errors="replace"))
                with self.assertRaisesRegex(ValueError, "kilitli"): store.recover(crash_root)
                # Test-only manual release: exact synthetic locks, known exited owner.
                for lock in (crash_root / ".ofis.lock", crash_root / ".ofis-store/case-locks/T-1.lock"):
                    owner = json.loads((lock / "owner.json").read_text())
                    self.assertEqual(owner["pid"], child.pid)
                    self.assertIsNotNone(child.poll())
                    (lock / "owner.json").unlink(); lock.rmdir()
                result = store.recover(crash_root)
                target = crash_root / "cases/T-1/crash.txt"
                if point == "before_commit":
                    self.assertFalse(target.exists()); self.assertEqual(len(result["abandoned"]), 1)
                else:
                    self.assertEqual(target.read_text(), "committed bytes"); self.assertEqual(len(result["recovered"]), 1)

    def test_malformed_lock_owner_retained_without_masking_original_error(self):
        with self.assertRaisesRegex(RuntimeError, "original"):
            with store.writer(self.root, case_id="T-1"):
                (self.root / ".ofis.lock/owner.json").write_text("broken")
                raise RuntimeError("original")
        self.assertTrue((self.root / ".ofis.lock").exists())

    def test_path_escape_ads_and_reserved_names_rejected(self):
        for name in ["../a", "cases/T-1/../x", "cases/T-1/a:stream", "C:/outside", "cases/T-1/NUL.txt", "cases/T-1/x.", "cases/T-1//x", "cases\\T-1\\a", ".ofis-store/x"]:
            with self.subTest(name=name), self.assertRaises(ValueError): self.publish({name: "x"})
        self.assertFalse((self.root / "cases").exists())

    def test_case_scope_enforced_before_publication(self):
        with self.assertRaisesRegex(ValueError, "kapsaminda"): self.publish({"cases/T-2/a.txt": "wrong"})
        self.assertFalse((self.root / "cases").exists())

    def test_phase_blocks_before_archive_metadata_or_locks(self):
        self.config(current_phase_gate={"case_processing_allowed": False})
        original = store.no_links
        def guard(path):
            if Path(path) == self.base / "archive": raise AssertionError("archive metadata was read")
            return original(path)
        with patch.object(store, "no_links", side_effect=guard), self.assertRaisesRegex(ValueError, "FAZ_KAPISI"):
            self.publish()
        self.assertFalse((self.root / ".ofis.lock").exists())

    def test_system_update_does_not_touch_source_metadata(self):
        self.config()
        original = store.no_links
        def guard(path):
            if Path(path) == self.base / "archive": raise AssertionError("archive metadata was read")
            return original(path)
        with patch.object(store, "no_links", side_effect=guard):
            store.publish(self.root, "00_SISTEM/RUNS/test.json", {}, operation="system_update")

    def test_system_update_cannot_publish_case_or_config(self):
        self.config()
        for name in ["cases/T-1/a", "00_SISTEM/TERCIHLER.json", "01_PORTFOY/other.json"]:
            with self.subTest(name=name), self.assertRaises(ValueError): store.publish(self.root, name, {}, operation="system_update")

    def test_pilot_exact_scope_and_case_are_required(self):
        self.config()
        approved = self.base / "archive/UYAP/Pilot/a.txt"
        self.assertIsInstance(store.processing_config(self.root, approved, "intake", "T-1"), dict)
        for source, case in [(self.base / "archive/UYAP/PilotOther/a.txt", "T-1"), (approved, "T-2"), (self.base / "outside.txt", "T-1")]:
            with self.subTest(source=source, case=case), self.assertRaises(ValueError): store.processing_config(self.root, source, "intake", case)

    def test_no_pilot_selection_blocks_even_approved_phase(self):
        self.config(pilot_selection={"status": "PENDING"})
        with self.assertRaisesRegex(ValueError, "PILOT_SECIMI"): self.publish()

    def test_unapproved_processing_blocks_inventory(self):
        self.config(processing_approval={"required": True, "status": "pending"})
        with self.assertRaisesRegex(ValueError, "BASLANGIC"): store.processing_config(self.root, operation="inventory")

    def test_internal_file_directory_conflict_rejected_before_commit(self):
        for files in [{"cases/T-1/a": "x", "cases/T-1/a/b": "y"}]:
            with self.assertRaisesRegex(ValueError, "cakismasi"): self.publish(files)
        with self.assertRaisesRegex(ValueError, "cakismasi"):
            store.publish_many(self.root, {"cases/T-1/a": "x"}, case_id="T-1", directories=["cases/T-1/a"])
        store.read_guard(self.root)

    def test_existing_file_parent_conflict_rejected_before_commit(self):
        (self.root / "cases").write_text("file")
        with self.assertRaises(ValueError): self.publish()
        store.read_guard(self.root)

    def test_hardlink_destination_is_rejected(self):
        target = self.root / "cases/T-1/a.txt"; target.parent.mkdir(parents=True)
        original = self.base / "original"; original.write_text("one")
        try: os.link(original, target)
        except OSError as e: self.skipTest(str(e))
        with self.assertRaisesRegex(ValueError, "Hardlink"): self.publish()
        self.assertEqual(original.read_text(), "one")

if __name__ == "__main__": unittest.main()
