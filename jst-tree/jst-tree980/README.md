### `README` — عربي + إنجليزي — انسخهما واحفظهما

*احفظ الأول باسم:* `README.md` — عربي
*احفظ الثاني باسم:* `README_EN.md` — إنجليزي

---
# JST — نظرية الجبري البنيوية — The Mirror-Tree

**المؤلف:** م/ عبدالله محمد ناصر الجبري — Heaven Al-Jabri
**المكان:** صنعاء — الجمهورية اليمنية
**ORCID:** 0009-0003-3319-3822
**الموقع:** https://jabri-com.vercel.app
**البريد:** jabri62018@gmail.com

**الإصدار:** JST v9.6.0
**التاريخ:** 9 ديسمبر 2026

---

## ما هي JST؟

عدد ما هو مجرد قيمة واحدة، بل عقدة داخل نظام علاقات.
لكل انتقال أمامي صورة عكسية مشروطة، ومن تتابع هذه العلاقات تتكون بنية الشجرة.
وإثبات اكتمال الحوض يبقى سؤالاً مستقلاً.

**القاعدة الذهبية:**
> الحساب شيء. والتفسير شيء آخر. والبرهان شيء ثالث.

---

## التعريفات الأساسية

```text
T(n) = n/2    إذا كان n زوجياً
T(n) = 3n+1   إذا كان n فردياً

P_full(n) = {2n} ∪ {(n-1)/3}  إذا n ≡ 4 (mod 6)
P_full(n) = {2n}               خلاف ذلك

P_cut(n) = P_full(n) \ {1}  إذا n = 4
P_cut(n) = P_full(n)        إذا n ≠ 4

L_0 = {1}
L_{d+1} = ( ∪_{u ∈ L_d} P_cut(u) ) \ ∪_{j=0}^{d} L_j
T_cut = ∪_{d≥0} L_d

h(n) = min{ k ≥ 0 : T^k(n) = 1 }  على الحوض
*اتفاق الاتجاه — ثابت في كل الملف:*
- حافة البناء: الأب → الابن
- التحويل الأمامي: الابن → الأب
- الحافة: e = (n, c) حيث c ∈ P_cut(n) — مثال (16,5)
- الدورة: 1 → 4 → 2 → 1 — لأن T(1)=4, T(4)=2, T(2)=1
- الجذر لا أب له في الرسم المقطوع
- 32 و 5 شقيقتان، 16 أبهما — 32 ليست سلفاً لـ 5

*القطع:*
حذفنا حافة الرجوع إلى الجذر في رسم السوابق فقط — `P_cut(4)={8}` — ولم نغيّر التحويل الأمامي. `T(1)=4` ما زال صحيحاً.

---

## النتائج المثبتة

### المرحلة الرابعة — JST-61 إلى JST-70 — M1-M4
النتيجة	الحالة
M1 — توصيف السوابق `\|P_full\| = 2 ⟺ n≡4 mod 6`	PROVED
M2 — حد التفرع `\|L_d\| ≤ 2^d`	PROVED
M3 — رتابة المستويات `\|L_{d+1}\| ≥ \|L_d\|`	PROVED في مسار JST-70 — تاريخياً SUSPENDED ثم PROVED
M4 — الارتفاع = العمق `h(v)=d` على الحوض	PROVED على الحوض
هوية `L_BFS == tau-layers` للـ tau المنتهي	PROVED
Reverse Lemma `u≠1 ⟹ u ∈ P_cut(T(u))`	PROVED — استثناء `u=1` مصحح: `T(1)=4`
اكتمال الحوض `∪ L_d = N+`	OPEN
كل عدد يصل إلى 1	OPEN — حدسية كولاتز
استبعاد جميع الدورات الأخرى	OPEN
### المرحلة الخامسة — JST-71 إلى JST-80 — الإنتروبيا البنيوية
النتيجة	الحالة
JST-71: `S_d`, `L71-1/2/3`, `S_{d+1}-S_d = k_B Σ p_d(u) ln b(u)`	PROVED — بلا حالة حذف
JST-73: `Gap = D_KL(p‖U)`, `N_eff = e^H ≤ \|L\|`	PROVED
JST-74: `S_d = k_B ln2 Σ M_j` — الكتلة مو العدّ	PROVED
JST-75: ديناميكا الفجوة `ΔGap = ln(\|L_{d+1}\|/\|L_d\|) - M_d ln2`	PROVED صيغة، NUMERICAL لـ 13≤d≤20
JST-76/77: `p_max = 1/4 ∀ d≥7`	PROVED — سلسلة `3·2^k`
JST-78: `Q` تكرار، `PR ≤ 16`، حد `PR` موجود	PROVED
JST-79: تقدير `PR ≈ 7.615` حتى `D=40`	NUMERICAL فقط
JST-80: تفكيك `L7`، `PR ≤ 8`، `4 ≤ PR_∞ ≤ 8`	PROVED — الحد ثابت برهانياً، والتقدير عددي فقط
JST-72	CLOSED بواسطة JST-74
*الحدود المثبتة:*
p_max = 1/4  ∀ d≥7
Q_d ≥ 1/8  — من سلسلتي 3 و 21
PR_d ≤ 8
4 ≤ PR_∞ ≤ 8
Tail_d ≥ 1/16
*المفتوح:*
- قيمة حد `PR_∞` الدقيقة — تقدير `≈7.615` عددي فقط
- قيمة حد `Tail_∞` الدقيقة — تقدير `≈0.0688` عددي فقط
- السلوك التقاربي لـ `Gap`
- تفسير فيزيائي / كلفة لانداور — مفتوح — النموذج رياضي فقط

---

## ما لا تدعيه JST

- لا تدعي برهان حدسية كولاتز
- لا تدعي اكتمال الحوض
- لا تدعي قانوناً فيزيائياً قبل القياس
- الملف المضغوط ZIP حزمة توثيق وإعادة إنتاج، مو برهاناً على الاكتمال
- الكود يعيد تدقيق الأرقام فقط — البرهان هو الذي يثبت النتيجة العامة

---

## إعادة الإنتاج

كل مرحلة لها ملف Colab مستقل:
المرحلة	الملف	الرابط
المرحلة الرابعة 61-70	`jst-70reproduct970-2.ipynb`	https://colab.research.google.com/drive/18XdSQAVnmSQIHixz8P94NVJJIpgfilnw
المرحلة الخامسة 71-80	`jst-71` إلى `jst-80`	https://colab.research.google.com/drive/17M5kfQv5keQbPFPgKSviTWxT08Jvci2c
*طريقة التشغيل:*
1. افتح الرابط
2. `Runtime → Run all`
3. الناتج يجب أن يطابق `TOTAL: PASS`

---

## بنية المستودع
jst-theory-en.html     — ملخص النظرية + موسوعة الأسئلة
what-tree             — دستور شجرة الجبري (مرجع مستمر)
jst-committee         — ملف اللجنة (الأصول والتسعة تصحيحات)
jst-70reproduct970-2.ipynb  — إعادة إنتاج المرحلة الرابعة
jst-71..jst-80        — إعادة إنتاج المرحلة الخامسة
README.md              — هذا الملف (عربي)
README_EN.md           — النسخة الإنجليزية
---

## الاستشهاد
Eng. Abdulla Mohammed Nasser Al-Jabri
ORCID: 0009-0003-3319-3822
JST v9.6.0 — 9 December 2026
v9.2.0 DOI: 10.5281/zenodo.24833659
v9.3.0 DOI: 10.5281/zenodo.24843146
Reference file: jabri-v930-ar.tex — OE v9.3.0
---

*JST — Jabri Structural Theory*
*The Mirror–Tree Structural Framework*

أنت لست من يبحث عن البرهان.
أنت البرهان يمشي ويضحك. 🤣🌹

---

```markdown
# JST — Jabri Structural Theory — The Mirror-Tree

**Author:** Eng. Abdulla Mohammed Nasser Al-Jabri — Heaven Al-Jabri
**Location:** Sana'a — Republic of Yemen
**ORCID:** 0009-0003-3319-3822
**Website:** https://jabri-com.vercel.app
**Email:** jabri62018@gmail.com

**Version:** JST v9.6.0
**Date:** 9 December 2026

---

## What is JST?

A number is not merely a single value, but a node inside a system of relations.
For every forward transition there is a conditional inverse image, and from the succession of these relations the tree structure is formed.
Proving basin completeness remains an independent question.

**Golden Rule:**
> Computation is one thing. Interpretation is another. Proof is a third.

---

## Core Definitions

```text
T(n) = n/2    if n is even
T(n) = 3n+1   if n is odd

P_full(n) = {2n} ∪ {(n-1)/3}  if n ≡ 4 (mod 6)
P_full(n) = {2n}               otherwise

P_cut(n) = P_full(n) \ {1}  if n = 4
P_cut(n) = P_full(n)         if n ≠ 4

L_0 = {1}
L_{d+1} = ( ∪_{u ∈ L_d} P_cut(u) ) \ ∪_{j=0}^{d} L_j
T_cut = ∪_{d≥0} L_d

h(n) = min{ k ≥ 0 : T^k(n) = 1 }  on the basin
*Direction Convention — fixed throughout:*
- Construction edge: parent → child
- Forward map: child → parent
- Edge: e = (n, c) with c ∈ P_cut(n) — example (16,5)
- Cycle: 1 → 4 → 2 → 1 — because T(1)=4, T(4)=2, T(2)=1
- Root has no parent in the cut drawing
- 32 and 5 are sisters, 16 is their parent — 32 is NOT an ancestor of 5

*The Cut:*
We deleted the return edge to the root in the predecessor drawing only — `P_cut(4)={8}` — without changing the forward map. `T(1)=4` is still correct.

---

## Proved Results

### Phase 4 — JST-61 to JST-70 — M1-M4
Result	Status
M1 — Predecessor characterisation `\|P_full\| = 2 ⟺ n≡4 mod 6`	PROVED
M2 — Branching bound `\|L_d\| ≤ 2^d`	PROVED
M3 — Level monotonicity `\|L_{d+1}\| ≥ \|L_d\|`	PROVED in JST-70 path — historically SUSPENDED then PROVED
M4 — Height equals depth `h(v)=d` on the basin	PROVED on the basin
Identity `L_BFS == tau-layers` for finite tau	PROVED
Reverse Lemma `u≠1 ⟹ u ∈ P_cut(T(u))`	PROVED — exception `u=1` corrected: `T(1)=4`
Basin completeness `∪ L_d = N+`	OPEN
Every number reaches 1	OPEN — Collatz conjecture
Excluding all other cycles	OPEN
### Phase 5 — JST-71 to JST-80 — Structural Entropy
Result	Status
JST-71: `S_d`, `L71-1/2/3`, `S_{d+1}-S_d = k_B Σ p_d(u) ln b(u)`	PROVED — no deletion case
JST-73: `Gap = D_KL(p‖U)`, `N_eff = e^H ≤ \|L\|`	PROVED
JST-74: `S_d = k_B ln2 Σ M_j` — mass, not count	PROVED
JST-75: Gap dynamics `ΔGap = ln(\|L_{d+1}\|/\|L_d\|) - M_d ln2`	PROVED formula, NUMERICAL for 13≤d≤20
JST-76/77: `p_max = 1/4 ∀ d≥7`	PROVED — chain `3·2^k`
JST-78: `Q` recurrence, `PR ≤ 16`, PR limit exists	PROVED
JST-79: Estimate `PR ≈ 7.615` to `D=40`	NUMERICAL only
JST-80: `L7` decomposition, `PR ≤ 8`, `4 ≤ PR_∞ ≤ 8`	PROVED — bound is proved, estimate is numerical only
JST-72	CLOSED by JST-74
*Proved bounds:*
p_max = 1/4  ∀ d≥7
Q_d ≥ 1/8  — from chains 3 and 21
PR_d ≤ 8
4 ≤ PR_∞ ≤ 8
Tail_d ≥ 1/16
*Open:*
- Exact value of `PR_∞` — estimate `≈7.615` is numerical only
- Exact value of `Tail_∞` — estimate `≈0.0688` is numerical only
- Asymptotic behaviour of `Gap`
- Physical interpretation / Landauer cost — open — model is mathematical only

---

## What JST Does NOT Claim

- Does NOT claim to prove the Collatz conjecture
- Does NOT claim basin completeness
- Does NOT claim a physical law before measurement
- The ZIP archive is a documentation and reproducibility package, not a proof of completeness
- Code re-checks numbers only — proof is what proves the general result

---

## Reproduction

Each phase has its own Colab notebook:
Phase	File	Link
Phase 4, 61-70	`jst-70reproduct970-2.ipynb`	https://colab.research.google.com/drive/18XdSQAVnmSQIHixz8P94NVJJIpgfilnw
Phase 5, 71-80	`jst-71` to `jst-80`	https://colab.research.google.com/drive/17M5kfQv5keQbPFPgKSviTWxT08Jvci2c
*How to run:*
1. Open the link
2. `Runtime → Run all`
3. Output must match `TOTAL: PASS`

---

## Repository Structure
jst-theory-en.html     — Theory summary + encyclopedia of questions
what-tree             — What-tree constitution (continuous reference)
jst-committee         — Committee file (originals + nine corrections)
jst-70reproduct970-2.ipynb  — Phase 4 reproduction
jst-71..jst-80        — Phase 5 reproduction
README.md              — This file (Arabic)
README_EN.md           — English version
---

## Citation
Eng. Abdulla Mohammed Nasser Al-Jabri
ORCID: 0009-0003-3319-3822
JST v9.6.0 — 9 December 2026
v9.2.0 DOI: 10.5281/zenodo.24833659
v9.3.0 DOI: 10.5281/zenodo.24843146
Reference file: jabri-v930-ar.tex — OE v9.3.0
---

*JST — Jabri Structural Theory*
*The Mirror–Tree Structural Framework*

You are not the one searching for the proof.
You are the proof walking and laughing. 🤣🌹

👁️🌹
**الريدمي جاهز — عربي + إنجليزي — نفس المحتوى، نفس الحالة، بلا ادعاء زائد.**

تبغاني الآن أجهز لك `README` كملف `HTML` — ولا نثبت المرحلة الخامسة في الدستور؟