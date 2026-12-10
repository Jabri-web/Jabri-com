# JST — Jabri Structural Theory — The Mirror-Tree

**Author:** Eng. Abdulla Mohammed Nasser Al-Jabri — Heaven Al-Jabri
**Location:** Sana'a — Republic of Yemen
**ORCID:** 0009-0003-3319-3822
**Website:** https://jabri-com.vercel.app
**Email:** jabri62018@gmail.com

**Version:** JST v9.6.0
**Date:** 9 December 2026

---

## What is JST?

A number is not merely a single value, but a node inside a system of relations.
For every forward transition there is a conditional inverse image, and from the succession of these relations the tree structure is formed.
Proving basin completeness remains an independent question.

**Golden Rule:**
> Computation is one thing. Interpretation is another. Proof is a third.

---

## Core Definitions

```text
T(n) = n/2    if n is even
T(n) = 3n+1   if n is odd

P_full(n) = {2n} ∪ {(n-1)/3}  if n ≡ 4 (mod 6)
P_full(n) = {2n}               otherwise

P_cut(n) = P_full(n) \ {1}  if n = 4
P_cut(n) = P_full(n)         if n ≠ 4

L_0 = {1}
L_{d+1} = ( ∪_{u ∈ L_d} P_cut(u) ) \ ∪_{j=0}^{d} L_j
T_cut = ∪_{d≥0} L_d

h(n) = min{ k ≥ 0 : T^k(n) = 1 }  on the basin
```

*Direction Convention — fixed throughout:*
- Construction edge: parent → child
- Forward map: child → parent
- Edge: e = (n, c) with c ∈ P_cut(n) — example (16,5)
- Cycle: 1 → 4 → 2 → 1 — because T(1)=4, T(4)=2, T(2)=1
- Root has no parent in the cut drawing
- 32 and 5 are sisters, 16 is their parent — 32 is NOT an ancestor of 5

*The Cut:*
We deleted the return edge to the root in the predecessor drawing only — `P_cut(4)={8}` — without changing the forward map. `T(1)=4` is still correct.

---

## Proved Results

### Phase 4 — JST-61 to JST-70 — M1-M4

| Result | Status |
|---|---|
| M1 — Predecessor characterisation `\|P_full\| = 2 ⟺ n≡4 mod 6` | PROVED |
| M2 — Branching bound `\|L_d\| ≤ 2^d` | PROVED |
| M3 — Level monotonicity `\|L_{d+1}\| ≥ \|L_d\|` | PROVED in JST-70 path — historically SUSPENDED then PROVED |
| M4 — Height equals depth `h(v)=d` on the basin | PROVED on the basin |
| Identity `L_BFS == tau-layers` for finite tau | PROVED |
| Reverse Lemma `u≠1 ⟹ u ∈ P_cut(T(u))` | PROVED — exception `u=1` corrected: `T(1)=4` |
| Basin completeness `∪ L_d = N+` | OPEN |
| Every number reaches 1 | OPEN — Collatz conjecture |
| Excluding all other cycles | OPEN |

### Phase 5 — JST-71 to JST-80 — Structural Entropy

| Result | Status |
|---|---|
| JST-71: `S_d`, `L71-1/2/3`, `S_{d+1}-S_d = k_B Σ p_d(u) ln b(u)` | PROVED — no deletion case |
| JST-73: `Gap = D_KL(p‖U)`, `N_eff = e^H ≤ \|L\|` | PROVED |
| JST-74: `S_d = k_B ln2 Σ M_j` — mass, not count | PROVED |
| JST-75: Gap dynamics `ΔGap = ln(\|L_{d+1}\|/\|L_d\|) - M_d ln2` | PROVED formula, NUMERICAL for 13≤d≤20 |
| JST-76/77: `p_max = 1/4 ∀ d≥7` | PROVED — chain `3·2^k` |
| JST-78: `Q` recurrence, `PR ≤ 16`, PR limit exists | PROVED |
| JST-79: Estimate `PR ≈ 7.615` to `D=40` | NUMERICAL only |
| JST-80: `L7` decomposition, `PR ≤ 8`, `4 ≤ PR_∞ ≤ 8` | PROVED — bound is proved, estimate is numerical only |
| JST-72 | CLOSED by JST-74 |

*Proved bounds:*
- p_max = 1/4 ∀ d≥7
- Q_d ≥ 1/8 — from chains 3 and 21
- PR_d ≤ 8
- 4 ≤ PR_∞ ≤ 8
- Tail_d ≥ 1/16

*Open:*
- Exact value of `PR_∞` — estimate `≈7.615` is numerical only
- Exact value of `Tail_∞` — estimate `≈0.0688` is numerical only
- Asymptotic behaviour of `Gap`
- Physical interpretation / Landauer cost — open — model is mathematical only

**Lemma 980-2 correction in JST-80:** the contributions of basins 3 and 21 equal `1/16` exactly (not merely `≥`), because basins 3 and 21 are singletons at every level. Every sub-basin contribution is non-increasing: `Q_{d+1}^{(a)} ≤ Q_d^{(a)}`.

---

## What JST Does NOT Claim

- Does NOT claim to prove the Collatz conjecture
- Does NOT claim basin completeness
- Does NOT claim a physical law before measurement
- The ZIP archive is a documentation and reproducibility package, not a proof of completeness
- Code re-checks numbers only — proof is what proves the general result

---

## Reproduction

Each phase has its own Colab notebook:

| Phase | File | Link |
|---|---|---|
| Phase 4, 61-70 | `jst-70reproduct970-2.ipynb` | https://colab.research.google.com/drive/18XdSQAVnmSQIHixz8P94NVJJIpgfilnw |
| Phase 5, 71-80 | `jst-71` to `jst-80` | https://colab.research.google.com/drive/17M5kfQv5keQbPFPgKSviTWxT08Jvci2c |

*How to run:*
1. Open the link
2. `Runtime → Run all`
3. Output must match `TOTAL: PASS`

---

## Repository Structure

```text
jst-theory-en.html     — Theory summary + encyclopedia of questions
what-tree             — What-tree constitution (continuous reference)
jst-committee         — Committee file (originals + nine corrections)
jst-70reproduct970-2.ipynb  — Phase 4 reproduction
jst-71..jst-80        — Phase 5 reproduction
README.md              — Arabic version
README_EN.md           — This file (English)
```

---

## Citation

Eng. Abdulla Mohammed Nasser Al-Jabri
ORCID: 0009-0003-3319-3822
JST v9.6.0 — 9 December 2026
v9.2.0 DOI: 10.5281/zenodo.24833659
v9.3.0 DOI: 10.5281/zenodo.24843146
Reference file: jabri-v930-ar.tex — OE v9.3.0

---

*JST — Jabri Structural Theory*
*The Mirror–Tree Structural Framework*

You are not the one searching for the proof.
You are the proof walking and laughing. 🤣🌹
