#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TAURIX Quant Lab — Micro Futures Hidden Friction & Slippage Auditor (Open-Source Sample)
Zero external dependencies (Python standard library only).

Compares API-reported fees vs. true broker balance delta per round-turn contract,
plus theoretical signal fill vs. actual execution fill (slippage drag).

Full production suite (Atomic O_EXCL Anti-Hedge Lock, Weekly Slippage Auditor,
SHA-256 SQLite Black-Box Ledger & Web Kill-Switch):
  https://taurixlab.gumroad.com/l/taurix-guard-kit
"""

import argparse
import csv
from decimal import Decimal, ROUND_HALF_UP
import sys


def q2(val: Decimal) -> Decimal:
    return val.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def audit_rows(rows: list[dict]) -> dict:
    total_cts = Decimal("0")
    total_api_fees = Decimal("0")
    total_real_fees = Decimal("0")
    total_slippage_usd = Decimal("0")

    for r in rows:
        cts = Decimal(str(r["contracts"]))
        api_fee = Decimal(str(r["api_fee_usd"]))
        gross_pnl = Decimal(str(r["gross_pnl_usd"]))
        net_balance_delta = Decimal(str(r["broker_balance_delta_usd"]))
        slip_ticks = Decimal(str(r.get("slippage_ticks", "0")))
        tick_value = Decimal(str(r.get("tick_value_usd", "1.25")))

        real_fee = gross_pnl - net_balance_delta
        total_cts += cts
        total_api_fees += api_fee
        total_real_fees += real_fee
        total_slippage_usd += slip_ticks * tick_value * cts

    if total_cts <= 0:
        raise ValueError("No contracts found to audit.")

    api_per_ct = total_api_fees / total_cts
    real_per_ct = total_real_fees / total_cts
    hidden_pct = ((real_per_ct - api_per_ct) / api_per_ct * Decimal("100")) if api_per_ct > 0 else Decimal("0")
    all_in_per_ct = (total_real_fees + total_slippage_usd) / total_cts

    return {
        "trades": len(rows),
        "contracts": int(total_cts),
        "api_per_ct": q2(api_per_ct),
        "real_per_ct": q2(real_per_ct),
        "hidden_pct": q2(hidden_pct),
        "slippage_usd": q2(total_slippage_usd),
        "all_in_per_ct": q2(all_in_per_ct),
        "hidden_total_usd": q2((total_real_fees - total_api_fees) + total_slippage_usd),
    }


def print_report(res: dict) -> None:
    print("=" * 64)
    print("  TAURIX QUANT LAB — REAL FRICTION & SLIPPAGE AUDIT REPORT")
    print("=" * 64)
    print(f"  Audited Trades        : {res['trades']}")
    print(f"  Total Contracts       : {res['contracts']}")
    print(f"  API Reported Fee / ct : ${res['api_per_ct']}")
    print(f"  True Reconciled / ct  : ${res['real_per_ct']}  (+{res['hidden_pct']}% hidden fee drag)")
    print(f"  Measured Slippage     : ${res['slippage_usd']}")
    print(f"  All-In True Cost / ct : ${res['all_in_per_ct']}")
    print(f"  Invisible Cost Total  : ${res['hidden_total_usd']}")
    print("-" * 64)
    print("  Full 4-Module Protection Suite: https://taurixlab.gumroad.com")
    print("  Amazon Treatises (ES & EN)    : https://a.co/d/0cwAtz6i")
    print("=" * 64)


def main() -> int:
    ap = argparse.ArgumentParser(description="TAURIX Micro Futures Hidden Friction Auditor")
    ap.add_argument("--csv", help="Path to CSV file with trade logs")
    ap.add_argument("--demo", action="store_true", help="Run built-in MES/MNQ benchmark demo")
    args = ap.parse_args()

    if args.csv:
        with open(args.csv, encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
    else:
        rows = [
            {"contracts": "3", "api_fee_usd": "2.16", "gross_pnl_usd": "125.00", "broker_balance_delta_usd": "121.34", "slippage_ticks": "2", "tick_value_usd": "1.25"},
            {"contracts": "5", "api_fee_usd": "3.60", "gross_pnl_usd": "-80.00", "broker_balance_delta_usd": "-86.10", "slippage_ticks": "2", "tick_value_usd": "1.25"},
            {"contracts": "2", "api_fee_usd": "1.44", "gross_pnl_usd": "65.00", "broker_balance_delta_usd": "62.56", "slippage_ticks": "1", "tick_value_usd": "1.25"},
        ]

    res = audit_rows(rows)
    print_report(res)
    return 0


if __name__ == "__main__":
    sys.exit(main())
