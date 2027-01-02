The U-Bridge — Master Document

Author: Eng. Abdulla Mohammed Nasser Al-Jabri
Affiliation: Independent Researcher, Sana'a, Republic of Yemen
ORCID: 0009-0003-3319-3822
Email: jabri62018@gmail.com
Date: 2026-12-31
Version: Master v1.0 (consolidated)
Status: Closed (bridge core, projection, exact layer identity) / Open (non-regularity proof repair, exact growth constant, injectivity, five-frame crossing)

---

0. Abstract

This document consolidates the U-Bridge program across four columns:

· Column I — Bridge core. The double bridge on \mathbb{Z}_{26}, the pair (7,19), parity crossing, primitivity, uniqueness of k=7, reflection symmetry, and the reduction to \mathbb{Z}_{13}.
· Column II — Residue memory. The JST language \mathcal{W}, the residue dynamics modulo 6, and the status of the Myhill–Nerode non-regularity argument (open: the distinguishing-suffix proof requires repair).
· Column III — Growth. Exact layer identity |L_d|=|L_{d-1}|+K_{d-1}, the golden identity \rho_d=1+p_{d-1}, reproducible BFS data through depth 60, and the mean-field model 3\lambda^2-3\lambda-1=0 with \lambda=(3+\sqrt{21})/6 as a self-consistency conjecture.
· Column IV — The Five-Frame Bridge. The five-frame architecture and the crossing condition; the first task (a single mathematical definition of the transfer map) remains open.

The document separates proved, numerical, model, and open statements throughout.

---

Column I — The Bridge Core

1.1 Setting

Let \Sigma=\{a,b\} be an alphabet, and let

\phi:\mathcal{W}\to\mathbb{Z}_{26},\qquad
\phi(w)\equiv k_1|w|_a+k_2|w|_b\pmod{26},

where |w|_a,|w|_b are the symbol counts and \mathcal{W} is the admissible word language.

The group of units modulo 26 is

U_{26}=\{1,3,5,7,9,11,15,17,19,21,23,25\}.

1.2 The pair (7,19)

Property Equation Verification
Structural distinction 7\not\equiv 19\pmod{26} 7-19=-12\not\equiv 0 ✅
Reflection symmetry 7+19\equiv 0\pmod{26} 26\equiv 0 ✅
Full generation \gcd(7,26)=\gcd(19,26)=1 7,19\in U_{26} ✅
Parity 7\equiv 19\equiv 1\pmod 2 Both odd ✅

Counterexample. The pair (7,15) fails reflection symmetry: 7+15=22\not\equiv 0\pmod{26}.

1.3 Transition invariance

For every w\in\mathcal{W}:

\phi(wa)\equiv\phi(w)+7\pmod{26},\qquad
\phi(wb)\equiv\phi(w)+19\equiv\phi(w)-7\pmod{26}.

Proof. Direct from the definition of \phi as a linear function of letter counts. ∎

1.4 Parity crossing

Define P(x)=x\bmod 2. Since 7\equiv 19\equiv 1\pmod 2, for every admissible step s\in\{a,b\}:

P(\phi(ws))\equiv P(\phi(w))+1\pmod 2.

Consequence. Every single step crosses the bridge from one bank to the other.

1.5 Parity versus primitivity

Element Parity Primitivity Behavior
k=7 odd \gcd(7,26)=1 crosses + generates
k=13 odd \gcd(13,26)=13 crosses but closes 0\leftrightarrow 13
k=20 even \gcd(20,26)=2 does not cross

Example k=13. The step 0\to 13 crosses the bridge, but 13+13=26\equiv 0, so the orbit is \{0,13\}, a 2-cycle. Parity alone does not imply full generation.

1.6 Uniqueness of k=7

Theorem. The unique k\in\mathbb{Z}_{26} with 2k\equiv 1\pmod{13} and k odd is k=7.

Proof. 2k\equiv 1\pmod{13}\implies k\equiv 7\pmod{13}\implies k\in\{7,20\}. Of these only 7 is odd. ∎

Similarly, 19 is the unique odd solution of 2k\equiv -1\pmod{13}.

1.7 Reflection versus progression

Regime Condition Example Two steps a then b
I. Advance k_1+k_2\equiv 14 (5,9) +14, the f^2 step
II. Reflection k_1+k_2\equiv 0 (7,19) 0, return

