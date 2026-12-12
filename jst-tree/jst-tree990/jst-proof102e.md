# JST-Proof-102E — Derivations and Proof
## Jabri Structural Theory — Photonic Phase
### Scope: JST-81 to JST-102, with emphasis on JST-101 and JST-102

**Status:** Mathematical derivation and computational audit of a proposed model. This document is not an experimental proof of photonic-device performance.

---

## 1. Purpose and scope

This document consolidates the mathematical foundations supported by the JST-81 to JST-102 record. It distinguishes what follows mathematically from the stated definitions, what the supplied computational tests demonstrate, and what remains a physical hypothesis or an open experimental question.

Further code expansion is paused at this stage. This document does not propose new code and does not treat successful execution of authored tests as proof of the physical model.

JST-101 defines the optical-comparison performance vector:

\[
F=\left(\eta_{\rm path},P_{\rm leak},V,A_{\rm chip},N_{\rm MZ}\right),
\]

where the components denote path efficiency, leakage probability, visibility, chip area, and number of Mach–Zehnder units, respectively.

No overall superiority claim should be based on one component in isolation or without controlling the comparison conditions.

## 2. Definition of power and amplitude

### Definition 2.1 — Power

For an output amplitude \(a_j\), the corresponding relative power is:

\[
P_j=|a_j|^2.
\]

Therefore, if \(0.7\) and \(0.3\) are powers, power conservation requires:

\[
P_1+P_2=0.7+0.3=1.
\]

If instead \(0.7\) and \(0.3\) are amplitudes, their total power is:

\[
|0.7|^2+|0.3|^2=0.58,
\]

which is not one. Thus \(0.7^2+0.3^2\) must not be labelled power conservation when \(0.7\) and \(0.3\) are themselves powers.

### Proposition 2.1 — Converting powers to amplitudes

For any two non-negative powers \(P_1,P_2\) whose sum is one, choose non-negative real amplitudes:

\[
a_1=\sqrt{P_1},\qquad a_2=\sqrt{P_2}.
\]

Then:

\[
|a_1|^2+|a_2|^2=P_1+P_2=1.
\]

This is a direct algebraic result. It does not, by itself, establish that a particular physical device realizes those values.

## 3. Derivation of the ideal Mach–Zehnder model

Take a normalized input amplitude, an ideal balanced splitter, and a phase difference \(\phi\) between the two arms. In a simplified representation, the two output amplitudes are:

\[
a(\phi)=\frac{1+e^{i\phi}}{2},\qquad
b(\phi)=\frac{1-e^{i\phi}}{2}.
\]

Using:

\[
|1+e^{i\phi}|^2
=(1+e^{i\phi})(1+e^{-i\phi})
=2+2\cos\phi,
\]

we obtain:

\[
P_a(\phi)=|a(\phi)|^2
=\frac{1+\cos\phi}{2}.
\]

Similarly:

\[
|1-e^{i\phi}|^2=2-2\cos\phi,
\]

and therefore:

\[
P_b(\phi)=|b(\phi)|^2
=\frac{1-\cos\phi}{2}.
\]

Adding the two outputs gives:

\[
P_a(\phi)+P_b(\phi)=1.
\]

Thus the ideal model conserves power across the two outputs for every \(\phi\).

### Check values

- At \(\phi=0\): \(P_a=1\), \(P_b=0\).
- At \(\phi=\pi/2\): \(P_a=P_b=1/2\).
- At \(\phi=\pi\): \(P_a=0\), \(P_b=1\).

These are results of the ideal mathematical model. They do not automatically include coupling loss, absorption, propagation loss, splitter imbalance, fabrication variation, or detector effects.

## 4. Path efficiency and loss in decibels

Let \(\eta_{\rm coup}\) be coupling efficiency, \(\alpha\) the linear loss coefficient in dB per unit length, \(L\) the path length, \(\eta_{\rm bend}\) the efficiency of each bend, and \(N_b\) the number of bends. An additive loss model is:

\[
\mathcal L_{\rm dB}
=-10\log_{10}(\eta_{\rm coup})
+\alpha L
+N_b[-10\log_{10}(\eta_{\rm bend})].
\]

The equivalent linear efficiency is:

\[
\eta_{\rm path}=10^{-\mathcal L_{\rm dB}/10}.
\]

