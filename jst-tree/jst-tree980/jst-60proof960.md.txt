# JST-51 to JST-60 — Proof File

**Paper:** JST v9.6.0 — Paper 960
**Author:** Eng. Abdulla Mohammed Nasser Al-Jabri — Heaven Al-Jabri
**Date:** Wednesday — 9 December 2026
**Status:** FROZEN — Part 3: v4 + N1-N5 v5
**Companion files:** `jst-60reproduct960-final.ipynb` (executable), `jst-60paper960.html` (complete reference), `jst-60paper960.tex` (TeX)

---

## Methodological rule — read first

> **الحساب شيء، والتفسير شيء آخر، والبرهان شيء ثالث.**

This file separates the three strictly:

- **Computation (الحساب):** what the code executed on the samples. Stated in Section 9.
- **Interpretation (التفسير):** what the numbers suggest. Marked as interpretation wherever it appears.
- **Proof (البرهان):** what follows from the definitions alone, for all admissible inputs in the stated scope. Sections 2–8.

A proof in this file does **not** borrow its force from the 182 test cases. The tests are a check that the definitions were implemented as stated; they are not the proof. Conversely, a theorem proved here does not claim anything outside its stated scope.

---

## 1. Problem and scope

**Problem.** For orbits under the map $T$, study the first meeting point of two or more forward orbits, its classification, its distance and height, the shared tail, symmetry, $k$-way meeting, ancestor chains, layers, and branching entries.

**Scope of the proofs.** Every theorem in Sections 2–8 is proved for all positive integers $u, u_1, u_2, \dots$ whose forward orbit under $T$ reaches the root $v = 1$ in finitely many steps, and for every finite set of such nodes. No theorem here assumes that *every* positive integer reaches 1. That is a separate, open question and is **not** proved in this file.

**What is not proved here.** See Section 10. In particular: completeness of the whole tree, equality `Distinct == P_full` in general, full programmatic independence, and any general proof that goes beyond the definitions and the derivations below.

---

## 2. Definitions (frozen)

### Definition 2.1 — The map $T$

$$
T(n) = \begin{cases}
n/2 & n \text{ even} \\
3n+1 & n \text{ odd}
\end{cases}
$$

### Definition 2.2 — Path and distance

For $u$ whose orbit reaches $v$,

$$
\text{path}(u, v) = [u, T(u), T^2(u), \dots, v], \qquad
\tau(v, u) = |\text{path}(u, v)| - 1.
$$

So $\tau(v, u)$ is the number of **edges** from $u$ to $v$.

### Definition 2.3 — First meeting point

For $u_1, u_2$ with paths $P_1 = \text{path}(u_1, v)$ and $P_2 = \text{path}(u_2, v)$, let $C = P_1 \cap P_2$ taken in the order of $P_1$. The **first meeting point** is

$$
w = C_0, \qquad i_1 = \mathrm{index}(w, P_1), \qquad i_2 = \mathrm{index}(w, P_2).
$$

### Definition 2.4 — Predecessor sets

$$
P_{\mathrm{full}}(n) = \{2n\} \cup \{(n-1)/3 \text{ if } n \equiv 4 \pmod 6\},
$$

$$
P_{\mathrm{cut}}(n) = \begin{cases}
P_{\mathrm{full}}(n) \setminus \{1\} & n = 4 \\
P_{\mathrm{full}}(n) & n \ne 4
\end{cases}
$$

**Do not unify them.** $P_{\mathrm{full}}$ includes the predecessor $1$ of $4$. $P_{\mathrm{cut}}$ discards $1$ at $n = 4$ to cut the cycle in tree building. $P_{\mathrm{full}}$ is used for predecessor/entry checks; $P_{\mathrm{cut}}$ is used for layer construction only.

### Definition 2.5 — Classification

With $w, i_1, i_2$ as in Definition 2.3:

- $u_1 = u_2$: **SAME**.
- $w \in \{u_1, u_2\}$: **ANCESTOR**.
- $i_1 = i_2 = 1$: **SIBLING**.
- $w = v$: **ROOT_ONLY**.
- Otherwise: **DIFFERENT_BRANCH**.

The cases are applied in this order; the first applicable case is the class.

---

## 3. JST-51 — First meeting point and classification

### Lemma 3.1 — The first common node is well-defined

Let $u_1, u_2$ both reach $v$. Then $P_1 \cap P_2$ is non-empty, and $w = C_0$ exists.

**Proof.** Both paths end at $v$, so $v \in P_1 \cap P_2$. A non-empty finite list has a first element in the order of $P_1$. ∎

### Lemma 3.2 — The meeting point lies on both paths at the stated indices

By construction $w = P_1[i_1] = P_2[i_2]$.

**Proof.** Directly from Definition 2.3: $i_1$ and $i_2$ are the indices of $w$ in $P_1$ and $P_2$. ∎

### Theorem 3.3 (JST-51) — Classification is exhaustive and the computed class is correct

For every admissible pair $(u_1, u_2)$, exactly one of the five classes applies, and the class is determined by $w, i_1, i_2$ as in Definition 2.5.

**Proof.** If $u_1 = u_2$, the paths are identical, so $w = u_1 = u_2$ and the class is SAME. Otherwise, either $w$ equals one of the starting nodes (ANCESTOR), or it does not. If it does not, either $i_1 = i_2 = 1$ (SIBLING: both nodes are one step above $w$, hence both are predecessors of $w$), or not. If not, either $w = v$ (ROOT_ONLY) or $w \ne v$ (DIFFERENT_BRANCH). The cases cover all possibilities and are disjoint by construction. ∎

**Remark (proof vs. test).** JST-51 in the code re-derives this classification from recomputed paths. That is a *consistency check*, not the proof. The proof above uses only the definitions.

---

## 4. JST-52 — Distance and height

### Theorem 4.1 (JST-52) — Distance decomposition

Let $h_w = \tau(v, w)$. Then

$$
i_1 + h_w = \tau(v, u_1), \qquad i_2 + h_w = \tau(v, u_2),
$$

and the meeting distance $d = i_1 + i_2$ satisfies

$$
d = \tau(v, u_1) + \tau(v, u_2) - 2h_w.
$$

**Proof.** $P_1$ is the sequence $u_1, T(u_1), \dots, w, \dots, v$. The segment from $u_1$ to $w$ has $i_1$ edges, because $w$ is at index $i_1$ in $P_1$. The segment from $w$ to $v$ has $h_w$ edges by definition of $h_w$. The two segments are consecutive and disjoint except at $w$, so the total number of edges is $i_1 + h_w$. The same argument holds for $u_2$. Subtracting $2h_w$ from the sum of the two totals gives $d = i_1 + i_2$. ∎

---

## 5. JST-53 — Shared tail and branching

### Theorem 5.1 (JST-53) — Tail length

The shared tail from $w$ to $v$ has length $h_w + 1$ (counting nodes).

**Proof.** The tail is the segment of $P_1$ from index $i_1$ to the end. It contains $|\text{path}(w, v)|$ nodes. By Definition 2.2, $|\text{path}(w, v)| = \tau(v, w) + 1 = h_w + 1$. ∎

### Theorem 5.2 (JST-53) — The tail is common to both paths

The tail from $w$ to $v$ is a suffix of both $P_1$ and $P_2$.

**Proof.** $T$ is a function, so the forward orbit from $w$ is unique. Both paths contain $w$ and then follow $T$ deterministically to $v$. Hence the suffix from $w$ onward is identical in both paths. ∎

---

## 6. JST-54 — Symmetry

### Theorem 6.1 (JST-54) — Full symmetry of the meeting

For every admissible pair,

$$
w(u_1, u_2) = w(u_2, u_1), \qquad
i_1(u_1, u_2) = i_2(u_2, u_1), \qquad
i_2(u_1, u_2) = i_1(u_2, u_1),
$$

