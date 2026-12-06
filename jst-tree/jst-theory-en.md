# JST — Jabri Structural Theory
## The Mirror–Tree Structural Framework

*Version:* Prepared version for committee attachment — definitions and references completed only
*Date:* Sunday — 6 December 2026
*Author:* Eng. Abdulla Al-Jabri

> This version is prepared for the committee. The original text is preserved as received in `jst-theory-original.md` without modification.
> Every completion here is documented in `jst-theory-audit.md`, with location and reason.

---

## 1. The Founding Statement

> A number is not a single value alone, but a node within a system of relations.
> Every forward transition has a conditional inverse image, and from the succession of these relations the tree structure is formed,
> while proving basin completeness remains an independent question.

*The Golden Rule:*
> Computation is one thing, interpretation is another, and proof is a third.

---

## 2. The Journey — From S to S′
You do not travel from place to place, but from face to face:
- *Your front face:* your image *+1* — generates the successor.
- *Your back face:* your shadow *−1* — recovers the predecessor.

As if you turn your image +1 and your shadow −1, searching for yourself in the mirror, and find yourself from the other side.

*Note:* This is a metaphorical formulation of the founding idea, not a proved result. Proved results are in Section 6 only.

---

## 3. The Six Vocables — Predecessor, Successor, Pair, Child, Node, Basin

*The arithmetic translation of the six vocables — completed with the official JST definitions:*

| Vocable | Arithmetic Translation |
|---|---|
| **Predecessor** | The node from which we reach another node along the tree direction: $T(\text{successor}) = \text{predecessor}$ |
| **Successor** | The node produced by applying the forward relation: $\text{successor} = T(\text{predecessor})$ |
| **Pair** | Two nodes linked by a defined relation: $(y, T(y))$ — the test unit |
| **Child** | A valid inverse predecessor of the node: $x \in P_{\mathrm{cut}}(y)$ |
| **Node** | A numerical element with a position and relations in the drawing: $v \in \mathcal{V}$ |
| **Basin** | The set of nodes reaching a common root: $B_D(m) = \{n \in \mathcal{V} : d(n) \le D, \, m \text{ ancestor of } n\}$ |

> A node is a bundle of lines, not a point. A line is a crossing position where the branching degree changes.

---

## 4. The Mirror — Mirror

The mirror is the law of the conditional inverse.

*Corrected wording — correction to the original:*
One branch always exists, and one branch is conditional — not both branches for every node.

- *+1 / D:* $y \to 2y$. Always exists. Your front face. Generates the successor.
- *−1 / U:* $y \to (y-1)/3$. Exists only if $y \equiv 4 \pmod 6$. Your back shadow. Recovers the predecessor.

*The Mirror Law:*
> Every descent has an ascent. But not every ascent has a unique descent.

> The arrival point alone is not enough. The complete choice record is enough.

*Formal definition:* See the Mirror Identity, JST Lemma 1, in the paper: $g(f(x)) = x$ and $f(g(y)) = y$ on the controlled domain $Y = \{y \in 2\mathbb{N} : y \equiv 1 \pmod 3, \, y \ge 4\}$.

---

## 5. The Tree — Tree

*Definitions — completed, with reference to the official definitions:*

- *Root:* $H = 1$ — the common root of the connected component $\mathcal{V}$.
- *Trunk:* $1 \to 2 \to 4 \to 8 \to 16 \dots$ via $D$ only — the path using only the even branch.
- *Branches:* Every $U$ branch opens a new branch — every use of the odd predecessor $(y-1)/3$.
- *Crown:* Basin leaves. Members. $Members(P)$ = the set of members of basin $P$, its vertices up to depth $D$.
- *Mirror in the crown:* The first meeting between two branches is the witness. $Witness(P)$ = the first node where two branches of $P$ meet.

*JST vs OE clarification — by committee decision:*
> The reference Def. 0.0 — $S$ compressed, $S(n)$ always odd — is a reference to the independent OE project, not part of the mathematical foundation of JST.
> The mathematical foundation of JST is: $T$, $P_{\mathrm{full}}$, $P_{\mathrm{cut}}$, $L_d$, and $B_1$ as in the paper. The two projects are not mixed in the committee file.

---

## 6. What Is Proved, What Is Open

*Proved:*
- $T^{-1}$ has two conditional branches — see M1: $|P_{\mathrm{full}}(n)| = 2 \iff n \equiv 4 \pmod 6$.
- The complete choice record determines the descending path uniquely — see the exact covering lemma.
- The arrival point alone does not determine the path. Counterexample: $16$ from $5$ or from $32$.
- *Numerical result — with reference to its record:*
  At $P_{\max}=5000$, $G_H=8$: the future exists, and depth $\ge 3$ for the indirect case.
  *Reference:* This is a numerical run result within the declared execution scope, not a general proof.
  *Note:* $P_{\max}$ is the upper search bound in the test record, and $G_H$ is the future measure used in that record.
  *Status:* NUMERICAL — not upgraded to PROVED by passing a program test.

*Open:*
- The general analytic proof from $F$.
- All basins.
- $P \to \infty$.
- *Clarification of the original phrase "Collatz 1 & 2":*
  It means the two research questions in the OE project — (1) every number reaches 1, (2) cycle uniqueness —
  both open. **We do not claim to solve the Collatz conjecture.**

---

## 7. Conclusion

*The proved conclusion — separated from metaphor:*

> A number is a node. The successor is one. The predecessor is conditional. The pair is the test unit. The child is a direct predecessor. The leaf is the member. The meeting is the witness. The basin is the scope.

*The metaphorical statement — separated, not a result:*

> Whoever knows the way up knows how to go down — *if the ascent record is complete.*

> Going up to the top of the tree is not the problem. The problem is to come down without breaking the tree itself. And safe descent is to descend on the same branches you ascended.

---

## Author Information

**Name:** Eng. Abdulla Mohammed Nasser Al-Jabri
**Role:** Independent Researcher
**Place:** Sana'a - Republic of Yemen
**ORCID:** 0009-0003-3319-3822
**Email:** jabri62018@gmail.com
**Website:** jabri-com.vercel.app

## Author Declaration and Scientific Originality

> I, Eng. Abdulla Mohammed Nasser Al-Jabri, declare that this package documents the original versions of the Jabri Structural Theory (JST) project, and that the presentation of results and their classification into PROVED, NUMERICAL, THEORETICAL, and OPEN reflects the status of each result according to its scope and evidence. I bear responsibility for the scientific content and documentation submitted for review.

**Author signature:** Eng. Abdulla Al-Jabri
**Date:** Sunday — 6 December 2026
