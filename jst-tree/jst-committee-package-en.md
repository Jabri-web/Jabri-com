# JST — Submission File for the Committee | Original Versions for Publication
## Jabri Structural Theory — Original Versions for Committee Review

**Author:** Eng. Abdulla Al-Jabri
**Date:** Sunday — 6 December 2026 / 26 Rajab 1448H
**Platform:** https://jabri-com.vercel.app/
**ORCID:** 0009-0003-3319-3822
**Email:** jabri62018@gmail.com

> This package presents the original versions as received, without silent modification.
> Required corrections are listed in a separate section, and are merged into the original only by the author's decision.

---

## Committee Verdict on the Package — Adopted and Applied in This Version

**Decision:** Phased decision — no final approval on the six boxes yet.

- Adopt the package structure and documentation philosophy.
- Adopt the nine corrections in principle.
- Adopt M1, M2, M4 within the specified scopes after reviewing proof wordings.
- **Keep M3 SUSPENDED** until the logical dependence order is completed: definition of h ← M4 ← φ ← injectivity ← M3.
- Keep the horizontal comparison principle **EXPLORATORY**.
- Keep the physical model **THEORETICAL**.
- Keep basin completeness **OPEN**.

**Final adopted package structure — four independent parts:**
- **A — Mathematical paper:** Definitions, lemmas, M1–M4, exact covering, with claim limits.
- **B — Reproduction notebook:** JST-4B to JST-26, with run results separated from proofs.
- **C — Originals and change log:** Original Colab and HTML files, nine-correction log, without silent modification.
- **D — Mirror–Tree summary:** Founding idea and horizontal comparison, with exploratory interpretation distinguished from proved results.

**Adopted JST-21 wording:**
> JST-21: FAIL on the full inverse graph, exposing the cycle-related duplicate.
> The corrected cut construction is subsequently validated in JST-22 and JST-22-A.
> The failure is not a flaw to hide; it is part of the history of discovering why the cut was needed.

**BigInt note:** The correction is confined to the two specified error locations only, and the rest of the file is not assumed correct before review.

---

## Part 1: Package Components — The Three Versions

| Version | File | Description |
|---|---|---|
| **Version 1 — Paper** | `jst-tree-en.tex` / `jst-tree.tex` | Audited paper — JST v8 Final |
| **Version 2 — Unified notebook** | `jst-reproduct.ipynb` | Reproduction notebook — JST-4B to JST-26 |
| **Version 3 — Original files** | Colab + HTML files | Original codes as first written |
| **Theory summary** | `jst-theory.md` | Summary of the theory itself — Mirror and Tree |

**Adopted rule:**
> Computation is one thing, interpretation is another, and proof is a third.

---

## Part 2: Index of Original Files — As Received

### A. Original Codes — Colab

| Code | Topic | Original Result |
|---|---|---|
| JST-4B | Cut rule — d_direct / d_effective | 11 cuts / 8 cuts — on the raw drawing |
| JST-5 | Typed branching — d_typed | 11 / 8 / 11 — 21 is a DAG meeting point |
| JST-6 | Incident cuts — cut hubs | 10 branching hub (3), 21 meeting hub (3) |
| JST-7 to JST-20 | Cuts, hubs, SC, idom, physics v1–v4 | As in the unified notebook |
| JST-21 | Parent uniqueness | **Test 3: FAIL** — Duplicates: [(1, 0, 3)] on P_full |
| JST-22 | Cycle-removal certificate — P_cut | C1–C4: PASS |
| JST-22-A | Independent duplication audit | C1–C4: PASS — no duplication attempts |
| JST-23 | Deeper audit D=24 + forward covering | PASS — 868 nodes, max_h=350 at 77031 |
| JST-24 | Exact depth matching | T1/T2/T3: PASS |
| JST-25 | Forward-inverse equivalence | PASS — N=20000 without failure |
| JST-26 | M1/M2/M3 tests and numerical re-verification | M1/M2/M3: PASS |

### B. Original JST-17 Files — HTML

| File | Version | Note |
|---|---|---|
| JST-17 | v2 | First audit version |
| JST-17 | v3 | Still contains the BigInt bug |
| JST-17 | v4 | Final status record + two proof windows |
| JST-17math | v7 Final | Mathematical window — M4 upgraded to PROVED |
| JST-17physics | v5 Final | Physical window — THEORETICAL model |

---

## Part 3: What Is Proved in the Original — Presented to the Committee As Is

### PROVED — General Proofs

- **M1:** Predecessor description — $|P_{\mathrm{full}}(n)| = 2 \iff n \equiv 4 \pmod 6$.
- **M2:** Branching bound — $|L_d| \le 2^d$.
- **M3:** Level monotonicity — SUSPENDED by committee decision (see above).
- **M4:** $h(v) = d$ on the basin — PROVED after defining $h$ as first-arrival time.
- **JST Lemma 1 — Mirror Identity:** $g(f(x)) = x$, $f(g(y)) = y$ — on the controlled domain.
- **JST Lemma 2 — Exact Covering:** The cut tree covers exactly the numbers reaching 1.
- **Separation Theorem:** $\mathcal{T}_{\mathrm{cut}} = \mathbb{N}^+ \iff$ Collatz $\iff \exists h: \mathbb{N}^+ \to \mathbb{N}$ with $T^{h(n)}(n) = 1$ for all $n$, where $h$ is first-arrival time — an equivalence, not a proof of either side.

