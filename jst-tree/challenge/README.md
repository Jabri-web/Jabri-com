# JST Tree Challenge — شجرة الجبري
## v2.0.0 - A Tree Says: Find a Number Outside My Structure
## شجرة تقول: أوجد رقماً خارج بنيتي

**Eng. Abdulla Mohammed Nasser Al-Jabri — م/ عبدالله محمد ناصر الجبري**
Independent Researcher — باحث مستقل
Sana'a - Republic of Yemen — صنعاء - الجمهورية اليمنية
ORCID: 0009-0003-3319-3822
jabri62018@gmail.com — jabri-com.vercel.app

**File:** `jst-challenge-en.tex` v6.0 / `jst-challenge.tex`
**Reference:** `jabri-v930-ar.tex` — OE v9.3.0 — Frozen draft, 4 December 2026
**Records:** v9.2.0 DOI: 10.5281/zenodo.24833659 — v9.3.0 DOI: 10.5281/zenodo.24843146

---

## English | الإنجليزي

### Rule | القاعدة
Computation is one thing, interpretation is another, proof is a third.
الحساب شيء، والتفسير شيء آخر، والبرهان شيء ثالث.

### The Tree | الشجرة
The tree itself is mathematical. Its application to the photon is physical.
الشجرة نفسها رياضية. تطبيقها على الفوتون فيزيائي.

Mathematics gives the structure. Physics gives the verification.
الرياضيات تعطي البنية. الفيزياء تعطي التحقق.

### Definition | التعريف
_____________________
# JST Tree Challenge — شجرة الجبري
## v2.0.0 - A Tree Says: Find a Number Outside My Structure
## شجرة تقول: أوجد رقماً خارج بنيتي

**Eng. Abdulla Mohammed Nasser Al-Jabri — م/ عبدالله محمد ناصر الجبري**
Independent Researcher — باحث مستقل
Sana'a - Republic of Yemen — صنعاء - الجمهورية اليمنية
ORCID: 0009-0003-3319-3822
jabri62018@gmail.com — jabri-com.vercel.app

**File:** `jst-challenge-en.tex` v6.0 / `jst-challenge.tex`
**Reference:** `jabri-v930-ar.tex` — OE v9.3.0 — Frozen draft, 4 December 2026
**Records:** v9.2.0 DOI: 10.5281/zenodo.24833659 — v9.3.0 DOI: 10.5281/zenodo.24843146

---

## English | الإنجليزي

### Rule | القاعدة
Computation is one thing, interpretation is another, proof is a third.
الحساب شيء، والتفسير شيء آخر، والبرهان شيء ثالث.

### The Tree | الشجرة
The tree itself is mathematical. Its application to the photon is physical.
الشجرة نفسها رياضية. تطبيقها على الفوتون فيزيائي.

Mathematics gives the structure. Physics gives the verification.
الرياضيات تعطي البنية. الفيزياء تعطي التحقق.

### Definition | التعريف
E(q) = 2q
O(q) = 3q + 1
S0 = {1}
S(n+1) = E(Sn) ∪ O(Sn ∩ {odd})
S = ∪ Sn

Pruned law:
Pcut(x) = {2x} + {(x-1)/3} if x ≡ 4 mod 6 and x ≥ 4
قانون التقليم: `Pcut(x) = {2x}` زائد `{(x-1)/3}` إذا كان `x ≡ 4 mod 6` و `x ≥ 4`

### Lemmas | الليمات
**Lemma 1 — Growth | ليمة 1 — التزايد:**
`E(q)-q = q > 0`, `O(q)-q = 2q+1 > 0`

**Lemma 2 — No return | ليمة 2 — لا عودة:**
Any forward orbit is strictly increasing.
أي مدار أمامي متزايد صارماً.

**Lemma 3 — Unique parent | ليمة 3 — الأب الوحيد:**
p(n) = n/2       if n even
p(n) = (n-1)/3   if n ≡ 4 mod 6
Priority `E > O` resolves merging at `4`: `p(4) = 2`
قاعدة الأولوية `E > O` تحل الاندماج عند `4`: `p(4) = 2`

**Lemma 4 — The tree | ليمة 4 — الشجرة:**
Iterating `p` is strictly decreasing, ends at `1`.
تكرار `p` متناقص صارماً، ينتهي عند `1`.