Substituting and combining terms gives:

\[
\boxed{
\eta_{\rm path}
=\eta_{\rm coup}\,10^{-\alpha L/10}\,
\eta_{\rm bend}^{N_b}
}
\]

provided the efficiencies lie between zero and one and the loss contributions are independent and additive in dB under the assumed model.

This is a loss-model equation. It does not establish the parameter values or the independence of loss mechanisms in a real device.

## 5. Visibility and phase-error models

Two distinct models must be kept separate. Neither should be presented as a universal law.

### 5.1 Independent random errors

Assume independent, zero-mean Gaussian phase errors with standard deviation \(\epsilon\). For one error \(\delta\):

\[
\mathbb E[e^{i\delta}]=e^{-\epsilon^2/2}.
\]

For \(N\) independent, identically distributed errors:

\[
\mathbb E\left[e^{i\sum_{k=1}^{N}\delta_k}\right]
=e^{-N\epsilon^2/2}.
\]

A corresponding visibility-decay model can therefore take the form:

\[
V_{\rm inc}=V_0e^{-N\epsilon^2/2}.
\]

This derivation depends on independence, Gaussianity, and the adopted definition of visibility.

### 5.2 Fixed coherent phase bias

If each stage contributes a fixed phase bias \(\epsilon\), the accumulated phase is \(N\epsilon\). In an appropriate interference arrangement, a response of the form

\[
V_{\rm coh}=V_0\cos(N\epsilon)
\]

may arise.

However, this does not automatically represent physical visibility loss. A fixed bias may be calibratable and may shift the fringe position rather than reduce its envelope. A phase scan and a reference measurement are needed to distinguish phase displacement from a reduction in visibility.

**Conclusion:** \(V_{\rm inc}\) and \(V_{\rm coh}\) are conditional models, not universal laws for arbitrary photonic networks.

## 6. Uncertainty intervals and evidence labels

For an estimate \(\hat\theta\) with standard deviation \(\sigma\), the interval

\[
[\hat\theta-2\sigma,\hat\theta+2\sigma]
\]

is approximately a central \(95.45\%\) interval under a Gaussian model when \(\sigma\) is known or the approximation is otherwise justified. It must not automatically be described as an exact experimental confidence interval without specifying the estimator, sample size, distributional assumptions, and whether parameters were estimated from the data.

If the comparison threshold is \(1\), the following descriptive classifications can be applied to an interval \([lo,hi]\):

- `EVIDENCE_FOR` if \(lo>1\).
- `EVIDENCE_AGAINST` if \(hi\leq1\).
- `INCONCLUSIVE` if the interval contains \(1\).

These labels are conditional on the metric, hypothesis, and direction of preference. They do not turn an interval alone into a definitive proof, nor do they replace a sound statistical design.

## 7. Independent recomputation and its limits

JST-102 reports recomputing selected quantities through a code path different from the project's functions, including:

1. Selected examples of the children generated by \(P_{\rm cut}\).
2. Mach–Zehnder outputs using complex amplitudes.
3. Path efficiency from the dB expression, compared with its linear form.
4. Failure collection without stopping at the first failed condition.

Here, independence means a different computational implementation relative to the named project functions. It does not mean independent experimental evidence or external peer review. A test whose expected values and conditions are derived from the same assumptions may reproduce the same conceptual error even when its code path differs.

### Audit note on the tree test

In the JST-102 construction shown, the `seen` set prevents a repeated node from being inserted into a later layer. Therefore, the absence of duplicates across the generated layers follows directly from the construction mechanism; it is not an independent test for duplicates in a raw edge list.

Likewise, the `parent` dictionary retains only the first discovered parent for a node. Checking the number of dictionary keys does not establish that the raw edge list contains no node with multiple incoming edges.

The relation

\[
|E|=|V|-1
\]

is a known condition for a finite connected tree, but it is not sufficient by itself to prove connectivity or acyclicity for an arbitrary graph. It must be accompanied by an independent connectivity and cycle/indegree check, or by an appropriate structural proof.

Accordingly, the reported Test 100 results support consistency of the particular construction executed by the test. They do not, on their own, independently establish every tree property.

## 8. Fair optical comparison — JST-101

JST-101 defines the comparison vector:

\[
F=\left(\eta_{\rm path},P_{\rm leak},V,A_{\rm chip},N_{\rm MZ}\right).
\]

For a fair comparison between the Jabri Tree architecture and a reference architecture, the following must be fixed or controlled:

- The input-to-output functional map.
- The number of inputs, outputs, and operating modes.
- The light source and its properties, and detector calibration.
- Fabrication conditions, materials, and geometric constraints.
- Operational definitions and measurement procedures for every metric.
- Loss budget and measurement limits.
- Network depth or the level of functionality being implemented.
- The accounting rules for chip area and MZ-unit count.
- No component or loss may be omitted from one architecture while being counted in the other.

Matching the number of inputs and outputs alone does not establish functional equivalence. The two systems must be shown to implement the same transformation over the relevant state space or specified test set.

A lower number of MZ units alone does not establish overall superiority. Area, loss, leakage, visibility, and calibration complexity may change independently.

## 9. What is established, and what is not

### 9.1 Mathematical results under the stated definitions

1. If \(0.7\) and \(0.3\) are powers, their sum is one.
2. Converting those powers to amplitudes by square roots makes the sum of squared amplitude magnitudes equal to one.
3. The stated ideal Mach–Zehnder amplitudes yield \(P_a=(1+\cos\phi)/2\) and \(P_b=(1-\cos\phi)/2\), whose sum is one.
4. The linear path-efficiency expression follows algebraically from the assumed additive dB loss model.
5. The exponential visibility model follows from the stated model of independent, identically distributed Gaussian phase errors, subject to the adopted visibility definition.

### 9.2 What the supplied JST-102 run demonstrated

The supplied execution record reports zero failures among the tests executed by that version of the suite. This establishes that the authored test cases satisfied their specified conditions in that run.

It does not establish the truth of every model assumption, independence from all shared assumptions, or performance in a physical device.

### 9.3 What has not yet been established

- No physical photonic chip has been shown here to achieve the assumed loss parameters.
- No experimental superiority over a binary reference network has been established.
- A reduction in MZ-unit count has not been shown to necessarily reduce area, energy, or loss.
- The selected visibility model has not been validated for a real device by calibration and measurement.
- Full functional equivalence between two architectures does not follow merely from matching input and output counts.
- JST-102 provides no laboratory measurements or raw data from a photonic device.

## 10. Required falsification protocol

For the model to become independently testable, the following must be specified before the experiment:

1. **Hypothesis:** What precise claim is being tested? Example: a reduction in \(N_{\rm MZ}\) while keeping \(P_{\rm leak}\), \(V\), and \(\eta_{\rm path}\) within predeclared limits.
2. **Reference:** A comparison architecture implementing the same function.
3. **Metrics:** Operational definitions for every component of \(F\).
4. **Calibration:** Procedures for phase, power, detectors, and loss.
5. **Replication:** Number of measurements, runs, and samples, with statistical justification.
6. **Uncertainty:** Estimation method and uncertainty sources.
7. **Pass/fail criteria:** Quantitative thresholds registered before measurement.
8. **Data:** Publication of raw and processed measurements and device settings.
9. **Reproducibility:** Enable an independent team to reconstruct the system and analyze the data.

If the model fails a criterion declared in advance, that failure must be reported as such; the metric must not be redefined after observing the result.

## 11. Scientific challenge statement

> We present a photonic model based on the Jabri Tree structure, together with mathematical definitions, performance equations, and a computational test suite. We do not ask that a superiority claim be accepted in advance. We invite researchers to review the derivation, verify functional equivalence against a reference architecture, independently reproduce the calculations, and test the predictions on a physical device. The outcome will be classified as supporting, inconclusive, or contrary to the hypothesis according to measurement criteria specified before the experiment.

## 12. Conclusion

JST-102 is a corrected computational audit within the scope of its authored tests, and JST-101 defines a useful starting vector for optical comparison. The derivations in this document establish mathematical results conditional on their models and assumptions.

The central physical question — whether the Jabri Tree architecture achieves a measurable advantage over a reference architecture implementing the same function — is not settled by derivation or code success. It requires a fair experimental design and independent, reproducible measurements.

**Methodological distinction:**

\[
\boxed{\text{Calculation is one thing; interpretation, proof, and physical measurement are distinct.}}
\]