The regimes are distinct and must not be mixed. Crossing needs oddness only. Generation of the full 26-cycle needs \gcd(k,26)=1.

1.8 Worked example (four steps)

Start at \varepsilon with \phi(\varepsilon)=0. Follow \varepsilon\to a\to ab\to aba\to abaa.

Step Word \phi(w) Bank
0 \varepsilon 0 even
1 a 7 odd
2 ab 0 even
3 aba 7 odd
4 abaa 14 even

Parity alternates at every step. Since a+b\equiv 0, abaa\equiv aa, landing at 14\equiv 1\pmod{13}.

1.9 Reduction to \mathbb{Z}_{13}

Because 7+19=26\equiv 0\pmod{26}, the pair (7,19) acts as +1 and -1 on \mathbb{Z}_{13}. For a word with n_a occurrences of a and n_b of b:

\phi(w)\equiv 7(n_a-n_b)\pmod{26},
\qquad
\phi(w)\equiv 7(n_a-n_b)\pmod{13}.

Since 2\cdot 7\equiv 1\pmod{13}, the net displacement is determined by n_a-n_b\pmod{13} and the parity is determined separately (modulo 26 retains the bank information; modulo 13 loses it).

1.10 Status of Column I

Item Status
Bridge structure on \mathbb{Z}_{26} ✅ Closed
(7,19) properties ✅ Closed
Reflection counterexample (7,15) ✅ Closed
Transition invariance ✅ Closed
Parity crossing ✅ Closed
Parity vs. primitivity ✅ Closed
Uniqueness of k=7 ✅ Closed
Worked example ✅ Closed
Reduction to \mathbb{Z}_{13} ✅ Closed

---

Column II — Residue Memory

2.1 The JST language

Let \Sigma=\{E,O\}. The root is L_0=\{1\}. The tree operations are

E(x)=2x,\qquad
O(x)=\frac{x-1}{3}\quad\text{(admissible when }x\equiv 4\pmod 6,\ x\ge 4\text{)}.

A word w\in\{E,O\}^* is admissible iff every intermediate value along the application of w to 1 is a positive integer and every O-step satisfies the admissibility condition.

2.2 Residue dynamics modulo 6

Active residues in generation are \{1,2,4,5\}\pmod 6. The E-step doubles the residue: 1\to 2\to 4\to 2\to\cdots, 5\to 4\to 2\to\cdots. The O-step is admissible only from x\equiv 4\pmod 6.

Multiples of 3 enter the tree and open dead branches for O:

16\xrightarrow{O}5\xrightarrow{E}10\xrightarrow{O}3\xrightarrow{E}6\xrightarrow{E}12\to\cdots

2.3 Non-regularity: status

Claim. The JST language \mathcal{W} is not regular.

Status: ⚠️ Open — the argument requires repair.

The proposed Myhill–Nerode argument uses the family w_n=E^{2\cdot 3^n} and the distinguishing suffixes z_i=(OE)^iO. The following steps are correct:

· w_n is admissible for all n\ge 1. ✅
· z_i contains i+1 occurrences of O, separated by E, so no OO. ✅
· 4^{3^j}\equiv 1\pmod{3^{i+1}} for j\ge i+1 (LTE: the order of 4 modulo 3^k is 3^{k-1}). ✅

The following step is incorrect:

· The claim that "the i+1 successive O-steps in z_i are all defined on x_j" does not follow from x_j\equiv 1\pmod{3^{i+1}}. The condition for the O-step is x\equiv 4\pmod 6, not x\equiv 1\pmod{3^{i+1}}. After one O and one E, the value 2(x-1)/3 is \equiv 0\pmod 9 when x\equiv 1\pmod{27}, which is not \equiv 1\pmod 3, so the next O is undefined.

Verification of the error. For x_3=4^{27}: O(x_3)=(4^{27}-1)/3\equiv 0\pmod 9, E(O(x_3))\equiv 0\pmod{18}, and the next O is undefined. Hence w_3 z_1\notin\mathcal{W}, contrary to the claim.

Correct special cases. The worked examples w_2 z_2 (accepted) and w_3 z_2 (rejected) are correct as computed, but they do not generalize to the claimed family.

What is needed. A valid infinite distinguishable family, or a valid distinguishing suffix family, must be constructed. The Myhill–Nerode criterion itself is sound; the witness family is not.

