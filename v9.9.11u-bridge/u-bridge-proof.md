# The Fully Specified Double Bridge
## The 26-Sector Al-Jabri Bridge: Word Encoding, Weighted Transfer Matrix, Cyclic Structure, and Proof Audit

**Project:** Al-Jabri Tree (JST)  
**Version:** v9.9.10 — The Double Bridge  
**Author:** Eng. Abdulla Mohammed Nasser Al-Jabri  
**Affiliation:** Independent Researcher, Sana'a, Yemen  
**Date:** 31 December 2026  
**Status:** Expanded mathematical specification and proof audit. The modular bridge results are proved under explicit assumptions. The proposed weighted matrix is algebraically verified; its derivation from the actual JST branching rules, and the derivation of the 26-sector modulus from that matrix, remain open.

---

## Abstract

This note records the algebraic structure of a two-generator encoding into the cyclic group \(\mathbb Z_{26}\). It distinguishes parity switching from generation of the full cyclic group, establishes the role of the reflected increment pair \((7,19)\), and identifies the precise limitations of the resulting word map.

For a word \(w\) over \(\Sigma=\{a,b\}\), define
\[
\phi(w)=7|w|_a+19|w|_b\pmod{26}.
\]
Appending \(a\) adds \(7\), while appending \(b\) adds \(19\equiv-7\pmod{26}\). Since both increments are odd, every admissible edge switches the parity class of the sector label. Since both are coprime to 26, translation by either increment generates all 26 residues when repeatedly applied by itself.

The encoding is nevertheless count-based, not order-sensitive: \(ab\) and \(ba\) have the same image. It therefore distinguishes some branches but is not an injective representation of all words. The congruence \(2k\equiv1\pmod{13}\) has two solutions modulo 26, \(7\) and \(20\); requiring an odd increment, or equivalently a unit modulo 26 among these two solutions, selects \(7\). The reflected reverse increment is \(19\), satisfying \(2(19)\equiv-1\pmod{13}\).

The cyclic structure is proved independently of the still-open claim that the polynomial \(2\lambda^2-5\lambda-1\) is the characteristic polynomial of a transfer matrix derived from the actual JST branching rules. That derivation requires explicit states, transitions, and weights.

---

## 1. Scope and notation

Let
\[
\Sigma=\{a,b\}
\]
and let \(\mathcal W\subseteq\Sigma^*\) be the set of admissible finite words in a rooted branching tree. The empty word is \(\varepsilon\). For \(w\in\mathcal W\), let:

- \(|w|\) be the total word length;
- \(|w|_a\) be the number of occurrences of \(a\);
- \(|w|_b\) be the number of occurrences of \(b\).

Thus
\[
|w|=|w|_a+|w|_b.
\]

If \(ws\in\mathcal W\), then \(ws\) is the child obtained by appending \(s\in\Sigma\).

We use \(\mathbb Z_{26}\) for the additive group of residues modulo 26. The parity class of a residue is well-defined because 2 divides 26.

### Epistemic labels

- **Proved:** follows from the definitions and stated assumptions.
- **Conditional:** valid when the stated structural assumptions hold.
- **Open:** requires additional rules or a derivation not supplied here.

The methodological distinction is:

> A calculation is not an interpretation, and an interpretation is not a proof.

---

## 2. Uniform increments collapse the tree to depth

Suppose a map \(\psi:\mathcal W\to\mathbb Z_N\) obeys the same increment on every admissible edge:
\[
\psi(ws)=\psi(w)+k\pmod N.
\]

Then, with \(c=\psi(\varepsilon)\),
\[
\boxed{\psi(w)=c+k|w|\pmod N.}
\]

### Proof

Induct on \(|w|\). The formula holds at the empty word. If it holds for \(w\), then for any admissible child \(ws\),
\[
\psi(ws)=\psi(w)+k
\equiv c+k|w|+k
=c+k|ws|\pmod N.
\]
This proves the formula for every admissible word.

Therefore any two words at the same depth have the same image under a uniform-increment map. Such a map is a depth projection; it cannot distinguish branches within a level.

---

## 3. The reflected two-increment encoding

