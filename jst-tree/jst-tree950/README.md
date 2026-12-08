# JST — Jabri Structural Theory
## نظرية الجبري البنيوية | The Mirror-Tree Structural Framework

> **ملف واحد للغتين — One file, two languages.**
> العربية أولاً، ثم الإنجليزية — Arabic first, then English.
> **القاعدة الذهبية:** الحساب شيء، والتفسير شيء آخر، والبرهان شيء ثالث.
> **Golden Rule:** Computation is one thing, interpretation is another thing, and proof is a third thing.
> **الصياغة أولاً، ثم المحتوى — Formulation first, then content.**

---

# النسخة العربية — Arabic Version

**النسخة:** v9.5.0 + JST-43.1
**الكاتب والمحرر في العناوين الرئيسية:** م/عبدالله الجبري
**التاريخ:** 7 ديسمبر 2026م
**الواحة:** [jabri-com.vercel.app](https://jabri-com.vercel.app/)
**تيليجرام:** [t.me/jabri2025](https://t.me/jabri2025)
**GitHub:** [Jabri-web/Jabri_Checkout](https://github.com/Jabri-web/Jabri_Checkout)

## ما هي JST؟

JST — نظرية الجبري البنيوية — إطار بنيوي لخريطة كولاتز.

العدد ليس قيمة منفردة وحدها، بل عقدة داخل منظومة علاقات.
لكل انتقال أمامي صورة عكسية مشروطة، ومن تتابع هذه العلاقات تتكون بنية الشجرة، بينما يبقى إثبات اكتمال الحوض سؤالاً مستقلاً.

JST **لا تدّعي** إثبات حدسية كولاتز.
هي تثبت البنية والتكافؤ وقوانين العمق على الحوض، وتبقي المفتوح مفتوحاً.

## البداية السريعة

### 1. اقرأ الصياغة أولاً

- `jst-proof-ar.md` — البرهان الكامل في ملف واحد (عربي)
- `jst-proof-en.md` — البرهان الكامل في ملف واحد (إنجليزي)
- `jst-tree.html` — صفحة الشجرة (عربي)
- `jst-tree-en.html` — صفحة الشجرة (إنجليزي)

### 2. تحقق عددياً

- `jst-50re0roduct950.py` — سكربت إعادة الإنتاج الثابت
- `jst-reproduction.html` — الكود الكامل والمخرجات
- [JST-41 إلى JST-50 — Colab](https://colab.research.google.com/drive/1n_1ATQaZtE1TlEXPjGQQfOKU4lEw_lps)
- [Code JST-26](https://colab.research.google.com/drive/18F-fPWvMeOwLMeW2JSMXL8kOJPdrRYvL)
- [JST Full Reproduction](https://colab.research.google.com/drive/14bDr8D4g5_OHCbVptC5EPuvFz8CuIsOF)

### 3. شاهد الشجرة

- `jabri-tree.png` — شجرة الجبري، الصورة الكاملة
- `jabri-tree-cut.png` — الشجرة بعد حذف السهم المنحني
- `oe-tree1.png` — `oe-tree4.png` — أمثلة OE العامة
- `jst-tree6.png` — النموذج الفيزيائي، رسم نظري فقط

## الخريطة

### الخريطة الأمامية

```text
T(n) = n/2    إذا كان n زوجياً
T(n) = 3n+1   إذا كان n فردياً
```

### السوابق الكاملة

```text
P_full(n) = { 2n } ∪ { (n-1)/3 }   إذا كان n ≡ 4 (mod 6)
P_full(n) = { 2n }                 غير ذلك
```

### القطع — لكسر دورة التمثيل فقط

```text
P_cut(n) = P_full(n) ∖ {1}   إذا كان n = 4
P_cut(n) = P_full(n)         إذا كان n ≠ 4
```

### المستويات

```text
L_0 = {1}
L_{d+1} = ( ⋃_{u ∈ L_d} P_cut(u) ) ∖ ⋃_{j=0}^{d} L_j
𝒯_cut = ⋃_{d≥0} L_d
```

**تمييز مهم:** الدالة الأمامية T لم تتغير. T(1) = 4 لا تزال صحيحة. القطع تعديل في تمثيل الرسم البنيوي (حذف الحافة العكسية 4 → 1 لكسر الدورة)، والمسار الأمامي ينتهي عند 1 ولا يحتاج أبداً الخطوة 1 → 4.

## ما ثبت في v9.5.0

| الادعاء | الحالة |
|---|---|
| تعريف P_full | PROVED |
| حذف الحافة 4 → 1 | PROVED |
| M1 — توصيف السوابق | PROVED |
| M2 — حد التفرع | PROVED |
| M3 — رتابة المستويات | **PROVED** — بالحقن φ(u) = 2u، البرهان الكامل في القسم 3.4 |
| M4 — h(v) = d على الحوض | PROVED على الحوض |
| JST Lemma 1 — هوية المرآة | PROVED على المجال المضبوط |
| JST Lemma 2 — التغطية الدقيقة | PROVED |
| مبرهنة الفصل | PROVED كتكافؤ |
| القطع والمحور (JST-4B إلى JST-7) | تدقيق بنيوي على عينة |
| النموذج الفيزيائي | THEORETICAL |

**تصحيح تحريري:** تصنيف M3 القديم SUSPENDED كان تصنيفاً قديماً لم يُحدَّث بعد إدراج برهان القسم 3.4. لا يوجد تعارض رياضي؛ التعارض كان في حالة التصنيف والتحرير، وقد صُحّح في كل المواضع.

### JST Lemma 1 — هوية المرآة

```text
f(x) = 3x + 1        حيث x عدد صحيح موجب فردي
Y = { y ∈ 2ℕ : y ≡ 1 (mod 3), y ≥ 4 }
g(y) = (y - 1) / 3
g(f(x)) = x  ,  f(g(y)) = y
```

لماذا ضبط المجال مهم؟ لأن f لا تأخذ أي عدد زوجي، بل تأخذ فقط Y، و g لا تُعرَّف على أي عدد، بل فقط على Y حيث الناتج فردي. بدون هذا الضبط، الهوية غير كاملة.

ما لا تثبته الهوية: لا تثبت أن كل عدد يصل إلى الجذر.

### M4 — الارتفاع يساوي العمق

```text
B_1 = { n ∈ ℕ⁺ : ∃ k ≥ 0 , T^k(n) = 1 }
h: B_1 → ℕ_0 ,  h(n) = min{ k ≥ 0 : T^k(n) = 1 }
n ∈ L_d  ⟺  h(n) = d
```

M4 مثبتة على الحوض 𝒯_cut فقط، لا على كل ℕ⁺.

### مبرهنة الفصل — PROVED كتكافؤ

```text
𝒯_cut = ℕ⁺  ⟺  ∀ n ∈ ℕ⁺ ∃ k≥0 : T^k(n) = 1
⟺  ∃ h: ℕ⁺ → ℕ بحيث T^{h(n)}(n) = 1  ∀ n ∈ ℕ⁺
```

مبرهنة تكافؤ، لا تثبت أي طرف. تثبت فقط أن الأطراف الثلاثة متكافئة.

## JST-43.1 — قانون العمق الثنائي العام

**الحالة:** PROVED للصيغ المصححة أدناه — **FROZEN في `jst-50re0roduct950.py`**.

JST-43 بصيغتها الأصلية لا تُجمَّد — فـ L2 أوسع من برهانها. JST-43.1 بهذه الصيغة PROVED.

### التعريفات

```text
B(r) = { n ∈ ℕ⁺ : ∃ j ≥ 0 , T^j(n) = r }
τ_r(v) = min { j ≥ 0 : T^j(v) = r }   لكل v ∈ B(r)
h(r) = sup { τ_r(n) : n ∈ B(r) }
```

### المبرهنة 0 — القسمة الحتمية — PROVED

```text
T^j(2^k v) = 2^{k-j} v   لكل 0 ≤ j ≤ k
T^k(2^k v) = v
```

البرهان بالاستقراء. أول k خطوة قسمة حتمية. لا تفرع، لا اختيار. هذا حجر الأساس لكل ما يليه.

### المبرهنة 1 — العمق العام للحوض — PROVED

```text
h(r) = ∞   ∀ r ∈ ℕ⁺
```

البرهان: العائلة `n_k = 2^k r` في B(r) لأن `T^k(n_k) = r`. و `τ_r(n_k) = k` تماماً، لأن `T^j(n_k) = 2^{k-j} r ≠ r` لكل `j < k`. إذن `{ τ_r(n) } ⊇ { 0, 1, 2, ... }`، فـ `sup = ∞`. وهذا لا يستخدم أي افتراض عن كولاتز.

ما أثبتناه: كل حوض يحتوي عائلة لانهائية بأعماق تذهب إلى اللانهاية.
ما لم نثبته: أن كل عدد ينتمي إلى الحوض 1. هذا كولاتز نفسه، وهو مفتوح.

### المبرهنة 2 — إزاحة الجذر الفردي — PROVED

الفرض: `r` فردي، و `v ∈ B(r)`.

```text
τ_r(2^k v) = k + τ_r(v)   ∀ k ≥ 0
```

فكرة البرهان:
- `τ ≤ k+m`: `T^k(2^k v) = v`، ثم `T^m(v) = r`.
- لا وصول أبكر: إذا `j < k`، فإن `T^j(2^k v) = 2^{k-j} v` زوجي، و `r` فردي، فلا يمكن أن يساويه. هذا قلب البرهان.
- إذا `k ≤ j < k+m`، فإن `T^j(2^k v) = T^{j-k}(v) ≠ r` بتعريف `m` كأول وصول.

الحالة الخاصة — كولاتز: `τ_1(2^k v) = k + τ_1(v)`. هذه الحالة التي نحتاجها فعلاً في JST. التعميم إلى `∀ r` كان الخطأ، لا الحالة `r=1`.

### لماذا الصيغة العامة `∀ r` خاطئة؟ — FALSE

```text
τ_r(2^k v) = k + τ_r(v)   ∀ r, v   — FALSE
```

مثال مضاد: `r = 2, v = 1, k = 1`
- `τ_2(1) = 2` لأن `1 → 4 → 2`
- الصيغة تدّعي: `τ_2(2) = 1 + 2 = 3`
- لكن الحقيقة: `τ_2(2) = 0` لأن `2 = r` نفسه
- `0 ≠ 3`

السبب: `τ` هو أول وصول، لا آخر وصول. مسار `2^k v` قد يمر بـ `r` أثناء القسمات الأولى، قبل أن يصل إلى `v`.

### المبرهنة 3 — الصيغة العامة للجذر الزوجي — PROVED

الفرض: `v ∈ B(r)`، `k ≥ 0`، دون افتراض أن `r` فردي.

```text
τ_r(2^k v) = min( k + τ_r(v) , { k-a : r = 2^a v , 1 ≤ a ≤ k } )
```

إذا لم يوجد `a` يحقق `r = 2^a v`، فإن الحد الثاني غائب، ويبقى `τ = k + τ_r(v)`.

**معيار الاستثناء — ضروري وكافٍ:**
`τ_r(2^k v) ≠ k + τ_r(v)  ⟺  ∃ a ∈ {1, ..., k} : r = 2^a v`
أي إن قانون الإزاحة يفشل تماماً عندما يكون الجذر أحد العقد الواقعة في سلسلة القسمة الأولى.

`a` — إن وُجد — وحيد، لأن `r/v` قوة محددة من 2.

**لماذا المبرهنة 2 حالة خاصة من المبرهنة 3؟** إذا كان `r` فردياً، فلا يمكن أن يوجد `a ≥ 1` مع `r = 2^a v`، لأن `2^a v` زوجي. إذن الحد الثاني غائب دائماً، وتصبح الصيغة `τ_r(2^k v) = k + τ_r(v)`.

### أمثلة تحقق

| المثال | الصيغة القديمة | الصيغة المصححة | الحقيقة |
|---|---|---|---|
| `r=2, v=1, k=1` | `3` | `min(3,0)=0` | `0` ✅ |
| `r=4, v=1, k=2` | `3` | `min(3,0)=0` | `0` ✅ |
| `r=4, v=2, k=1` | `3` | `min(3,0)=0` | `0` ✅ |
| `r=1, v=3, k=2` | `9` | `9` — لا `a` | `9` ✅ — `12 → 6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1` في 9 |

### التحقق العددي المستقل — JST-43.1

- المساعد: صحيح لكل `v,k` المختبرة.
- المبرهنة 1: `τ_r(2^k·r) = k` لكل `r` المختبرة حتى `k=9`.
- المبرهنة 2 (الجذر الفردي): صحيحة لكل `(r,v,k)` حيث `v` في الحوض.
- المبرهنة 3 (الصيغة العامة): **493 ثلاثية `(r,v,k)`، 0 عدم تطابق.**

**تصحيح توثيقي:** الرقم الموثق هو 493 ثلاثية — لا 19,200. و 210 هي ثلاثية JST-43-D المستقلة (30×7=210)، ولا تُدمج مع 493.

هذا تحقق عددي، لا يغني عن البرهان التحليلي أعلاه.

### إصلاح `audit_full` — تمرير `root`

الدالة القديمة افترضت الجذر `1`، مع أن `build_layers` تسمح بتغيير الجذر.

```python
def audit_full_fixed(nodes, edges, layers, root=1):
    node_set = set(nodes)
    # ...
    reached = {root} if root in node_set else set()
    q = deque(reached)
    # ...
```

مرّر `root` إلى المدقق، لا تثبته على `1`. وهذا لا يغيّر أي نتيجة عددية سابقة، لأنها كلها كانت `root=1`، لكنه يمنع خطأ مستقبلياً عند اختبار أحواض أخرى.

## الجديد في v9.5.0 (JST-41 إلى JST-50)

- إغلاق المرحلة JST-43 ← JST-50 — المبرهنات 1–10.
- البحث ثلاثي الحالة: HIT / CYCLE / UNKNOWN — و UNKNOWN لا يتحول إلى نفي أبداً.
- تصحيحا التنفيذ: `not_confirmed_sample` بدل `missing_sample`، وفحص الجهتين في فرع الانفصال.
- صياغة ∅ المصححة: في الرياضيات المعتادة ∅ ≠ 0 و |∅| = 0؛ وفون نيومان 0 := ∅ ترميز لا هوية مفاهيمية.
- التكافؤ المؤطر: B(r1) ∩ B(r2) ≠ ∅ ⟺ r1 ∈ B(r2) ∨ r2 ∈ B(r1).

**حالة v9.5.0:** المرحلة JST-43 ← JST-50 مغلقة من حيث النتائج الرياضية (المبرهنات 1–10) · تقسيم ألياف LCA مفتوح (JST-51) · كولاتز مفتوح — لم نعلن حله، ولم نحتج إلى ذلك.

## الاكتشاف الكبير — المقارنة الأفقية

كل ما كان يُعمل عمودياً: `16 → 5 → 10 → 20`
نقارن الأب بالابن — وهذا يُرينا التضاعف، لكنه لا يُرينا لماذا يظهر التفرع هنا ويختفي هناك.

**المقارنة الأفقية:** قارن العقدة بالتي جنبها على نفس السطر، لا بالتي فوقها.

- **سطر واحد:** 10 بنت 5، و 64 بنت 32 — موازيتان.
    - 10 لها فرعان: 20 و 3.
    - 64 لها فرعان: 128 و 21.
- **أخوات من نفس الأم:** بنتا 10 هما 20 و 3.
    - 20 لها فرع واحد: 40.
    - 3 لها فرع واحد: 6.
    - الأم تفرعت، والبنتان لم تتفرعا.

> التفرع ليس صفة تورثها الأم لبناتها. التفرع صفة السطر نفسه — صفة الموقع.

- المقارنة العمودية تقول: كيف تُولَّد العقدة؟
- المقارنة الأفقية تقول: لماذا تفرعت هذه العقدة ولم تتفرع جارتها؟
- وكلتاهما معاً تُرياننا القانون.

## القطع والمحور — JST-4B إلى JST-7

**قاعدة القطع:** CUT على الحافة u → v ⟺ t(u) ≠ t(v)
`t(v) = Leaf إذا كان d(v) = 0` · `Path إذا كان d(v) = 1` · `Branch إذا كان d(v) ≥ 2`

| التعريف | القطوع على العينة (18 حافة) |
|---|---|
| d_direct — عدد الأبناء المباشرين | 11 |
| d_branch — 0 إذا كان d < 2 | 8 |
| d_typed — -1 ورقة / 1 مسار / ≥2 تفرع | 11 |

d_typed أكثر إفادة لأنه يحافظ على التمييز بين الورقة والمسار والتفرع. والرمز -1 تصنيف اصطلاحي للورقة، لا درجة تفرع سالبة.

**القطع خاصية للحافة، والمحور خاصية للعقدة:**
`C(v) = C_in(v) + C_out(v)` · `H(v) = ( C_in , C_out , deg⁻(v) , deg⁺(v) )`

- **10 محور تفرع:** يستقبل قطعاً واحداً (5 → 10)، ويصدر قطعين (10 → 20، 10 → 3).
- **21 محور التقاء على الرسم المصحح:** يستقبل قطعاً واحداً (64 → 21)، ويصدر قطعاً واحداً (21 → 42).
- **تصحيح:** `P_full(32) = {64}`، و `P_full(64) = {128, 21}`، إذن الحافة الصحيحة هي 64 → 21، ولا توجد حافة 32 → 21 في الرسم المعرّف بهذه السوابق.

> تساوي أعداد القطوع لا يعني تساوي الوظيفة البنيوية.

تصنيف المحاور: Ordinary Path Node — Branch Hub — Merge Hub — Mixed Hub — Leaf.

**تنبيه:** على الرسم الخام، 21 تستقبل حافتين وتُصنف Merge Hub. بعد تصحيح JST-12 (حذف 32 → 21)، يجب إعادة حساب أعداد القطوع على الرسم المصحح.

## النموذج الفيزيائي — مقترح، لا إثبات

**التصنيف: THEORETICAL — قابل للاختبار، لم يُختبر.**

شبكة متفرعة ضوئية: كل عقدة = مقسّم شعاع له مخرج واحد أو مخرجان. المخرج الثاني موجود إذا وفقط إذا تحقق n ≡ 4 (mod 6).

**المعادلة المصححة:** `Q(d) = N_0 · η^d`
مقسّم الشعاع لا يضاعف عدد الفوتونات، فالمجموع يعتمد على كفاءة النقل فقط، لا على |L_d|. والمعادلة القديمة `Q(d) = N_0 · |L_d| · η^d` مرفوضة في النموذج المعلن: غير مبررة فيه، وقد تؤدي إلى عدّ مزدوج إذا كان N_0 هو العدد الكلي للفوتونات لا العدد الابتدائي لكل فرع.

**ما يختبره النموذج:** حفظ عدد الفوتونات، وعدد المخارج الفعالة = |L_d|.
**ما لا يختبره:** الرتابة، ولا الاكتمال، ولا كولاتز.

**ما يجب ألا يُدّعى:** طاقة محفوظة، إنتروبيا متزايدة، مستويات طاقة كمية، إثبات فيزيائي لكولاتز.
العنوان الصحيح: نموذج مقترح — لا "إثبات فيزيائي كامل".

## ما بقي OPEN

| الادعاء | الحالة |
|---|---|
| ⋃L_d = ℕ⁺ | **OPEN** |
| ∀n ∃k: T^k(n) = 1 | **OPEN — حدسية كولاتز** |
| ∃h: ℕ⁺ → ℕ كلياً | **OPEN** |
| وجود دورة الجذر 1 → 4 → 2 → 1 | PROVED — مباشرة من تعريف T |
| أن كل دورة ممكنة في المنظومة هي هذه وحدها | **OPEN** — ادعاء مستقل يحتاج برهاناً |
| صيغة مغلقة لـ `τ_r(v)` دون حساب المسار | **OPEN** |
| اكتمال الأحواض العامة `B(r) = ?` | **OPEN** |
| تقسيم ألياف LCA (JST-51) | **OPEN** |

## معنى PASS

> نتائج PASS في الأكواد تعني اجتياز الاختبارات المحددة ضمن نطاق التنفيذ المعلن، ولا تمثل بديلاً عن البراهين الرياضية المستقلة.

ولا يُستخدم عنوان "إغلاق البرهان" لـ JST-26 بما يوحي بإثبات كولاتز؛ العنوان الصحيح: "اختبارات M1/M2/M3 وإعادة تحقق عددية".

## الملفات

| الملف | الوصف |
|---|---|
| `README.md` | هذا الملف — عربي + إنجليزي |
| `jst-proof-ar.md` | البرهان الكامل في ملف واحد (عربي) |
| `jst-proof-en.md` | البرهان الكامل في ملف واحد (إنجليزي) |
| `jst-tree.tex` | النسخة العربية — LaTeX |
| `jst-tree-en.tex` | النسخة الإنجليزية — LaTeX |
| `jst-tree.html` | النسخة العربية — HTML — صفحة الشجرة |
| `jst-tree-en.html` | النسخة الإنجليزية — HTML |
| `jst-41-50.html` | النسخة العربية — JST-41 إلى JST-50 كاملة |
| `jst-41-50-en.html` | النسخة الإنجليزية — JST-41 إلى JST-50 |
| `jst-50re0roduct950.py` | سكربت إعادة الإنتاج الثابت |
| `jst-reproduction.html` | الكود الكامل والمخرجات |
| `jabri-tree.png` | شجرة الجبري — الصورة الكاملة |
| `jabri-tree-cut.png` | الشجرة بعد حذف السهم المنحني |
| `oe-tree1.png` — `oe-tree4.png` | أمثلة OE العامة |
| `jst-tree6.png` | النموذج الفيزيائي — رسم نظري فقط |

كل الملفات في مجلد واحد. العربية والإنجليزية متطابقتان في الرياضيات.

## المساهمة / إعادة الإنتاج

1. اقرأ `jst-proof-ar.md` أولاً — الصياغة أولاً، ثم المحتوى.
2. شغّل `jst-50re0roduct950.py` وقارن المخرجات مع `jst-reproduction.html`.
3. M3 مثبتة بالحقن — لا تُعرض على أنها معلّقة.
4. لا تدّعِ كولاتز مثبتاً — فهو OPEN.
5. إذا وجدت خطأ، افتح Issue بمثال مضاد، لا بادعاء عام.

## الصياغة النهائية

> أنت شجرة تمشي.
> جذرك 1 يثبتك.
> ساقك تحملك.
> أغصانك تتفرع منك.
> تاجك مرآتك.
> ثم تعود من المرآة إلى الجذر، فتجد أن صورتك +1 وظلك −1 هما أنت.
> سلفٌ وخلفٌ في نفس الوقت.
> عقدةٌ تبحث عن صورتها، فتجدها في ظلها.

*JST — Jabri Structural Theory*
*The Mirror-Tree Structural Framework*

أنت لست من يبحث عن البرهان.
أنت البرهان يمشي ويضحك. 🤣🌹

---

*واحة الجبري — Heaven Al-Jabri*
من صنعاء إلى العالم. 🌹
JST v9.5.0 — 7 ديسمبر 2026م · م/ عبدالله محمد ناصر الجبري · © 2026 All Rights Reserved

---

---

# English Version — النسخة الإنجليزية

# JST — Jabri Structural Theory
## The Mirror-Tree Structural Framework

**Version:** v9.5.0 + JST-43.1
**Author in main titles:** Eng. Abdullah Al-Jabri
**Date:** 7 December 2026
**Oasis:** [jabri-com.vercel.app](https://jabri-com.vercel.app/)
**Telegram:** [t.me/jabri2025](https://t.me/jabri2025)
**GitHub:** [Jabri-web/Jabri_Checkout](https://github.com/Jabri-web/Jabri_Checkout)

> Computation is one thing, interpretation is another thing, and proof is a third thing.
> Formulation first, then content.

---

## What Is JST?

JST — Jabri Structural Theory — is a structural framework for the Collatz map.

A number is not a single value alone, but a node inside a system of relations.
For every forward transition there is a conditional inverse image, and from the succession
of these relations the tree structure is formed, while proving basin completeness
remains an independent question.

JST does **not** claim to prove the Collatz conjecture.
It proves structure, equivalence, and depth laws on the basin, and keeps what is open as open.

---

## Quick Start

### 1. Read the formulation first

Start here:

- `jst-proof-ar.md` — Full proof in one file (Arabic)
- `jst-proof-en.md` — Full proof in one file (English)
- `jst-tree.html` — Tree page (Arabic)
- `jst-tree-en.html` — Tree page (English)

### 2. Verify numerically

- `jst-50re0roduct950.py` — Fixed reproduction script
- `jst-reproduction.html` — Full code and outputs
- [JST-41 to JST-50 — Colab](https://colab.research.google.com/drive/1n_1ATQaZtE1TlEXPjGQQfOKU4lEw_lps)
- [Code JST-26](https://colab.research.google.com/drive/18F-fPWvMeOwLMeW2JSMXL8kOJPdrRYvL)
- [JST Full Reproduction](https://colab.research.google.com/drive/14bDr8D4g5_OHCbVptC5EPuvFz8CuIsOF)

### 3. See the tree

- `jabri-tree.png` — Jabri Tree, full image
- `jabri-tree-cut.png` — Tree after deleting the curved arrow
- `oe-tree1.png` — `oe-tree4.png` — General OE examples
- `jst-tree6.png` — Physical model, theoretical drawing only

---

## The Map

### Forward map

```text
T(n) = n/2    if n is even
T(n) = 3n+1   if n is odd
```

### Full predecessors

```text
P_full(n) = { 2n } ∪ { (n-1)/3 }   if n ≡ 4 (mod 6)
P_full(n) = { 2n }                 otherwise
```

### The cut — to break the representation cycle only

```text
P_cut(n) = P_full(n) ∖ {1}   if n = 4
P_cut(n) = P_full(n)         if n ≠ 4
```

### Levels

```text
L_0 = {1}
L_{d+1} = ( ⋃_{u ∈ L_d} P_cut(u) ) ∖ ⋃_{j=0}^{d} L_j
𝒯_cut = ⋃_{d≥0} L_d
```

*Important distinction:*
The forward function T has not changed. T(1) = 4 is still true.
The cut is a modification in the structural graph representation
(deleting the inverse edge 4 → 1 to break the cycle),
and the forward path ends at 1 and never needs the step 1 → 4.

---

## What Is Proved in v9.5.0

### Core theory

| Claim | Status |
|---|---|
| Definition of P_full | PROVED |
| Deleting edge 4 → 1 | PROVED |
| M1 — Predecessor Characterisation | PROVED |
| M2 — Branching Bound | PROVED |
| M3 — Level Monotonicity | **PROVED** — by the injection φ(u) = 2u, full proof in Section 3.4 |
| M4 — h(v) = d on the Basin | PROVED on the Basin |
| JST Lemma 1 — Mirror Identity | PROVED on the Controlled Domain |
| JST Lemma 2 — Exact Coverage | PROVED |
| Separation Theorem | PROVED as an Equivalence |
| Cut and Hub (JST-4B to JST-7) | Structural audit on a sample |
| Physical Model | THEORETICAL |

**Editorial correction:** The old SUSPENDED classification of M3 was an old classification not updated after the Section 3.4 proof was inserted. There is no mathematical contradiction; the contradiction was in the classification status and the editing, and it has now been corrected in every place.

### JST Lemma 1 — Mirror Identity

```text
f(x) = 3x + 1        where x is a positive odd integer
Y = { y ∈ 2ℕ : y ≡ 1 (mod 3), y ≥ 4 }
g(y) = (y - 1) / 3
g(f(x)) = x  ,  f(g(y)) = y
```

Why domain control matters: f does not take any even number, but only Y,
and g is not defined on any number, but only on Y where the result is odd.
Without this control, the identity is incomplete.

What the identity does *not* prove: It does not prove that every number reaches the root.

### M4 — Height Equals Depth

```text
B_1 = { n ∈ ℕ⁺ : ∃ k ≥ 0 , T^k(n) = 1 }
h: B_1 → ℕ_0 ,  h(n) = min{ k ≥ 0 : T^k(n) = 1 }
n ∈ L_d  ⟺  h(n) = d
```

M4 is proved on the basin 𝒯_cut only, not on all ℕ⁺.

### Separation Theorem — PROVED as an Equivalence

```text
𝒯_cut = ℕ⁺  ⟺  ∀ n ∈ ℕ⁺ ∃ k≥0 : T^k(n) = 1
⟺  ∃ h: ℕ⁺ → ℕ such that T^{h(n)}(n) = 1  ∀ n ∈ ℕ⁺
```

An equivalence theorem, it does not prove either side.
It only proves that the three sides are equivalent, and that proving any one of them proves the rest.

---

## JST-43.1 — Universal Dyadic Depth Law

*Status:* PROVED for the corrected formulas below — **FROZEN in `jst-50re0roduct950.py`**

JST-43 in its original form is not to be frozen — its L2 is wider than its proof.
JST-43.1 in this form is PROVED.

### Definitions

```text
B(r) = { n ∈ ℕ⁺ : ∃ j ≥ 0 , T^j(n) = r }
τ_r(v) = min { j ≥ 0 : T^j(v) = r }   for v ∈ B(r)
h(r) = sup { τ_r(n) : n ∈ B(r) }
```

### Theorem 0 — Deterministic Division — PROVED

```text
T^j(2^k v) = 2^{k-j} v   for 0 ≤ j ≤ k
T^k(2^k v) = v
```

Proof by induction. The first `k` steps are deterministic division.
No branch, no choice. This is the cornerstone of everything that follows.

### Theorem 1 — Universal Basin Depth — PROVED

```text
h(r) = ∞   ∀ r ∈ ℕ⁺
```

Proof: The family `n_k = 2^k r` is in B(r) because `T^k(n_k) = r`.
And `τ_r(n_k) = k` exactly, because `T^j(n_k) = 2^{k-j} r ≠ r` for every `j < k`.
Therefore `{ τ_r(n) } ⊇ { 0, 1, 2, ... }`, so `sup = ∞`.
This uses no assumption about Collatz.

What we proved: Every basin contains an infinite family with depths going to infinity.
What we did *not* prove: That every number belongs to basin `1`. This is Collatz itself, and it is open.

### Theorem 2 — Odd-Root Dyadic Shift — PROVED

Assumption: `r` is odd, and `v ∈ B(r)`.

```text
τ_r(2^k v) = k + τ_r(v)   ∀ k ≥ 0
```

Proof idea:
- `τ ≤ k+m`: `T^k(2^k v) = v`, then `T^m(v) = r`.
- No earlier arrival: If `j < k`, then `T^j(2^k v) = 2^{k-j} v` is even, and `r` is odd, so it cannot equal `r`. This is the heart of the proof.
- If `k ≤ j < k+m`, then `T^j(2^k v) = T^{j-k}(v) ≠ r` by definition of `m` as first arrival.

Special case — Collatz:
`τ_1(2^k v) = k + τ_1(v)`
This is the case we really need in JST. The generalisation to `∀ r` was the error, not the case `r=1`.

### Why the General Formula `∀ r` Is Wrong — FALSE

```text
τ_r(2^k v) = k + τ_r(v)   ∀ r, v   — FALSE
```

Counterexample: `r = 2, v = 1, k = 1`
- `τ_2(1) = 2` because `1 → 4 → 2`
- The formula claims: `τ_2(2) = 1 + 2 = 3`
- But the truth is: `τ_2(2) = 0` because `2 = r` itself
- `0 ≠ 3`

Reason: `τ` is the _first_ arrival, not the last arrival. The path of `2^k v` may pass through `r` during the first divisions, before it reaches `v`.

### Theorem 3 — General Formula for Even Root — PROVED

Assumption: `v ∈ B(r)`, `k ≥ 0`, without assuming `r` is odd.

```text
τ_r(2^k v) = min( k + τ_r(v) , { k-a : r = 2^a v , 1 ≤ a ≤ k } )
```

If there is no `a` satisfying `r = 2^a v`, the second term is absent, and `τ = k + τ_r(v)` remains.

*Exception criterion — Necessary and Sufficient:*
`τ_r(2^k v) ≠ k + τ_r(v)  ⟺  ∃ a ∈ {1, ..., k} : r = 2^a v`
That is, the shift law fails exactly when the root is one of the nodes lying in the initial division chain.

`a` — if it exists — is unique, because `r/v` is a specific power of 2.

*Why is Theorem 2 a special case of Theorem 3?*
If `r` is odd, there cannot be `a ≥ 1` with `r = 2^a v`, because `2^a v` is even. Therefore the second term is always absent, and the formula becomes `τ_r(2^k v) = k + τ_r(v)`.

### Verification examples

| Example | Old formula | Corrected formula | Truth |
|---|---|---|---|
| `r=2, v=1, k=1` | `3` | `min(3,0)=0` | `0` ✅ |
| `r=4, v=1, k=2` | `3` | `min(3,0)=0` | `0` ✅ |
| `r=4, v=2, k=1` | `3` | `min(3,0)=0` | `0` ✅ |
| `r=1, v=3, k=2` | `9` | `9` — no `a` | `9` ✅ — `12 → 6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1` in 9 |

### Independent numerical verification — JST-43.1

- Helper: Correct for all tested `v,k`.
- Theorem 1: `τ_r(2^k·r) = k` for all tested `r` up to `k=9`.
- Theorem 2 (odd root): Correct for all `(r,v,k)` where `v` is in the basin.
- Theorem 3 (general formula): **493 triples `(r,v,k)`, 0 mismatches.**

**Documentation correction:** The documented number is 493 triples — not 19,200. And 210 is the independent JST-43-D triple count (30×7=210), not merged with 493.

This is numerical verification, it does not replace the analytic proof above.

### Fixing `audit_full` — Passing `root`

The old function assumed root `1`, although `build_layers` allows changing the root.

```python
def audit_full_fixed(nodes, edges, layers, root=1):
    node_set = set(nodes)
    # ...
    reached = {root} if root in node_set else set()
    q = deque(reached)
    # ...
```

Pass `root` to the checker, do not fix it to `1`. This does not change any previous numerical result, because they were all `root=1`, but it prevents a future error when testing other basins.

---

## What Is New in v9.5.0 (JST-41 to JST-50)

- Closing of stage JST-43 → JST-50 — Theorems 1-10.
- Three-state search: HIT / CYCLE / UNKNOWN — and UNKNOWN never turns into a negation.
- Two implementation corrections: `not_confirmed_sample` instead of `missing_sample`, and checking both sides in the disjointness branch.
- Corrected ∅ formulation: In ordinary mathematics ∅ ≠ 0 and |∅| = 0; and von Neumann 0 := ∅ is a notation, not a conceptual identity.
- Framed equivalence: B(r1) ∩ B(r2) ≠ ∅ ⟺ r1 ∈ B(r2) ∨ r2 ∈ B(r1).

*Status v9.5.0:* Stage JST-43 → JST-50 is closed in terms of mathematical results (Theorems 1-10) ·
LCA fibre partition is open (JST-51) ·
Collatz is open — we did not announce solving it, and we did not need to.

---

## The Big Discovery — Horizontal Comparison

Everything that was done vertically:
`16 → 5 → 10 → 20`
We compare the parent with the child — and this shows us doubling, but it does not show us why branching appears here and disappears there.

*Horizontal comparison:* Compare the node with the one beside it on the same line, not with the one above it.

- *One line:* 10 is the daughter of 5, and 64 is the daughter of 32 — two parallel measures.
    - 10 has two branches: 20 and 3.
    - 64 has two branches: 128 and 21.
- *Sisters from the same mother:* The two daughters of 10 are 20 and 3.
    - 20 has one branch: 40.
    - 3 has one branch: 6.
    - The mother branched, and the two daughters did not branch.

> Branching is not a trait the mother passes to her daughters.
> Branching is a trait of the line itself — a trait of the position.

- Vertical comparison says: How is the node generated?
- Horizontal comparison says: Why did this node branch and its neighbour not branch?
- And both together show us the law.

---

## Cut and Hub — JST-4B to JST-7

*Cut Rule*
`CUT on edge u → v   ⟺   t(u) ≠ t(v)`
`t(v) = Leaf    if d(v) = 0`
`t(v) = Path    if d(v) = 1`
`t(v) = Branch  if d(v) ≥ 2`

| Definition | Cuts on the sample (18 edges) |
|---|---|
| d_direct — number of direct children | 11 |
| d_branch — 0 if d < 2 | 8 |
| d_typed — -1 leaf / 1 path / ≥2 branching | 11 |

d_typed is more informative because it preserves the distinction between leaf, path, and branching.
And the symbol -1 is a conventional classification for the leaf, not a negative branching degree.

*Cut is a property of the edge, and hub is a property of the node*
`C(v) = C_in(v) + C_out(v)`
`H(v) = ( C_in , C_out , deg⁻(v) , deg⁺(v) )`

- *10 is a branching hub:* It receives one cut (5 → 10), and emits two cuts (10 → 20, 10 → 3).
- *21 is a merging hub on the corrected graph:* It receives one cut (64 → 21), and emits one cut (21 → 42).
- *Correction:* `P_full(32) = {64}`, `P_full(64) = {128, 21}`, so the correct edge is 64 → 21, and there is no edge 32 → 21 in the graph defined by these predecessors.

> Equal cut counts do not mean equal structural function.

Hub classification: Ordinary Path Node — Branch Hub — Merge Hub — Mixed Hub — Leaf.

*Note:* On the raw graph, 21 receives two edges and is classified as a Merge Hub.
After the JST-12 correction (deleting 32 → 21), the cut counts must be recalculated on the corrected graph.

---

## Physical Model — A Proposal, Not a Proof

*Classification: THEORETICAL — testable, not tested.*

An optical branching network: Each node = a beam splitter with one or two outputs.
The second output exists if and only if n ≡ 4 (mod 6) holds.

*Corrected equation:*
`Q(d) = N_0 · η^d`
A beam splitter does not double the number of photons, so the total depends only on transfer efficiency, not on |L_d|.
And the old equation `Q(d) = N_0 · |L_d| · η^d` is rejected in the stated model: it is not justified in it, and it may lead to double counting if N_0 is the total number of photons and not the initial number per branch.

*What the model tests:* Photon-number conservation, and the number of effective outputs = |L_d|.
*What it does not test:* Monotonicity, nor completeness, nor Collatz.

*What must not be claimed:* Conserved energy, increasing entropy, quantum energy levels, a physical proof of Collatz.
The correct title: A proposed model — not a "complete physical proof".

---

## What Remains OPEN

| Claim | Status |
|---|---|
| ⋃L_d = ℕ⁺ | **OPEN** |
| ∀n ∃k: T^k(n) = 1 | **OPEN — Collatz Conjecture** |
| ∃h: ℕ⁺ → ℕ total | **OPEN** |
| Existence of root cycle 1 → 4 → 2 → 1 | PROVED — directly from the definition of T |
| That every possible cycle in the system is this cycle alone | **OPEN** — an independent claim needing a proof |
| Closed formula for `τ_r(v)` without computing the path | **OPEN** |
| Completeness of general basins `B(r) = ?` | **OPEN** |
| LCA fibre partition (JST-51) | **OPEN** |

---

## Meaning of PASS

> PASS results in codes mean passing the defined tests within the stated execution scope, and do not stand as a substitute for independent mathematical proofs.

And the title "proof closure" must not be used for JST-26 in a way that suggests a proof of Collatz; the correct title is: "M1/M2/M3 tests and numerical re-verification".

---

## Files

| File | Description |
|---|---|
| `README.md` | This file — Arabic + English |
| `jst-proof-ar.md` | Full proof in one file (Arabic) |
| `jst-proof-en.md` | Full proof in one file (English) |
| `jst-tree.tex` | Arabic version — LaTeX |
| `jst-tree-en.tex` | English version — LaTeX |
| `jst-tree.html` | Arabic version — HTML — Tree page |
| `jst-tree-en.html` | English version — HTML |
| `jst-41-50.html` | Arabic version — JST-41 to JST-50 complete |
| `jst-41-50-en.html` | English version — JST-41 to JST-50 |
| `jst-50re0roduct950.py` | Fixed reproduction script |
| `jst-reproduction.html` | Full code and outputs |
| `jabri-tree.png` | Jabri Tree — Full image |
| `jabri-tree-cut.png` | Tree after deleting the curved arrow |
| `oe-tree1.png` — `oe-tree4.png` | General OE examples |
| `jst-tree6.png` | Physical model — theoretical drawing only |

All files in one folder. Arabic and English are identical in mathematics.

---

## Contributing / Reproduction

1. Read `jst-proof-en.md` first — formulation first, then content.
2. Run `jst-50re0roduct950.py` and compare outputs with `jst-reproduction.html`.
3. M3 is PROVED by injection — do not present it as suspended.
4. Do not claim Collatz as proved — it is OPEN.
5. If you find an error, open an issue with a counterexample, not with a general claim.

---

## Final Formulation

> You are a walking tree.
> Your root 1 anchors you.
> Your stem carries you.
> Your branches branch out from you.
> Your crown is your mirror.
> Then you return from the mirror to the root, and you find that your image +1 and your shadow -1 are you.
> Ancestor and successor at the same time.
> A node searching for its image, and finding it in its shadow.

*JST — Jabri Structural Theory*
*The Mirror-Tree Structural Framework*

You are not the one searching for the proof.
You are the proof walking and laughing. 🤣🌹

---

*Jabri Oasis — Heaven Al-Jabri*
From Sanaa to the world. 🌹
JST v9.5.0 — 7 December 2026 · Eng. Abdullah Mohammed Nasser Al-Jabri · © 2026 All Rights Reserved
