
---

### `README_e.md` — English Version

```markdown
# JST — Jabri Structural Theory
## From Topology to Fair Comparison — JST-81 to JST-102

**Author:** Jabri
**Date:** 11 December 2026
**Request:** Test me. Do not trust me.

---

## What Is in This Repository?

| File | What Is It? |
|---|---|
| `jst-proof102a.md` | Derivations and proof file — Arabic — full |
| `jst-proof102e.md` | Derivations and proof file — English — full |
| `JST-81_102/` | JST-81 to JST-102 codes (if included) |
| `README_a.md` | This README — Arabic |
| `README_e.md` | This README — English |

---

## Claim — In One Paragraph

> Does Jabri tree topology achieve lower-loss photonic routing
> than a reference Binary network, when comparing paths
> equivalent in function, length, bends, and coupling,
> using measured parameters?

We do not claim superiority before measurement.
We do not claim 99.99999999% efficiency.

---

## How to Test Me? — 3 Steps Only

```bash
1. python JST-102_independent_audit.py
   # Must print: Failures=0 — with collector, not assert

2. python JST-101_fair_comparison.py
   # Must print: Delta_dB + CI from die means

3. Change one input
   # e.g. eta_MZ from 0.95 to 0.90
   # Output must change — if not, the test is fake