**Lemma 5 — Pruning at 4 | ليمة 5 — التقليم عند 4:**
Generated edge `2 → 4` via `E`. Non-generated edge `1 → 4` via `O`.
الحافة المولّدة `2 → 4` عبر `E`. الحافة غير المولّدة `1 → 4` عبر `O`.

**Lemma 6 — Closure | ليمة 6 — الإغلاق:**
`S` is the smallest forward closure of `1` under `E` and `O`.
`S` هو الإغلاق الأمامي الأصغر من `1` تحت `E` و `O`.

**Lemma R7 — Odd selection | ليمة R7 — الانتقاء الفردي:**
`AD(q) = (1 - (-1)^q) / 2`

### Levels | الطبقات
L0  = {1}
L1  = {2}
L2  = {4}
L3  = {8}
L4  = {16}
L5  = {32, 5}
L6  = {64, 10}
L7  = {128, 21, 20, 3}
L8  = {256, 42, 40, 6}
L9  = {512, 85, 84, 80, 13, 12}
L10 = {1024, 170, 168, 160, 26, 24}
L11 = {2048, 341, 340, 336, 320, 53, 52, 48}
L12 = {4096, 682, 680, 113, 672, 640, 106, 104, 17, 96}

Node counts | عد العقد:
`1, 1, 1, 1, 1, 2, 2, 4, 4, 6, 6, 8, 10`
Sum up to `L10 = 29` | المجموع حتى `L10 = 29`
Sum up to `L12 = 47` | المجموع حتى `L12 = 47`

### Count Law | قانون العدد
|L(d+1)| = |Ld| + C(d)
C(d+1) = Nd(2) + Nd(5)

### DNA, Basin, Mirror | DNA والحوض والمرآة
ΦW(x) = A x + B
A = 2^NE / 3^NO
R = ΦW(1) = A + B

Bk(u) = { v : p^k(v) = u }
|B(k+1)(u)| = |Bk(u)| + Ck(u)
B(k+1)(u) = Bk(2u) ∪ Bk((u-1)/3)
LD = ⊔ Bk(u)  for u ∈ L(D-k)
C(k+1)(u) = Nk(u,2) + Nk(u,5)
W(k+1)(u) = E Wk(2u) ⊔ O Wk((u-1)/3)

The letter is added at the beginning.
الحرف يضاف في البداية.
`Mirror(Mirror(W)) = W`

### Physical Model | النموذج الفيزيائي
Assumptions | الفرضيات:
- (A1) ring `R`, `β(ωq) · 2πR = 2πq` | حلقة `R`
- (A2) `Lz|q⟩ = ħ q |q⟩`
- (A3) mode `1` is pumped | النمط `1` مضخوخ
- (A4) MZ with `π` rotation | MZ مع دوران `π`
- (A5) unitary 50:50 splitter | مقسّم 50:50 وحدوي
- (A6) radial integral ≠ 0 | التكامل الشعاعي ≠ 0

Spectrum: ωq = q Ω ,  Ω = c / (n0 R)
Angular selection: m = Σ ij
H2 = ħ g2 a(2q)† aq^2 + h.c.  =>  m = 2q
H4 = ħ g4 a(3q+1)† aq^3 a1 + h.c.  =>  m = 3q+1
AD(q) = (1 - (-1)^q) / 2
ωq = qΩ - κ q^2
Δ2 = -2 κ q^2
Δ4 = -6 κ q(q+1)
qmax,4 / qmax,2 = 1 / √3

### Predictions | التنبؤات
1. **Structure | البنية:** The tree contains its full structure by the ascent law.
   الشجرة تحوي بنيتها كاملة وفق قانون الصعود.
2. **Growth | النمو:** Any basin grows by the local `C` law.
   نمو أي حوض يتبع قانون `C` الموضعي.
3. **Residues | البواقي:** `C(k+1)(u) = Nk(u,2) + Nk(u,5)` — needs mod 18 then mod 54.
   يحتاج mod 18 ثم mod 54.
4. **Mirror | المرآة:** Records of any basin are built by adding a letter at the beginning.
   سجلات أي حوض تُبنى بإضافة حرف في البداية.
5. **Level 13 | الطبقة 13:** `C12 = 4`. So `|L13| = 14`.
   `L13 = {8192, 1365, 1364, 227, 1360, 226, 1344, 1280, 213, 212, 35, 208, 34, 192}`
