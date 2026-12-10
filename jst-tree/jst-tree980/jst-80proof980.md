# jst-80proof980-v2.md
# JST-80 — Proof Ledger for Part 5 (JST-71 → JST-80)
# Version: 980-v2 (Release 80, Documentation Audit Corrected)
# Author: Eng. Abdulla Mohammed Nasser Al-Jabri
# Date: 9 December 2026
# Status: PART 5 MATHEMATICAL RESULTS FROZEN — DOCUMENTATION AUDIT PASSED
# Domain: V_test = {u ∈ ℕ⁺ : τ(u) finite}, layers via τ
# Companion files: jst-80lemma980.md, jst-80code980.ipynb,
#                  jst-80reproduct980.ipynb, jst-80README980.md

---

## 0. Scope and Honest Disclaimer

This file records **what has been proved, what has been verified
numerically, what is conditional, and what remains open** in Part 5
(JST-71 → JST-80) as of 9 December 2026.

**M3 (monotonicity) was PROVED in Part 4 (JST-67).**
**Part 5 builds a structural entropy model on top of M3.**
**Completeness (∪ L_d = ℕ⁺) remains OPEN from Part 4.**
**The exact value of PR_∞ remains OPEN.**
**Physical interpretation (Landauer, thermodynamics) remains OPEN.**

**On reproducibility:** The computational checks and numerical results
(D ≤ 40) are reproducible via `jst-80reproduct980.ipynb`. The general
mathematical statements are established by the written proofs in §2,
**not** by numerical extrapolation.

Every claim is tagged with its epistemic status.

---

## 1. Definitions (Formal, adopted for Part 5)

### 1.1 Forward map T (from Part 4)

    T(n) = { n/2        if n even
           { 3n + 1     if n odd

### 1.2 Minimal distance τ (from Part 4)

    τ(u) = min{ k ≥ 0 : T^k(u) = 1 }
         = undefined if no such k exists

### 1.3 Inverse generator P_cut (from Part 4)

    P_full(n) = { 2n } ∪ { (n-1)/3 : n ≡ 4 (mod 6) }

    P_cut(n) = P_full(n) \ {1}   if n = 4
             = P_full(n)          otherwise

### 1.4 Layer definition

    L_d = { u ∈ ℕ⁺ : τ(u) = d }

**Finiteness:** |L_d| ≤ 2^d for all d (by induction from Part 4).
This is required for the probability and entropy definitions below.

### 1.5 Branching function

    b(u) = |P_cut(u)|

    b(u) = 2   if u ≡ 4 (mod 6), u ≠ 4
    b(u) = 1   otherwise

    (b(4) = 1 because P_cut(4) = {8})

### 1.6 Probability distribution on layers

    p_0(1) = 1
    p_{d+1}(v) = p_d(T(v)) / b(T(v))   for v ∈ L_{d+1}

### 1.7 Structural entropy (Shannon, in units of k_B)

    S_d = -k_B Σ_{v∈L_d} p_d(v) ln p_d(v)

### 1.8 Effective number and participation ratio

    N_eff,d = exp(S_d / k_B)
    Q_d     = Σ_{v∈L_d} p_d(v)²
    PR_d    = 1 / Q_d

### 1.9 Uniformity gap

    Gap_d = ln|L_d| − S_d/k_B

### 1.9a Tail (JST-79 definition) — Residue above peak

    Tail_d^(1) = Q_d − 1/16

### 1.9b Tail (JST-80 definition) — Residue above fixed chains

    Tail_d^(2) = Q_d − 1/8 = Q_d^(20) + Q_d^(128)

**Note:** Both definitions are valid but distinct. JST-79 uses
Tail^(1); JST-80 decomposes Tail^(2). They must not be confused.

### 1.10 Branching mass

    B_d = { u ∈ L_d : b(u) = 2 }
    M_d = Σ_{u∈B_d} p_d(u)

### 1.11 Rényi entropy of order 2

    H2_d = −ln Σ_{v∈L_d} p_d(v)² = ln PR_d

### 1.12 Peak probability

    p_max,d = max_{v∈L_d} p_d(v)

### 1.13 Sub-basin decomposition (JST-80)

For a ∈ L_7 = {3, 20, 21, 128}:

    L_d^(a) = { v ∈ L_d : ancestor of v in L_7 is a }
    Q_d^(a) = Σ_{v∈L_d^(a)} p_d(v)²

**Note:** Q_d^(a) is the sum of squares p_d(v)² over the sub-basin,
**not** the square of the sum of probabilities. This distinction is
essential for JST-80.

---

## 2. Part 5 Lemmas — The Complete Proof Chain

### L71-1 (Probability normalization)
**Status:** PROVED
**Statement:** Σ_{v∈L_d} p_d(v) = 1 for all d.
**Proof:** By induction. Base: p_0(1)=1. Step: each parent u ∈ L_d
distributes its probability p_d(u) equally among its b(u) children,
and every valid child appears in L_{d+1} (Lemma No Deletion below).
Sum over all parents = 1. ∎

### L71-2 (Entropy bounds)
**Status:** PROVED
**Statement:** 0 ≤ S_d ≤ k_B ln|L_d| for all d.
**Proof:** Non-negativity of Shannon entropy. Upper bound by maximum
entropy principle (uniform distribution on L_d). ∎

### Lemma (No Deletion in JST)
**Status:** PROVED
**Statement:** For every u ∈ L_d and every c ∈ P_cut(u), c ∈ L_{d+1}
(no child is discarded by `seen`).
**Proof:** c ∈ P_cut(u) ⟹ T(c) = u (Edge Validity, Part 4) ⟹
τ(c) = τ(u)+1 = d+1 ⟹ c ∈ L_{d+1}. ∎

**Consequence:** The `seen` filter in BFS is redundant; deleted = 0.

### L71-3 (Structural entropy increase)
**Status:** PROVED
**Statement:** S_{d+1} − S_d = k_B Σ_{u∈L_d} p_d(u) ln b(u).
**Proof:** By definition,
  S_{d+1} = −k_B Σ_{v∈L_{d+1}} p_{d+1}(v) ln p_{d+1}(v)
          = −k_B Σ_{u∈L_d} Σ_{v∈P_cut(u)} (p_d(u)/b(u)) [ln p_d(u) − ln b(u)]
          = −k_B Σ_{u∈L_d} p_d(u) ln p_d(u) + k_B Σ_{u∈L_d} p_d(u) ln b(u)
          = S_d + k_B Σ_{u∈L_d} p_d(u) ln b(u). ∎

### Corollary: S_{d+1} ≥ S_d
**Status:** PROVED
**Reason:** b(u) ≥ 1 ⟹ ln b(u) ≥ 0 ⟹ each term non-negative.

### Lemma (Gap = KL divergence)
**Status:** PROVED (JST-73-v2)
**Statement:** Gap_d = D_KL(p_d ‖ U_d), where U_d is uniform on L_d.
**Proof:**
  Gap_d = ln|L_d| − H_d = Σ p_d(u) [ln|L_d| + ln p_d(u)]
        = Σ p_d(u) ln(p_d(u) / (1/|L_d|)) = D_KL(p_d ‖ U_d). ∎

### Lemma (Gap ≥ 0)
**Status:** PROVED
**Proof:** Gibb's inequality: D_KL ≥ 0, with equality iff p_d = U_d.

### Lemma (N_eff ≤ |L_d|)
**Status:** PROVED (JST-73-v2)
**Statement:** N_eff,d ≤ |L_d|.
**Proof:** N_eff,d = exp(H_d) ≤ exp(ln|L_d|) = |L_d|, by L71-2. ∎

### Lemma (ΔS = k_B M_d ln 2)
**Status:** PROVED (JST-73-v2)
**Statement:** S_{d+1} − S_d = k_B M_d ln 2.
**Proof:** From L71-3, ln b(u) = ln 2 if b(u) = 2, else 0.
  Sum = k_B ln 2 Σ_{u∈B_d} p_d(u) = k_B M_d ln 2. ∎

### Lemma (Telescoping: S_d = k_B ln2 Σ_{j<d} M_j)
**Status:** PROVED (JST-74)
**Statement:** S_d = k_B ln2 Σ_{j<d} M_j for all d.
**Proof:** Sum ΔS_j = S_{j+1} − S_j from j=0 to j=d−1:
  S_d − S_0 = k_B ln2 Σ_{j<d} M_j. Since S_0 = 0, result follows. ∎

### Lemma (Branching count insufficient)
**Status:** PROVED (JST-74)
**Statement:** |B_d| alone does not determine ΔS_d.
**Proof:** Counterexample: d=6 has |B|=2, M=1.00, ΔS=0.693;
  d=8 has |B|=2, M=0.50, ΔS=0.347. Same count, different mass. ∎

### Lemma (Entropy bound S_d ≤ d k_B ln 2)
**Status:** PROVED (JST-74)
**Proof:** 0 ≤ M_j ≤ 1 for each j, so Σ_{j<d} M_j ≤ d. ∎

### Lemma (H_d ≥ H2_d)
**Status:** PROVED (JST-76)
**Proof:** Rényi entropy is non-increasing in α: H_1 ≥ H_2. ∎

### Lemma (PR_d ≤ N_eff,d)
**Status:** PROVED (JST-76)
**Statement:** PR_d ≤ N_eff,d.
**Proof:** From H_d ≥ H2_d:
  exp(H_d) ≥ exp(H2_d).
  Since N_eff,d = exp(H_d) and PR_d = exp(H2_d):
  N_eff,d ≥ PR_d, i.e., PR_d ≤ N_eff,d. ∎

### Lemma (p_max,d = 1/4 for d ≥ 7) — JST-77
**Status:** PROVED
**Proof:**
  (a) Monotonicity: p_{d+1}(v) = p_d(T(v))/b(T(v)) ≤ p_d(T(v))
      since b ≥ 1. Hence p_max,d+1 ≤ p_max,d.
  (b) Lower bound by chain preservation: The chain
      3 → 6 → 12 → 24 → 48 → ...
      has b(3·2^k) = 1 for all k ≥ 0. Since 3 ∈ L_7 with p_7(3) = 1/4,
      the node 3·2^k has p_{7+k}(3·2^k) = 1/4 for all k ≥ 0.
      Hence p_max,d ≥ 1/4 for all d ≥ 7.
  (c) Combining: p_max,d = 1/4 for all d ≥ 7. ∎

### Lemma (Q recurrence) — JST-78
**Status:** PROVED
**Statement:** Q_{d+1} = Q_d − ½ Σ_{u∈B_d} p_d(u)².
**Proof:** For u with b(u)=1, p_d(u)² is preserved. For u with b(u)=2,
  each child gets p_d(u)/2, so total contribution = 2·(p_d(u)/2)² = p_d(u)²/2.
  Hence Q_{d+1} = Σ_{b=1} p_d(u)² + Σ_{B_d} p_d(u)²/2
              = Q_d − ½ Σ_{B_d} p_d(u)². ∎

### Corollary: PR_d non-decreasing
**Status:** PROVED
**Proof:** Q_{d+1} ≤ Q_d ⟹ PR_{d+1} = 1/Q_{d+1} ≥ 1/Q_d = PR_d. ∎

### Lemma (PR_d ≤ 16 for d ≥ 7) — JST-78
**Status:** PROVED
**Proof:** Q_d = Σ p² ≥ p_max,d² = 1/16. Hence PR_d ≤ 16. ∎

### Theorem (PR limit exists) — JST-78
**Status:** PROVED
**Statement:** lim_{d→∞} PR_d = L exists.
**Proof:** {PR_d} is monotone non-decreasing (Corollary above) and
bounded above by 16 (Lemma above). By the monotone bounded sequence
theorem, the limit exists. Moreover, 4 ≤ L ≤ 16 since PR_7 = 4. ∎

### Lemma (Q ≥ 1/8) — JST-79/JST-80
**Status:** PROVED
**Statement:** Q_d ≥ 1/8 for all d ≥ 7.
**Proof:** Two persistent chains: 3·2^k and 21·2^k. Both have b=1 at
  each step. Thus p_d(3·2^{d-7}) = 1/4 and p_d(21·2^{d-7}) = 1/4.
  Q_d ≥ (1/4)² + (1/4)² = 1/8. ∎

### Theorem (PR limit bound 8) — JST-80
**Status:** PROVED
**Statement:** PR_∞ ≤ 8.
**Proof:** PR_d ≤ 1/(1/8) = 8 for all d ≥ 7. Pass to limit. ∎

### Corollary (4 ≤ PR_∞ ≤ 8)
**Status:** PROVED
**Proof:** Lower bound PR_∞ ≥ PR_7 = 4 (monotone). Upper bound from
Theorem. ∎

### Theorem (Sub-basin decomposition) — JST-80
**Status:** PROVED
**Statement:** Q_d = Σ_{a∈L_7} Q_d^(a).
**Proof:** Each v ∈ L_d has a unique ancestor in L_7 (unique parent
chain in the tree). Hence L_d = ⨆_a L_d^(a), and Q_d is the sum of
partial sums. ∎

### Theorem (Limits of sub-basins exist) — JST-80
**Status:** PROVED
**Statement:** Q_∞^(a) exists for each a ∈ L_7.
**Proof:** Each Q_d^(a) is non-increasing (same Q recurrence applied
inside the sub-basin) and non-negative. Hence converges. ∎

### Corollary (Q_∞ = 1/8 + Q_∞^(20) + Q_∞^(128))
**Status:** PROVED
**Proof:** Q_∞^(3) = Q_∞^(21) = 1/16 (chain preservation). Hence
Q_∞ = 1/16 + 1/16 + Q_∞^(20) + Q_∞^(128) = 1/8 + sum. ∎

---

## 3. Numerical Results (verified, D ≤ 40)

### N1. S_d growth (JST-71-v2)
**Domain:** D ≤ 12, P_cut BFS
**Result:** S_d matches D_KL-based calculation; S_d < S_max from d=9.

### N2. ΔS = k_B M_d ln 2 (JST-74)
**Domain:** D ≤ 12
**Result:** Telescoping verified to machine precision.

### N3. Gap growth (JST-75)
**Domain:** D ≤ 20
**Result:** Gap increases from 0.223 (d=12) to 1.277 (d=20).
**Status:** NUMERICAL — no asymptotic claim.

### N4. p_max,d = 1/4 (JST-77)
**Domain:** 7 ≤ d ≤ 20
**Result:** Consistent with PROVED theorem.

### N5. PR_d values (JST-76, JST-78)
**Domain:** D ≤ 40
**Key values:** PR_7=4.000, PR_12=6.400, PR_20=7.564, PR_40=7.615.
**Status:** NUMERICAL. Values are decimal approximations, not
exact computed lower bounds.

### N6. Q_d values (JST-78, JST-79)
**Domain:** D ≤ 40
**Key values:** Q_7=0.250, Q_20=0.132, Q_40=0.131.
**Tail:** 
- Tail^(1)_40 = Q_40 − 1/16 ≈ 0.068820 (JST-79 definition).
- Tail^(2)_40 = Q_40 − 1/8 ≈ 0.006320 (JST-80 definition).
**Status:** NUMERICAL.

### N7. Sub-basin contributions (JST-80)
**Domain:** D ≤ 20
**Key observations:**
- Q^(3) = 0.0625 constant (chain 3 preserves p=1/4).
- Q^(21) = 0.0625 constant (chain 21 preserves p=1/4).
- Q^(20) decreasing: 0.0625 → 0.0033 (T(20)=10, sub-basin splits).
- Q^(128) decreasing: 0.0625 → 0.0039.

**Note (updated):** The chain 128 → 256 → 512 → ... does **not**
preserve p=1/4 forever, because 256 ≡ 4 (mod 6), so b(256) = 2. The
sub-basin Q^(128) therefore decreases. Its limit Q_∞^(128) exists
but may be positive or zero — **OPEN**.

**Status:** NUMERICAL.

---

## 4. Open Questions and Unresolved Values

### O1. Exact values of Q_∞^(20) and Q_∞^(128)
**Status:** OPEN
**What is needed:** Either prove they converge to 0, or determine
their positive limits.

### O2. Exact value of PR_∞
**Status:** OPEN
**Current bounds:** 7.615 ≲ PR_∞ ≤ 8.
**Note:** The lower bound 7.615 is a numerical estimate (from PR_40
decimal approximation), not an exact computed value. The upper bound
8 is PROVED.

### O3. Gap asymptotic behavior
**Status:** OPEN
**Statement:** Does Gap_d → ∞ as d → ∞?
**What is needed:** Prove ln(|L_{d+1}|/|L_d|) > M_d ln 2 for all d ≥ D_0.

### O4. Physical interpretation
**Status:** OPEN
**Statement:** Is there a Landauer-type cost associated with the
structural entropy?
**Note:** P_cut removal of 1 is DEFINITIONAL, not physical erasure.

### O5. Completeness (V = ℕ⁺)
**Status:** OPEN (from Part 4)
**Statement:** ∪_d L_d = ℕ⁺.

---

## 5. Summary Table

| ID  | Statement                                   | Status      |
|-----|---------------------------------------------|-------------|
| L71-1 | Σ p_d = 1                                 | PROVED      |
| L71-2 | 0 ≤ S_d ≤ k_B ln|L_d|                     | PROVED      |
| ND  | No deletion of valid children               | PROVED      |
| L71-3 | S_{d+1} − S_d = k_B Σ p_d ln b            | PROVED      |
| KL  | Gap = D_KL(p_d ‖ U_d)                      | PROVED      |
| G0  | Gap ≥ 0                                     | PROVED      |
| NE  | N_eff ≤ |L_d|                              | PROVED      |
| M   | ΔS = k_B M_d ln 2                          | PROVED      |
| TS  | S_d = k_B ln2 Σ M_j (telescoping)          | PROVED      |
| BC  | |B_d| insufficient for ΔS                  | PROVED      |
| EB  | S_d ≤ d k_B ln 2                           | PROVED      |
| H2  | H_d ≥ H2_d                                 | PROVED      |
| PE  | PR_d ≤ N_eff,d                             | PROVED      |
| PM  | p_max,d = 1/4 for d ≥ 7                    | PROVED      |
| QR  | Q_{d+1} = Q_d − ½ Σ_B p²                  | PROVED      |
| PRM | PR_d non-decreasing                        | PROVED      |
| B16 | PR_d ≤ 16                                  | PROVED      |
| LE  | lim PR_d exists                            | PROVED      |
| Q8  | Q_d ≥ 1/8 for d ≥ 7                        | PROVED      |
| B8  | PR_d ≤ 8                                   | PROVED (improved) |
| R8  | 4 ≤ PR_∞ ≤ 8                               | PROVED      |
| SB  | Q_d = Σ Q_d^(a)                            | PROVED      |
| SBL | Q_∞^(a) exists                             | PROVED      |
| SQ  | Q_∞ = 1/8 + Q_∞^(20) + Q_∞^(128)          | PROVED      |
| O1  | Exact Q_∞^(20), Q_∞^(128)                  | OPEN        |
| O2  | Exact PR_∞ value                           | OPEN        |
| O3  | Gap → ∞?                                   | OPEN        |
| O4  | Physical (Landauer) interpretation         | OPEN        |
| O5  | Completeness (V = ℕ⁺)                      | OPEN        |

---

## 6. What This File Does NOT Claim

- It does **not** claim completeness (∪ L_d = ℕ⁺).
- It does **not** claim exact value of PR_∞.
- It does **not** claim physical law or Landauer cost.
- It does **not** claim asymptotic behavior of Gap.
- It does **not** claim Q_∞^(20) = 0 or Q_∞^(128) = 0.

It **does** claim:
- JST-71 through JST-80 are internally consistent.
- All lemmas are established by written proofs in §2.
- The computational checks (D ≤ 40) are reproducible via
  `jst-80reproduct980.ipynb`; numerical results do not substitute
  for proofs.
- p_max = 1/4 is PROVED (not just numerical).
- PR has a real limit (by monotone bounded sequence theorem).
- Q_∞ decomposes as 1/8 + Q_∞^(20) + Q_∞^(128).

---

## 7. Next Steps (Part 6 — JST-81 onward)

### JST-81 — Q_∞^(20) and Q_∞^(128)
- Attempt to determine the exact asymptotic values of the two
  remaining sub-basin contributions.
- Use tree structure and chain analysis.

### JST-82 — Gap asymptotic behavior
- Prove or disprove Gap_d → ∞.

### JST-83 — Physical interpretation
- Formulate conditions for a Landauer-type interpretation.
- Clarify difference between definitional cut and physical erasure.

### JST-84 — Part 5 final ledger
- Freeze `jst-80lemma980.md` after JST-81..83.

---

## 8. Signature

Prepared by: Eng. Abdulla Mohammed Nasser Al-Jabri
Date: 9 December 2026
Status: Part 5 Mathematical Results Frozen.
Documentation Audit Passed (Tail definitions separated, PR proof
cleaned, reproducibility clarified, L_d finiteness noted,
Q^(128) chain behaviour corrected).
Open questions: O1–O5.
Companion: jst-80lemma980.md, jst-80code980.ipynb,
           jst-80reproduct980.ipynb, jst-80README980.md