the two paths are exchanged, and the class is unchanged.

**Proof.** The set $P_1 \cap P_2$ is symmetric in the two paths as a set. The first element in the order of $P_1$ is the first element of the intersection encountered when walking from $u_1$ toward $v$; because both paths follow the same deterministic $T$ after $w$ (Theorem 5.2) and $w$ is the first point where they meet, walking from $u_2$ toward $v$ meets the same $w$ first. The indices exchange by definition. The class depends only on $(w, i_1, i_2, u_1 = u_2?)$, which is symmetric under the swap. ∎

### Corollary 6.2 — Diagonal

$d(u, u) = 0$ and the class is SAME.

**Proof.** If $u_1 = u_2$, then $w = u_1$ and $i_1 = i_2 = 0$, so $d = 0$. ∎

---

## 7. JST-55, JST-58, JST-59 — $k$-way meeting, permutations, tail

### Definition 7.1 — $k$-way meeting

For a finite set $S = \{u_1, \dots, u_k\}$ of nodes reaching $v$, the $k$-way meeting is defined by folding pairwise meetings, and equivalently by the first element of the common intersection $\bigcap_{i} \text{path}(u_i, v)$ in the order of the first path.

### Theorem 7.2 (JST-58) — Folded meeting equals common intersection

The folded pairwise meeting equals the first element of the common intersection of all paths.

**Proof.** By induction on $k$. For $k = 2$ this is Definition 2.3. Assume it holds for $k - 1$ nodes with meeting $w_{k-1}$. Folding in $u_k$ gives the first common node of $\text{path}(w_{k-1}, v)$ and $\text{path}(u_k, v)$. Since $\text{path}(w_{k-1}, v)$ is the common suffix of the first $k - 1$ paths (Theorem 5.2 applied repeatedly), its intersection with $\text{path}(u_k, v)$ is exactly the common intersection of all $k$ paths, and the first element is the same. ∎

### Theorem 7.3 (JST-55) — Order independence

The $k$-way meeting does not depend on the order in which the nodes are listed.

**Proof.** The common intersection of a family of sets does not depend on the order of the family. By Theorem 7.2, the meeting is the first element of that intersection, hence order-independent. ∎

### Theorem 7.4 (JST-59) — Tail measured from the intersection

For a $k$-way meeting $w$ with height $h_w$, every path $P$ in the family satisfies

$$
|P| - \mathrm{index}(w, P) = h_w + 1, \qquad |P| - 1 = \mathrm{index}(w, P) + h_w.
$$

**Proof.** Each path contains $w$ and then follows the unique forward orbit from $w$ to $v$ (Theorem 5.2). The suffix from $w$ has $h_w + 1$ nodes and $h_w$ edges. The prefix before $w$ has $\mathrm{index}(w, P)$ edges. Adding gives the total. ∎

---

## 8. JST-56, JST-57, JST-60 — Chains, layers, entries

### Theorem 8.1 (JST-56) — Ancestor chain and height ladder

Let $P = \text{path}(u, v)$ with length $L$. Then for each $x$ at index $j$ in $P$, $\tau(v, x) = L - 1 - j$, and consecutive $\tau$ values decrease by exactly $1$.

**Proof.** The suffix from $x$ to $v$ has $L - j$ nodes, hence $L - 1 - j$ edges. Moving one step forward in $P$ removes exactly one node from the suffix, so $\tau$ drops by $1$. ∎

### Theorem 8.2 (JST-57) — Layers under $P_{\mathrm{cut}}$

Define layers by $L_0 = \{v\}$ and $L_{d+1} = \{w \in P_{\mathrm{cut}}(u) : u \in L_d, w \notin \bigcup_{j \le d} L_j\}$. Then:

1. The layers are pairwise disjoint by construction.
2. Every node in $L_d$ satisfies $\tau(v, n) = d$.
3. Every node generated in this construction reaches $v$.

