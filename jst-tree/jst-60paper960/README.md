# JST-51 إلى JST-60 — ورقة 960

## JST — Jabri Structural Theory | نظرية المرآة والشجرة

**المؤلف:** م. عبدالله محمد ناصر الجبري — واحة الجبري
**التاريخ:** الأربعاء — 9 ديسمبر 2026م
**النسخة:** JST v9.6.0 — Paper 960
**الحالة:** Part 3: FROZEN — v4 + N1-N5 v5

**الموقع:** https://jabri-com.vercel.app/
**قناة تيليجرام:** https://t.me/jabri2025
**البريد:** jabri62018@gmail.com
**ORCID:** 0009-0003-3319-3822

---

## ما هذا المشروع؟

هذا المستودع يوثّق الجزء الثالث من نظرية الجبري البنيوية JST، من JST-51 إلى JST-60.

**المشكلة:** دراسة نقطة الالتقاء الأولى لمسارين أو أكثر تحت التحويل $T$، وتصنيف ذلك الالتقاء، ومسافته وارتفاعه، والذيل المشترك، والتماثل، والالتقاء $k$-way، وسلاسل الأسلاف، والطبقات، ومداخل التفرع.

**القاعدة المنهجية:**

> **الحساب شيء، والتفسير شيء آخر، والبرهان شيء ثالث.**

- **الحساب:** ما نفّذه الكود على العينات.
- **التفسير:** ما توحي به الأرقام.
- **البرهان:** ما يتبع من التعريفات وحدها، لكل مدخل مقبول في النطاق المعلن.

البرهان لا يستمد قوته من عدد الحالات المختبرة، والاختبارات ليست بديلاً عن البرهان.

---

## الملفات

| الملف | الوصف |
|---|---|
| `jst-60proof960.md` | **ملف البرهان — الأهم.** البراهين الكاملة لـ JST-51 إلى JST-60، مع فصل صارم بين البرهان والحساب والمفتوح |
| `jst-60reproduct960-final.ipynb` | الدفتر التنفيذي الكامل: الدفتر الأصلي + ما ثبت في Part 3 + كود JST-60-v5 كاملاً |
| `jst-60reproduct960-4.ipynb` | الدفتر الرئيسي المجمّد — 182 TEST CASES |
| `jst-60-n1n5-v5.ipynb` | اختبار JST-60-v5: N1–N5 + مقارنة مباشرة ORIGINAL مقابل REF |
| `jst-60-n1n5-v4.ipynb` | اختبار JST-60-v4: N1–N5 بدوال مرجعية منفصلة |
| `jst-60paper960.html` | المرجع الكامل HTML: جداول كل الحالات، الكود، المخرجات، المسارات |
| `jst-60paper960.tex` | المرجع الكامل TeX، مطابق لـ HTML |
| `README-en.md` | النسخة الإنجليزية الكاملة من هذا الريدمي |

---

## التعريفات (مجمّدة)

- **$T(n)$:** ‏$n/2$ إذا كان $n$ زوجياً، وإلا $3n+1$.
- **$\text{path}(u, v)$:** ‏$[u, T(u), T^2(u), \dots, v]$.
- **$\tau(v, u)$:** عدد الحواف من $u$ إلى $v$.
- **نقطة الالتقاء الأولى $w$:** أول عنصر في تقاطع المسارين، بترتيب المسار الأول. و $i_1$ و $i_2$ موقعاها في المسارين.
- **$P_{\mathrm{full}}(n)$:** ‏$\{2n\} \cup \{(n-1)/3 \text{ إذا كان } n \equiv 4 \pmod 6\}$. يتضمن سلف 4 وهو 1.
- **$P_{\mathrm{cut}}(n)$:** ‏$P_{\mathrm{full}}(n)$ بدون 1 عند $n=4$، لقطع الدورة في بناء الشجرة. **لا توحيد بينهما.**
- **$\text{max\_steps}$:** حد عدد الحواف في المسار، والوصول يُفحص قبل الحد.

---

## ما ثبت — برهاناً

