# JST-PROOF-102e — Derivations and Proof File
## Jabri Structural Theory — From Topology to Fair Comparison
### JST-81 to JST-102

**Author:** Jabri
**Date:** 11 December 2026
**Request to the committee:** Test me. Do not trust me.

---

## 1. Claim — Limited and Precise

We do not claim physical superiority before measurement.
We do not claim 99.99999999% efficiency.

The only testable claim is:

> Does Jabri tree topology achieve lower-loss photonic routing
> than a reference Binary network, when comparing paths
> equivalent in function, length, bends, and coupling,
> using measured parameters?

---

## 2. Definitions

### 2.1 Branching Rule

$$
P_{\rm cut}(n) =
\begin{cases}
[2n] & n \not\equiv 4 \pmod 6 \\
[8] & n = 4 \\
[2n, (n-1)/3] & n \equiv 4 \pmod 6,\ n \ne 4
\end{cases}
$$

Example:
$$
P_{\rm cut}(16) = [32, 5]
$$

Order matters: 70% goes to 32, 30% goes to 5.

### 2.2 Tree

- Nodes to depth 8: 17
- Edges: 16
- Rule: $|E| = |V| - 1$
- No node has more than one parent.
- No node repeats across layers.

Reference Binary tree to same depth:
511 nodes, 510 edges.

---

## 3. Derivation 1 — Mach-Zehnder Routing by Phase

For inputs $a_1, a_2$:

$$
A_+ = \frac{a_1 + a_2 e^{i\phi}}{\sqrt{2}}, \qquad
A_- = \frac{a_1 - a_2 e^{i\phi}}{\sqrt{2}}
$$

### 3.1 Conservation

$$
|A_+|^2 + |A_-|^2 = |a_1|^2 + |a_2|^2
$$

Cancellation in one port = transfer to the other port, not disappearance of power.

### 3.2 Routing

For balanced input:

$$
P_{\rm target} = \cos^2(\phi/2), \qquad
P_{\rm other} = \sin^2(\phi/2)
$$

| $\phi$ | $P_{\rm target}$ |
|---|---|
| 0° | 1 |
| 90° | 0.5 |
| 180° | 0 |

### 3.3 Leakage

$$
P_{\rm leak} = \sin^2(\Delta\phi/2)
$$

| $\Delta\phi$ | $P_{\rm leak}$ |
|---|---|
| 5° | 0.19% |
| 10° | 0.76% |
| 15° | 1.70% |
| 20° | 3.02% |

The thermal limit is not placed on $\Delta\phi$ directly, but on $P_{\rm leak}$ according to system requirements.

If the system requires $P_{\rm leak} \le 1\%$:
$$
\Delta\phi_{\rm max} = 2\arcsin(\sqrt{0.01}) = 11.48^\circ
$$

If it requires $P_{\rm leak} \le 0.1\%$:
$$
\Delta\phi_{\rm max} = 3.62^\circ
$$

---

## 4. Derivation 2 — Loss

$$
\eta_{\rm path} = \eta_{\rm coup} \times 10^{-\alpha L/10} \times \eta_{\rm bend}^N \times \eta_{\rm PS}^{N_{\rm PS}}
$$

In log form:

$$
\ln\eta = \ln\eta_{\rm coup} - \frac{\ln 10}{10}\alpha L + N\ln\eta_{\rm bend} + N_{\rm PS}\ln\eta_{\rm PS}
$$

---

## 5. Derivation 3 — Best Path

Exhaustive search over all leaves to depth 30 gives the best path:

$$
[1, 2, 4, 8, 16, 5, 10, 3, 6, 12, 24, 48, 96, 192, \dots]
$$

Number of MZ units in it:
$$
MZ_{\rm min} = 2
$$

Why? After $16 \to 5 \to 10 \to 3 \to 6$, the chain becomes pure doubling:
$6, 12, 24, 48, \dots$, all $\not\equiv 4 \pmod 6$, so it never branches again.

Worst path: pure doubling chain, $MZ \sim D/2$.

General law:
$$
MZ_{\rm max} \sim D/2, \qquad MZ_{\rm min} = 2, \qquad MZ_{\rm avg} \sim 0.4D
$$

---

## 6. Derivation 4 — Fair Comparison

### 6.1 Functional Map

Not enough: 1 input → 1 selected output.
We must specify:

- One optical input
- $M$ available outputs
- $K$ phase control modes $\phi_k$
- One map: $\mathcal{M}(\phi_k) =$ output index