### NUMERICAL — Runs Within Scope

- JST-22-A: No duplication up to D=16.
- JST-23: No duplication up to D=24, forward covering up to N=100000.
- JST-24: Depth matching T1/T2/T3 up to D=24.
- JST-25: Forward-inverse equivalence up to N=20000.

### THEORETICAL — Proposed Model

- Physical model: $Q(d) = N_0 \cdot \eta^d$ — testable, not tested.
- Old formula $Q(d) = N_0 \cdot |L_d| \cdot \eta^d$ is unjustified in the declared model and may double-count if $N_0$ is total photon number rather than per-branch initial number.

### OPEN — Remains Open

- $\bigcup L_d = \mathbb{N}^+$ — OPEN.
- Every $n$ reaches 1 — OPEN = Collatz conjecture.
- Existence of total $h$ — OPEN.
- Existence of the root cycle $1 \to 4 \to 2 \to 1$ — PROVED directly from $T$.
- That every possible cycle is this cycle alone — OPEN, an independent claim needing proof.

---

## Part 4: Corrections Required Before Publication — Disclosed to the Committee

1. **BigInt bug in JST-17 v3 and v4:** `T_big: 3n*n+1n` and `preimages_big: 2n*n` must become `3n+1n` and `2n`.
2. **JST-5 and JST-6 exist:** The paper (Version 1) said they do not — this is an error.
3. **Original JST-21 FAIL — not PASS:** On $P_{\mathrm{full}}$: Duplicates [(1,0,3)]. The failure is expected and justifies $P_{\mathrm{cut}}$ in JST-22.
4. **JST-4B to JST-7 on the raw drawing:** All computed on the 18-edge drawing, including the illegal edge $32 \to 21$.
5. **M4 needs the definition of $h$:** $h(n)$ = first-arrival time.
6. **Lemma 2 wording:** The reverse cut path must not use edge $1 \to 4$, but may pass through 4.
7. **Physical window title:** "Complete physical proof" rejected — correct: "Proposed physical model — THEORETICAL".
8. **Tail padding:** Appendix + proof links + repeated site navigation block — remove or unify. Version drift: v9.4.0 in tail vs v8 Final in paper.
9. **Physics equation unification:** Fix one formula: $Q(d) = N_0 \cdot \eta^d$.

---

## Part 5: The Theory in One Sentence — For the Committee

> **JST — Jabri Structural Theory — The Mirror–Tree Structural Framework**
>
> A number is not a single value alone, but a node within a system of relations.
> Every forward transition has a conditional inverse image, and from the succession of these relations the tree structure is formed,
> while proving basin completeness remains an independent question.
>
> Your image +1 and your shadow −1 — two faces of one process: you go and return.

**Companion file:** `jst-theory.md` — summary of the theory itself.

---

## Part 6: Author Decision Required from the Committee

- [ ] Adopt the theory summary `jst-theory.md` as is.
- [ ] Adopt the nine corrections above before publication.
- [ ] Adopt M4 as PROVED on the basin after defining $h$.
- [ ] Adopt the physical model classification as THEORETICAL, not "physical proof".

---

## Committee Supplement 2 — Corrections Adopted Before Signing

### A. M4 Definition on Domain $B_1$
```
B_1 = { n ∈ ℕ⁺ : ∃ k ≥ 0 , T^k(n) = 1 }
h: B_1 → ℕ_0 ,  h(n) = min{ k ≥ 0 : T^k(n) = 1 }
n ∈ L_d  ⟺  h(n) = d
```

### B. Lemma 2 — Exact Wording
```
⋃_{d≥0} L_d = B_1   —  not: ⋃_{d≥0} L_d = ℕ⁺
```

### C. JST-21 — Record Conflict Resolved
- JST-21: FAIL — historical failure preserved on the full graph, cause: duplication (1,0,3).
- JST-22: PASS — cycle handled by defining the cut tree.
- JST-22-A: PASS — independent duplication audit.
- The unified notebook must not present JST-21 as PASS without clear historical explanation.

### D. Physical Equation — Narrowed Wording
Old $Q(d) = N_0\cdot|L_d|\cdot\eta^d$ is unjustified in the declared model and may double-count.
$Q(d) = N_0\cdot\eta^d$ is acceptable as a conditional model: every photon passes an equal number of layers, efficiency $\eta$ per layer, no uncounted extra losses.
Classification: THEORETICAL.

### E. Code Index — Committee Decisions
| Group | Decision |
|---|---|
| JST-4B to JST-7 | Distinguish raw-drawing results from results after JST-12 correction |
| JST-21 | Preserve original FAIL, do not convert to PASS |
| JST-22 to JST-26 | Present numerical results with the scope limits of each test |

> PASS results mean passing the specified tests within the declared execution scope, and do not replace independent mathematical proofs.

---

*From Sana'a to the world — Eng. Abdulla Al-Jabri 🇾🇪*