| القسم | النتيجة المبرهنة |
|---|---|
| JST-51 | الالتقاء الأول معرّف جيداً، والتصنيف الخماسي شامل ومتنافر |
| JST-52 | تفكيك المسافة: $i + h_w = \tau$، و $d = \tau_1 + \tau_2 - 2h_w$ |
| JST-53 | طول الذيل $h_w + 1$، والذيل لاحقة مشتركة لأن $T$ دالة |
| JST-54 | التماثل الكامل عند عكس الزوج، والقطر $d(u,u) = 0$ |
| JST-55 | الالتقاء $k$-way لا يعتمد على ترتيب العقد |
| JST-58 | الالتقاء المطوي يساوي أول عنصر في التقاطع المشترك |
| JST-59 | ذيل كل مسار $h_w + 1$، وتفكيك المسافة على كل مسار |
| JST-56 | سلم الارتفاع ينقص 1 في كل خطوة |
| JST-57 | الطبقات متنافرة، وكل عقدة فيها $\tau = d$ — ضمن البناء المعلن فقط |
| JST-60 | N1–N5 مبرهنة لكل مدخل مقبول، مع N5 ضعيفة فقط |

**ملاحظة N5:** المبرهن هو $|E_w| \le |P_{\mathrm{full}}(w)|$ فقط، لا $E_w = P_{\mathrm{full}}(w)$.

---

## ما ثبت — حساباً (على العينات)

| القسم | الحالات |
|---|---|
| JST-51 | 14 |
| JST-52 | 16 |
| JST-53 | 23 |
| JST-54 | 64 |
| JST-55 | 10 حالات، 60/60 تبديل (عداد فرعي) |
| JST-56 | 12 سلسلة، 433 خطوة |
| JST-57 | 13 طبقة حتى العمق 12، 47 عقدة |
| JST-58 | 8 مجموعات، 23/23 تبديل (حتى 3 لكل مجموعة) |
| JST-59 | 10 |
| JST-60 | 12 |
| **الإجمالي** | **182 CASE RECORDS PASS — 0 FAIL** |

182 هو عدد سجلات الحالات الرئيسية. وهو **ليس** عدد تعليمات `assert`، و**ليس** مجموع الفحوص الفرعية.

### JST-60-v5 — المقارنة المباشرة

- **12 مجموعة PASS — 0 FAIL**
- **N1–N5 على 11 مجموعة غير فارغة: 55/55 PASS (N5 ضعيفة فقط)**
- **ORIG مقابل REF مباشرة: 12/12 مجموعة** — المقارنات التي تتطلب مسارات فعلية: 11/11 (مسارات، التقاء، $P_{\mathrm{full}}$، $\tau$)، و Empty Guard ‏1/1
- **الحالة الفارغة:** `EMPTY GUARD=PASS, N1-N5=NOT APPLICABLE, ORIG==REF=PASS`
- **الاستقلال:** ما زال PARTIAL — $T$ مشتركة بين التنفيذين

---

## كيف تشغّل؟

### الدفتر الرئيسي

```bash
jupyter notebook jst-60reproduct960-final.ipynb
```

شغّل الخلايا بالترتيب. كل خلية تطبع مخرجاتها. خلية التحقق الأخيرة تؤكد أن التقسيم يساوي 182.

### اختبار JST-60-v5 وحده

```bash
jupyter notebook jst-60-n1n5-v5.ipynb
```

النتيجة المتوقعة:

```text
TOTAL sets: 12 PASS: 12 FAIL: 0
N1-N5 checks on 11 non-empty: 55/55 PASS (weak N5 only)
ORIG vs REF direct: 12/12 PASS (paths + lca + P_full)
```

### ملاحظة عن العدّ في الدفتر الأصلي

خلايا الدفتر الأصلي (الأقسام 1–8) تعدّ فقط أزواج `tests_jst51` الأربعة عشر. العدّ المجمّد هو عدّ v4 في الجدول أعلاه. لا تخلط العدّين.

---

## ما هو مفتوح — بصراحة

| البند | الحالة |
|---|---|
| مساواة `Distinct == P_full` عموماً | **مفتوح** — ظهورها في العينة ملاحظة عددية فقط، ليست نظرية |
| الاستقلال البرمجي الكامل | **مفتوح** — $T$ مشتركة، والمقارنة ليست برهاناً مستقلاً |
| البرهان العام beyond أقسام البرهان | **مفتوح** — لا ادعاء يتجاوز التعريفات والاشتقاقات |
| اكتمال الشجرة كلها | **غير مثبت** بهذا الاختبار |
| وصول كل عدد موجب إلى 1 تحت $T$ | **غير مثبت** — خارج نطاق هذا الملف |

---

## التجميد

- **FROZEN:** براهين الأقسام 2–8 في `jst-60proof960.md`، ضمن نطاقها المعلن.
- **FROZEN:** النتائج العددية لـ JST-51 إلى JST-60 ضمن عيناتها (182؛ JST-55 ‏60/60؛ JST-58 ‏23/23).
- **FROZEN:** JST-60-v4 — N1–N5 ‏55/55 + Empty Guard.
- **FROZEN:** JST-60-v5 — المقارنة المباشرة ‏12/12 — الاختبار المرجعي الأقوى حالياً.
- **FROZEN:** Part 3 — v4 + N1-N5 v5 — Empty Guard + N1-N5 CLOSED.
- **OPEN كبند مستقل:** الاستقلال الكامل، مساواة Distinct عموماً، اكتمال الشجرة.

---

## الخطوة التالية

ليست زيادة عدد الحالات عشوائياً، بل اختبار حالات حدّية مصممة خصيصاً لكشف اختلاف المسارات أو الالتقاء أو السوابق، مع إبقاء حدود كل ادعاء واضحة.

---

## الاستشهاد

```text
Al-Jabri, A. M. N. (2026). JST-51 to JST-60 — Paper 960.
Jabri Structural Theory (JST), v9.6.0. Part 3: FROZEN — v4 + N1-N5 v5.
```

---

*م. عبدالله محمد ناصر الجبري — من صنعاء إلى العالم*
*JST — Jabri Structural Theory — Paper 960 — 9 December 2026*

---

---

# JST-51 to JST-60 — Paper 960

## JST — Jabri Structural Theory | The Mirror–Tree Structural Framework

**Author:** Eng. Abdulla Mohammed Nasser Al-Jabri — Heaven Al-Jabri
**Date:** Wednesday — 9 December 2026
**Version:** JST v9.6.0 — Paper 960
**Status:** Part 3: FROZEN — v4 + N1-N5 v5

**Website:** https://jabri-com.vercel.app/
**Telegram:** https://t.me/jabri2025
**Email:** jabri62018@gmail.com
**ORCID:** 0009-0003-3319-3822

---

## What is this?

This repository documents Part 3 of Jabri Structural Theory (JST), from JST-51 to JST-60.

**Problem:** study the first meeting point of two or more forward orbits under the map $T$, its classification, its distance and height, the shared tail, symmetry, $k$-way meeting, ancestor chains, layers, and branching entries.

**Methodological rule:**

> **Computation is one thing, interpretation is another, and proof is a third.**

- **Computation:** what the code executed on the samples.
- **Interpretation:** what the numbers suggest.
- **Proof:** what follows from the definitions alone, for every admissible input in the stated scope.

A proof does not borrow its force from the number of tested cases, and tests are not a substitute for proof.

---

## Files

| File | Description |
|---|---|
| `jst-60proof960.md` | **The proof file — the most important.** Complete proofs for JST-51 to JST-60, with a strict separation of proof, computation, and open items |
| `jst-60reproduct960-final.ipynb` | The full executable notebook: the original notebook + what was proven in Part 3 + the complete JST-60-v5 code |
| `jst-60reproduct960-4.ipynb` | The frozen main notebook — 182 TEST CASES |
| `jst-60-n1n5-v5.ipynb` | JST-60-v5 test: N1–N5 + direct ORIGINAL vs REF comparison |
| `jst-60-n1n5-v4.ipynb` | JST-60-v4 test: N1–N5 with separate reference functions |
| `jst-60paper960.html` | Complete HTML reference: all case tables, code, outputs, paths |
| `jst-60paper960.tex` | Complete TeX reference, identical to the HTML |
| `README.md` | This file — Arabic first, English below |

---

## Definitions (frozen)

- **$T(n)$:** $n/2$ if $n$ is even, else $3n+1$.
- **$\text{path}(u, v)$:** $[u, T(u), T^2(u), \dots, v]$.
- **$\tau(v, u)$:** the number of edges from $u$ to $v$.
- **First meeting point $w$:** the first element of the intersection of the two paths, in the order of the first path. $i_1$ and $i_2$ are its indices in the two paths.
- **$P_{\mathrm{full}}(n)$:** $\{2n\} \cup \{(n-1)/3 \text{ if } n \equiv 4 \pmod 6\}$. It includes the predecessor $1$ of $4$.
- **$P_{\mathrm{cut}}(n)$:** $P_{\mathrm{full}}(n)$ without $1$ at $n=4$, to cut the cycle in tree building. **Do not unify them.**
- **$\text{max\_steps}$:** the maximum number of edges in a path; arrival is checked before the limit.

---

## What was proven — by proof

