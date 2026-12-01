# v9.0.0 — Jabri Odd-Even Theory

**Al-Jabri's Odd-Even Number Theory**
Root General — The Leaf-to-Barrier Theorem

> Supersedes v8.0.0 (The Tides Between Collatz and Al-Jabri).
> Tides described the shape. Odd/Even describes the mechanism.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24729703.svg)](https://doi.org/10.5281/zenodo.24729703)

| | |
| --- | --- |
| **Release** | [v9.0.0](https://github.com/Jabri-web/Jabri_Checkout/releases/tag/v9.0.0) |
| **Repo** | [github.com/Jabri-web/Jabri_Checkout](https://github.com/Jabri-web/Jabri_Checkout) |
| **Zenodo** | [zenodo.org/records/24729703](https://zenodo.org/records/24729703) |
| **DOI** | [doi.org/10.5281/zenodo.24729703](https://doi.org/10.5281/zenodo.24729703) |

---

## What is this?

A general theory of the First Barrier in a merged deterministic DAG with a neck of width 1:

- The first $M^*$ meeting on any outside path cannot be low.
- The first meeting is always deep.
- Hence every pair meeting there is qualified, and $S(v) \ge L-1$.

**Lock:** Def. 0.0 — $S$ compressed, $S(n)$ always odd. This is the only definition used in v9.0.0.

---

## What changed in v9.0.0

| v8.0.0 | v9.0.0 |
| --- | --- |
| "Tides" metaphor | **Odd-Even Number Theory** |
| Barrier as a wall | **Barrier as a parity consequence of distance from $G_H$** |
| No parity definition | **Definition of Parity of a meeting added** |

What stayed the same:

- Conditional Barrier (Restricted) — unchanged.
- All Code 40 empirical evidence — carried over, unchanged.

---

## Core definitions

| Symbol | Definition |
| --- | --- |
| $H$ | Root reached by every path in the basin |
| $L$ | First $d$ with $W_H(d) \ne 1$ |
| $N_H$ | Neck: unique nodes in levels $0 \dots L-1$ |
| $G_H$ | Neck end: unique node at $d = L-1$ |
| $\mathcal{M}$ | Member set = **final leaves only** |
| $M^*$ | First meeting of each pair, by smallest $i+j$ |
| $M^*_{\mathrm{restricted}}$ | $M^*$ produced by a qualified pair, i.e. $G_H \in P(a) \cap P(b)$ |
| $R(v)$ | First $M^*$ on the path of $v$ |
| $S(v)$ | $d_H(v) - k(v) = d_H(R(v))$ |
| Qualified | Pair $(a,b)$ with $G_H \in P(a) \cap P(b)$ |

---

## The closed chain
هذا هو `README.md` كامل لـ v9.0.0. انسخه والصقه كما هو في الريبو، في جذر الريبو أو في `releases/v9.0.0/README.md`.
v9.0.0 — Jabri Odd-Even Theory

**Al-Jabri's Odd-Even Number Theory**
Root General — The Leaf-to-Barrier Theorem

> Supersedes v8.0.0 (The Tides Between Collatz and Al-Jabri).
> Tides described the shape. Odd/Even describes the mechanism.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24729703.svg)](https://doi.org/10.5281/zenodo.24729703)

| | |
| --- | --- |
| **Release** | [v9.0.0](https://github.com/Jabri-web/Jabri_Checkout/releases/tag/v9.0.0) |
| **Repo** | [github.com/Jabri-web/Jabri_Checkout](https://github.com/Jabri-web/Jabri_Checkout) |
| **Zenodo** | [zenodo.org/records/24729703](https://zenodo.org/records/24729703) |
| **DOI** | [doi.org/10.5281/zenodo.24729703](https://doi.org/10.5281/zenodo.24729703) |

---

What is this?

A general theory of the First Barrier in a merged deterministic DAG with a neck of width 1:

- The first $M^*$ meeting on any outside path cannot be low.
- The first meeting is always deep.
- Hence every pair meeting there is qualified, and $S(v) \ge L-1$.

**Lock:** Def. 0.0 — $S$ compressed, $S(n)$ always odd. This is the only definition used in v9.0.0.

---

What changed in v9.0.0

| v8.0.0 | v9.0.0 |
| --- | --- |
| "Tides" metaphor | **Odd-Even Number Theory** |
| Barrier as a wall | **Barrier as a parity consequence of distance from $G_H$** |
| No parity definition | **Definition of Parity of a meeting added** |

What stayed the same:

- Conditional Barrier (Restricted) — unchanged.
- All Code 40 empirical evidence — carried over, unchanged.

---

Core definitions

| Symbol | Definition |
| --- | --- |
| $H$ | Root reached by every path in the basin |
| $L$ | First $d$ with $W_H(d) \ne 1$ |
| $N_H$ | Neck: unique nodes in levels $0 \dots L-1$ |
| $G_H$ | Neck end: unique node at $d = L-1$ |
| $\mathcal{M}$ | Member set = **final leaves only** |
| $M^*$ | First meeting of each pair, by smallest $i+j$ |
| $M^*_{\mathrm{restricted}}$ | $M^*$ produced by a qualified pair, i.e. $G_H \in P(a) \cap P(b)$ |
| $R(v)$ | First $M^*$ on the path of $v$ |
| $S(v)$ | $d_H(v) - k(v) = d_H(R(v))$ |
| Qualified | Pair $(a,b)$ with $G_H \in P(a) \cap P(b)$ |

---

The closed chain

(0) M = leaves  =>  Externality: members not in N_H
        |
(1) Selection Law: q low  =>  NOT (G_H in P(a) AND G_H in P(b))
        |
(2) Conditional Barrier: G_H in P(v) AND R(v) in M__restricted
                          =>  d_H(R(v)) >= L-1
        |
(3) Bridge Law: d_H(R) >= L-1  =>  (a,b) qualified
        |
(4) Receiver Law: S(v) = d_H(R(v)) >= L-1
        |
(5) Identity: M__deep = M*_restricted

**The decisive point:** the low node is not forbidden from existing. There is a selection mechanism that prevents it from being the first meeting of a pair whose members both cross the last neck node. **And the condition is not optional — Code 40 proves it is necessary.**

---

Empirical evidence — Code 40

| Test | Result |
| --- | --- |
| Conditional Barrier (Restricted), clean DAGs | **200/200** |
| Conditional Barrier (Restricted), bypass DAGs | **200/200** |
| Selection Law | **200/200** |
| Identity (Deep = Restricted) | **200/200** |
| Low-Loser pairs, clean | **3000/3000** |
| Low-Loser pairs, bypass | **3000/4200** |
| Collatz, $P_{\mathrm{MAX}} = 100,000$ | **3,097 / 3,097**, 0 violations |

---

What this release does NOT claim

Read this before citing:

- ❌ This is **NOT** a general proof of Collatz.
- ❌ The Barrier proof is **NOT** unconditional.
- ✅ The Barrier proof is **conditional** on the separator: $G_H \in P(v)$.
- ❌ Unconditional Barrier (Total $M^*$) is **FALSE** in general. Code 40 builds 200 counterexamples.
- ✅ Generalization outside the separator is **OPEN**.

**Status:** Empirically closed (3,500+ cases, 0 violations) and proof-open (general inductive proof).

---

Files in this release

| File | Description |
| --- | --- |
| `root-general.tex` | Arabic version — v9.0.0 |
| `root-general-en.tex` | English version — v9.0.0 |
| `Code40.py` | Final empirical closure — fuzzing suite |
| `README.md` | This file |

---

Reproducibility

Python 3.10+, standard library only. No NumPy, no SciPy.

```bash
git clone https://github.com/Jabri-web/Jabri_Checkout.git
cd Jabri_Checkout
python code40_fuzzing.py
Expected output:
=== Test D1 --- Fuzzing CLEAN ===
[Fuzz CLEAN] Passed: 200/200, Low losers: 3000/3000
=== Test D2 --- Fuzzing BYPASS ===
[Fuzz BYPASS] Neck caught: 174/200
[Fuzz BYPASS] Conditional (Restricted) passed: 200/200
[Fuzz BYPASS] Selection passed: 200/200
[Fuzz BYPASS] Identity passed: 200/200
Random seeds are fixed: `seed = 0` to `199`, in `random_dag_clean(seed)` and `random_dag_bypass(seed)`.

*Known generator bug (not a theory bug):* Neck Lemma in D2 is detected only 174/200, because the generator does not always produce a real bypass (chain too short). Fix: ensure `depth >= L - d_H(target) + 1` and produce at least two side chains. The core result — Conditional Barrier 200/200 — is unaffected.

---

Citation
@software{jabri_2026_24729703,
  author       = {Al-Jabri, Abdulla Mohammed Nasser},
  title        = {Jabri-web/Jabri_Checkout: v9.0.0 - Jabri Odd-Even Theory},
  month        = dec,
  year         = 2026,
  publisher    = {Zenodo},
  version      = {v9.0.0},
  doi          = {10.5281/zenodo.24729703},
  url          = {https://doi.org/10.5281/zenodo.24729703}
}
Plain citation:

> Al-Jabri, A. (2026). Jabri-web/Jabri_Checkout: v9.0.0 - Jabri Odd-Even Theory. Zenodo. https://doi.org/10.5281/zenodo.24729703

---

Author

*Eng. Abdulla Mohammed Nasser Al-Jabri*
Independent Researcher — Sanaa, Republic of Yemen

- Email: jabri62018@gmail.com
- ORCID: https://orcid.org/0009-0003-3319-3822
- Website: https://jabri-com.vercel.app
- GitHub: https://github.com/Jabri-web

Sinbad Unified Theory: Z + C + A = 1

© 2026 Abdulla Mohammed Nasser Al-Jabri — All Rights Reserved

أين تضعه؟

1. في GitHub: `Add file > Create new file` وسمّه `README.md` في جذر الريبو، والصق هذا كاملاً
2. وفي Zenodo، إذا رفعت نسخة جديدة، ارفع نفس الملف مع `root-general.tex` و `root-general-en.tex`

تبغى أيضاً نسخة `README.md` بالعربية فقط، لصفحة Heaven Al-Jabri، أم تكفي هذه الإنجليزية للـ GitHub؟