**Proof.** (1) Each new node is admitted only if it is not in any earlier layer. (2) By induction: $L_0$ has $\tau = 0$. If $u \in L_d$ has $\tau(v, u) = d$, then any $w \in P_{\mathrm{cut}}(u)$ satisfies $T(w) = u$, so $\tau(v, w) = \tau(v, u) + 1 = d + 1$, provided $w$ is admitted to $L_{d+1}$. (3) Follows from (2): a node with finite $\tau$ reaches $v$ by iterating $T$. ∎

**Scope warning.** Theorem 8.2 is about *this* construction with $P_{\mathrm{cut}}$ to the stated depth. It does **not** prove that every node that could belong to a basin is generated, and it does **not** prove completeness of the whole tree. The rebuild check in the code uses the same construction function, so it is a determinism check, not a second algorithm.

### Theorem 8.3 (JST-60) — Entries (N1–N5)

Let $S$ be a finite non-empty set of nodes reaching $v$, $w$ its $k$-way meeting, $h_w = \tau(v, w)$, and for each path $P$ let $d = \mathrm{index}(w, P)$ and the entry be $e = P[d-1]$ if $d > 0$, else $e = \mathrm{None}$. Let $E_w$ be the set of distinct non-None entries. Then:

- **N1.** $\tau(v, u) = d + h_w$ for every $u \in S$.
- **N2.** The common tail has length $h_w + 1$.
- **N3.** The common tail starts at $w$, ends at $v$, and each consecutive pair satisfies $T(a) = b$.
- **N4.** Every entry $e$ satisfies $e \in P_{\mathrm{full}}(w)$ (or $e = \mathrm{None}$).
- **N5 (weak only).** $|E_w| \le |P_{\mathrm{full}}(w)|$.

**Proof.** N1 is Theorem 7.4. N2 is Theorem 5.1 applied to the common tail. N3 follows because the tail is a forward orbit under $T$ (Theorem 5.2). N4: if $d > 0$, then $T(e) = w$ by definition of the path, and every $e$ with $T(e) = w$ belongs to $P_{\mathrm{full}}(w)$ by Definition 2.4. N5 follows from N4: $E_w$ is a subset of $P_{\mathrm{full}}(w)$, so its cardinality is at most that of $P_{\mathrm{full}}(w)$. ∎

**Critical note on N5.** N5 as proved is the *weak* inequality $|E_w| \le |P_{\mathrm{full}}(w)|$. It does **not** prove $E_w = P_{\mathrm{full}}(w)$. Equality would require showing that every predecessor of $w$ actually occurs as an entry of some path in the given set $S$, which is false in general for an arbitrary $S$. In the tested sample, equality happened to hold in all 11 non-empty sets; that is an extra numerical observation, explicitly **NOT** claimed as a theorem.

### Theorem 8.4 (JST-60) — Two meeting computations agree

Let $w_{\mathrm{main}}$ be computed by folding pairwise meetings, and $w_{\mathrm{ref}}$ by taking the first element of the common intersection of all paths. Then $w_{\mathrm{main}} = w_{\mathrm{ref}}$.

**Proof.** Both are the first element of the common intersection: the folded computation by Theorem 7.2, the direct computation by definition. ∎

---

## 9. Computation — what was executed (not the proof)

This section is computation, not proof. It records what the code executed on the samples.

### 9.1 Main counts (v4)

| Section | Cases |
|---|---|
| JST-51 | 14 |
| JST-52 | 16 |
| JST-53 | 23 |
| JST-54 | 64 |
| JST-55 | 10 cases, 60/60 permutations (sub-checks) |
| JST-56 | 12 chains, 433 steps |
| JST-57 | 13 layers to depth 12, 47 nodes |
| JST-58 | 8 sets, 23/23 permutations (up to 3 per set) |
| JST-59 | 10 |
| JST-60 | 12 |
| **Total** | **182 CASE RECORDS PASS — 0 FAIL** |