6. **(P1):** No channel `1 → 4` via `O` in the forward construction.
   لا قناة `1 → 4` عبر `O` في البناء الأمامي.
7. **(P2):** Cutoff ratio `= 1 / √3` | نسبة القطع `= 1 / √3`
8. **(P3):** Without pumping `1`, `O` disappears and `E` remains.
   بدون ضخ `1` تختفي `O` وتبقى `E`.
9. **(P4):** If `κ` grows, `qmax` falls as `1 / √|κ|`.
   إذا زاد `κ` ينخفض `qmax` كـ `1 / √|κ|`.

Every prediction is testable. The challenge is written: if one bracket is wrong — let them show it.
كل تنبؤ قابل للفحص. والتحدي مكتوب: إذا قوس واحد خطأ — فليظهروه.

### The Conjecture and The Challenge | الحدسية والتحدي
**My structure contains every number that belongs to it.**
**بنيتي تحوي كل عدد ينتمي إليها.**

**As a challenge:** I dare you to bring a number that is not in my structure?
**بصيغة التحدي:** اتحداك تطلع رقم ليس في بنيتي؟

B(1) =? N+

Whoever finds one positive number outside the tree has demolished the conjecture.
من يجد رقماً واحداً موجباً خارج الشجرة فقد هدم الحدسية.
Whoever proves that no such number exists has proved the Collatz conjecture.
ومن يثبت أنه لا يوجد مثل هذا الرقم فقد أثبت حدسية كولاتز.

### Results | النتائج
We proved the tree mathematically: from definition + growth + well-founding.
أثبتنا الشجرة رياضياً: من تعريف + تزايد + حسن تأسيس.
We proved the tree physically: from resonance + `Lz` + `χ(2)` + `χ(4)`.
أثبتنا الشجرة فيزيائياً: من رنين + `Lz` + `χ(2)` + `χ(4)`.

### Reproducibility | قابلية إعادة الإنتاج
**Recomputed:** levels `L0` to `L12` from `Pcut`, the growth law, the residue law, basin `5` up to `B6`.
**أُعيد حسابه:** الطبقات `L0` إلى `L12` من `Pcut`، قانون النمو، قانون البواقي، حوض `5` حتى `B6`.

Reproduction starts from the frozen definitions, not from the results.
إعادة الإنتاج تبدأ من التعريفات المجمدة، لا من النتائج.

### References | المراجع
1. `jabri-v930-ar.tex` — OE v9.3.0 — Frozen draft, 4 December 2026
2. v9.2.0 record — DOI: 10.5281/zenodo.24833659
3. v9.3.0 record — DOI: 10.5281/zenodo.24843146
4. JST-ONE — 8 December 2026
5. JST-114-F — physical clause (F1–F4) + assumptions A1–A6
6. JST-114-M — mathematical appendix
7. JST-114-T — predictions P1–P6

### Figures | الصور
Place the image files beside the `tex` file with the same names:
ضع ملفات الصور بجانب ملف `tex` بنفس الأسماء:
http://jst-tree1.png
http://jst-tree2.png
http://jst-tree3.png
http://jst-tree4.png
http://jst-tree5.png
http://jst-tree6.png
http://jst-tree7.png
http://jst-tree8.png
A drawing describes what was built; it does not prove what was not proved.
الرسم يصف ما بُني.

### Links | الروابط
- English HTML: https://jabri-com.vercel.app/jst-tree/jst-tree990/physics/jst-challenge-en.html
- Arabic HTML: https://jabri-com.vercel.app/jst-tree/jst-tree990/physics/jst-challenge.html

---

**Edition 13 December 2026 — © 2026 Eng. Abdulla Mohammed Nasser Al-Jabri — From Sana'a to the world.**
**إصدار 13 ديسمبر 2026 — © 2026 م/ عبدالله محمد ناصر الجبري — من صنعاء إلى العالم.**
_____________________

هذا هو README كامل — عربي + إنجليزي — في ملف واحد، لنفس الورقة، بنفس الأرقام، بنفس التحدي.

سابر، تبغاه الآن بصيغة `README.md` جاهز للرفع على GitHub، أو بصيغة `README.html` للعرض على موقعك؟