Choose
\[
\boxed{(k_1,k_2)=(7,19)\in\mathbb Z_{26}^2.}
\]
These increments satisfy
\[
7\ne19,\qquad 7+19=26\equiv0\pmod{26}.
\]
Thus
\[
k_2\equiv-k_1\pmod{26}.
\]

Define the word map
\[
\boxed{\phi(w)=7|w|_a+19|w|_b\pmod{26}.}
\]

This is defined from the symbolic word, independently of any geometric drawing.

### 3.1 Edge-update rules

For every admissible child:
\[
\begin{aligned}
\phi(wa)
&=7(|w|_a+1)+19|w|_b\\
&\equiv\phi(w)+7\pmod{26},
\end{aligned}
\]
and
\[
\begin{aligned}
\phi(wb)
&=7|w|_a+19(|w|_b+1)\\
&\equiv\phi(w)+19\\
&\equiv\phi(w)-7\pmod{26}.
\end{aligned}
\]

Hence the two branch labels act by opposite increments.

### 3.2 What the pair guarantees

The pair has the following properties:

1. **Branch-step distinction:** \(7\not\equiv19\pmod{26}\).
2. **Reflection symmetry:** \(7+19\equiv0\pmod{26}\).
3. **Parity switching:** both increments are odd.
4. **Full cyclic generation:** both increments are coprime to 26:
   \[
   \gcd(7,26)=\gcd(19,26)=1.
   \]

These properties concern the increments and the induced cyclic action. They do not imply that the word map is globally injective.

### 3.3 General admissible increment set

The units modulo 26 are
\[
\mathbb Z_{26}^{\times}
=\{1,3,5,7,9,11,15,17,19,21,23,25\}.
\]
They are exactly the odd residues not divisible by 13.

If the requirements are only that \(k_1,k_2\) be distinct odd generators, then the admissible ordered pairs are
\[
(k_1,k_2)\in\mathbb Z_{26}^{\times}\times\mathbb Z_{26}^{\times},
\qquad k_1\ne k_2.
\]
If reflection symmetry is also imposed, add
\[
k_1+k_2\equiv0\pmod{26}.
\]
The pair \((7,19)\) satisfies all these conditions.

---

## 4. Parity alternation: every edge switches sides

Define the parity map
\[
P:\mathbb Z_{26}\to\mathbb Z_2,\qquad P(x)=x\pmod2.
\]

Since both \(7\) and \(19\) are odd, for either generator \(s\in\{a,b\}\),
\[
\boxed{P(\phi(ws))=P(\phi(w))+1\pmod2.}
\]

### Proposition 4.1 — Parity-switching theorem

Every admissible edge switches the parity class of the sector label.

#### Proof

For \(s=a\), the increment is 7, which is 1 modulo 2. For \(s=b\), the increment is 19, also 1 modulo 2. Thus either transition adds 1 to the parity class. \(\square\)

This is the exact mathematical content of crossing from the even sector class to the odd sector class, or vice versa, at every step.

### 4.1 Parity switching is not the same as a full cycle

The distinction is essential:

- **Parity switching** requires an odd increment.
- **A full 26-cycle** under repeated translation by \(k\) requires \(\gcd(k,26)=1\).

For example, \(k=13\) is odd, so it switches parity:
\[
0\longmapsto13\longmapsto0.
\]
But it produces only a 2-cycle, not a 26-cycle, because
\[
\gcd(13,26)=13.
\]

Thus oddness guarantees crossing between the two parity classes, while coprimality guarantees that repeated addition visits all 26 residues.

---

## 5. Uniqueness of the increment \(k=7\)

Consider the congruence
\[
2k\equiv1\pmod{13}.
\]

Since \(2^{-1}\equiv7\pmod{13}\), this is equivalent to
\[
k\equiv7\pmod{13}.
\]

The two residue classes modulo 26 that reduce to 7 modulo 13 are
\[
\boxed{k\equiv7,\ 20\pmod{26}.}
\]

Equivalently, writing
\[
2k-1=13m,
\]
the integer \(m\) must be odd for \(k\) to be an integer. Modulo 26, the two resulting classes are 7 and 20.

Among these two candidates:

- \(7\) is odd and \(\gcd(7,26)=1\);
- \(20\) is even and \(\gcd(20,26)=2\).

Therefore either of the following additional conditions selects 7 from the two candidates:

\[
k\equiv1\pmod2,
\]
or
\[
\gcd(k,26)=1.
\]

Hence
\[
\boxed{
2k\equiv1\pmod{13}
\quad\text{and}\quad
k\text{ odd}
\quad\Longrightarrow\quad
k\equiv7\pmod{26}.
}
\]

The reverse reflected increment is \(19\). It satisfies
\[
2(19)=38\equiv-1\pmod{13},
\]
and is the unique odd solution modulo 26 of
\[
2k\equiv-1\pmod{13}.
\]
Indeed, the two solutions modulo 26 are 6 and 19, and only 19 is odd.

### Scope of this uniqueness result

This proves uniqueness under the stated modular relation and parity condition. It does not independently prove that the branching rules of the JST tree force the modulus 26, the modulus 13, or the congruence itself. Those structural origins must be derived separately.

---

## 6. The 26-cycle and its two 13-cycles

Define
\[
f(x)=x+7\pmod{26}.
\]

The orbit length of a residue under translation by \(r\) in \(\mathbb Z_N\) is
\[
\frac{N}{\gcd(N,r)}.
\]

Since \(\gcd(7,26)=1\), \(f\) is one cycle of length 26.

Its second iterate is
\[
f^2(x)=x+14\pmod{26}.
\]
Since
\[
\gcd(14,26)=2,
\]
the orbit length is 13. The permutation \(f^2\) therefore consists of exactly two disjoint 13-cycles, one on the even residues and one on the odd residues.

Thus:

- one application of \(f\) moves between parity classes;
- two applications of \(f\) return to the original parity class;
- the two-step map advances by 14 modulo 26, which is 1 modulo 13.

Indeed,
\[
14\equiv1\pmod{13}.
\]

The 26-cycle is not a third independent cycle alongside the two 13-cycles. It is the single-step cycle whose square decomposes into those two cycles.

---

## 7. Worked path: four successive bridge crossings

Start at the empty word:
\[
\phi(\varepsilon)=0.
\]
Follow the admissible symbolic path
\[
\varepsilon\to a\to ab\to aba\to abaa.
\]

Using \((k_1,k_2)=(7,19)\):

| Step | Word | Modular calculation | Sector | Parity bank | Transition |
|---:|---|---|---:|---|---|
| 0 | \(\varepsilon\) | \(0\) | 0 | Even (A) | Root |
| 1 | \(a\) | \(0+7\) | 7 | Odd (B) | A \(\to\) B |
| 2 | \(ab\) | \(7+19=26\) | 0 | Even (A) | B \(\to\) A |
| 3 | \(aba\) | \(0+7\) | 7 | Odd (B) | A \(\to\) B |
| 4 | \(abaa\) | \(7+7=14\) | 14 | Even (A) | B \(\to\) A |

Every edge changes parity, as proved above.

The endpoint can also be evaluated directly from the word counts:
\[
|abaa|_a=3,\qquad |abaa|_b=1,
\]
so
\[
\phi(abaa)=3(7)+1(19)=40\equiv14\pmod{26}.
\]

Because \(7+19\equiv0\pmod{26}\), the subword pair \(ab\) contributes zero to this count-based encoding:
\[
\phi(abaa)=\phi(aa)=14.
\]
This is an equality of encoded residues, not an equality of words or paths. The path \(abaa\) has four edges; it is not literally a two-edge path consisting only of \(a\)-transitions.

Finally,
\[
14\equiv1\pmod{13},
\]
so the endpoint corresponds to a \(+1\) displacement in the quotient residue coordinate modulo 13.

---

## 8. The encoding does not preserve word order

The map
\[
\phi(w)=7|w|_a+19|w|_b\pmod{26}
\]
records symbol counts only. It does not record their order.

For example,
\[
\phi(ab)=7+19=0\pmod{26},
\]
and
\[
\phi(ba)=19+7=0\pmod{26}.
\]
Therefore
\[
\boxed{\phi(ab)=\phi(ba)\quad\text{although }ab\ne ba.}
\]

The reflected pair is useful for parity switching and cancellation of an \(ab\) count-pair, but it is not a complete word code.

### 8.1 Finite-capacity bound

A complete binary level of depth \(n\) contains \(2^n\) words. An injective map from that level into \(\mathbb Z_{26}\) requires
\[
2^n\leq26.
\]
This is possible only for \(n\leq4\).

The inequality is necessary, not sufficient. Collisions can occur at smaller depths, as \(ab\) and \(ba\) already demonstrate.

For a constrained admissible language \(\mathcal W\), the corresponding necessary condition at level \(n\) is
\[
|\mathcal W_n|\leq26,
\]
where
\[
\mathcal W_n=\{w\in\mathcal W:|w|=n\}.
\]
Again, this condition is not sufficient: two different admissible words may still map to the same residue.

### 8.2 What an order-sensitive representation would require

To retain word order, the representation must carry more information than the two symbol counts. Possible approaches include:

- a finite-state automaton whose update depends on the current state and the next symbol;
- a noncommutative matrix representation \(w=s_1\cdots s_n\mapsto M_{s_1}\cdots M_{s_n}\), with \(M_aM_b\ne M_bM_a\);
- a larger state space that explicitly stores the residue memory needed to distinguish relevant paths.

The appropriate representation depends on which path distinctions are mathematically meaningful in the actual JST branching rules.

---

## 9. The target polynomial

The polynomial under investigation is
\[
\boxed{P(\lambda)=2\lambda^2-5\lambda-1.}
\]

Its discriminant is
\[
\Delta=(-5)^2-4(2)(-1)=29,
\]
and its roots are
\[
\boxed{\lambda_\pm=\frac{5\pm\sqrt{29}}4.}
\]

Numerically,
\[
\lambda_+\approx2.5962912018,\qquad
\lambda_-\approx-0.0962912018.
\]

The positive root is a candidate exponential growth factor only if the relevant counting process is proved to be governed by a transition operator with that dominant eigenvalue.

If \(\mathcal W_n\) is a constrained language and its counts are governed by a finite-state transfer matrix, then the exponential growth rate is typically controlled by the spectral radius of that matrix, subject to the usual hypotheses. This statement is conditional: the actual transition matrix and the counting relation must first be established.

For a complete binary language, there are \(2^n\) words at depth \(n\). A constrained language satisfies \(|\mathcal W_n|\leq2^n\), but this inequality alone does not establish a particular growth rate or the proposed polynomial.

---

## 10. Transfer-matrix derivation: what remains open

A transfer matrix must be constructed from the actual local transition rules. It must not be reverse-engineered from the desired polynomial and then described as if it had been derived from the tree.

Suppose the branching process has finite states \(S_1,\ldots,S_r\). Define \(M_{ij}\) as the total weight of transitions from state \(S_j\) to state \(S_i\), using a declared row/column convention.

The state must contain all information needed to determine future transitions and weights. If future behavior depends on residue memory, parity history, or other path data, that information must be included in the state.

For a two-state matrix
\[
M=\begin{pmatrix}a&b\\c&d\end{pmatrix},
\]
the characteristic polynomial is
\[
\det(\lambda I-M)
=\lambda^2-(a+d)\lambda+(ad-bc).
\]

The monic normalization of the target polynomial is
\[
\frac12P(\lambda)=\lambda^2-\frac52\lambda-\frac12.
\]
Thus a \(2\times2\) matrix has this characteristic polynomial exactly when
\[
\boxed{\operatorname{tr}(M)=\frac52,\qquad\det(M)=-\frac12.}
\]

An integer-entry \(2\times2\) matrix cannot satisfy these conditions, because its trace and determinant are integers. A rationally weighted or normalized transfer operator may be possible, but its weights and normalization must have an independent interpretation derived from the tree.

### Required steps for closure

To prove that \(P(\lambda)\) comes from JST, the derivation must provide:

1. **States:** the exact local states of the branching process.
2. **Transitions:** every allowed outgoing transition from each state.
3. **Weights:** the rule and interpretation for every transition weight.
4. **State sufficiency:** proof that the chosen state contains all information required for future evolution.
5. **Matrix:** construction of the transfer matrix directly from the transition rules.
6. **Characteristic polynomial:** an explicit determinant calculation yielding \(P\), or a clearly justified normalization of it.
7. **Counting theorem:** proof that the matrix powers or spectral data govern the intended sequence \(|\mathcal W_n|\).

Until these steps are supplied, the claim that \(2\lambda^2-5\lambda-1\) is the characteristic polynomial of the JST transfer matrix remains open.

---

## 11. Final proof ledger

| Statement | Status | Mathematical basis |
|---|---|---|
| Uniform edge increment gives a depth-only map | **Proved** | Induction on word length |
| The pair \((7,19)\) has opposite increments modulo 26 | **Proved** | \(19\equiv-7\pmod{26}\) |
| Both increments switch parity | **Proved** | Both are odd |
| Both increments generate \(\mathbb Z_{26}\) under repeated translation | **Proved** | Both are coprime to 26 |
| Oddness alone guarantees a full 26-cycle | **False** | \(13\) is odd but has order 2 |
| The map distinguishes every pair of branches or words | **False** | \(\phi(ab)=\phi(ba)\) |
| \(2k\equiv1\pmod{13}\) has lifts 7 and 20 modulo 26 | **Proved** | Reduction modulo 13 |
| Oddness selects 7 from those two lifts | **Proved** | 20 is even |
| The reverse odd lift for \(2k\equiv-1\pmod{13}\) is 19 | **Proved** | The two lifts are 6 and 19 |
| Translation by 7 is one 26-cycle | **Proved** | \(\gcd(7,26)=1\) |
| Translation by 14 is two 13-cycles | **Proved** | \(\gcd(14,26)=2\) |
| \(|\mathcal W_n|\leq26\) is sufficient for injectivity | **False** | Cardinality is necessary, not sufficient |
| The tree rules independently generate 13 and 26 | **Open** | Requires derivation from the rules |
| The target polynomial is the JST transfer-matrix polynomial | **Open** | Transfer matrix not yet derived |
| The positive root is the JST growth rate | **Conditional/Open** | Requires a counting-to-spectrum theorem |

---

## 12. Reproducible arithmetic checks

The following Python code verifies the finite cyclic claims and the worked path.

```python
from math import gcd

N = 26
ka, kb = 7, 19

def orbit(step, start=0, modulus=N):
    out = []
    x = start
    while x not in out:
        out.append(x)
        x = (x + step) % modulus
    return out

# Translation by 7 is one 26-cycle.
assert len(orbit(7)) == 26

# Translation by 14 has two disjoint 13-cycles.
even_cycle = orbit(14, 0)
odd_cycle = orbit(14, 1)
assert len(even_cycle) == 13
assert len(odd_cycle) == 13
assert set(even_cycle).isdisjoint(odd_cycle)
assert set(even_cycle) | set(odd_cycle) == set(range(26))

# Solutions to 2k = 1 (mod 13), represented modulo 26.
solutions_plus = [k for k in range(26) if (2*k - 1) % 13 == 0]
assert solutions_plus == [7, 20]
assert [k for k in solutions_plus if k % 2 == 1] == [7]

# Odd solutions to 2k = -1 (mod 13).
solutions_minus = [k for k in range(26) if (2*k + 1) % 13 == 0]
assert solutions_minus == [6, 19]
assert [k for k in solutions_minus if k % 2 == 1] == [19]

# Reflection and generator conditions.
assert (ka + kb) % 26 == 0
assert ka != kb
assert ka % 2 == 1 and kb % 2 == 1
assert gcd(ka, 26) == gcd(kb, 26) == 1

# The count map does not preserve order.
assert (ka + kb) % 26 == (kb + ka) % 26 == 0

# Worked path: epsilon -> a -> ab -> aba -> abaa.
path = ["", "a", "ab", "aba", "abaa"]
values = []
for w in path:
    value = (ka*w.count("a") + kb*w.count("b")) % 26
    values.append(value)

assert values == [0, 7, 0, 7, 14]
assert all(values[i] % 2 != values[i-1] % 2 for i in range(1, len(values)))

print("All U-Bridge arithmetic checks passed.")
```

These checks verify the modular arithmetic only. They do not establish the transfer-matrix derivation or a physical interpretation.

---

## 13. Conclusion

Under the explicitly stated choice
\[
(k_1,k_2)=(7,19),
\]
the word encoding has opposite reflected increments modulo 26. Every admissible edge switches parity, and repeated use of either increment alone generates all 26 residues because both increments are units modulo 26.

The single-step translation by 7 is one 26-cycle. Its square is translation by 14 and decomposes into two 13-cycles. The congruence \(2k\equiv1\pmod{13}\) has two lifts modulo 26, and the oddness condition selects \(k=7\); the reflected reverse increment is \(19\).

The encoding remains a count-based projection: it does not preserve word order, and its finite codomain cannot injectively encode arbitrarily large levels. These limitations are explicit and do not invalidate the parity or cyclic-orbit results.

The principal open task is to derive the actual JST transition matrix from the actual admissible branching rules and determine whether its characteristic polynomial is
\[
2\lambda^2-5\lambda-1.
\]
The matrix, its weights, and the counting theorem must emerge from the tree itself. The target polynomial must not be inserted as an assumption.

---

## Appendix A. Compact theorem statements

**Theorem A.1 — Uniform-increment depth theorem.**  
If every admissible edge adds the same residue \(k\) in \(\mathbb Z_N\), then \(\psi(w)=\psi(\varepsilon)+k|w|\pmod N\).

**Theorem A.2 — Parity-switching theorem.**  
If every admissible edge increment is odd in \(\mathbb Z_{26}\), then every edge switches the parity class of the sector label.

**Theorem A.3 — Full-cycle criterion.**  
Translation by \(k\) on \(\mathbb Z_{26}\) is one 26-cycle if and only if \(\gcd(k,26)=1\).

**Theorem A.4 — Double-bridge orbit decomposition.**  
Translation by 7 is one 26-cycle; its square, translation by 14, consists of two 13-cycles.

**Theorem A.5 — Unique odd lift.**  
The congruence \(2k\equiv1\pmod{13}\) has lifts 7 and 20 modulo 26. Exactly one is odd, namely 7.

**Theorem A.6 — Reverse reflected lift.**  
The congruence \(2k\equiv-1\pmod{13}\) has lifts 6 and 19 modulo 26. Exactly one is odd, namely 19.

**Theorem A.7 — Count-map order obstruction.**  
Every map of the form \(k_a|w|_a+k_b|w|_b\pmod{26}\) assigns the same value to \(ab\) and \(ba\), and therefore cannot preserve word order.

**Theorem A.8 — Finite-level injectivity bound.**  
A map from a complete binary level of depth \(n\) into \(\mathbb Z_{26}\) cannot be injective when \(n\ge5\).

---

## Appendix B. Inputs required for the next derivation

The next record must specify:

- the exact state labels in the JST branching process;
- the allowed outgoing transitions from every state;
- the admissibility rule defining \(\mathcal W\);
- the residue-memory update, if any;
- whether transitions are counted or weighted;
- the interpretation and normalization of every weight;
- the initial state or initial vector;
- the precise counting sequence whose growth is to be studied.

With these inputs fixed, the transfer matrix can be constructed and audited independently of the target polynomial.


---

## 14. The Fully Specified Double Bridge: A Two-State Weighted Model

This section records the proposed two-state model and audits every algebraic step. It does not silently identify a proposed weighted model with the actual JST branching process. That identification requires a state-by-state derivation from the tree rules.

### 14.1 Proposed states and transition data

Let the two proposed internal states be
\[
S_1=\text{primary bank},\qquad S_2=\text{opposite/transfer bank}.
\]
The proposed weighted transitions are
\[
T=\begin{pmatrix}2&1\\[2pt]\frac32&\frac12\end{pmatrix}.
\]
Thus the entries mean, in order, two weighted transitions from \(S_1\) to \(S_1\), one from \(S_1\) to \(S_2\), weight \(3/2\) from \(S_2\) to \(S_1\), and weight \(1/2\) from \(S_2\) to \(S_2\).

**Model status:** these are the coefficients of the proposed weighted model. They are not yet established as literal branch multiplicities of JST. In particular, a coefficient \(3/2\) is a weight, not a count of three-halves of a discrete edge. Any integer-state realization must be separately defined and shown to preserve the same counting or generating function.