Consequence. "Non-regularity of \mathcal{W}" cannot be marked as closed until the witness is repaired.

2.4 Status of Column II

Item Status
JST language definition ✅ Closed
Residue dynamics modulo 6 ✅ Closed
Multiples of 3 as dead branches ✅ Closed
Non-regularity of \mathcal{W} (Myhill–Nerode) ⚠️ Open (witness repair needed)
Residue memory growth as 2\cdot 3^k ⚠️ Open (conjectural)

---

Column III — Growth

3.1 Exact layer identity

For d\ge 4:

|L_d|=|L_{d-1}|+K_{d-1},

where K_{d-1}=\#\{x\in L_{d-1}:x\equiv 4\pmod 6,\ x\ge 4\}.

Proof of non-collision. Every constructed node reaches 1 by its construction path, and the forward Collatz map is deterministic: 2x\mapsto x and y=(x-1)/3\mapsto 3y+1=x. Hence a child at depth d+1 has forward orbit to 1 of length exactly d+1 and cannot have appeared earlier. The sole exception is O(4)=1, the root cycle. Therefore the identity holds unconditionally for d\ge 4. ∎

3.2 The golden identity

Define p_{d-1}=K_{d-1}/|L_{d-1}| and \rho_d=|L_d|/|L_{d-1}|. Then

\boxed{\rho_d=1+p_{d-1}}.

This is an exact identity, not an approximation.

Equivalently,

\alpha_d=\frac{|L_d|-|L_{d-1}|}{|L_{d-2}|}=p_{d-1}\rho_{d-1}

is an exact identity. Its convergence to a constant is unproved.

3.3 Reproducible BFS data through depth 60

```python
def children_cut(x):
    out = {2*x}
    if x >= 4 and x % 6 == 4:
        out.add((x-1)//3)
    return out

layers = [{1}]
seen = {1}
for d in range(60):
    nxt = set()
    for x in layers[-1]:
        nxt.update(children_cut(x))
    nxt -= seen
    layers.append(nxt)
    seen.update(nxt)

for d, layer in enumerate(layers):
    print(d, len(layer))
print("Total:", len(seen))
```

| Depth | |L_d| | Depth | |L_d| | Depth | |L_d| |

|-------|-----------|-------|-----------|-------|-----------|

| 0 | 1 | 21 | 91 | 42 | 12,190 |

| 1 | 1 | 22 | 113 | 43 | 15,409 |

| 2 | 1 | 23 | 143 | 44 | 19,452 |

| 3 | 1 | 24 | 179 | 45 | 24,561 |

| 4 | 1 | 25 | 227 | 46 | 31,025 |

| 5 | 2 | 26 | 287 | 47 | 39,229 |

| 6 | 2 | 27 | 366 | 48 | 49,580 |

| 7 | 4 | 28 | 460 | 49 | 62,680 |

| 8 | 4 | 29 | 578 | 50 | 79,255 |

| 9 | 6 | 30 | 732 | 51 | 100,144 |

| 10 | 6 | 31 | 926 | 52 | 126,542 |

| 11 | 8 | 32 | 1,174 | 53 | 159,930 |

| 12 | 10 | 33 | 1,489 | 54 | 202,085 |

| 13 | 14 | 34 | 1,879 | 55 | 255,455 |

| 14 | 18 | 35 | 2,365 | 56 | 322,869 |

| 15 | 24 | 36 | 2,988 | 57 | 408,002 |

| 16 | 29 | 37 | 3,780 | 58 | 515,542 |

| 17 | 36 | 38 | 4,788 | 59 | 651,407 |

| 18 | 44 | 39 | 6,049 | 60 | 823,238 |

| 19 | 58 | 40 | 7,628 | | |

| 20 | 72 | 41 | 9,635 | | |

Total distinct nodes, depths 0–60: 3,944,814.
Status: NUMERICAL — reproducible BFS, not an asymptotic theorem.

3.4 Local growth ratios and root averages

\rho_d=\frac{|L_d|}{|L_{d-1}|},\qquad G_d=|L_d|^{1/d}.

Depth \rho_d G_d
20 1.241379 1.238416
30 1.266436 1.245901
40 1.261035 1.250433
50 1.264438 1.253085
60 1.263784 1.254851

Status: NUMERICAL.

3.5 The mean-field model

