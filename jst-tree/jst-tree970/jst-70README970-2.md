# JST-70 — ورقة 970 — README — نسخة 2

**المؤلف:** م. عبدالله محمد ناصر الجبري
**التاريخ:** الأربعاء — 9 ديسمبر 2026م
**الحالة:** ورقة إعداد علمي — ليست إيداعاً نهائياً
**المبدأ:** الحساب شيء، والتفسير شيء آخر، والبرهان شيء ثالث
**الوصف المعتمد:** Part 4 — Mathematical Results Frozen; Documentation Audit Required

---

## ما هذه الحزمة؟

هذه حزمة Part 4 الكاملة، بالنسخة المصححة 2.
تثبت ثلاثة أشياء ضمن التعريفات المعتمدة، ولا تدّعي أكثر منها:

1. **لمّة العكس** — PROVED مع الاستثناء المصحّح.
2. **هوية الطبقات** `L_d^BFS = {u : τ(u) = d}` — PROVED على العناصر ذات τ منتهٍ.
3. **رتابة M3** `|L_{d+1}| ≥ |L_d|` — PROVED ضمن التعريفات.

---

## ملفات الحزمة

| الملف | ما فيه |
|---|---|
| `jst-70paper970.html` | الورقة الكاملة — المشكلة، التعريفات، السلسلة، التدقيق، القرار |
| `jst-70proof970-2.md` | البرهان الكامل |
| `jst-70lemma970-2.md` | اللمّات فقط — الأب، العكس، الاستثناء، الهوية، D1–D4، ونظرية M3 |
| `jst-70reproduct970-2.ipynb` | دفتر كولاب واحد — إعادة إنتاج JST-61 إلى JST-70 |
| `jst-70README970-2.md` | هذا الملف |

---

## كيف تقرأ الحزمة؟

1. ابدأ بالورقة `jst-70paper970.html` — القسم 2 للتعريفات، والقسم 16 للقرار الرسمي.
2. ثم البرهان `jst-70proof970-2.md` — القسم 4 للبرهان الكامل.
3. ثم اللمّة `jst-70lemma970-2.md` — مرجع سريع للّمات.
4. ثم شغّل الدفتر `jst-70reproduct970-2.ipynb` في كولاب من الأعلى للأسفل.

---

## التعريفات — باختصار

- `T(n) = n/2` إذا كان `n` زوجياً، و `3n+1` إذا كان فردياً. `T` ليست حقنية.
- `φ(u) = 2u` — حقني على ℕ⁺. مختلف تماماً عن `T`.
- `L_0 = {1}`، و `L_{d+1} = ( ∪_{y ∈ L_d} P_cut(y) ) \ ( ∪_{j=0..d} L_j )`.
- `P_full(n) = {2n} ∪ {(n−1)/3}` إذا كان `n ≡ 4 (mod 6)`، و `P_full(n) = {2n}` في غير ذلك.
- `P_cut(4) = P_full(4) \ {1}`، و `P_cut(n) = P_full(n)` إذا كان `n ≠ 4`.
- `τ(u) = min{k ≥ 0 : T^k(u) = 1}` إذا وُجد، وإلا فـ τ غير منتهية.
- أي حدّ عددي في الكود (10000 أو 100000) هو أمان محاكاة فقط، وليس تعريفاً لـ τ.

---

## النتائج — باختصار

| البند | الحالة |
|---|---|
| تعريف الطبقات BFS بـ `P_cut` + `seen` | مثبت تعريفاً |
| فحص كل الحواف المولّدة حتى D = 12 | NUMERICAL PASS |
| فصل `ψ` عن `φ_M3` | مثبت ترميزاً ورياضياً |
| لمّة الأب | PROVED |
| لمّة العكس، `u ≠ 1`، مع الاستثناء `T(1) = 4` | PROVED |
| مطابقة `L_d^BFS = {u : τ(u) = d}` على العناصر ذات τ منتهٍ | PROVED بنيوياً |
| انتقال `φ` + حقنية | PROVED |
| برهان M3: `\|L_{d+1}\| ≥ \|L_d\|` | PROVED ضمن التعريفات المعتمدة |
| اكتمال `V = ℕ⁺` | OPEN |
| استقلال كامل عبر `P_T` | OPEN |
| شرط إضافي في نص M3 الأصلي؟ | رُوجع مقتطف v9.5.0 — التحقق الكامل من النص الكامل OPEN |

---

## النتائج العددية — توضيح فقط

