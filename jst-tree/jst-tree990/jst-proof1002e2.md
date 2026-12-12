# Jabri Structural Theory — Derivations and Proof
# JST-81 to JST-102
# File: jst-proof102e.md
# Version: 102e — English

> **This file is not a claim of victory.**
> This file says: here are our definitions, here are our derivations, here are our falsification conditions.
> If you find an error in a derivation, correct it. If you have a measurement, test us.

---

## 0. What this file proves, and what it does not prove

**It proves:**
- That the definitions are internally consistent.
- That the derivations follow mathematically from the definitions.
- That the falsification conditions were written before measurement.

**It does not prove:**
- That the tree is physically superior.
- That fabrication will succeed.
- Any number beyond D=8, or L=8.1cm, or outside 20-25C.
- Anything before measurement on a real chip.

**The honest summary:**
> The model is consistent. The physics is not proven. Fabrication is not proven.

---

## 1. Frozen definitions — SPEC

### 1.1 Branching rule P_cut

For each node n, its children are:

- If n = 4: children = [8]
- If n % 6 = 4 and n != 4: children = [2n, (n-1)/3]
- Otherwise: children = [2n]

**Examples:**
- P_cut(1) = [2]
- P_cut(2) = [4]
- P_cut(4) = [8]
- P_cut(10) = [20, 3] — because 10 % 6 = 4, so it branches. Not [20].
- P_cut(16) = [32, 5]
- P_cut(6) = [12] — because 6 % 6 != 4, so no branch.

**Why the special case n = 4?**
Because the general formula gives (4-1)/3 = 1, and child 1 is the root itself. That creates a cycle. So we exclude it and set [8].

### 1.2 The tree

Start from root 1. At each depth D, apply P_cut to every node in the frontier.
Every node has exactly one parent. No duplication across layers.

**Verified result:**
- At D = 8: number of nodes V = 17, number of edges E = 16.
- Relation: |E| = |V| - 1. That is the definition of a tree.
- Leaves at D = 8: 4. Leaves at D = 12: 10. Leaves at D = 20: 72.

### 1.3 Best and worst paths

- Best path at D = 8: [1, 2, 4, 8, 16, 5, 10, 3, 6]
- Worst path at D = 8: [1, 2, 4, 8, 16, 32, 64, 128, 256]

**Greedy rule:**
- At each branch, choose the smaller child (n-1)/3 to reach the best path.
- Choose the larger child 2n to reach the worst path.
- At D = 30: best 25165824, worst 1073741824.

### 1.4 Number of MZ units in the path

An MZ unit exists only at branching nodes, i.e. nodes with two children.

- At D = 8: best has 2 MZ, worst has 2 MZ.
- At D = 12: best has 2 MZ, worst has 4 MZ.
- At D = 20: best has 2 MZ, worst has 8 MZ.
- At D = 30: best has 2 MZ.

**Binary design at D = 8 has 8 MZ in every path.**
**MZ difference at D = 8 is: 8 - 2 = 6.**

---

## 2. MZ physics — derivation from the phasor

### 2.1 The two outputs

For one input, the two MZ outputs are:
