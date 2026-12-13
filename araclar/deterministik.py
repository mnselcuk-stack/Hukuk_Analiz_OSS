"""Pure, offline mechanical checks. Metadata attestations are NOT authentication.

No filesystem/network/clock access; no Turkish procedural duration is hardcoded.
All dates are date-only; intraday, recess extensions and business-day durations
are intentionally unsupported. Callers must keep candidates and reviewed outputs
separate, retain raw records and authenticate reviewers outside this module.
"""
from __future__ import annotations

import calendar as _calendar
from copy import deepcopy
from datetime import date, timedelta
from decimal import Decimal, localcontext
import hashlib
import json
import re
from urllib.parse import urlparse

ENGINE_VERSION = "0.4.0"
SHA = re.compile(r"[0-9a-f]{64}\Z")
# Kullanici karari K-11: yalniz norm metnini yayimlamaya yetkili resmi kaynaklar.
# Resmi Gazete (yayim) ve onun resmi derlemesi Mevzuat Bilgi Sistemi; fark varsa
# Resmi Gazete esas alinir. Kurum siteleri, veritabani kopyalari ve TBMM kabul
# metinleri norm kaynagi sayilmaz (acik liste; ".gov.tr" soneki yeterli degildir).
# K-11; Bedesten ürün sahibi kararıyla eklendi (17.10.2026).
OFFICIAL_HOSTS = {"resmigazete.gov.tr", "www.resmigazete.gov.tr",
                  "mevzuat.gov.tr", "www.mevzuat.gov.tr",
                  "bedesten.adalet.gov.tr"}


def _result(status, reasons=(), **data):
    return {"status": status, "reasons": list(reasons), **data}


