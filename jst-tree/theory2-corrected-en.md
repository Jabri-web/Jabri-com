# Theory 2 — Corrected Derivation | Theory 2 — Corrected Derivation
## Exact Counting of the Four Families — Up to L_total Only

**Status:** Exact derivation of L_total = PROVED.
**Transition to s_D(5):** Closed — see theory2-closure.md for the link proof.
**Decision:** Do not add the old text to the paper. Add the corrected derivation up to L_total only, plus the closure.

---

## 1. Definition — Proved

```
M_a = D - d(a)
```

Condition on t:

```
0 ≤ k ≤ M_a - 1 - 2t
```

Hence the number of possible values:

```
N_a(t, D) = M_a - 2t
```

Valid provided $M_a - 2t \ge 0$.

Then:

```
T_a(D) = floor((M_a - 1) / 2)
L_a(D) = Σ_{t=t_min}^{T_a} (M_a - 2t)
```

---

## 2. Closed Form for L_a — Proved Algebraically

Using the arithmetic-series sum:

```
L_a(D) = (T_a - t_min + 1) · (M_a - T_a - t_min)
```

This formula is exact, not approximate, and needs no linear summation in t.

---

## 3. Asymptotic Expansion — Corrected

Write:

```
T_a = (D - d(a) - 1 - ε_a) / 2
```

where $\epsilon_a \in \{0,1\}$ according to the parity of $(M_a - 1)$.

Put:

```
X_a = d(a) + 2·t_min - 1
```

Then the first factor:

```
D/2 - (X_a + ε_a)/2
```

And the second factor:

```
D/2 - (X_a - ε_a)/2
```

Multiplying:

```
L_a(D) = D²/4 - (X_a·D)/2 + (X_a² - ε_a)/4
```

**Adopted correction:**
The constant from multiplication is $(X_a^2 - \epsilon_a)/4$, not the product after subtracting $\epsilon_a$ alone.
What was written before dropped part of the constant during the derivation.

---

## 4. Correct Computation for the Four Families

| Family | d(a) | t_min | X_a |
|---|---|---|---|
| 40 | 8 | 0 | 7 |
| 13 | 9 | 1 | 10 |
| 37 | 21 | 1 | 22 |
| 61 | 19 | 1 | 20 |

```
Σ X_a = 59
```

Quadratic coefficient:

```
4 · (D²/4) = D²
```

Linear coefficient:

```
-(59·D)/2 = -29.5·D
```

The constant depends on the $\epsilon_a$ values and must not be ignored.

When D is even:

```
(ε_40, ε_13, ε_37, ε_61) = (1, 0, 0, 0)
Sum of constants = 258
```

When D is odd:

```
(ε_40, ε_13, ε_37, ε_61) = (0, 1, 1, 1)
Sum of constants = 257.5
```

---

## 5. Exact Result — By Parity of D

If D is even:

```
L_total(D) = D² - 29.5·D + 258
```

If D is odd:

```
L_total(D) = D² - 29.5·D + 257.5
```

This is stronger than the asymptotic formula, because it gives the exact expression by parity of D.

---

## 6. Rejected: The Constant K

**K is not accepted.**
- The constant is not K; it changes with the parity of D.
- The difference is not a vague O(1), but a bounded constant difference between the even and odd cases: 258 vs 257.5.
- We do not need K at all if we use the exact formula.

A unified bound can be written:

```
L_total(D) ≥ D² - 29.5·D + 257.5
```

for every positive integer D within the definition domain.

Hence:

```
lim_{D→∞} L_total(D) / D² = 1
```

This result is proved from the exact algebraic formula.

---

## 7. Numerical Table Correction

| D | Correct | Sent Value |
|---|---|---|
| 24 | **126** | 124 ❌ |
| 32 | 338 | 338 ✓ |
| 36 | 492 | 492 ✓ |
| 50 | 1283 | 1283 ✓ |
| 60 | 2088 | 2088 ✓ |

One numerical error: the value at D = 24 must be 126, not 124.

---

## 8. What Was Not Accepted — s_D(5) | Now Closed via theory2-closure.md

Previously written:

```
s_D(5) ≥ D² - 29.5·D - K
```

This was not accepted then, because the text had not defined $s_D$ and had not proved the relation between $s_D$ and the four families.
The closure is now in `theory2-closure.md`: $s_D$ defined from the original v9.3.0 file, families inside $B_D(5)$ by Lemma 3 + ancestor paths, pairwise disjoint by Lemma 4, hence $s_D(5) \ge L_{\mathrm{total}}(D)$.

---

## 9. Theory 2 Decision

| Item | Status |
|---|---|
| Definition of M_a | Proved |
| Closed form for L_a | Proved |
| Quadratic coefficient D² | Proved |
| Linear coefficient -29.5·D | Proved |
| Sent constant | Corrected — 258 (even) / 257.5 (odd) |
| Exact formula by parity of D | Proved algebraically |
| L_total table | Corrected — D=24 equals 126 |
| Constant K | Rejected — deleted |
| Inequality for s_D(5) | Proved — after closing the link (see theory2-closure.md) |

**Adopted separation:**
Exact derivation of L_total = PROVED.
Transition from this number to $s_D(5)$ = PROVED via the closure file.

We do not allow a correct algebraic counting result to carry with it an inequality we have not proved.
