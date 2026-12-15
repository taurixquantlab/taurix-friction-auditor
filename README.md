# 🛡️ TAURIX Quant Lab — Micro Futures Hidden Friction Auditor (`audit_real_fees.py`)

[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-stdlib%20only-10b981.svg)](#)
[![License: MIT](https://img.shields.io/badge/license-MIT-f2d68a.svg)](LICENSE)

> **Open-source auditing sample from [TAURIX Quant Lab](https://taurixlab.gumroad.com).**  
> Reconcile your real broker balance deltas against what your trading API reports in its `"fees"` column — exposing hidden round-turn commissions and live slippage drag in Micro futures (`MES`, `MNQ`, `MGC`, `MCL`).

---

## 🔬 Why This Tool Exists (Real Audited Data)

Across **2,106 reconciled trades (6,279 Micro futures contracts)**, we found a silent discrepancy that invalidates most retail backtests:

| Metric | Platform API `"fees"` | True Reconciled Cost | Impact |
|---|---:|---:|---|
| **Round-Turn Commission** | `$0.72 / ct` | **`$1.22 / ct`** | **`+69.4%` hidden cost** |
| **Prop-Firm Payouts (400 paths)** | `$77,718` (central) | **`$18,986`** (pessimistic) | **`-75.6%` payout collapse** |

---

## ⚡ Quick Start (Zero External Dependencies)

```bash
# 1. Run with the included sample CSV
python audit_real_fees.py --csv sample_trades.csv

# 2. Or run the built-in benchmark demo
python audit_real_fees.py --demo
```

---

## 📚 Go Deeper — Official TAURIX Quant Lab Resources

This repository is a free, verifiable engineering sample. For the full production architecture, 11-year studies, and fail-safe execution modules:

| Resource | Format | Link |
|---|---|---|
| 🎁 **TAURIX Free Starter Pack** | PDF (ES + EN) + 4 Checklists (`$0`) | [Download Free ($0)](https://taurixlab.gumroad.com/l/taurix-starter-free) |
| 📗 **Prop-Firm Systems Engineering (EN)** | Amazon Kindle (`$9.99`) & Color Paperback (`$49.99`) | [Buy on Amazon (EN)](https://a.co/d/0cwAtz6i) |
| 📘 **Tratado Técnico TAURIX (ES)** | Amazon Kindle (`$9.99`) & Tapa Blanda Color (`$49.99`) | [Comprar en Amazon (ES)](https://a.co/d/0hZdgb2B) |
| 🛡️ **TAURIX Prop-Firm Guard Kit v1.0** | 4 Production Python Modules (`$99` · Code `TAURIX15`) | [Get Guard Kit](https://taurixlab.gumroad.com/l/taurix-guard-kit) |
| 🏛️ **Complete Quant Lab Bundle** | Both Treatises + Guard Kit (`$119` · Save `$68`) | [Get Complete Bundle](https://taurixlab.gumroad.com/l/taurix-complete-bundle) |
| 📡 **Telegram Quant Channel (24/7)** | Daily NY Premarket Briefs & Weekly Studies | [Join @TaurixQuantLab](https://t.me/TaurixQuantLab) |

---

## 🛡️ Anti-Scam & Transparency Policy
- ❌ We **NEVER** sell trade signals or alerts.
- ❌ We **NEVER** manage third-party accounts or funds.
- ✅ All research is pre-registered, reconciled against real costs, and strictly educational / software engineering.