Same map in both designs. If maps differ, we compare different tasks.

Example $M=8$:
$\phi_k = [0, 45, 90, \dots, 315] \to$ outputs $[0..7]$ in both designs.

### 6.2 General Delta Formula

Define:
$$
\Delta_{\rm dB} = Loss_{\rm Binary}({\rm dB}) - Loss_{\rm Jabri}({\rm dB})
$$

Positive means Jabri wins.

$$
\boxed{
\Delta_{\rm dB} = -10\Delta N_{\rm MZ}\log_{10}\eta_{\rm MZ} -10\Delta N_b\log_{10}\eta_{\rm bend} - \Delta L_{\rm extra}\alpha - \Delta C_{\rm dB}
}
$$

Where:
- $\Delta N = N_{\rm Binary} - N_{\rm Jabri}$
- $\Delta L_{\rm extra} = L_{\rm Jabri} - L_{\rm Binary}$
- $\Delta C_{\rm dB}$ = difference in coupling and other component loss

Break-even when:
$$
\Delta_{\rm dB} = 0
$$

### 6.3 Examples

| Case | $\Delta_{\rm dB}$ |
|---|---|
| MZ only, difference 6 | 1.336 dB |
| Jabri longer by 2.67 cm | 0.00 dB |
| Jabri +4 bends +1 cm | 0.66 dB |

### 6.4 Break-Even

$$
\Delta L_{\rm break} = \frac{-10\Delta N_{\rm MZ}\log_{10}\eta_{\rm MZ}}{\alpha}
$$

Important correction:
- JST-90: difference 7 (1 vs 8) → 3.12 cm
- JST-100: difference 6 (2 vs 8, corrected) → 2.67 cm

Do not use 2.67 cm if bends or coupling differ. Use the general formula.

### 6.5 Two Comparisons — Do Not Conflate

**A. Controlled (causal):**
$L, N_b$, coupling, components as equal as possible.
Isolates the effect of topology.

**B. Practical (engineering):**
Each design with best geometry in same area and same function.
Answers: which design is better in practice?

Report both.

### 6.6 Two Metrics — Do Not Collapse

- **Optical:** $\eta_{\rm path}, P_{\rm leak}, V$, routing stability
- **Cost:** $A_{\rm chip}, N_{\rm MZ}$, wiring complexity, thermal control power

One design may win in loss and another in area.

---

## 7. Derivation 5 — Parameter Separation

$$
\Theta = \{\eta_{\rm coup}, \alpha, \eta_{\rm bend}, \eta_{\rm PS}, R_V, \eta_{\rm MZ}, \Delta\phi_{\rm thermal}\}
$$

### JST-97 Correction

Old (wrong label):
$$
\eta_{\rm phase} = V_{\rm off}/V_0
$$

Correct:
$$
R_V = \frac{V_{\rm off}}{V_0}, \qquad
\eta_{\rm PS} = \frac{P_{\rm out, with\ PS}}{P_{\rm out, reference}}
$$

- $R_V$: did the device preserve interference quality?
- $\eta_{\rm PS}$: did the device preserve optical power?

Do not multiply the power product by $R_V$.
Do not count $\eta_{\rm coup}$ twice.
Do not multiply $\eta_{\rm PS}$ and $\eta_{\rm MZ}$ together for the same unit if one already includes the other.

---

## 8. Derivation 6 — Uncertainty

### 8.1 General Formula

$$
\sigma_{\ln\eta}^2 = \nabla f^T \Sigma \nabla f
$$

where $\Sigma$ is the covariance matrix.

JST-98 assumed $\Sigma$ diagonal (independence).
JST-99 corrected it: cutback fit extracts $\alpha$ and $\eta_{\rm coup}$ from the same fit, so they are correlated.

Example: $\rho(\alpha, \eta_{\rm coup}) = -0.7$ raises $\sigma_\eta$ from 0.0206 to 0.0245 (+18.6%).

### 8.2 Length Uncertainty

$$
\frac{\partial \ln\eta}{\partial L} = -\frac{\ln 10}{10}\alpha
$$

### 8.3 Monte Carlo

JST-98 mentioned Monte Carlo only as a print statement.
JST-99 implemented it: 50,000 samples, correlated sampling via Cholesky.

Example: mean 0.3183, $\sigma = 0.0249$, 95% CI:
$$
[27.18\%,\ 36.99\%]
$$

### 8.4 Ratio Uncertainty

