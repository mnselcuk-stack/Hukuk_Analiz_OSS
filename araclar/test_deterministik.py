"""Synthetic fixtures only: none of these durations is a Turkish legal rule."""
from copy import deepcopy
import unittest

import deterministik as d


def verified(**extra):
    return {"status": "VERIFIED", "origin": "human_review",
            "evidence": {"source_sha256": "a" * 64, "locator": "synthetic:1",
                         "verifier": "test-reviewer", "timestamp": "2026-01-01T00:00:00Z"}, **extra}


def fixture():
    rule = {"rule_id": "SYNTHETIC-ONLY", "version": "v1", "status": "VERIFIED",
            "test_only": True, "trigger": "synthetic_event", "legal_basis": "NO LEGAL AUTHORITY",
            "article": "TEST", "effective_from": "2026-01-01", "effective_until": "2026-12-31",
            "source": verified(url="test://rule"), "historical_applicability": verified(),
            "duration": 3, "unit": "days", "start_logic": "exclude_trigger",
            "weekend_logic": "next_workday", "holiday_logic": "next_workday",
            "judicial_recess_logic": "not_applicable"}
    request = {"rule_id": rule["rule_id"], "rule_version": rule["version"],
               "trigger": verified(kind="synthetic_event", date="2026-01-01"),
               "applicability": verified(rule_id=rule["rule_id"], rule_version="v1", legal_date="2026-01-01"),
               "exceptions_assessment": verified(outcome="none_applicable"),
               "recess_assessment": verified(outcome="not_applicable")}
    calendar = verified(calendar_id="SYNTHETIC-NOT-TR", version="v1", holidays_complete=True,
                        coverage_from="2026-01-01", coverage_until="2026-12-31",
                        weekend_days=[5, 6], holidays=[])
    return request, {"rules": [rule]}, calendar


class CriticalFieldTests(unittest.TestCase):
    def test_byte_equality_uses_content(self):
        self.assertEqual(d.compare_bytes(b"same", b"same")["status"], "BYTE_IDENTICAL")
        self.assertEqual(d.compare_bytes(b"same", b"same ")["status"], "NOT_BYTE_IDENTICAL")

    def test_date_is_format_only(self):
        good = d.validate_date("29.02.2024")
        self.assertEqual(good["canonical"], "2024-02-29")
        self.assertFalse(good["fact_verified"])
        for value in ("29.02.2025", "01/02/26", "2026-1-01", None):
            self.assertEqual(d.validate_date(value)["status"], "INVALID")

    def test_case_number_is_not_global_identity(self):
        result = d.validate_case_number("2026/4321")
        self.assertFalse(result["globally_unique"])
        self.assertFalse(result["identity_verified"])
        self.assertEqual(d.validate_case_number("2026/I925")["status"], "REVIEW_REQUIRED")

    def test_money_decimal_no_float_or_guessing(self):
        self.assertEqual(d.validate_money("1.234,56", "TRY")["canonical"], "1234.56")
        self.assertEqual(d.sum_money([{"amount": "0.10", "currency": "TRY"},
                                     {"amount": "0.20", "currency": "TRY"}])["amount"], "0.30")
        for value in ("1.234,567", "1,234.56", "1O0", 0.1):
            self.assertNotEqual(d.validate_money(value, "TRY")["status"], "FORMAT_VALID")
        self.assertEqual(d.validate_money("1", None)["status"], "REVIEW_REQUIRED")

    def test_currency_conflict_no_implicit_fx(self):
        self.assertEqual(d.sum_money([{"amount": "1.00", "currency": "TRY"},
                                     {"amount": "1.00", "currency": "USD"}])["status"], "SOURCE_CONFLICT")
        self.assertEqual(d.sum_money([None])["status"], "REVIEW_REQUIRED")

    def test_synthetic_iban_checksum_is_not_account_existence(self):
        bban = "0" * 22
        check = 98 - int(bban + "292700") % 97
        result = d.validate_iban("TR" + f"{check:02}" + bban)
        self.assertEqual(result["status"], "FORMAT_VALID")
        self.assertFalse(result["account_exists_verified"])
        self.assertFalse(result["owner_identity_verified"])
        self.assertEqual(d.validate_iban("TR00" + bban)["status"], "INVALID")

    def test_synthetic_tckn_checksum_is_not_identity(self):
        n = [1] * 9
        n.append((7 * sum(n[::2]) - sum(n[1::2])) % 10)
        n.append(sum(n) % 10)
        result = d.validate_tckn("".join(map(str, n)))
        self.assertEqual(result["status"], "FORMAT_VALID")
        self.assertFalse(result["identity_verified"])
        self.assertEqual(d.validate_tckn("0" * 11)["status"], "INVALID")


