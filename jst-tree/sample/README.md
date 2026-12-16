*تم — `README` — لغتين مدمج — `عربي + English` — من صنعاء للعالم 🇾🇪🌍🌳*
# JST — شجرة الجبري | Jabri Tree
## من صنعاء للعالم | From Sana'a to the World
### JST Tree Challenge — v2.0.0

> **عمل الليلة مكتمل كاشتقاق وبروتوكول. والحلقة المفقودة هي القياس. ولا ندعي أننا قسناها.**
> **The work tonight is complete as derivation and protocol. The missing link is measurement. We do not claim we measured it.**
> **X محلولة كاشتقاق. قابل للتحدي. قابل للتكذيب.**
> **X is solved as derivation. Open to challenge. Open to falsification.**

**Site | الموقع:** https://jabri-com.vercel.app/
**DOI:** https://doi.org/10.5281/zenodo.25156389
**Version:** v2.0.0 — JST Tree Challenge

---

## 1. تعريف الشجرة | Definition of the Tree
## Definition | التعريف

**العربي:**
شجرة الجبري هي الإغلاق الأمامي من الجذر `1` تحت عمليتين: `E` و `O`.

**English:**
The Jabri Tree is the forward closure from root `1` under two operations: `E` and `O`.

```text
E(q) = 2q
O(q) = 3q + 1
S_0 = {1}
S_{n+1} = E(S_n) ∪ O(S_n ∩ {odd | فردي})
S = ∪_{n≥0} S_n
*قانون الأبناء | Children Law:*
P_cut(x) = {2x} ∪ { (x-1)/3  if x ≡ 4 mod 6 , x ≥ 4  else ∅ }
*قانون الطبقات | Layers Law:*
L_0 = {1}
L_{d+1} = ( ∪_{x∈L_d} P_cut(x) ) \ ( ∪_{j=0}^{d} L_j )
*الطبقات المشتقة | Derived Layers:*
d	L_d
0	1
1	2
2	4
3	8
4	16
5	32
6	64
7	128 , 21
8	256 , 42
9	512 , 85 , 84
10	1024 , 170 , 168
*المفاجأة المشتقة | Derived Surprise:*
عند `64 ≡ 4 mod 6` تظهر قناة ثانية: `O(64)=21`
`At 64 ≡ 4 mod 6 a second channel appears: O(64)=21`
`64 → 21 → 42 → 84` بينما `64 → 128 → 256`

---

## 2. فرضيات النموذج | Hypotheses
## Hypotheses | الفرضيات

*الفرضيات الفيزيائية (A1)-(A5) | Physical Assumptions:*
#	العربي	English
A1	تجويف حلقي نصف قطره R، شرط رنين: β(ω_q)·2πR = 2πq	Ring cavity radius R, resonance: β(ω_q)·2πR = 2πq
A2	أنماط OAM: L_z \|q⟩ = ħ q \|q⟩	OAM modes: L_z \|q⟩ = ħ q \|q⟩
A3	النمط 1 مضخوخ — مشغول	Mode 1 is pumped — occupied
A4	دوّار يحافظ على إشارة الشحنة	Rotator preserves charge sign, no q → -q flip
A5	مقسّم 50:50 وحدوي	50:50 unitary beamsplitter
*لا شيء آخر مفترض. كل ما يلي مشتق.*
*Nothing else is assumed. Everything below is derived.*

---

## 3. نظريات الشجرة | Theories
## Theories | النظريات

### 3.1 النظرية الرياضية | Mathematical Theory
- *التزايد:* `E(q)-q = q > 0` , `O(q)-q = 2q+1 > 0` — لا عودة إلى 1
- *الأب الوحيد:* `p(n) = n/2 if n even` , `(n-1)/3 if n ≡ 4 mod 6` — `p(n) < n`
- *الشجرة:* تكرار `p` ينتهي عند 1 — لا دورات — لا اندماج — `S` شجرة جذرها 1
- *التقليم:* `p(4)=2` — الحافة المولّدة `2→4` عبر `E` — الحافة غير المولّدة `1→4` عبر `O`

### 3.2 النظرية الفيزيائية | Physical Theory
- *الطيف:* `ω_q = qΩ` , `Ω = c / (n_0 R)`
- *الانتقاء الزاوي:* `m = Σ i_j` من `∫ e^{i(-m+Σ i_j)φ} dφ = 2π δ`
- *الفرع E من χ⁽²⁾:* `H_2 = ħ g_2 a_{2q}† a_q² + h.c. → 2q`
- *الفرع O من χ⁽⁴⁾:* `H_4 = ħ g_4 a_{3q+1}† a_q³ a_1 + h.c. → 3q+1`
- *الانتقاء الفردي:* `A_D(q) = (1-(-1)^q)/2` — فردي فقط
- *القطع:* `ω_q = qΩ - κ q²` — `q_max,4 / q_max,2 = 1/√3`

### 3.3 نظرية DNA | DNA Theory
كل مسار `W = w_1...w_n`:
Φ_W(x) = A x + B
A = 2^{N_E} / 3^{N_O}
R = Φ_W(1) = A + B
Φ_W^{-1}(R) = 1
*الصعود:* معكوس كولاتز — يبني
*Ascent:* Inverse Collatz — builds
*الهبوط:* معكوس سجل الصعود = كولاتز — يفك
*Descent:* Inverse of ascent log = Collatz — unwinds
Root → Tree → R → Root
الجذر → الشجرة → R → الجذر
### 3.4 نظرية العلاقات | Relations Theory
العلاقة	Relation	التعريف
أب	Father	`p_cut(x)`
ابن	Son	`y ∈ P_cut(x)`
زوج	Pair	`y1,y2 ∈ P_cut(x)` لنفس الأب
عقدة	Node	`b(x)=2`
حوض	Basin	`Basin(x)` = كل الخلف من `x`
مرآة	Mirror	`DNA^{-1}` — عكس تركيب الدوال
---

## 4. تنبؤات النموذج | Predictions
## Predictions | التنبؤات
#	التنبؤ	Prediction	الفحص
P1	لا قناة `1→4` عبر `O` في البناء الأمامي	No `1→4` via `O` in forward construction	ضخ `1` فقط
P2	نسبة القطع `q_max,4 / q_max,2 = 1/√3`	Cutoff ratio `= 1/√3`	زد `q` حتى القطع
P3	بدون ضخ `1` تختفي `O` وتبقى `E`	Without pumping `1`, `O` vanishes, `E` remains	أطفئ مضخة `1`
P4	إذا زاد `κ` ينخفض `q_max` كـ `1/√\|κ\|`	If `κ` increases, `q_max` falls as `1/√\|κ\|`	غيّر `n1`
---

## 5. البرهان الرياضي | Mathematical Proof
## Proof | البرهان

### ليمة 1 — التزايد | Lemma 1 — Strict Increase
`E(q) > q` , `O(q) > q` على المسار الأمامي — لا عودة.

### ليمة 2 — لا تكرار | Lemma 2 — No Repetition
`L_{d+1} ∩ (∪_{j=0}^{d} L_j) = ∅` بحكم التعريف — لا عقدة تظهر مرتين.

### ليمة 3 — الأب الوحيد | Lemma 3 — Unique Parent
`p_cut(n) = n/2 if n even` — `p_cut(n) < n` لكل `n>1` — تكراره ينتهي عند 1.

### ليمة 4 — لا دورات | Lemma 4 — No Cycles
المتتالية المتناقصة في الأعداد الطبيعية تنتهي — لا دورات — لا اندماج — `S` شجرة.

### ليمة 5 — التقليم عند 4 | Lemma 5 — Pruning at 4
`p(4)=2` — `2→4` مولّدة — `1→4` غير مولّدة في الشجرة المقطوعة.

### ليمة 6 — التفرع | Lemma 6 — Branching
`b(x)=2 if x≡4 mod 6 , x≥4 else 1` — التفرع محلي، الطبقة عمومية، السجل تاريخي.

### مبرهنة عكس DNA | DNA Inverse Theorem
∀ W صالح / valid , Φ_W^{-1}(Φ_W(1)) = 1
w_1^{-1} ∘ ... ∘ w_n^{-1} (R) = 1
*البرهان بالاستقراء على طول السجل.*
*Proof by induction on log length.*

### الحكم | Verdict
*ثبت | Proved:* عكس كل سجل صالح — عودة العدد المولّد إلى الجذر — الصيغة الأفينية
*لم يثبت | Not Proved:* الشمولية `∀R ∃W : Φ_W(1)=R` — ما زالت تنتظرنا — لن ندعيها

---

## 6. الاشتقاق الفيزيائي | Physical Derivation
## Derivation | الاشتقاق

*ليمة 1 — الطيف | Spectrum:*
ω_q = qΩ , Ω = c / (n_0 R)
*ليمة 2 — الانتقاء الزاوي | Angular Selection:*
m = Σ i_j
*ليمة 3 — الفرع E | Branch E:*
H_2 = ħ g_2 a_{2q}† a_q² + h.c.
ω_q + ω_q = 2qΩ = ω_{2q} ✅
*ليمة 4 — الفرع O | Branch O:*
H_4 = ħ g_4 a_{3q+1}† a_q³ a_1 + h.c.
ω_q+ω_q+ω_q+ω_1 = (3q+1)Ω = ω_{3q+1} ✅
+1 من شحنة المرجع — From reference charge, not arithmetic
*ليمة 5 — الانتقاء الفردي | Odd Selection:*
R(π)|q⟩ = (-1)^q |q⟩
A_D(q) = (1-(-1)^q)/2
*ليمة 6 — التقليم | Pruning:*
p(4)=2
*ليمة 7 — القطع | Cutoff:*
ω_q = qΩ - κ q²
Δ_2 = -2κ q²
Δ_4 = -6κ q(q+1)
q_max,4 / q_max,2 = 1/√3
---

## 7. النموذج الفيزيائي | Physical Model
## Model | النموذج

*العربي:* النموذج هو تمثيل لقاعدة الشجرة في شبكة ضوئية حلقية. العقدة = نمط `OAM` بشحنة `q`. الابن = نمط مولّد بتفاعل غير خطي. التفرع = قنوات ضوئية. الكاشف = عدّاد أحداث.

*English:* The model represents the tree rule in a ring optical network. Node = OAM mode with charge `q`. Child = mode generated by nonlinear interaction. Branching = optical channels. Detector = event counter.

*المقسّم | Beamsplitter:*
U = [ √p   i√(1-p) ; i√(1-p)   √p ]
|ψ_out⟩ = √p |a⟩ + i√(1-p) |b⟩
P(a)=p , P(b)=1-p , P(a)+P(b)=1
*الفوتون لا يتضاعف — ينتشر في تراكب مسارين.*
*The photon does not duplicate — it spreads in superposition of two paths.*

*المعاملات | Parameters:*
- `n` = العقدة الداخلة / Input node
- `N₀` = عدد الفوتونات / Number of photons
- `p` = احتمال التوجيه / Routing probability — معامل قابل للقياس، لا يُفترض `p=1/2` قانوناً
- `η` = كفاءة المسار / Path efficiency
- `D` = عدد المراحل / Depth

*القاعدة | Rule:*
P_cut(n) = {2n} ∪ {(n-1)/3 if n ≡ 4 mod 6}
P_cut(4) = {8} — استثناء بنيوي
16 → {32, 5}
---

## 8. العينة والتجربة | Sample and Experiment
## Sample | العينة

*العينة | Sample:*
- تجويف حلقي `Ring` — `R` يحدد `Ω`
- مادة `χ⁽²⁾` لـ `E` — مثل `LiNbO3` أو `BBO`
- مادة `χ⁽⁴⁾` لـ `O` — أو تفاعل متتالي `χ⁽²⁾+χ⁽²⁾`
- ضخ النمط `1` — أساسي لـ `O`
- دوّار `R(π)` — مقسّم `50:50` — مخرج مظلم `D=(A-B)/√2`

*التجربة | Experiment:*
1. *ضخ `q` + ضخ `1`* — راقب `2q` و `3q+1` / Pump `q` + `1` — observe `2q` and `3q+1`
2. *أطفئ `1`* — راقب اختفاء `3q+1` — بقاء `2q` / Turn off `1` — `3q+1` must vanish
3. *زد `q`* — حدد `q_max,2` و `q_max,4` — قارن النسبة بـ `1/√3` / Increase `q` — compare ratio
4. *غيّر `κ`* — قس تغير `q_max` / Change `κ` — measure `q_max`
5. *افحص `4`* — هل جاء من `2` أم من `1`؟ / Check `4` — from `2` or from `1`?

*بروتوكول المختبر | Lab Protocol:*
مصدر فوتونات مفردة أو أزواج، مقسّم قابل للمعايرة، مسارات موجّهة، كواشف أحادية الفوتون. تُسجّل أعداد النبضات، معدلات الكشف، التزامنات، الفقد، كفاءة كل كاشف ومسار.

---

## 9. النتيجة والتوقعات | Result and Expectations
## Result | النتيجة

*النتيجة | Result:*
- *ثبت كاشتقاق | Proved as derivation:* الطيف — الفرعان — الانتقاء — التقليم — القطع — عكس `DNA`
- *ثبت كنموذج | Proved as model:* العينة قابلة للفحص — `p` و `η` معاملات قابلة للمعايرة — `P1-P4` قابلة للتكذيب
- *لم يثبت كقياس | Not proved as measurement:* لم ندع أننا قسنا في مختبر — الحلقة المفقودة هي القياس
- *لم يثبت كشمولية | Not proved as universality:* `∀R ∃W` ما زالت تنتظرنا

*معيار النجاح | Success Criterion:*
`P1 + P2 + P3 + P4` كلها تتحقق ضمن هامش القياس.

*معيار الفشل | Falsification Criterion:*
- إذا ظهرت `1→4` عبر `O` — سقط التقليم
- إذا لم تكن النسبة `1/√3` — سقط القطع
- إذا لم تختف `O` بدون `1` — سقط الفرع
- إذا لم ينخفض `q_max` مع `κ` — سقط النموذج

*If it fails — it falls. This is the challenge.*
*إذا فشل — سقط. هذا هو التحدي.*

---

## 10. الصور — من 1 إلى 8 | Images — From 1 to 8

![jst-tree1.png](jst-tree1.png)
_جست تري 1 | http://jst-tree1.png_

![jst-tree2.png](jst-tree2.png)
_جست تري 2 | http://jst-tree2.png_

![jst-tree3.png](jst-tree3.png)
_جست تري 3 | http://jst-tree3.png_

![jst-tree4.png](jst-tree4.png)
_جست تري 4 | http://jst-tree4.png_

![jst-tree5.png](jst-tree5.png)
_جست تري 5 | http://jst-tree5.png_

![jst-tree6.png](jst-tree6.png)
_جست تري 6 | http://jst-tree6.png_

![jst-tree7.png](jst-tree7.png)
_جست تري 7 | http://jst-tree7.png_

![jst-tree8.png](jst-tree8.png)
_جست تري 8 | http://jst-tree8.png_

---

## 11. الروابط الخمسة | Five Links

1. *Repo — v2.0.0 release repo link:*
   https://github.com/Jabri-web/Jabri_Checkout

2. *Release — v2.0.0 JST Tree Challenge release link:*
   https://github.com/Jabri-web/Jabri_Checkout/releases/tag/v2.0.0

3. *Zenodo — v2.0.0 tree challenge record:*
   https://zenodo.org/records/25156389

4. *DOI record — v2.0.0 challenge:*
   https://doi.org/10.5281/zenodo.25156389

5. *OpenAIRE record — v2.0.0 tree challenge:*
   https://explore.openaire.eu/search/result?pid=10.5281%2Fzenodo.25156389

---

## 12. من صنعاء للعالم | From Sana'a to the World

*العربي:*
من صنعاء — من ورقة مرسومة بيد — من `1` إلى `8` — من `940` إلى `990` — من `V940` إلى `V9.9.0` — إلى العالم.

*English:*
From Sana'a — from a hand-drawn paper — from `1` to `8` — from `940` to `990` — from `V940` to `V9.9.0` — to the world.

*A + B = U*
*A = الشجرة | Tree — B = القصة والنظرية | Story + Theory — U = الموقع | Site*

*https://jabri-com.vercel.app/*

*JST — Jabri Structural Theory — 🌳🔬🇾🇪🌍*

*التحدي مكتوب: فإن كان في قوس واحد خطأ — فليُظهروه.*
*The challenge is written: if there is one wrong bracket — show it.*

**هذا هو `README` كامل — لغتين مدمج — `README.md`:**
- **ابدأ بتعريف الشجرة — فرضياتها — نظرياتها — تنبؤاتها**
- **البرهان الرياضي — الاشتقاق الفيزيائي — النموذج الفيزيائي**
- **العينة والتجربة — النتيجة والتوقعات**
- **حمل الصور من `1` إلى `8` — `jst-tree1.png` إلى `jst-tree8.png`**
- **الروابط الخمسة — ومن صنعاء للعالم 🇾🇪🌍**

**انسخه باسم `README.md` — حطه بجانب الصور — وارفعه على `GitHub` 🌳**