def _digest(data):
    return hashlib.sha256(json.dumps(data, ensure_ascii=False, sort_keys=True,
                                    separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def compare_bytes(left: bytes, right: bytes):
    """Actual byte comparison as well as SHA-256; filenames never imply equality."""
    return _result("BYTE_IDENTICAL" if left == right else "NOT_BYTE_IDENTICAL",
                   left_sha256=hashlib.sha256(left).hexdigest(),
                   right_sha256=hashlib.sha256(right).hexdigest())


def validate_date(raw):
    if not isinstance(raw, str):
        return _result("INVALID", ["DATE_STRING_REQUIRED"], raw=raw)
    try:
        if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", raw):
            parsed = date.fromisoformat(raw)
        elif re.fullmatch(r"[0-9]{2}\.[0-9]{2}\.[0-9]{4}", raw):
            d, m, y = map(int, raw.split("."))
            parsed = date(y, m, d)
        else:
            raise ValueError()
        return _result("FORMAT_VALID", raw=raw, canonical=parsed.isoformat(), fact_verified=False)
    except ValueError:
        return _result("INVALID", ["INVALID_OR_AMBIGUOUS_DATE"], raw=raw)


def _date(raw):
    checked = validate_date(raw)
    if checked["status"] != "FORMAT_VALID":
        raise ValueError("INVALID_DATE")
    return date.fromisoformat(checked["canonical"])


def validate_case_number(raw, namespace=None, authority=None):
    """Narrow YEAR/positive-number grammar; other court identifiers need review."""
    if not isinstance(raw, str) or not re.fullmatch(r"[1-9][0-9]{3}/[1-9][0-9]*", raw):
        return _result("REVIEW_REQUIRED", ["CASE_NUMBER_INVALID_OR_OCR_AMBIGUOUS"], raw=raw)
    year, number = raw.split("/")
    return _result("FORMAT_VALID", raw=raw, canonical=raw, year=int(year), number=number,
                   namespace=namespace, authority=authority,
                   globally_unique=False, identity_verified=False)


def validate_money(raw, currency, locale="tr_TR"):
    """No float conversion, implicit currency, rounding or OCR substitution."""
    if not isinstance(currency, str) or currency not in {"TRY", "USD", "EUR", "GBP"}:
        return _result("REVIEW_REQUIRED", ["CURRENCY_UNSUPPORTED_OR_AMBIGUOUS"], raw=raw)
    if not isinstance(raw, str) or len(raw) > 80:
        return _result("INVALID", ["DECIMAL_STRING_REQUIRED"], raw=raw)
    patterns = {"tr_TR": r"-?(?:[0-9]+|[1-9][0-9]{0,2}(?:\.[0-9]{3})+)(?:,[0-9]{1,2})?",
                "canonical": r"-?[0-9]+(?:\.[0-9]{1,2})?"}
    if locale not in patterns or not re.fullmatch(patterns[locale], raw):
        return _result("REVIEW_REQUIRED", ["AMOUNT_FORMAT_OR_PRECISION"], raw=raw)
    canonical = raw.replace(".", "").replace(",", ".") if locale == "tr_TR" else raw
    with localcontext() as ctx:
        ctx.prec = 100
        value = Decimal(canonical).quantize(Decimal("0.01"))
    return _result("FORMAT_VALID", raw=raw, canonical=format(value, ".2f"), currency=currency,
                   fact_verified=False)


def sum_money(items):
    if not items:
        return _result("REVIEW_REQUIRED", ["NO_AMOUNTS"])
    if not isinstance(items, list) or any(not isinstance(i, dict) for i in items):
        return _result("REVIEW_REQUIRED", ["AMOUNT_RECORDS_REQUIRED"])
    checked = [validate_money(i.get("amount"), i.get("currency"), "canonical") for i in items]
    if any(i["status"] != "FORMAT_VALID" for i in checked):
        return _result("REVIEW_REQUIRED", ["INVALID_AMOUNT"])
    if len({i["currency"] for i in checked}) != 1:
        return _result("SOURCE_CONFLICT", ["CURRENCY_CONFLICT"])
    with localcontext() as ctx:
        ctx.prec = 100 + len(str(len(items)))
        total = sum((Decimal(i["canonical"]) for i in checked), Decimal("0"))
    return _result("ARITHMETIC_VALID", amount=format(total, ".2f"), currency=checked[0]["currency"])


def validate_iban(raw):
    if not isinstance(raw, str):
        return _result("INVALID", ["IBAN_STRING_REQUIRED"], raw=raw)
    value = raw.replace(" ", "").upper()
    if not re.fullmatch(r"TR[0-9]{24}", value):
        return _result("INVALID", ["ONLY_TR_IBAN_FORMAT_SUPPORTED"], raw=raw)
    rotated = value[4:] + value[:4]
    digits = "".join(str(ord(c) - 55) if c.isalpha() else c for c in rotated)
    if int(digits) % 97 != 1:
        return _result("INVALID", ["IBAN_CHECKSUM"], raw=raw)
    return _result("FORMAT_VALID", raw=raw, canonical=value, account_exists_verified=False,
                   owner_identity_verified=False)


def validate_tckn(raw):
    if not isinstance(raw, str) or not re.fullmatch(r"[1-9][0-9]{10}", raw):
        return _result("INVALID", ["TCKN_FORMAT"], raw=raw)
    n = list(map(int, raw))
    if ((7 * sum(n[:9:2]) - sum(n[1:8:2])) % 10 != n[9]
            or sum(n[:10]) % 10 != n[10]):
        return _result("INVALID", ["TCKN_CHECKSUM"], raw=raw)
    return _result("FORMAT_VALID", raw=raw, canonical=raw, identity_verified=False)


def critical_field(kind, raw, **kwargs):
    funcs = {"date": validate_date, "case_number": validate_case_number,
             "money": validate_money, "iban": validate_iban, "tckn": validate_tckn}
    if kind not in funcs:
        return _result("REVIEW_REQUIRED", ["UNSUPPORTED_FIELD"], kind=kind, raw=raw)
    return funcs[kind](raw, **kwargs)


def _verified(item):
    """Checks an externally authenticated attestation's shape, not its truth."""
    if (not isinstance(item, dict) or item.get("status") != "VERIFIED"
            or str(item.get("origin", "")).strip().lower() == "llm"):
        return False
    e = item.get("evidence", {})
    return (isinstance(e, dict) and isinstance(e.get("source_sha256"), str)
            and SHA.fullmatch(e["source_sha256"]) is not None
            and all(isinstance(e.get(k), str) and bool(e[k].strip())
                    for k in ("locator", "verifier", "timestamp")))


def make_correction(raw_record, proposed_value, evidence, reviewer, correction_id,
                    reason="", timestamp="", verified=False):
    entry = {"correction_id": correction_id, "raw_record_digest": _digest(raw_record),
             "original_value": deepcopy(raw_record.get("raw_value")),
             "corrected_value": deepcopy(proposed_value), "source_sha256": raw_record.get("source_sha256"),
             "source": raw_record.get("source"), "reason": reason, "verifier": reviewer,
             "timestamp": timestamp, "evidence": deepcopy(evidence), "status": "CANDIDATE_CORRECTION"}
    if verified:
        attest = {"status": "VERIFIED", "evidence": evidence}
        if (not _verified(attest) or evidence.get("verifier") != reviewer
                or evidence.get("source_sha256") != raw_record.get("source_sha256")
                or not reason or not correction_id or not timestamp):
            return _result("REVIEW_REQUIRED", ["CORRECTION_VERIFICATION_INCOMPLETE"], entry=entry)
        entry["status"] = "VERIFIED_CORRECTION"
    entry["entry_digest"] = _digest(entry)
    return _result(entry["status"], entry=entry, raw_retained=True)


def effective_value(raw_record, ledger):
    """No last-write-wins: distinct verified corrections require resolution."""
    applicable = []
    for entry in ledger:
        if entry.get("raw_record_digest") != _digest(raw_record) or entry.get("status") != "VERIFIED_CORRECTION":
            continue
        content = {k: v for k, v in entry.items() if k != "entry_digest"}
        if (entry.get("entry_digest") != _digest(content)
                or entry.get("source_sha256") != raw_record.get("source_sha256")
                or not _verified({"status": "VERIFIED", "evidence": entry.get("evidence")})
                or entry["evidence"].get("source_sha256") != raw_record.get("source_sha256")
                or entry["evidence"].get("verifier") != entry.get("verifier")):
            return _result("REVIEW_REQUIRED", ["LEDGER_INTEGRITY"], value=raw_record.get("raw_value"))
        applicable.append(entry)
    values = {_digest(e["corrected_value"]) for e in applicable}
    if len(values) > 1:
        return _result("SOURCE_CONFLICT", ["CONFLICTING_CORRECTIONS"], value=raw_record.get("raw_value"))
    return _result("VERIFIED_CORRECTION" if applicable else "RAW_UNVERIFIED",
                   value=deepcopy(applicable[0]["corrected_value"] if applicable else raw_record.get("raw_value")),
                   correction_ids=[e["correction_id"] for e in applicable])


def match_records(left, right):
    """identifiers: {case_id/receipt_id/document_id/identity_id: attestation}.

    Each identifier needs value, namespace and authority. Case IDs include year
    in YEAR/number. Supporting fields never promote a match to VERIFIED_MATCH.
    Different identifiers in the same slot veto a same-record link, even when
    unverified; different-document relationships need their own reference proof.
    """
    if (not isinstance(left, dict) or not isinstance(right, dict)
            or any(not isinstance(r.get(k, {}), dict) for r in (left, right)
                   for k in ("identifiers", "supporting"))):
        return _result("REVIEW_REQUIRED", ["RECORD_MAPPING_REQUIRED"])
    conflicts, strong, candidates = [], [], []
    l_ids, r_ids = left.get("identifiers", {}), right.get("identifiers", {})
    for kind in sorted(set(l_ids) & set(r_ids)):
        a, b = l_ids[kind], r_ids[kind]
        if not isinstance(a, dict) or not isinstance(b, dict):
            conflicts.append(kind + ":INVALID_IDENTIFIER")
            continue
        if a.get("value") is None or b.get("value") is None:
            continue
        if any(a.get(k) != b.get(k) for k in ("value", "namespace", "authority")):
            conflicts.append(kind)
            continue
        full = all(isinstance(r.get(k), str) and r[k].strip()
                   for r in (a, b) for k in ("value", "namespace", "authority"))
        valid = kind != "case_id" or validate_case_number(a["value"])["status"] == "FORMAT_VALID"
        if full and valid and kind in {"case_id", "receipt_id", "document_id", "identity_id"} and _verified(a) and _verified(b):
            strong.append(kind)
        else:
            candidates.append(kind)
    supports = []
    for key in sorted(set(left.get("supporting", {})) & set(right.get("supporting", {}))):
        a, b = left["supporting"][key], right["supporting"][key]
        if a == b and a is not None:
            supports.append(key)
        elif key in {"amount", "currency"} and a is not None and b is not None:
            conflicts.append(key)
    if conflicts:
        status = "SOURCE_CONFLICT"
    elif strong and all(str(r.get("origin", "")).strip().lower() != "llm" for r in (left, right)):
        status = "VERIFIED_MATCH"
    elif candidates:
        status = "STRONG_CANDIDATE" if any(k in {"receipt_id", "document_id", "case_id"} for k in candidates) else "CANDIDATE_MATCH"
    elif supports or strong:
        status = "CANDIDATE_MATCH"
    else:
        status = "NO_MATCH"
    return _result(status, ["CONFLICT_VETO"] if conflicts else [], conflicts=conflicts,
                   strong_identifiers=strong, candidate_identifiers=candidates, supporting_matches=supports,
                   verified_identifier_scopes=strong if status == "VERIFIED_MATCH" else [],
                   byte_identity_verified=False)


def validate_rule(rule, as_of, allow_test_rules=False):
    if not isinstance(rule, dict):
        return _result("REVIEW_REQUIRED", ["RULE_MAPPING_REQUIRED"])
    reasons = []
    if rule.get("status") != "VERIFIED":
        reasons.append("RULE_NOT_VERIFIED")
    for k in ("rule_id", "version", "trigger", "legal_basis", "article", "effective_from"):
        if not isinstance(rule.get(k), str) or not rule[k].strip():
            reasons.append("RULE_MISSING_" + k.upper())
    if "effective_until" not in rule:
        reasons.append("EFFECTIVE_UNTIL_REQUIRED_NULL_ALLOWED")
    try:
        anchor, start = _date(as_of), _date(rule.get("effective_from"))
        end = _date(rule["effective_until"]) if rule.get("effective_until") else None
        if anchor < start or (end and (anchor > end or end < start)):
            reasons.append("RULE_OUTSIDE_EFFECTIVE_PERIOD")
    except (ValueError, TypeError):
        reasons.append("RULE_EFFECTIVE_DATE_INVALID")
    source = rule.get("source", {})
    if not _verified(source):
        reasons.append("OFFICIAL_SOURCE_NOT_VERIFIED")
    try:
        url = urlparse(source.get("url", "") if isinstance(source, dict) else "")
        if not isinstance(url.scheme, str):
            raise ValueError("URL_STRING_REQUIRED")
        host = url.hostname
    except (ValueError, TypeError, AttributeError):
        url, host = urlparse(""), None
        reasons.append("OFFICIAL_SOURCE_URL_INVALID")
    if rule.get("test_only") is True:
        if not allow_test_rules or url.scheme != "test":
            reasons.append("TEST_RULE_NOT_ALLOWED")
    elif url.scheme != "https" or host not in OFFICIAL_HOSTS or url.username or url.password:
        reasons.append("OFFICIAL_SOURCE_HOST_UNSUPPORTED")
    if not _verified(rule.get("historical_applicability", {})):
        reasons.append("HISTORICAL_APPLICABILITY_UNVERIFIED")
    if type(rule.get("duration")) is not int or rule.get("duration", 0) <= 0:
        reasons.append("DURATION_INVALID")
    if rule.get("unit") not in ("days", "weeks", "months"):
        reasons.append("UNIT_UNSUPPORTED")
    if rule.get("start_logic") not in ("exclude_trigger", "include_trigger"):
        reasons.append("START_LOGIC_UNSUPPORTED")
    if rule.get("unit") in ("weeks", "months") and rule.get("start_logic") != "exclude_trigger":
        reasons.append("ANNIVERSARY_START_LOGIC_UNSUPPORTED")
    for k in ("weekend_logic", "holiday_logic"):
        if rule.get(k) not in ("none", "next_workday"):
            reasons.append(k.upper() + "_UNSUPPORTED")
    if rule.get("judicial_recess_logic") != "not_applicable":
        reasons.append("RECESS_LOGIC_REQUIRES_SPECIAL_IMPLEMENTATION")
    if rule.get("unit") == "months" and rule.get("month_end_logic") not in ("clamp", "reject_missing_day"):
        reasons.append("MONTH_END_LOGIC_UNSUPPORTED")
    return _result("RULE_VALIDATED" if not reasons else "REVIEW_REQUIRED", reasons,
                   rule_id=rule.get("rule_id"), version=rule.get("version"))


def calculate_deadline(request, registry, calendar, allow_test_rules=False):
    """See synthetic fixtures for complete input. Never returns a final legal deadline.

    effective_until is inclusive. legal_date is expressly selected by the legal
    reviewer; it is not silently inferred from a document or today's date.
    """
    if (not all(isinstance(x, dict) for x in (request, registry, calendar))
            or not isinstance(registry.get("rules", []), list)
            or any(not isinstance(r, dict) for r in registry.get("rules", []))
            or any(not isinstance(request.get(k, {}), dict) for k in
                   ("trigger", "applicability", "exceptions_assessment", "recess_assessment", "human_review"))):
        return _result("REVIEW_REQUIRED", ["INVALID_INPUT_SHAPE"], legal_final=False, calculated_deadline=None)
    base = {"engine_version": ENGINE_VERSION, "legal_final": False,
            "candidates": deepcopy(request.get("candidates", [])), "calculated_deadline": None}
    reasons = []
    trigger, applicability = request.get("trigger", {}), request.get("applicability", {})
    for key, obj in (("TRIGGER", trigger), ("APPLICABILITY", applicability),
                     ("EXCEPTIONS_ASSESSMENT", request.get("exceptions_assessment", {})),
                     ("RECESS_ASSESSMENT", request.get("recess_assessment", {}))):
        if not _verified(obj):
            reasons.append(key + "_UNVERIFIED")
    if request.get("exceptions_assessment", {}).get("outcome") != "none_applicable":
        reasons.append("EXCEPTIONS_UNKNOWN_OR_UNSUPPORTED")
    if request.get("recess_assessment", {}).get("outcome") != "not_applicable":
        reasons.append("RECESS_UNKNOWN_OR_UNSUPPORTED")
    matches = [r for r in registry.get("rules", []) if r.get("rule_id") == request.get("rule_id")
               and r.get("version") == request.get("rule_version")]
    if len(matches) != 1:
        return _result("REVIEW_REQUIRED", reasons + ["RULE_VERSION_MISSING_OR_DUPLICATE"], **base)
    rule = matches[0]
    check = validate_rule(rule, applicability.get("legal_date"), allow_test_rules)
    reasons.extend(check["reasons"])
    if trigger.get("kind") != rule.get("trigger"):
        reasons.append("TRIGGER_TYPE_MISMATCH")
    if applicability.get("rule_id") != rule.get("rule_id") or applicability.get("rule_version") != rule.get("version"):
        reasons.append("APPLICABILITY_RULE_MISMATCH")
    if not _verified(calendar) or calendar.get("holidays_complete") is not True:
        reasons.append("CALENDAR_UNVERIFIED_OR_INCOMPLETE")
    if not all(calendar.get(k) for k in ("calendar_id", "version", "coverage_from", "coverage_until")):
        reasons.append("CALENDAR_METADATA_MISSING")
    weekends = calendar.get("weekend_days")
    if not isinstance(weekends, list) or any(type(v) is not int or not 0 <= v <= 6 for v in weekends):
        reasons.append("WEEKEND_CALENDAR_INVALID")
    if not isinstance(calendar.get("holidays"), list):
        reasons.append("HOLIDAY_CALENDAR_MISSING")
    review = request.get("human_review", {})
    if review.get("decision") == "disagree":
        reasons.append("LEGAL_REVIEWER_DISAGREEMENT")
    if reasons:
        return _result("REVIEW_REQUIRED", reasons, **base)
    effects = []
    try:
        start = _date(trigger.get("date"))
        coverage_start, coverage_end = _date(calendar["coverage_from"]), _date(calendar["coverage_until"])
        holidays = {_date(x) for x in calendar["holidays"]}
        if coverage_start > start or coverage_end < start:
            raise ValueError("TRIGGER_OUTSIDE_CALENDAR_COVERAGE")
        if any(x < coverage_start or x > coverage_end for x in holidays):
            raise ValueError("HOLIDAY_OUTSIDE_DECLARED_COVERAGE")
        duration = rule["duration"]
        if rule["unit"] == "months":
            month_index = start.year * 12 + start.month - 1 + duration
            year, month_zero = divmod(month_index, 12)
            month = month_zero + 1
            maxday = _calendar.monthrange(year, month)[1]
            if start.day > maxday and rule["month_end_logic"] == "reject_missing_day":
                raise ValueError("MONTH_HAS_NO_CORRESPONDING_DAY")
            due = date(year, month, min(start.day, maxday))
            if start.day > maxday:
                effects.append({"effect": "MONTH_END_CLAMP", "to": due.isoformat()})
        else:
            days = duration * (7 if rule["unit"] == "weeks" else 1)
            due = start + timedelta(days=days - (rule["start_logic"] == "include_trigger"))
        unadjusted = due
        # Guard bounds are computational, never legal limits.
        for _ in range(367):
            if not coverage_start <= due <= coverage_end:
                raise ValueError("DEADLINE_OUTSIDE_CALENDAR_COVERAGE")
            why = []
            if rule["weekend_logic"] == "next_workday" and due.weekday() in weekends:
                why.append("WEEKEND")
            if rule["holiday_logic"] == "next_workday" and due in holidays:
                why.append("HOLIDAY")
            if not why:
                break
            effects.append({"date": due.isoformat(), "effect": why})
            due += timedelta(days=1)
        else:
            raise ValueError("CALENDAR_ITERATION_GUARD")
    except (ValueError, TypeError, OverflowError) as exc:
        return _result("REVIEW_REQUIRED", [str(exc)], **base)
    calc_digest = _digest({"request": {k: v for k, v in request.items() if k not in {"human_review", "candidates"}},
                           "rule": rule, "calendar": calendar, "engine": ENGINE_VERSION})
    reviewed = (_verified(review) and review.get("decision") == "agree"
                and review.get("calculation_digest") == calc_digest)
    base.update(trigger_date=start.isoformat(), rule_id=rule["rule_id"], rule_version=rule["version"],
                legal_date=applicability["legal_date"], duration=duration, unit=rule["unit"],
                start_logic=rule["start_logic"], calendar_id=calendar["calendar_id"],
                calendar_version=calendar["version"], unadjusted_deadline=unadjusted.isoformat(),
                calculated_deadline=due.isoformat(), effects=effects, calculation_digest=calc_digest,
                human_reviewed=reviewed)
    return _result("HUMAN_REVIEWED_CALCULATION" if reviewed else "CALCULATED_REVIEW_REQUIRED",
                   [] if reviewed else ["HUMAN_REVIEW_REQUIRED_FOR_THIS_CALCULATION"], **base)


def evaluate_closure(record):
    """Separate payment/obligation/submission/outcome/closure evidence dimensions.

    Payments require unique receipt IDs and verified allocations to an obligation.
    Full arithmetic payment never implies performance, finality or case closure.
    A closure can also be evidenced without any monetary obligation.
    """
    out = {"payment_state": "OPEN", "obligation_state": "OPEN", "submission_state": "OPEN",
           "court_outcome_state": "COURT_OUTCOME_PENDING", "case_state": "OPEN", "legal_final": False}
    if (not isinstance(record, dict) or not isinstance(record.get("payments", []), list)
            or any(not isinstance(p, dict) or not isinstance(p.get("allocation", {}), dict)
                   for p in record.get("payments", []))
            or any(not isinstance(record.get(k, {}), dict) for k in
                   ("obligation", "submission", "performance", "court_outcome", "closure", "human_review"))):
        return _result("REVIEW_REQUIRED", ["INVALID_INPUT_SHAPE"], **out)
    reasons, payments = [], record.get("payments", [])
    if payments:
        out["payment_state"] = "PERFORMANCE_EVIDENCE_FOUND"
    obligation = record.get("obligation", {})
    valid, seen = [], set()
    for p in payments:
        if not _verified(p) or not _verified(p.get("allocation", {})):
            reasons.append("PAYMENT_OR_ALLOCATION_UNVERIFIED")
            continue
        if not p.get("receipt_id") or p["receipt_id"] in seen:
            reasons.append("RECEIPT_MISSING_OR_DUPLICATE")
            continue
        seen.add(p["receipt_id"])
        if p["allocation"].get("obligation_id") != obligation.get("obligation_id") or not obligation.get("obligation_id"):
            reasons.append("PAYMENT_WRONG_OBLIGATION")
            continue
        money = validate_money(p.get("amount"), p.get("currency"), "canonical")
        if money["status"] != "FORMAT_VALID" or Decimal(money.get("canonical", "0")) <= 0:
            reasons.append("PAYMENT_AMOUNT_INVALID")
            continue
        valid.append({"amount": money["canonical"], "currency": money["currency"]})
    if valid:
        out["payment_state"] = "PAYMENT_VERIFIED"
        total = sum_money(valid)
        out["verified_total"] = total
        expected = validate_money(obligation.get("amount"), obligation.get("currency"), "canonical")
        if total["status"] != "ARITHMETIC_VALID":
            reasons.append("PAYMENT_CURRENCY_CONFLICT")
        elif not _verified(obligation) or expected["status"] != "FORMAT_VALID":
            reasons.append("OBLIGATION_AMOUNT_UNVERIFIED")
        elif total["currency"] != expected["currency"]:
            reasons.append("OBLIGATION_CURRENCY_CONFLICT")
        elif Decimal(total["amount"]) == Decimal(expected["canonical"]) and not reasons:
            out["payment_state"] = "PAYMENT_COMPLETE"
        elif Decimal(total["amount"]) < Decimal(expected["canonical"]):
            reasons.append("PARTIAL_PAYMENT")
        else:
            reasons.append("PAYMENT_RECONCILIATION_REQUIRED")
    case_id = record.get("case_id")
    def same_case(e):
        return bool(case_id) and _verified(e) and e.get("case_id") == case_id
    submission = record.get("submission", {})
    if same_case(submission):
        out["submission_state"] = "COURT_SUBMISSION_VERIFIED"
    performance = record.get("performance", {})
    if (same_case(performance) and performance.get("obligation_id") == obligation.get("obligation_id")
            and bool(obligation.get("obligation_id")) and performance.get("decision") == "performed"):
        out["obligation_state"] = "OBLIGATION_PERFORMED"
    outcome = record.get("court_outcome", {})
    if same_case(outcome):
        out["court_outcome_state"] = "COURT_OUTCOME_VERIFIED"
    closure, review = record.get("closure", {}), record.get("human_review", {})
    closure_digest = _digest({k: v for k, v in record.items() if k != "human_review"})
    if (same_case(closure) and same_case(outcome) and closure.get("decision") == "closed"
            and closure.get("outcome_source_sha256") == outcome["evidence"]["source_sha256"]
            and closure.get("finality_assessed") is True and closure.get("open_obligations_assessed") is True
            and closure.get("finality_status") == "FINAL"
            and closure.get("open_obligations_status") == "NONE"
            and same_case(review) and review.get("decision") == "agree"
            and review.get("record_digest") == closure_digest and not reasons):
        out["case_state"] = "CASE_CLOSURE_VERIFIED"
    elif closure:
        reasons.append("CLOSURE_EVIDENCE_OR_REVIEW_INCOMPLETE")
    out["record_digest"] = closure_digest
    return _result("REVIEW_REQUIRED" if reasons else "EVIDENCE_EVALUATED", reasons, **out)