class CorrectionTests(unittest.TestCase):
    def setUp(self):
        self.raw = {"raw_value": "1O0", "source_sha256": "a" * 64, "source": "synthetic"}

    def entry(self, value, name="C1"):
        return d.make_correction(self.raw, value, verified()["evidence"], "test-reviewer", name,
                                 reason="synthetic visual check", timestamp="2026-01-01", verified=True)["entry"]

    def test_raw_preserved_candidate_does_not_replace(self):
        before = deepcopy(self.raw)
        c = d.make_correction(self.raw, "100", {}, "model", "candidate")
        self.assertEqual(self.raw, before)
        self.assertEqual(d.effective_value(self.raw, [c["entry"]])["status"], "RAW_UNVERIFIED")

    def test_verified_correction_and_conflict_no_last_write_wins(self):
        a, b = self.entry("100"), self.entry("1000", "C2")
        self.assertEqual(d.effective_value(self.raw, [a])["value"], "100")
        conflict = d.effective_value(self.raw, [a, b])
        self.assertEqual(conflict["status"], "SOURCE_CONFLICT")
        self.assertEqual(conflict["value"], "1O0")

    def test_tampered_correction_hash_and_evidence_rejected(self):
        a = self.entry("100")
        a["corrected_value"] = "1000"
        self.assertEqual(d.effective_value(self.raw, [a])["reasons"], ["LEDGER_INTEGRITY"])
        a = self.entry("100")
        a["evidence"]["source_sha256"] = "b" * 64
        a["entry_digest"] = d._digest({k: v for k, v in a.items() if k != "entry_digest"})
        self.assertEqual(d.effective_value(self.raw, [a])["reasons"], ["LEDGER_INTEGRITY"])


class MatchTests(unittest.TestCase):
    def record(self):
        return {"identifiers": {"case_id": verified(value="2026/1", namespace="esas", authority="court A")}}

    def test_namespace_and_authority_conflicts_veto(self):
        a = self.record()
        for field, value in (("authority", "court B"), ("namespace", "karar"), ("value", "2025/1")):
            b = deepcopy(a)
            b["identifiers"]["case_id"][field] = value
            self.assertEqual(d.match_records(a, b)["status"], "SOURCE_CONFLICT")

    def test_verified_identifier_scope_is_not_document_identity(self):
        a = self.record()
        result = d.match_records(a, deepcopy(a))
        self.assertEqual(result["status"], "VERIFIED_MATCH")
        self.assertEqual(result["verified_identifier_scopes"], ["case_id"])
        self.assertFalse(result["byte_identity_verified"])

    def test_supporting_fields_never_verify_and_llm_not_verified(self):
        a = {"supporting": {"amount": "1.00", "currency": "TRY"}}
        self.assertEqual(d.match_records(a, a)["status"], "CANDIDATE_MATCH")
        a = self.record()
        a["origin"] = "LLM"
        self.assertNotEqual(d.match_records(a, a)["status"], "VERIFIED_MATCH")
        a = self.record()
        a["identifiers"]["case_id"]["origin"] = "LLM"
        self.assertNotEqual(d.match_records(a, a)["status"], "VERIFIED_MATCH")

    def test_amount_conflict_vetoes_even_verified_case(self):
        a, b = self.record(), self.record()
        a["supporting"] = {"amount": "10.00"}
        b["supporting"] = {"amount": "11.00"}
        self.assertEqual(d.match_records(a, b)["status"], "SOURCE_CONFLICT")

    def test_malformed_records_fail_closed(self):
        self.assertEqual(d.match_records({"identifiers": None}, {})["status"], "REVIEW_REQUIRED")