| Section | Proven result |
|---|---|
| JST-51 | The first meeting point is well-defined; the five-class classification is exhaustive and disjoint |
| JST-52 | Distance decomposition: $i + h_w = \tau$, and $d = \tau_1 + \tau_2 - 2h_w$ |
| JST-53 | Tail length $h_w + 1$; the tail is a common suffix because $T$ is a function |
| JST-54 | Full symmetry on swapping the pair; diagonal $d(u,u) = 0$ |
| JST-55 | The $k$-way meeting does not depend on node order |
| JST-58 | The folded meeting equals the first element of the common intersection |
| JST-59 | Every path has tail $h_w + 1$ and satisfies the distance decomposition |
| JST-56 | The height ladder decreases by $1$ at each step |
| JST-57 | Layers are disjoint and every node in layer $d$ has $\tau = d$ — within the stated construction only |
| JST-60 | N1–N5 proved for every admissible input, with N5 weak only |

**N5 note:** what is proved is $|E_w| \le |P_{\mathrm{full}}(w)|$ only, not $E_w = P_{\mathrm{full}}(w)$.

---

## What was proven — by computation (on the samples)

| Section | Cases |
|---|---|
| JST-51 | 14 |
| JST-52 | 16 |
| JST-53 | 23 |
| JST-54 | 64 |
| JST-55 | 10 cases, 60/60 permutations (sub-check) |
| JST-56 | 12 chains, 433 steps |
| JST-57 | 13 layers to depth 12, 47 nodes |
| JST-58 | 8 sets, 23/23 permutations (up to 3 per set) |
| JST-59 | 10 |
| JST-60 | 12 |
| **Total** | **182 CASE RECORDS PASS — 0 FAIL** |

182 is the number of main case records. It is **not** the number of `assert` statements, and **not** the sum of sub-checks.

### JST-60-v5 — direct comparison

- **12 sets PASS — 0 FAIL**
- **N1–N5 on 11 non-empty sets: 55/55 PASS (weak N5 only)**
- **ORIG vs REF direct: 12/12 sets** — comparisons requiring actual paths: 11/11 (paths, meeting, $P_{\mathrm{full}}$, $\tau$), Empty Guard 1/1
- **Empty case:** `EMPTY GUARD=PASS, N1-N5=NOT APPLICABLE, ORIG==REF=PASS`
- **Independence:** still PARTIAL — $T$ is shared by both implementations

---

## How to run

### Main notebook

```bash
jupyter notebook jst-60reproduct960-final.ipynb
```

Run the cells in order. Every cell prints its output. The final verification cell confirms the breakdown sums to 182.

### JST-60-v5 alone

```bash
jupyter notebook jst-60-n1n5-v5.ipynb
```

Expected output:

```text
TOTAL sets: 12 PASS: 12 FAIL: 0
N1-N5 checks on 11 non-empty: 55/55 PASS (weak N5 only)
ORIG vs REF direct: 12/12 PASS (paths + lca + P_full)
```

### Counting note on the original notebook

The original notebook cells (Sections 1–8) count only the fourteen pairs in `tests_jst51`. The frozen counting is the v4 counting in the table above. Do not mix the two countings.

---

## What is open — stated plainly

| Item | Status |
|---|---|
| Equality `Distinct == P_full` in general | **OPEN** — its appearance in the sample is a numerical observation only, not a theorem |
| Full programmatic independence | **OPEN** — $T$ is shared; comparison is not an independent proof |
| General proof beyond the proof sections | **OPEN** — no claim beyond the definitions and derivations |
| Completeness of the whole tree | **NOT PROVED** by this test |
| Every positive integer reaches 1 under $T$ | **NOT PROVED** — outside the scope of this file |

---

## Freeze

- **FROZEN:** The proofs in Sections 2–8 of `jst-60proof960.md`, within their stated scope.
- **FROZEN:** The numerical results of JST-51 to JST-60 within their samples (182; JST-55 60/60; JST-58 23/23).
- **FROZEN:** JST-60-v4 — N1–N5 55/55 + Empty Guard.
- **FROZEN:** JST-60-v5 — direct comparison 12/12 — the strongest current reference test.
- **FROZEN:** Part 3 — v4 + N1-N5 v5 — Empty Guard + N1-N5 CLOSED.
- **OPEN as a separate item:** Full independence, equality of Distinct in general, tree completeness.

---

## Next step

Not adding random cases, but testing specially designed edge cases that could expose a difference in paths, meeting, or predecessors — keeping the limits of every claim clear.

---

## Citation

```text
Al-Jabri, A. M. N. (2026). JST-51 to JST-60 — Paper 960.
Jabri Structural Theory (JST), v9.6.0. Part 3: FROZEN — v4 + N1-N5 v5.
```

---

*Eng. Abdulla Mohammed Nasser Al-Jabri — From Sanaa to the World*
*JST — Jabri Structural Theory — Paper 960 — 9 December 2026*