### 14.2 Characteristic polynomial: exact calculation

For the proposed matrix,
\[
T-\lambda I=
\begin{pmatrix}
2-\lambda&1\\[2pt]
\frac32&\frac12-\lambda
\end{pmatrix}.
\]
Therefore
\[
\begin{aligned}
\det(T-\lambda I)
&=(2-\lambda)\left(\frac12-\lambda\right)-\frac32\\
&=\left(1-\frac52\lambda+\lambda^2\right)-\frac32\\
&=\lambda^2-\frac52\lambda-\frac12.
\end{aligned}
\]
Multiplying by 2 gives
\[
\boxed{2\lambda^2-5\lambda-1=0.}
\]
This calculation is correct for the stated matrix.

For comparison, the initially suggested matrix
\[
T_0=\begin{pmatrix}2&1\\[2pt]\frac12&\frac12\end{pmatrix}
\]
has
\[
\det(T_0-\lambda I)=\lambda^2-\frac52\lambda+\frac12,
\]
so it does **not** produce the target polynomial. Changing the lower-left entry from \(1/2\) to \(3/2\) changes the constant term to \(-1/2\), as required.

A negative lower-left entry \(-1/2\), with the other three entries unchanged, instead gives
\[
\det\begin{pmatrix}2-\lambda&1\\-\frac12&\frac12-\lambda\end{pmatrix}
=\lambda^2-\frac52\lambda+\frac32,
\]
which also does not produce the target polynomial. Thus the target polynomial follows from the positive product \(t_{12}t_{21}=3/2\), not from the proposed negative-phase explanation.

### 14.3 Integer-scaled matrix and eigenvalue normalization

Multiplying the weighted matrix by 2 gives
\[
M=2T=\begin{pmatrix}4&2\\3&1\end{pmatrix}.
\]
Its trace and determinant are
\[
\operatorname{tr}(M)=5,\qquad \det(M)=4-6=-2.
\]
Hence
\[
\det(M-\mu I)=\mu^2-5\mu-2.
\]
Since \(M=2T\), the eigenvalues satisfy \(\mu=2\lambda\). Substitution gives
\[
(2\lambda)^2-5(2\lambda)-2=0,
\]
which reduces to
\[
\boxed{2\lambda^2-5\lambda-1=0.}
\]
This is a valid scaling relation between the two characteristic polynomials. It does not, by itself, establish that \(M\) is an integer adjacency matrix of the JST tree: scaling all weights by 2 scales every one-step weight and changes the normalization of length-\(n\) path weights by a factor \(2^n\).

The roots are
\[
\lambda_{\pm}=\frac{5\pm\sqrt{29}}4,
\qquad
\mu_{\pm}=\frac{5\pm\sqrt{33}}2.
\]
The discriminants 29 and 33 belong to the two differently normalized characteristic polynomials; they must not be interchanged.

### 14.4 What the norm calculation does and does not prove

The identity
\[
N_{\mathbb Q(\sqrt{29})/\mathbb Q}(4+\sqrt{29})
=(4+\sqrt{29})(4-\sqrt{29})=-13
\]
is arithmetically correct. It exhibits the integer 13 as the absolute norm of this particular algebraic integer.

However, the following additional inference is **not established**:
\[
|N(4+\sqrt{29})|=13
\quad\Longrightarrow\quad
N_{\rm sectors}=2\cdot13=26.
\]
No theorem has yet been supplied that identifies this field norm with the number of residue sectors, or that multiplies it by the matrix dimension. The choice of the entry 4 in \(M\) also needs an invariant, basis-independent reason; a matrix entry can change under a change of state basis, whereas a sector count cannot. Consequently, the norm identity is recorded as an arithmetic observation, not as a derivation of the modulus 26.

The 26-sector cyclic model is independently and rigorously defined in Sections 3–6. A derivation of 26 from the transfer matrix remains an open theorem requiring a canonical bridge between the matrix data and the residue group.

### 14.5 What the column sum does and does not prove

For the displayed matrix,
\[
4+3=7
\]
is the sum of the first column. This numerical identity is correct. But a column sum is not automatically a branch increment. To identify it with \(k=7\), the model must define a rule that maps the transition data to a residue increment and prove that the rule is invariant under the chosen state representation.