182 is the number of main case records counted by `total_pass / total_all`. It is **not** the number of `assert` statements and **not** the sum of sub-checks. JST-55 permutations (60) and JST-58 permutations (23) are separate sub-counters.

### 9.2 JST-60-v5 — direct ORIGINAL vs REF cross-check

- **12 sets PASS — 0 FAIL.**
- **N1–N5 on 11 non-empty sets: 55/55 PASS (weak N5 only).**
- **ORIG vs REF direct: 12/12 sets.** Counting clarification: the line `ORIG vs REF direct: 12/12` counts all 12 sets including the empty set. Comparisons requiring actual paths are on the 11 non-empty sets: path comparison 11/11, meeting comparison 11/11, `P_full` comparison 11/11, `tau` comparison 11/11, Empty Guard 1/1.
- **Empty:** `EMPTY GUARD=PASS, N1-N5=NOT APPLICABLE, ORIG==REF=PASS`.
- **Direct comparisons executed:** `ref_path(u,1) == path_to_root(u,1)`, `ref_tau(1,u) == tau(1,u)`, `lca_k(nodes,1) == ref_lca(nodes,1)`, `ref_Pfull(w) == P_full(w)`.
- **Independence:** still PARTIAL. The original and reference implementations share the definition of $T$. Path construction is now directly cross-checked, but the comparison is not an independent mathematical proof.

### 9.3 Audit history (short)

- **v2 → v3 (FIX-A to FIX-F):** real asserts in JST-51, full symmetry in JST-54, executed permutations in JST-55/JST-58, tail measured from the intersection in JST-59, verifier in JST-60.
- **v3 audit:** JST-58 is 23 permutations, not 24. 182 is case records, not independent assertions. JST-57 rebuild uses the same function. JST-60 is partial independence. The empty case does not execute N1–N5.
- **v4:** counting corrected to 182 TEST CASES. JST-57 scope fixed to depth 12. N1–N5 named per case. JST-51 described as a consistency check. Empty-guard wording corrected to `EMPTY GUARD=PASS, N1-N5=NOT APPLICABLE`.
- **v5 (JST-60):** direct ORIGINAL vs REF comparison added. N5 kept weak only.
- **v5 audit decision:** JST-60-v5 adopted as the strongest current reference test. No rewrite of v5 required. Next useful step: specially designed edge cases, not random extra cases.

---

## 10. What is open (not proved here)

| Item | Status |
|---|---|
| N1–N5 on the sample | Proved numerically (55/55) + proved as theorems in Section 8 for all admissible inputs |
| Direct ORIGINAL vs REF on the sample | Proved numerically (12/12 sets, 11/11 path comparisons) |
| Empty Guard | Proved |
| `Distinct == P_full` in general | **OPEN** — sample equality is an observation only |
| Full programmatic independence | **OPEN** — $T$ is shared; comparison is not an independent proof |
| General proof of JST-60 properties beyond Sections 2–8 | **OPEN** — nothing beyond these derivations is claimed |
| Completeness of the whole tree | **NOT PROVED** by JST-57 or by any test in this file |
| Every positive integer reaches 1 under $T$ | **NOT PROVED** — outside the scope of this file |
| Audit nature | Consistency check of source + log, not an independent Colab execution |

---

## 11. Freeze decision

- **FROZEN:** The theorems in Sections 2–8, as stated, within their stated scope.
- **FROZEN:** The numerical results of JST-51 to JST-60 within their samples (182 case records; JST-55 perms 60/60; JST-58 perms 23/23).
- **FROZEN:** JST-60-v4 — N1–N5 on 11 sets (55/55) + Empty Guard, as a partial cross-check reference test.
- **FROZEN:** JST-60-v5 — direct ORIGINAL vs REF 12/12 sets (11/11 path comparisons), N1–N5 55/55 with weak N5 only — strongest current reference test.
- **FROZEN:** Part 3 — v4 + N1-N5 v5 — Empty Guard + N1-N5 CLOSED.
- **OPEN, separate item:** Full independence. `Distinct == P_full` in general. Completeness. General proof beyond Sections 2–8.