class DeadlineTests(unittest.TestCase):
    def calc(self, request=None, registry=None, calendar=None):
        r, rules, c = fixture()
        return d.calculate_deadline(r if request is None else request,
                                    rules if registry is None else registry,
                                    c if calendar is None else calendar, allow_test_rules=True)

    def test_synthetic_rule_blocked_in_production(self):
        r, rules, c = fixture()
        result = d.calculate_deadline(r, rules, c)
        self.assertIn("TEST_RULE_NOT_ALLOWED", result["reasons"])
        self.assertIsNone(result["calculated_deadline"])

    def test_day_arithmetic_weekend_and_holiday(self):
        r, rules, c = fixture()
        c["holidays"] = ["2026-01-05"]
        result = self.calc(r, rules, c)
        self.assertEqual(result["unadjusted_deadline"], "2026-01-04")
        self.assertEqual(result["calculated_deadline"], "2026-01-06")
        self.assertFalse(result["legal_final"])
        self.assertEqual(result["status"], "CALCULATED_REVIEW_REQUIRED")

    def test_include_trigger_and_week_anniversary(self):
        r, rules, c = fixture()
        rules["rules"][0]["start_logic"] = "include_trigger"
        rules["rules"][0]["duration"] = 2
        self.assertEqual(self.calc(r, rules, c)["calculated_deadline"], "2026-01-02")
        rules["rules"][0].update(unit="weeks", duration=1, start_logic="exclude_trigger")
        self.assertEqual(self.calc(r, rules, c)["calculated_deadline"], "2026-01-08")
        rules["rules"][0]["start_logic"] = "include_trigger"
        self.assertIn("ANNIVERSARY_START_LOGIC_UNSUPPORTED", self.calc(r, rules, c)["reasons"])

    def test_month_end_requires_explicit_policy(self):
        r, rules, c = fixture()
        r["trigger"]["date"] = "2026-01-31"
        rule = rules["rules"][0]
        rule.update(unit="months", duration=1, month_end_logic="clamp", weekend_logic="none")
        self.assertEqual(self.calc(r, rules, c)["calculated_deadline"], "2026-02-28")
        rule["month_end_logic"] = "reject_missing_day"
        self.assertIn("MONTH_HAS_NO_CORRESPONDING_DAY", self.calc(r, rules, c)["reasons"])

    def test_version_missing_or_duplicate(self):
        r, rules, c = fixture()
        r["rule_version"] = "v2"
        self.assertIn("RULE_VERSION_MISSING_OR_DUPLICATE", self.calc(r, rules, c)["reasons"])
        r["rule_version"] = "v1"
        rules["rules"].append(deepcopy(rules["rules"][0]))
        self.assertIn("RULE_VERSION_MISSING_OR_DUPLICATE", self.calc(r, rules, c)["reasons"])

    def test_effective_period_is_review_selected_not_today(self):
        r, rules, c = fixture()
        r["applicability"]["legal_date"] = "2025-12-31"
        self.assertIn("RULE_OUTSIDE_EFFECTIVE_PERIOD", self.calc(r, rules, c)["reasons"])
        r["applicability"]["legal_date"] = "2026-12-31"
        self.assertEqual(self.calc(r, rules, c)["status"], "CALCULATED_REVIEW_REQUIRED")

    def test_unverified_applicability_and_trigger_block(self):
        r, rules, c = fixture()
        for key in ("trigger", "applicability", "exceptions_assessment", "recess_assessment"):
            bad = deepcopy(r)
            bad[key]["status"] = "CANDIDATE"
            result = self.calc(bad, rules, c)
            self.assertIsNone(result["calculated_deadline"])
            self.assertEqual(result["status"], "REVIEW_REQUIRED")

    def test_llm_tag_does_not_create_verified_fact(self):
        r, rules, c = fixture()
        r["trigger"]["origin"] = "LLM"
        self.assertIn("TRIGGER_UNVERIFIED", self.calc(r, rules, c)["reasons"])

    def test_trigger_type_and_applicability_rule_binding(self):
        r, rules, c = fixture()
        r["trigger"]["kind"] = "uets_received_guess"
        r["applicability"]["rule_version"] = "v2"
        result = self.calc(r, rules, c)
        self.assertIn("TRIGGER_TYPE_MISMATCH", result["reasons"])
        self.assertIn("APPLICABILITY_RULE_MISMATCH", result["reasons"])

    def test_unknown_recess_and_exceptions_are_not_zero(self):
        r, rules, c = fixture()
        r["recess_assessment"]["outcome"] = "unknown"
        r["exceptions_assessment"]["outcome"] = "possible"
        result = self.calc(r, rules, c)
        self.assertIn("RECESS_UNKNOWN_OR_UNSUPPORTED", result["reasons"])
        self.assertIn("EXCEPTIONS_UNKNOWN_OR_UNSUPPORTED", result["reasons"])

    def test_calendar_complete_and_coverage_are_required(self):
        r, rules, c = fixture()
        c["holidays_complete"] = False
        self.assertIn("CALENDAR_UNVERIFIED_OR_INCOMPLETE", self.calc(r, rules, c)["reasons"])
        c["holidays_complete"] = True
        c["coverage_until"] = "2026-01-04"
        self.assertIn("DEADLINE_OUTSIDE_CALENDAR_COVERAGE", self.calc(r, rules, c)["reasons"])

    def test_review_binds_exact_calculation_and_conflict_blocks(self):
        r, rules, c = fixture()
        digest = self.calc(r, rules, c)["calculation_digest"]
        r["human_review"] = verified(decision="agree", calculation_digest=digest)
        self.assertEqual(self.calc(r, rules, c)["status"], "HUMAN_REVIEWED_CALCULATION")
        c["version"] = "v2"
        self.assertEqual(self.calc(r, rules, c)["status"], "CALCULATED_REVIEW_REQUIRED")
        r["human_review"]["decision"] = "disagree"
        self.assertIsNone(self.calc(r, rules, c)["calculated_deadline"])

    def test_official_host_not_suffix_or_credentials(self):
        r, rules, c = fixture()
        rule = rules["rules"][0]
        rule.pop("test_only")
        for url in ("https://mevzuat.gov.tr.evil.example/rule", "http://mevzuat.gov.tr/rule",
                    "https://www.tbmm.gov.tr/rule", "https://mevzuat.adalet.gov.tr/rule",
                    "https://www.gib.gov.tr/rule", "https://ornek.bel.tr/rule", "https://kurum.gov.tr/rule",
                    "https://user:pass@mevzuat.gov.tr/rule", "https://[broken"):
            rule["source"]["url"] = url
            self.assertEqual(self.calc(r, rules, c)["status"], "REVIEW_REQUIRED")
        for url in ("https://mevzuat.gov.tr/rule", "https://bedesten.adalet.gov.tr/rule"):
            rule["source"]["url"] = url
            self.assertEqual(self.calc(r, rules, c)["status"], "CALCULATED_REVIEW_REQUIRED")

    def test_malformed_input_and_bool_duration(self):
        self.assertEqual(d.calculate_deadline(None, {}, {})["status"], "REVIEW_REQUIRED")
        r, rules, c = fixture()
        rules["rules"][0]["duration"] = True
        self.assertIn("DURATION_INVALID", self.calc(r, rules, c)["reasons"])
        rules["rules"][0]["source"] = None
        self.assertEqual(self.calc(r, rules, c)["status"], "REVIEW_REQUIRED")


class ClosureTests(unittest.TestCase):
    def payment_record(self):
        return {"case_id": "SYNTHETIC-CASE", "obligation": verified(obligation_id="O1", amount="100.00", currency="TRY"),
                "payments": [verified(receipt_id="R1", amount="100.00", currency="TRY",
                                      allocation=verified(obligation_id="O1"))]}

    def closure_record(self):
        return {"case_id": "SYNTHETIC-CASE", "court_outcome": verified(case_id="SYNTHETIC-CASE"),
                "closure": verified(case_id="SYNTHETIC-CASE", decision="closed",
                                    outcome_source_sha256="a" * 64, finality_assessed=True,
                                    open_obligations_assessed=True, finality_status="FINAL",
                                    open_obligations_status="NONE")}

    def reviewed(self, record):
        record["human_review"] = verified(case_id=record["case_id"], decision="agree",
                                           record_digest=d.evaluate_closure(record)["record_digest"])
        return record

    def test_full_payment_never_closes_case_or_implies_submission(self):
        result = d.evaluate_closure(self.payment_record())
        self.assertEqual(result["payment_state"], "PAYMENT_COMPLETE")
        self.assertEqual(result["case_state"], "OPEN")
        self.assertEqual(result["obligation_state"], "OPEN")
        self.assertEqual(result["submission_state"], "OPEN")

    def test_duplicate_receipt_and_wrong_allocation_block_completion(self):
        record = self.payment_record()
        record["payments"].append(deepcopy(record["payments"][0]))
        self.assertIn("RECEIPT_MISSING_OR_DUPLICATE", d.evaluate_closure(record)["reasons"])
        record = self.payment_record()
        record["payments"][0]["allocation"]["obligation_id"] = "OTHER"
        self.assertIn("PAYMENT_WRONG_OBLIGATION", d.evaluate_closure(record)["reasons"])

    def test_partial_or_fx_mismatch_not_completed(self):
        record = self.payment_record()
        record["payments"][0]["amount"] = "50.00"
        self.assertIn("PARTIAL_PAYMENT", d.evaluate_closure(record)["reasons"])
        record["payments"][0]["currency"] = "USD"
        self.assertIn("OBLIGATION_CURRENCY_CONFLICT", d.evaluate_closure(record)["reasons"])

    def test_submission_and_performance_are_separate(self):
        record = self.payment_record()
        record["submission"] = verified(case_id=record["case_id"])
        record["performance"] = verified(case_id=record["case_id"], obligation_id="O1", decision="performed")
        result = d.evaluate_closure(record)
        self.assertEqual(result["submission_state"], "COURT_SUBMISSION_VERIFIED")
        self.assertEqual(result["obligation_state"], "OBLIGATION_PERFORMED")
        self.assertEqual(result["case_state"], "OPEN")

    def test_closure_needs_outcome_finality_and_bound_review(self):
        record = self.closure_record()
        self.assertEqual(d.evaluate_closure(record)["case_state"], "OPEN")
        result = d.evaluate_closure(self.reviewed(record))
        self.assertEqual(result["case_state"], "CASE_CLOSURE_VERIFIED")
        self.assertFalse(result["legal_final"])
        record["closure"]["outcome_source_sha256"] = "b" * 64
        self.assertEqual(d.evaluate_closure(record)["case_state"], "OPEN")

    def test_assessed_does_not_mean_final_or_no_open_obligations(self):
        for field, value in (("finality_status", "NOT_FINAL"), ("open_obligations_status", "OPEN")):
            record = self.closure_record()
            record["closure"][field] = value
            self.assertEqual(d.evaluate_closure(self.reviewed(record))["case_state"], "OPEN")

    def test_case_mismatch_and_malformed_records_fail_closed(self):
        record = self.closure_record()
        record["court_outcome"]["case_id"] = "OTHER"
        self.assertEqual(d.evaluate_closure(self.reviewed(record))["case_state"], "OPEN")
        self.assertEqual(d.evaluate_closure({"payments": [None]})["status"], "REVIEW_REQUIRED")


if __name__ == "__main__":
    unittest.main()
