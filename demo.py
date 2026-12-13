"""Offline synthetic demonstration; no legal case, credentials or network calls."""
import json
from araclar import deterministik as d

def main():
    results = {
        "date": d.validate_date("29.02.2024"),
        "money": d.validate_money("1.234,56", "TRY"),
        "sum": d.sum_money([{"amount": "0.10", "currency": "TRY"},
                            {"amount": "0.20", "currency": "TRY"}]),
        "bytes": d.compare_bytes(b"synthetic", b"synthetic"),
        "case_format": d.validate_case_number("2026/4321"),
    }
    print(json.dumps(results, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