- مجموع العقد حتى D = 12: **47**.
- الحواف المولّدة: **46**. الحواف المحذوفة بسبب `seen`: **0** في هذا المجال فقط.
- تصادمات `ψ`: **10** — غير حقني، متوقع.
- صورة `φ`: **37** في `L(d+1)`، و **10** خارج `D_MAX` وهي عقد `L(12)`.
- الفحص حتى 20000: `τ ≤ 12` عدده **47**، و **0** مفقودة. لمّة العكس: `bad = 0`.

---

## تصحيحات النسخة 2 — اقرأها قبل أي استخدام

- **الرمز:** `τ(u)` — لا `tau(1,u)`.
- **الدورة:** `1 → 4 → 2 → 1` — لا `1-2-4-1`.
- **الاستثناء:** `T(1) = 4`، و `P_cut(4) = {8}` — لا `T(1) = 2`.
- **JST-69-v1 ملغاة تعليلياً** — المعتمد هو JST-69-v2 فقط.
- **اتجاه الحافة المحذوفة:** السلف المحذوف `1 ∈ P_full(4)` = حافة عكسية `4 ← 1`، وحافة أمامية `1 → 4`.
- **الوصف:** `Part 4 — Mathematical Results Frozen; Documentation Audit Required` — لا `Stage 4: FROZEN`.
- أي نسخة بوصف `Stage 4: FROZEN` أو بالرمز القديم لا تُعتمد ولا تُستخدم لملفات Release.

---

## ما تم وما لم يتم

**تم:** تثبيت تعريف الطبقات، فحص كل الحواف حتى 12، فصل التطبيقين، لمّتا الأب والعكس مع إثبات استثناء الجذر، هوية الطبقات بنيوياً، انتقال وحقنية `φ`، رتابة أحجام الطبقات ببرهانين، والتدقيق الوثائقي المستقل للسلسلة.

**لم يتم:** إثبات اكتمال الشجرة، إثبات الاستقلال الكامل عبر `P_T`، التأكد من عدم وجود شرط إضافي في نص M3 الأصلي كاملاً.

ثلاث مسائل منفصلة — لا تخلط: 1) رتابة M3 — PROVED. 2) هوية BFS=TAU — PROVED. 3) اكتمال الشجرة — OPEN. M3 لا تثبت الاكتمال، فلا نحمّلها أكثر مما تثبته.

---

## كيف تتحقق؟

شغّل `jst-70reproduct970-2.ipynb` في كولاب من الأعلى للأسفل.
يجب أن ترى في النهاية:
```
JST-61-v2 PASS
JST-62-v1 PASS
JST-63-v1 PASS
JST-64 / JST-65 / JST-68 PASS — Identity on finite tau
JST-66 / JST-67 PASS — M3 PROVED within adopted definitions
Reverse Lemma u!=1, [2,20000]: bad=0
```

---

من صنعاء إلى العالم — © 2026 م. عبدالله محمد ناصر الجبري — JST-70 README 970-2

---

# JST-70 — Paper 970 — README — Version 2

**Author:** Eng. Abdulla Mohammed Nasser Al-Jabri
**Date:** Wednesday — 9 December 2026
**Status:** Scientific preparation draft — not a final deposit
**Principle:** Computation is one thing, interpretation another, proof a third
**Adopted description:** Part 4 — Mathematical Results Frozen; Documentation Audit Required

---

## What is this package?

This is the complete Part 4 package, corrected version 2.
It proves three things within the adopted definitions, and claims nothing more:

1. **Reverse Lemma** — PROVED with the corrected exception.
2. **Layer Identity** `L_d^BFS = {u : τ(u) = d}` — PROVED on elements with finite τ.
3. **M3 Monotonicity** `|L_{d+1}| ≥ |L_d|` — PROVED within the definitions.

---

## Package files

| File | Contents |
|---|---|
| `jst-70paper970.html` | Full paper — problem, definitions, chain, audit, decision |
| `jst-70proof970-2.md` | Full proof |
| `jst-70lemma970-2.md` | Lemmas only — Parent, Reverse, Exception, Identity, D1–D4, M3 theorem |
| `jst-70reproduct970-2.ipynb` | One Colab notebook — reproduction of JST-61 to JST-70 |
| `jst-70README970-2.md` | This file |

---

## How to read the package