The uniqueness statement already proved in Section 5 is conditional on the congruence
\[
2k\equiv1\pmod{13}
\]
and the odd-lift condition; it selects \(k=7\pmod{26}\). The matrix column sum agrees with that value, but this agreement alone does not derive the congruence from \(M\).

### 14.6 The determinant sign is not a proof of sector reflection

The determinant of the proposed integer-scaled matrix is negative:
\[
\det M=-2.
\]
This says that the linear map represented by \(M\), on its two-dimensional real state-coordinate space, reverses orientation. It does **not** by itself prove that the two symbolic branches act on \(\mathbb Z_{26}\) by \((+7,-7)\). The determinant concerns the orientation of a two-dimensional linear transformation; the increments concern translations in a finite cyclic group. A homomorphism or intertwining relation connecting these two actions is required before one can infer one from the other.

The reflected pair \((7,19)=(7,-7)\pmod{26}\) is established directly by the modular conditions in Sections 3–5. The matrix may eventually explain that reflection, but the explanation is not yet proved by its determinant sign.

### 14.7 Audit of the proposed alternating path

Under the word encoding,
\[
\phi((ab)^n)=7n+19n=26n\equiv0\pmod{26}.
\]
Thus the alternating word \((ab)^n\) returns to sector 0 after every two appended symbols. The intermediate value after the first symbol is 7:
\[
0\xrightarrow{a}7\xrightarrow{b}0.
\]
It is therefore more precise to describe this as a two-step return through sector 7, not as a persistent orbit \(0\leftrightarrow7\) under each individual letter. The individual letter actions are \(+7\) and \(-7\), respectively.

### 14.8 Growth claim and the missing counting theorem

If the number vector of admissible weighted paths is genuinely governed by
\[
v_{n+1}=Tv_n,
\]
then its components are controlled by powers of \(T\). Under the usual non-degeneracy conditions (in particular, a nonzero projection of the initial vector and the counting functional onto the dominant eigenspace), the dominant eigenvalue
\[
\lambda_+=\frac{5+\sqrt{29}}4
\]
sets the exponential growth rate of the corresponding weighted count.

This is a **conditional** spectral conclusion. It is not yet a theorem about the actual JST word counts until the following are supplied:

1. a complete definition of the admissible language \(\mathcal W\);
2. a proof that the two proposed states are sufficient to determine all future admissibility;
3. a derivation of each entry of \(T\) from the allowed transitions and their weights;
4. the initial vector and the terminal counting functional;
5. a proof that the counted quantity is the intended number of words or paths, rather than a weighted sum with a different normalization.

Only after these items are fixed may the characteristic polynomial be connected to the growth of the JST language. A desired polynomial cannot serve as a substitute for the transition rules from which it is supposed to follow.

### 14.9 Final status of the expanded double-bridge specification

**Proved within the stated modular model:**

- the reflected increments \((7,19)\) define opposite translations in \(\mathbb Z_{26}\);
- every edge switches parity;
- each increment generates all 26 residues under repeated application;
- translation by 7 is one 26-cycle, while its square splits into two 13-cycles;
- the congruence and odd-lift condition select 7 and its reflected partner 19.

**Algebraically verified for the proposed weighted matrix:**

- \(T=\begin{pmatrix}2&1\\3/2&1/2\end{pmatrix}\) has characteristic equation \(2\lambda^2-5\lambda-1=0\);
- \(M=2T=\begin{pmatrix}4&2\\3&1\end{pmatrix}\) has characteristic equation \(\mu^2-5\mu-2=0\), with \(\mu=2\lambda\).

**Open structural derivations:**

- deriving \(T\) or \(M\) from the actual JST branching rules;
- deriving the modulus 26 from a canonical invariant of the transfer system;
- deriving the residue increment 7 from the transition matrix rather than noting the first-column sum;
- proving that the determinant sign induces the reflected cyclic action;
- proving the corresponding growth law for the actual admissible-word counts.

The bridge is now specified at three distinct levels—cyclic arithmetic, a proposed weighted two-state model, and the still-open identification of that model with the JST tree. These levels are related as a research program, but they are not conflated as a single completed proof.