$$
R = \eta_{\rm MZ}^{-\Delta N}, \qquad
\sigma_R \approx R \frac{\Delta N}{\eta_{\rm MZ}} \sigma_{\rm MZ}
$$

Example: $\eta_{\rm MZ} = 0.95 \pm 0.01$, $\Delta N = 6$:
$$
R = 1.360 \pm 0.086 \quad \text{(independent)}
$$

If $\eta_{\rm MZ}$ for both designs is measured on the same chip and correlated, uncertainty is smaller.

### 8.5 Replication Unit

Repeated measurements on the same die are not necessarily independent samples.

Replication unit = die.
Design: $\ge 3$ dies per design, $\ge 3$ measurements per die.
Confidence interval from die means, not from pooling all measurements.

If only one die is available: report within-die CI + state that die-to-die variation is unknown.

---

## 9. Corrections — Full Log

| Correction | Old | Correct |
|---|---|---|
| JST-83 | 70% → 5 | 70% → 32, 30% → 5 |
| JST-91 | Edges = Nodes | Edges = Nodes - 1 |
| JST-91 | Path MZ = 1 | Path MZ = 2 |
| JST-91 | Full MZ = 1 | Full MZ = 3 |
| JST-97 | $R_V = \eta_{\rm PS}$ | $R_V \ne \eta_{\rm PS}$ |
| JST-99 | Monte Carlo print-only | Real Monte Carlo via Cholesky |
| JST-100 | Break-even 3.12 cm fixed | 2.67 cm for difference 6, recalculated from measured params |
| JST-100 | ratio ≤ 1 within 2σ = FALSE | CI includes 1 = INSUFFICIENT, not FALSE |
| JST-100 | Thermal limit 10° | Limit on $P_{\rm leak}$ per system |
| JST-101 | 1 input → 1 output | One map $\mathcal{M}(\phi_k)$ |
| JST-102 | Test 81: $0.7^2+0.3^2=0.58$ conservation | $0.7+0.3=1$ or $\|\sqrt{0.7}\|^2+\|\sqrt{0.3}\|^2=1$ |
| JST-102 | PROVEN / FALSIFIED | EVIDENCE_FOR / INCONCLUSIVE / EVIDENCE_AGAINST |
| JST-102 | assert stops at first failure | Collector collects all failures |
| JST-102 | Test 100 formal | $\|E\|=\|V\|-1$ + no second parent + no layer duplication |

---

## 10. What Is Proven — What Is Not

### Proven Computationally

- $P_{\rm cut}$, layers, nodes, edges
- MZ routing by phase, conservation, leakage
- Best path $MZ=2$
- General $\Delta_{\rm dB}$ formula
- Parameter separation, uncertainty, CI construction

### Not Proven

- PDK-approved GDS file
- Chip fabrication
- Measured $\eta_{\rm coup}, \alpha, \eta_{\rm bend}, \eta_{\rm PS}$
- Physical superiority
- 99.99999999% efficiency

---

## 11. What Would Falsify the Claim

| Result | Interpretation |
|---|---|
| Lower bound of 95% CI > 1 | Evidence for superiority |
| 95% CI includes 1 | Insufficient evidence — not proof of no superiority |
| Upper bound of 95% CI ≤ 1 | Evidence against superiority claim |
| $\Delta_{\rm dB} \le 0$ with measured params | Jabri does not win for that layout |

---

## 12. How the Committee Tests Me

1. Run `JST-102` without editing — must print `Failures=0`, with collector, not `assert`.
2. Run `JST-101` — must print $\Delta_{\rm dB}$ and CI from die means.
3. Change one input — e.g. $\eta_{\rm MZ}$ from 0.95 to 0.90 — output must change. If not, the test is fake.

Committee checklist — filled by committee, not author:

- [ ] Did JST-102 run without editing?
- [ ] Did changing $\eta_{\rm MZ}$ change the ratio?
- [ ] Did independent phasor MZ match $\cos^2$?
- [ ] Was $|E|=|V|-1$ verified independently?
- [ ] Was Test 81 corrected?
- [ ] Are verdicts EVIDENCE_*, not PROVEN?
- [ ] Is raw data + GDS present? If no, physical claim = NOT PROVEN.

---

## 13. Conclusion

> Code success is evidence of passing the tests we wrote.
> Theory correctness needs independent evidence.
> Physical model correctness needs measurement.

> The tree chooses topology. Physics decides $\eta$. Measurement decides truth.

> Do not declare superiority before measurement.
> Do not declare failure merely because measurement gave insufficient evidence.

**Khatamaha misk.**