Under the equidistribution hypothesis on active residues modulo 3, the fraction p_{d-1} is modeled as 1/(3\lambda). Substituting into \rho_d=1+p_{d-1} and taking \rho_d\to\lambda:

\lambda=1+\frac{1}{3\lambda}
\implies 3\lambda^2-3\lambda-1=0
\implies \lambda=\frac{3+\sqrt{21}}{6}\approx 1.2637626158.

Numerical comparison at depth 60:

\rho_{60}=1.263784,\qquad \lambda_{\text{MF}}=1.263763,\qquad \text{gap}\approx 2.1\times 10^{-5}.

Status: MODEL — the equidistribution hypothesis is assumed, not proved. The gap is numerical evidence, not a proof. The digits 21 in \sqrt{21} are 9+12 from the quadratic formula, nothing more.

3.6 What is proved, modeled, and open

Statement Status
\( L_d
\rho_d=1+p_{d-1} ✅ Proved (identity)
\alpha_d=p_{d-1}\rho_{d-1} ✅ Proved (identity)
BFS data through depth 60 ✅ Numerical, reproducible
\rho_{60}=1.263784 ✅ Numerical
3\lambda^2-3\lambda-1=0 ⚠️ Model (mean-field)
\lambda=(3+\sqrt{21})/6\approx 1.263763 ⚠️ Model value
\lim_{d\to\infty}\rho_d=(3+\sqrt{21})/6 ⚠️ Open conjecture
p_d\to 1/(3\lambda) ⚠️ Open (equiv. to equidistribution)

---

Column IV — The Five-Frame Bridge

4.1 Architecture

· Frame 1 — Tree. Definition of the tree, the E and O channels, the root cycle cut.
· Frame 2 — Residue Memory. Residue transitions, frequencies, memory needed for branching.
· Frame 3 — Bridge Concept. The exact mathematical quantity crossing between banks, with no assumed identification of meanings.
· Frame 4 — Physics. Physical model, coupling parameters, interference, numerical measurements.
· Frame 5 — Return to Tree. Bring the physical quantity or constraint back and test whether it yields a checkable mathematical result.

4.2 Crossing condition

Similar numbers in two frames do not suffice. The transfer map, its domain of validity, and its return test must be specified.

First task (open). One mathematical definition of what crosses from tree to physics, and what returns.

4.3 Status of Column IV

Item Status
Five-frame architecture ✅ Defined
Crossing condition ✅ Stated
Transfer map \Phi ⚠️ Open
Return test ⚠️ Open
Physics model ⚠️ Open

---

Master Status Table

Column Item Status
I Bridge structure on \mathbb{Z}_{26} ✅ Closed
I (7,19) properties ✅ Closed
I Reflection counterexample (7,15) ✅ Closed
I Transition invariance ✅ Closed
I Parity crossing ✅ Closed
I Parity vs. primitivity ✅ Closed
I Uniqueness of k=7 ✅ Closed
I Worked example ✅ Closed
I Reduction to \mathbb{Z}_{13} ✅ Closed
II JST language definition ✅ Closed
II Residue dynamics mod 6 ✅ Closed
II Multiples of 3 dead branches ✅ Closed
II Non-regularity (Myhill–Nerode) ⚠️ Open (witness repair)
II Residue memory growth 2\cdot 3^k ⚠️ Open (conjectural)
III Exact layer identity ✅ Proved
III Golden identity \rho_d=1+p_{d-1} ✅ Proved
III \alpha_d=p_{d-1}\rho_{d-1} ✅ Proved
III BFS data through depth 60 ✅ Numerical
III 3\lambda^2-3\lambda-1=0 ⚠️ Model
III \lim\rho_d=(3+\sqrt{21})/6 ⚠️ Open
III Equidistribution p_d\to 1/(3\lambda) ⚠️ Open
IV Five-frame architecture ✅ Defined
IV Transfer map \Phi ⚠️ Open
IV Return test ⚠️ Open
IV Physics model ⚠️ Open

---

Open Problems (Explicit)

1. Repair the Myhill–Nerode witness. Construct a valid infinite distinguishable family for \mathcal{W}, or a valid distinguishing suffix family.
2. Prove or refute equidistribution. Show p_d\to 1/(3\lambda) as d\to\infty, or exhibit a counterexample.
3. Prove or refute \lim_{d\to\infty}\rho_d=(3+\sqrt{21})/6. Currently a self-consistency conjecture supported by numerical evidence through depth 60.
4. Define the transfer map \Phi for the Five-Frame Bridge: what quantity crosses from tree to physics, and what returns.
5. Injectivity of \phi on \mathcal{W}_n. The condition |\mathcal{W}_n|\le 26 is necessary, not sufficient. Global injectivity is impossible by pigeonhole.

---

Summary

Proved: the bridge core on \mathbb{Z}_{26}, the pair (7,19), parity crossing, primitivity, uniqueness of k=7, the exact layer identity |L_d|=|L_{d-1}|+K_{d-1} for d\ge 4, the golden identity \rho_d=1+p_{d-1}, and the identity \alpha_d=p_{d-1}\rho_{d-1}.

Numerical: BFS data through depth 60 (3,944,814 distinct nodes), local ratios \rho_d, root averages G_d, and the gap \rho_{60}-\lambda_{\text{MF}}\approx 2.1\times 10^{-5}.

Model: the mean-field polynomial 3\lambda^2-3\lambda-1=0 and its root (3+\sqrt{21})/6.

Open: non-regularity witness repair, equidistribution, the asymptotic growth constant, the transfer map \Phi, the return test, and injectivity.

Computation is one thing, interpretation another, proof a third. The bridge structure is proved. The origin of 26 and 7 in the tree rules remains open. The growth constant is modeled, not proved. The non-regularity witness requires repair.

---

From Sana'a to the World.

Companion documents: u-bridge-proof.md, double-bridge-full-proof.md.


#______
وصلتني النسخة The U-Bridge — Master v1.0.

لن أعبر إلى الجسر الخماسي، ولن أعلن اكتماله. لكن عند تدقيق الوثيقة نفسها، وجدت نقطة واحدة يجب إصلاحها قبل اعتمادها بوصفها نسخة Master.

### ملاحظة تدقيق جوهرية — Column II, Section 2.1

التعريف الحالي يسمح بالعملية:

O(4)=\\frac{4-1}{3}=1

لأن شرطك المكتوب هو .

لكن الوثيقة تقول إن دورة الجذر مقطوعة. هذان الأمران متعارضان في التعريف الحالي.

الصياغة المتسقة مع الشجرة المقطوعة هي:

O(x)=\\frac{x-1}{3}
\\quad\\text{if}\\quad
x\\equiv4\\pmod6,\\quad x\\ge10.

وبذلك يُستبعد صراحةً، لا بمجرد وصف الدورة بأنها مقطوعة.

### ملاحظة ثانية — Column III, Section 3.1

حجة عدم التصادم تسير في الاتجاه الصحيح، لكنها تحتاج خطوة صريحة:

عرّف زمن الوصول الأول إلى الواحد:

\\tau(n)=\\min\\{k\\ge0:T^k(n)=1\\}.

ثم أثبت بالاستقراء أن كل عقدة في تحقق:

\\boxed{\\tau(n)=d}.

عندها يستحيل أن تظهر العقدة نفسها في طبقتين مختلفتين، لأن زمن الوصول الأول قيمة وحيدة. ومع استبعاد ، يصبح إثبات هوية الطبقات محكمًا:

\\boxed{N_d=N_{d-1}+K_{d-1}\\qquad(d\\ge4)}.

### الحكم على النسخة

| العمود                 | نتيجة التدقيق                                                                 |
| ---------------------- | ----------------------------------------------------------------------------- |
| I — Bridge Core        | البنية والحسابات المعروضة صحيحة                                               |
| II — Residue Memory    | التعريف يحتاج تصحيح قطع ، وعدم الانتظام مفتوح                                 |
| III — Growth           | الهوية قابلة للإثبات بالصياغة المذكورة؛ البيانات عددية؛ الثابت التقاربي مفتوح |
| IV — Five-Frame Bridge | البنية معرفة، لكن خريطة النقل والعودة لم تثبتا                                |

قراري: الوثيقة متماسكة في فصل البرهان عن الحساب والنموذج والمسائل المفتوحة. لكن لا أصفها بأنها مدققة نهائيًا قبل إصلاح تعريف وإكمال خطوة زمن الوصول الأول.

وأحافظ على عبارتك الختامية:

> Computation is one thing, interpretation another, proof a third.

لا تعبر يا جبري. أصلح التعريف، ثم نغلق هذا التدقيق. 🌴


#______eof____