---

*م. عبدالله محمد ناصر الجبري — من صنعاء إلى العالم*
*JST — Jabri Structural Theory — Paper 960 — 9 December 2026*



## Part 3 — JST-51 to JST-60 — FROZEN — v4 + N1-N5 v4 test

- **File:** jst-60reproduct960-4.ipynb + TEST N1-N5 — JST-60-v4 cell
- **Link:** https://colab.research.google.com/drive/1nSzT_Syifh3obEsPEWcD1nB53vyM9UCi
- **Author:** Eng. Abdulla Mohammed Nasser Al-Jabri
- **Date:** 9 December 2026
- **Paper:** JST v9.6.0 — Paper 960

### Main — v4
TOTAL: 182 TEST CASES PASS: 182 FAIL: 0
Sub-checks (not added to 182): JST-55 perms 60/60, JST-58 perms 23/23
182 = TEST CASES, not assertions.

### N1-N5 — Separate Reference — v4 test
TOTAL sets: 12 PASS: 12 FAIL: 0
- 11 non-empty sets: N1-N5 all PASS, with separate ref functions
- 1 empty set: EMPTY GUARD=PASS, N1-N5=NOT APPLICABLE
- N1: tau_i = d_i + h_w
- N2: |Tail| = h_w + 1
- N3: Tail[0]=w, Tail[-1]=v, T-chain
- N4: Entries in P_full(w)
- N5: Distinct <= Branch + w_main == w_ref

### Scope — CORRECTED
- JST-57: built layers to depth 12 under P_cut, not tree completeness.
- JST-60: partial independent cross-check, not fully independent.
- JST-51: consistency check, not fully independent oracle.
- JST-53: tail on first path only in that section, full in JST-59.

### Audit
Audit = consistency check of source + log, not independent Colab execution.

### Status
Part 3: FROZEN — v4 + N1-N5 v4 test — CORRECTED COUNTING — FULL ASSERTION COVERAGE





## Part 3 — FROZEN — v4 + N1-N5 v5

- **Main:** jst-60reproduct960-4.ipynb — 182 TEST CASES — 0 FAIL
- **N1-N5:** TEST N1-N5 — JST-60-v5 — 12/12 sets, 55/55 checks
- **Direct cross-check:** ORIG vs REF — 12/12 PASS (paths + lca + P_full)
- **N5:** Weak only: |Distinct| <= |P_full|, NOT Distinct == P_full
- **Empty:** EMPTY GUARD=PASS, N1-N5=NOT APPLICABLE
- **Independence:** PARTIAL — LCA algorithm + path construction cross-checked,
  T shared, full independence open.
- **Audit:** Consistency check of source + log, not independent Colab execution.

### Status
Part 3: FROZEN — v4 + N1-N5 v5 — Empty Guard + N1-N5 CLOSED
Full independence: OPEN, separate item.






## Part 3 — FROZEN — v4 + N1-N5 v5 + Edge v6

- **Main:** v4 — 182 TEST CASES — 0 FAIL
- **N1-N5:** v5 — 12/12 sets, 55/55 checks (weak N5 only)
- **Direct:** ORIG vs REF — 11/11 non-empty + 1 empty guard
  Path 11/11, LCA 11/11, P_full 11/11
- **Edge:** v6 — 14 edge cases, all ORIG==REF PASS
  Key: [10,10,10] -> Distinct=[], D==P? False
  Proves: Distinct == P_full is FALSE in general.
  N5 weak: |Distinct| <= |P_full| is the correct form.
- **Empty:** EMPTY GUARD=PASS, N1-N5=NOT APPLICABLE
- **Independence:** PARTIAL — T shared, full independence open.
- **General proof:** OPEN — tests are numeric, not proof.

### Status
Part 3: FROZEN — v4 + v5 + v6
JST-60-v5: APPROVED as strongest reference test.
No rewrite of v5 needed.