1. Start with the paper `jst-70paper970.html` — Section 2 for definitions, Section 16 for the formal decision.
2. Then the proof `jst-70proof970-2.md` — Section 4 for the full proof.
3. Then the lemma `jst-70lemma970-2.md` — quick lemma reference.
4. Then run the notebook `jst-70reproduct970-2.ipynb` in Colab, top to bottom.

---

## Definitions — short version

- `T(n) = n/2` if `n` is even, and `3n+1` if `n` is odd. `T` is not injective.
- `φ(u) = 2u` — injective on ℕ⁺. Entirely different from `T`.
- `L_0 = {1}`, and `L_{d+1} = ( ∪_{y ∈ L_d} P_cut(y) ) \ ( ∪_{j=0..d} L_j )`.
- `P_full(n) = {2n} ∪ {(n−1)/3}` if `n ≡ 4 (mod 6)`, and `P_full(n) = {2n}` otherwise.
- `P_cut(4) = P_full(4) \ {1}`, and `P_cut(n) = P_full(n)` if `n ≠ 4`.
- `τ(u) = min{k ≥ 0 : T^k(u) = 1}` if it exists, otherwise τ is infinite.
- Any numeric limit in code (10000 or 100000) is simulation safety only, not the definition of τ.

---

## Results — short version

| Item | Status |
|---|---|
| BFS layer definition with `P_cut` + `seen` | Fixed by definition |
| Full edge check up to D = 12 | NUMERICAL PASS |
| Separation of `ψ` from `φ_M3` | Fixed in notation and mathematics |
| Parent Lemma | PROVED |
| Reverse Lemma, `u ≠ 1`, with exception `T(1) = 4` | PROVED |
| Identity `L_d^BFS = {u : τ(u) = d}` on finite-τ elements | PROVED structurally |
| `φ` transition + injectivity | PROVED |
| M3 proof: `\|L_{d+1}\| ≥ \|L_d\|` | PROVED within adopted definitions |
| Completeness `V = ℕ⁺` | OPEN |
| Full independence via `P_T` | OPEN |
| Extra condition in original M3 text? | Excerpt of v9.5.0 reviewed — full-text check OPEN |

---

## Numerical results — illustration only

- Total nodes up to D = 12: **47**.
- Generated edges: **46**. Edges deleted by `seen`: **0** in this domain only.
- `ψ` collisions: **10** — not injective, expected.
- `φ` image: **37** in `L(d+1)`, and **10** outside `D_MAX`, which are `L(12)` nodes.
- Search up to 20000: `τ ≤ 12` count is **47**, **0** missing. Reverse Lemma: `bad = 0`.

---

## Version 2 corrections — read before any use

- **Notation:** `τ(u)` — not `tau(1,u)`.
- **Cycle:** `1 → 4 → 2 → 1` — not `1-2-4-1`.
- **Exception:** `T(1) = 4`, and `P_cut(4) = {8}` — not `T(1) = 2`.
- **JST-69-v1 is superseded in reasoning** — JST-69-v2 is the adopted version.
- **Deleted edge direction:** the deleted predecessor `1 ∈ P_full(4)` is reverse edge `4 ← 1`, and forward edge `1 → 4`.
- **Description:** `Part 4 — Mathematical Results Frozen; Documentation Audit Required` — not `Stage 4: FROZEN`.
- Any draft described as `Stage 4: FROZEN` or using the old notation is not adopted and must not be used for Release files.

---

## What was done and what was not done

**Done:** layer definition fixed, full edge check up to 12, separation of the two maps, Parent and Reverse lemmas with root-exception proof, structural layer identity, `φ` transition and injectivity, layer-size monotonicity by two proofs, and independent documentary audit of the chain.

**Not done:** tree completeness proof, full independence via `P_T`, confirming no extra condition in the full original M3 text.

Three separate issues — do not mix: 1) M3 monotonicity — PROVED. 2) BFS=TAU identity — PROVED. 3) Tree completeness — OPEN. M3 does not prove completeness, so do not load it with more than it proves.

---

## How to verify

Run `jst-70reproduct970-2.ipynb` in Colab, top to bottom.
You should see at the end:
```
JST-61-v2 PASS
JST-62-v1 PASS
JST-63-v1 PASS
JST-64 / JST-65 / JST-68 PASS — Identity on finite tau
JST-66 / JST-67 PASS — M3 PROVED within adopted definitions
Reverse Lemma u!=1, [2,20000]: bad=0
```

---

From Sanaa to the world — © 2026 Eng. Abdulla Mohammed Nasser Al-Jabri — JST-70 README 970-2
