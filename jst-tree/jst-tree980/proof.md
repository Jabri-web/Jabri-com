# JST-80 — Tail Decomposition by L7 Ancestor
**Author:** Eng. Abdulla Mohammed Nasser Al-Jabri — Independent Researcher
**ORCID:** 0009-0003-3319-3822 | **Email:** jabri62018@gmail.com | **Website:** jabri-com.vercel.app | **Base:** Sana'a — Yemen
**Release:** JST-80-v1 — Lemma 980-2 — Paper 980 — inside JST v9.8.0 — Thursday, 10 December 2026
**Status:** PROVED (decomposition + bound) + NUMERICAL (contributions)
**Rule:** Computation is one thing. Interpretation is another. Proof is a third.
**From Sana'a to the World**


## 1. Definitions

$L_7 = \{3,20,21,128\}$, $p_7(a)=1/4$.
$Q_d$, $Q_d^{(a)}$, $PR_d$ as in `lemma.md`.
$T$, $P_{cut}$, $b$ as in `lemma.md`.

## 2. Proof — Decomposition

Each node $v \in L_d$ ($d\ge 7$) has a unique parent $T(v)$, hence by iterating $T$ a unique ancestor in $L_7$.
Therefore the four basins $anc_7(v)=a$ partition $L_d$ disjointly.
Summing squares over the partition gives $Q_d = \sum_a Q_d^{(a)}$.

## 3. Proof — Fixed contributions

Probability propagates by $p_d(v) = p_d(T(v))/b(T(v))$.
If $b=1$ along a chain, the probability passes whole, without splitting.
The chains $3\cdot 2^k$ and $21\cdot 2^k$ satisfy $\equiv 3$ or $0 \pmod 6$ always — never $\equiv 4 \pmod 6$ — hence no odd predecessor, and $b=1$.
Each contributes $(1/4)^2 = 1/16$ at every $d\ge 7$. **Lemma 980-2 strengthens this to equality:** basins 3 and 21 are singletons at every level — the chains $3\cdot 2^k$ and $21\cdot 2^k$ have $b=1$ at every step, so each basin has exactly one node with $p=1/4$, hence $Q_d^{(3)} = Q_d^{(21)} = 1/16$ exactly, not merely $\ge 1/16$.

## 3b. Proof — Sub-basin monotonicity (Lemma 980-2)

For each $u \in L_d$ with probability $p$: its children contribute $p^2$ if $b(u)=1$, and $2\cdot(p/2)^2 = p^2/2$ if $b(u)=2$. In both cases $\le p^2$. Summing over the basin of $a$ gives $Q_{d+1}^{(a)} \le Q_d^{(a)}$. Verified numerically to D=20.

## 4. Proof — Bound

$Q_d \ge 1/16 + 1/16 = 1/8$, so $PR_d = 1/Q_d \le 8$.
From JST-77, $p_{max}=1/4$, so $Q_d \le 1/4$ in the sense used there, giving $PR_\infty \ge 4$.
Hence $4 \le PR_\infty \le 8$. This improves the JST-78 bound from 16 to 8.

## 5. Proof — Limit decomposition

Each $Q_d^{(a)}$ is non-increasing (splitting a probability $p$ into $p/b$ parts gives $(p/b)^2 \cdot b = p^2/b \le p^2$ when $b\ge 1$) and bounded below by 0, so its limit exists.
Therefore $Q_\infty = 1/8 + Q_\infty^{(20)} + Q_\infty^{(128)}$ in proved form.

## 6. What is NOT proved here

- $Q_\infty^{(20)}$ and $Q_\infty^{(128)}$ values: OPEN.
- $PR_\infty \approx 7.615$: NUMERICAL from JST-79, D≤40, not proved.
- Tree completeness / Collatz: not used, not proved.
- Decrease of contributions up to 20 does not prove they go to zero.

## 7. Classification

| Claim | Status |
|---|---|
| Decomposition by L7 ancestor | PROVED |
| Fixed contributions of 3 and 21 | PROVED (= 1/16, Lemma 980-2) |
| $Q_d \ge 1/8$, $PR_d \le 8$ | PROVED |
| $4 \le PR_\infty \le 8$ | PROVED |
| Limit decomposition | PROVED (existence) |
| $PR_\infty \approx 7.615$ | NUMERICAL (JST-79, D≤40) |
| $Q_\infty^{(20)}$, $Q_\infty^{(128)}$ | OPEN |
| Physical law | OPEN |
