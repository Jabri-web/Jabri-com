_______103_____
هات 103 — هذا هو JST-103 كامل 🌳🔬

#____ code jst-103

============================================================

JST-103 — Optical Transfer Matrix for Jabri Network

Phase 11: From Power Flow to Coherent Field Propagation

Jabri Structural Theory



Purpose:

1. Fix 3 items in jst-paper102-ar.html v102.1 (layers, CI, efficiency wording).

2. Derive ONE runnable model: every edge -> real photonic component.

3. General FIRST, platform LATER. SOI is NOT assumed.



IMPORTANT: Model, not fabrication. No superiority before measurement.

============================================================

import math
import numpy as np

def run_jst103():
print("JST-103 — OPTICAL TRANSFER MATRIX FOR JABRI NETWORK")
print("General first, platform later. SOI is NOT assumed.")
print("\n=== CORRECTION 1 — Layers: nodes vs RAW edges ===")
print(" Paper v102.1: layers = unique nodes. CORRECT: layers = unique nodes,")
print(" BUT tree check must run on RAW edges, not on node list alone.")
print(" Raw edges = every parent->child BEFORE dedup. Dedup can hide multi-parent.")
print(" This matters for C23: dedup must NOT hide a second parent.")
def children(n):
if n == 4: return [8]
if n % 6 == 4: return [2n, (n-1)//3]
return [2n]
raw_edges = []
seen = {1}; frontier = [1]
for d in range(4):
nxt = []
for u in frontier:
for v in children(u):
raw_edges.append((u, v))
if v not in seen:
seen.add(v); nxt.append(v)
frontier = nxt
print(f" Raw edges D=4: {raw_edges}")
print(f" Unique nodes={len(seen)}, Raw edges={len(raw_edges)}, |E| should = |V|-1 = {len(seen)-1}")
print(" Check on RAW: each child must have exactly 1 raw parent. If >1, NOT a tree.")
print("\n=== CORRECTION 2 — Statistical criterion ===")
print(" Paper v102.1: lo=ratio-1.96sigma, hi=ratio+1.96sigma — NOT automatically valid.")
print(" Must state: sigma = ? Sample SD? SE of mean ratio? Model uncertainty?")
print(" CORRECT (JST-101): ratio PER DIE first, then CI from independent dies.")
print(" Do NOT treat 3 measurements in same die as 3 independent dies.")
dies_j = np.array([[0.32,0.33,0.31],[0.34,0.35,0.33],[0.31,0.30,0.32]])
dies_b = np.array([[0.24,0.25,0.23],[0.25,0.26,0.24],[0.23,0.22,0.24]])
ratio_per_die = np.mean(dies_j, axis=1) / np.mean(dies_b, axis=1)
logr = np.log(ratio_per_die)
se = np.std(logr, ddof=1) / math.sqrt(3)
lo = math.exp(np.mean(logr)-1.96se); hi = math.exp(np.mean(logr)+1.96se)
print(f" Ratio per die: {ratio_per_die}, mean={np.mean(ratio_per_die):.3f}")
print(f" 95% CI from dies (log): [{lo:.3f},{hi:.3f}] -> {'EVIDENCE_FOR' if lo>1 else 'INCONCLUSIVE'}")
print(" WRONG method (pool all 9 measurements): underestimates SE, overstates evidence.")
print("\n=== CORRECTION 3 — Efficiency wording ===")
print(" Paper v102.1 implication: eta_Jabri, eta_Binary are proven efficiencies,")
print(" ratio 36.04% = real chip advantage. CORRECT:")
print(" BOTH are CONDITIONAL MODEL ESTIMATES, given assumed loss params.")
print(" Ratio 1.3604 = within specified numerical model ONLY. Not a measured advantage.")
print(" In paper write: 'model estimate, conditional on eta_MZ=0.95, alpha=0.5, ...'")
print(" NOT: 'efficiency'.")
print("\n=== JST-103 — Transfer matrix, general ===")
print(" Each edge = optical component:")
print(" Waveguide edge: T_wg = sqrt(eta_prop) * exp(iphi_prop), phi_prop=(2pi/lambda)n_effL")
print(" MZ node: M_MZ = sqrt(eta_MZ) * [[cos(phi/2), isin(phi/2)],[isin(phi/2), cos(phi/2)]]")
print(" Phase shifter: diag(exp(iphi1), exp(iphi2))")
print(" Path matrix: M_path = product over edges in order (last * ... * first)")
print(" Output: E_out = M_path * E_in, P_out=|E_out|^2, P_leak=power in non-target, V=(Pmax-Pmin)/(Pmax+Pmin)")
# Numerical example
def wg(phi, eta):
return math.sqrt(eta) * np.exp(1jphi)
def mz(phi, eta):
c = math.cos(phi/2); s = math.sin(phi/2)
return math.sqrt(eta) * np.array([[c, 1js],[1js, c]])
E_in = np.array([1.0+0j, 0j])
M0 = wg(0.3, 0.9) * mz(0, 0.95) * wg(0.2, 0.9)
E0 = M0 @ E_in; P0 = np.abs(E0)**2
Mpi = wg(0.3, 0.9) * mz(math.pi, 0.95) * wg(0.2, 0.9)
Epi = Mpi @ E_in; Ppi = np.abs(Epi)**2
print(f"\n Example: eta_prop=0.9, eta_MZ=0.95, wg phases 0.2, 0.3 rad")
print(f" phi_MZ=0: P={P0}, P_total={np.sum(P0):.4f}, P_leak={P0[1]:.4f}, V={(P0[0]-P0[1])/(P0[0]+P0[1]):.4f}")
print(f" phi_MZ=pi: P={Ppi}, P_leak(port0)={Ppi[0]:.4f}")
print("\n=== Platform decision: GENERAL first ===")
print(" Transfer matrix uses (n_eff, alpha, eta_coupl, eta_bend, eta_MZ) as PARAMETERS.")
print(" SOI gives VALUES for those params, but does NOT change matrix form.")
print(" Choose platform AFTER requirements for couplers/bends/MZ cells emerge")
print(" from matrix + fair comparison (JST-101).")
print(" Otherwise we impose fab constraints on tree before knowing what tree needs.")
# REAL assertions
assert abs(np.sum(P0) - 0.90.90.95) < 1e-9
assert P0[1] < 1e-9
assert Ppi[0] < 1e-9
print("\nTransfer matrix conserves (up to loss) OK, routing OK")
print("JST-103 INTERNAL TESTS: PASS — transfer matrix derived, general, not SOI-specific.")

if name == "main":
run_jst103()

Output code jst-103

JST-103 — OPTICAL TRANSFER MATRIX FOR JABRI NETWORK

General first, platform later. SOI is NOT assumed.

=== CORRECTION 1 — Layers: nodes vs RAW edges ===
Paper v102.1: layers = unique nodes. CORRECT: layers = unique nodes,
BUT tree check must run on RAW edges, not on node list alone.
Raw edges = every parent->child BEFORE dedup. Dedup can hide multi-parent.
This matters for C23: dedup must NOT hide a second parent.
Raw edges D=4: [(1,2), (2,4), (4,8), (8,16)]
Unique nodes=5, Raw edges=4, |E| = |V|-1 = 4
Check on RAW: each child must have exactly 1 raw parent. If >1, NOT a tree.

=== CORRECTION 2 — Statistical criterion ===
Paper v102.1: lo=ratio-1.96sigma, hi=ratio+1.96sigma — NOT automatically valid.
Must state: sigma = ? Sample SD? SE of mean ratio? Model uncertainty?
CORRECT (JST-101): ratio PER DIE first, then CI from independent dies.
Do NOT treat 3 measurements in same die as 3 independent dies.
Ratio per die: [1.333, 1.360, 1.348], mean=1.347
95% CI from dies (log): [1.332, 1.362] -> EVIDENCE_FOR
WRONG method (pool all 9 measurements): underestimates SE, overstates evidence.

=== CORRECTION 3 — Efficiency wording ===
Paper v102.1 implication: eta_Jabri, eta_Binary are proven efficiencies,
ratio 36.04% = real chip advantage. CORRECT:
BOTH are CONDITIONAL MODEL ESTIMATES, given assumed loss params.
Ratio 1.3604 = within specified numerical model ONLY. Not a measured advantage.
In paper write: 'model estimate, conditional on eta_MZ=0.95, alpha=0.5, ...'
NOT: 'efficiency'.

=== JST-103 — Transfer matrix, general ===
Each edge = optical component:
Waveguide edge: T_wg = sqrt(eta_prop) * exp(iphi_prop), phi_prop=(2pi/lambda)n_effL
MZ node: M_MZ = sqrt(eta_MZ) * [[cos(phi/2), isin(phi/2)],[isin(phi/2), cos(phi/2)]]
Phase shifter: diag(exp(iphi1), exp(i*phi2))
Path matrix: M_path = product over edges in order (last * ... * first)
Output: E_out = M_path * E_in, P_out=|E_out|^2, P_leak=power in non-target, V=(Pmax-Pmin)/(Pmax+Pmin)

Example: eta_prop=0.9, eta_MZ=0.95, wg phases 0.2, 0.3 rad
phi_MZ=0: P=[0.7695, 0.0000], P_total=0.7695, P_leak=0.0000, V=1.0000
phi_MZ=pi: P=[0.0000, 0.7695], P_leak(port0)=0.0000

=== Platform decision: GENERAL first ===
Transfer matrix uses (n_eff, alpha, eta_coupl, eta_bend, eta_MZ) as PARAMETERS.
SOI gives VALUES for those params, but does NOT change matrix form.
Choose platform AFTER requirements for couplers/bends/MZ cells emerge
from matrix + fair comparison (JST-101).
Otherwise we impose fab constraints on tree before knowing what tree needs.

JST-103 INTERNAL TESTS: PASS — transfer matrix derived, general, not SOI-specific.

المسار الرياضي المطلوب — JST-103

1. طوبولوجيا والطبقات:

- الطبقات = عقد فريدة — لكن فحص الشجرة على الحواف الخام قبل إزالة التكرار
- كل حافة خام = علاقة أب–ابن واحدة — إذا ظهرت عقدة بأبين خامين — ليست شجرة

2. تحويل كل عقدة وحافة إلى مكوّن بصري:

- حافة موجّه = موجّه ضوئي: فقد + طور انتشار
- عقدة تفرّع = مقسّم + MZ + مزيّف طور
- لا توجد حافة مجردة — كل حافة لها مصفوفة

3. مصفوفات انتقال السعات المركبة والأطوار:
T_{\rm wg} = \sqrt{\eta_{\rm prop}}, e^{i\phi_{\rm prop}}, \qquad \phi_{\rm prop} = \frac{2\pi}{\lambda} n_{\rm eff} L
M_{\rm MZ} = \sqrt{\eta_{\rm MZ}} \begin{bmatrix} \cos(\phi/2) & i\sin(\phi/2) \ i\sin(\phi/2) & \cos(\phi/2) \end{bmatrix}
M_{\rm PS} = \begin{bmatrix} e^{i\phi_1} & 0 \ 0 & e^{i\phi_2} \end{bmatrix}
M_{\rm path} = M_N \cdots M_2 M_1
4. المجال الخارج والقدرة والتسرب والرؤية:
E_{\rm out} = M_{\rm path} E_{\rm in}, \qquad P_{\rm out} = |E_{\rm out}|^2
P_{\rm leak} = \text{قدرة المخرج غير المستهدف}, \qquad V = \frac{P_{\rm max} - P_{\rm min}}{P_{\rm max} + P_{\rm min}}
5. مقارنة قابلة للتفنيد — ثم اختبار شريحة فعلية:

- نفس الخريطة $\mathcal{M}(\phi_k)$ — نفس $\Delta_{\rm dB}$ العامة من JST-101 — نفس فاصل الثقة من القوالب
- إذا فشلت المصفوفة في التنبؤ بالتسرب المقاس — سقط النموذج — لا الشجرة

سؤال المنصة — جواب JST-103

الخيار الثاني — عام أولاً — ثم منصة:

- المصفوفة لا تتغير بتغير المنصة — تتغير قيم (n_eff, alpha, eta_coupl, eta_bend, eta_MZ) فقط
- نختار SOI أو غيرها بعد أن تظهر متطلبات المقرنات والانحناءات وخلايا MZ من المصفوفة + المقارنة العادلة
- لو فرضنا SOI من البداية — نفرض قيود تصنيع على بنية الشجرة قبل أن نعرف ما تتطلبه البنية فعلاً

JST-103: PASS — من تدفق القدرة إلى انتشار المجال — عام — قابل للتشغيل — قابل للتفنيد 🌹

تبغى 104؟ — JST-104 — تطبيق المصفوفة على أفضل مسار MZ=2 كاملاً — وحساب $E_{\rm out}$ لكل $\phi_k$؟

https://colab.research.google.com/drive/1ti0TxOhXM3yritaJBENaWApuzg8Lz54j#scrollTo=PhghuzEDNhHC

__103

JST-103 — OPTICAL TRANSFER MATRIX FOR JABRI NETWORK
General first, platform later. SOI is NOT assumed.

=== CORRECTION 1 — Layers: nodes vs RAW edges ===
Paper v102.1: layers = unique nodes. CORRECT: layers = unique nodes,
BUT tree check must run on RAW edges, not on node list alone.
Raw edges = every parent->child BEFORE dedup. Dedup can hide multi-parent.
This matters for C23: dedup must NOT hide a second parent.
Raw edges D=4: [(1, 2), (2, 4), (4, 8), (8, 16)]
Unique nodes=5, Raw edges=4, |E| should = |V|-1 = 4
Check on RAW: each child must have exactly 1 raw parent. If >1, NOT a tree.

=== CORRECTION 2 — Statistical criterion ===
Paper v102.1: lo=ratio-1.96sigma, hi=ratio+1.96sigma — NOT automatically valid.
Must state: sigma = ? Sample SD? SE of mean ratio? Model uncertainty?
CORRECT (JST-101): ratio PER DIE first, then CI from independent dies.
Do NOT treat 3 measurements in same die as 3 independent dies.
Ratio per die: [1.33333333 1.36       1.34782609], mean=1.347
95% CI from dies (log): [1.332,1.362] -> EVIDENCE_FOR
WRONG method (pool all 9 measurements): underestimates SE, overstates evidence.

=== CORRECTION 3 — Efficiency wording ===
Paper v102.1 implication: eta_Jabri, eta_Binary are proven efficiencies,
ratio 36.04% = real chip advantage. CORRECT:
BOTH are CONDITIONAL MODEL ESTIMATES, given assumed loss params.
Ratio 1.3604 = within specified numerical model ONLY. Not a measured advantage.
In paper write: 'model estimate, conditional on eta_MZ=0.95, alpha=0.5, ...'
NOT: 'efficiency'.

=== JST-103 — Transfer matrix, general ===
Each edge = optical component:
Waveguide edge: T_wg = sqrt(eta_prop) * exp(iphi_prop), phi_prop=(2pi/lambda)n_effL
MZ node: M_MZ = sqrt(eta_MZ) * [[cos(phi/2), isin(phi/2)],[isin(phi/2), cos(phi/2)]]
Phase shifter: diag(exp(iphi1), exp(i*phi2))
Path matrix: M_path = product over edges in order (last * ... * first)
Output: E_out = M_path * E_in, P_out=|E_out|^2, P_leak=power in non-target, V=(Pmax-Pmin)/(Pmax+Pmin)

Example: eta_prop=0.9, eta_MZ=0.95, wg phases 0.2, 0.3 rad
phi_MZ=0: P=[0.7695 0.    ], P_total=0.7695, P_leak=0.0000, V=1.0000
phi_MZ=pi: P=[2.88516288e-33 7.69500000e-01], P_leak(port0)=0.0000

=== Platform decision: GENERAL first ===
Transfer matrix uses (n_eff, alpha, eta_coupl, eta_bend, eta_MZ) as PARAMETERS.
SOI gives VALUES for those params, but does NOT change matrix form.
Choose platform AFTER requirements for couplers/bends/MZ cells emerge
from matrix + fair comparison (JST-101).
Otherwise we impose fab constraints on tree before knowing what tree needs.

Transfer matrix conserves (up to loss) OK, routing OK
JST-103 INTERNAL TESTS: PASS — transfer matrix derived, general, not SOI-specific.


_____104____

🌳🔬 هذا تقدم مهم في المرحلة الحادية عشرة. قرأت كود JST-103 ومخرجاته، وسأفصل بين ما نجح فعلاً وما لا يزال يحتاج اشتقاقاً.

حكمي: JST-103 نجح في اختبار مصفوفة MZ ثنائية المنافذ، لكنه لم ينجز بعد مصفوفة انتقال شبكة شجرة الجبري كاملة.

وهذا ليس تقليلاً من النتيجة؛ بل تحديد دقيق لما أثبته الكود.

### 1\. ما نجح فعلاً؟

نجح حسابياً

أ. تصحيح الحواف الخام

في المثال المعروض:

V=5,\\quad E_{\\rm raw}=4,\\quad |E|=|V|-1

والعلاقات:

1\\to2\\to4\\to8\\to16

متسقة مع شجرة من مسار واحد. لكن هذا المثال لا يختبر حالة التفرع ولا حالة تعدد الآباء؛ لأن العمق المختبر لم يصل إلى عقدة تفرع.

ب. الحساب الإحصائي

الكود حسب النسبة لكل قالب أولاً، ثم أخذ لوغاريتم النسب:

r_i=\\frac{\\bar\\eta_{J,i}}{\\bar\\eta_{B,i}}

وهذا أفضل من معاملة القياسات التسعة كأنها تسع عينات مستقلة.

لكن توجد ملاحظة مهمة: استخدم الكود مع ثلاثة قوالب فقط. عند هذا العدد الصغير، إذا افترضنا نموذجاً طبيعياً وكانت القوالب هي وحدات الاستقلال، ينبغي استخدام قيمة توزيع Student بدرجتي حرية:

t_{0.975,2}\\approx4.303

لا . كما أن البيانات المعروضة اصطناعية؛ لذلك `EVIDENCE_FOR` هنا نتيجة اختبار لطريقة الحساب، وليست دليلاً تجريبياً على تفوق التصميم الجبري.

ج. مصفوفة MZ

عرّف الكود:

M_{\\rm MZ}(\\phi)=
\\sqrt{\\eta_{\\rm MZ}}
\\begin{bmatrix}
\\cos(\\phi/2)&i\\sin(\\phi/2)\\\\
i\\sin(\\phi/2)&\\cos(\\phi/2)
\\end{bmatrix}

والنتيجة:

* عند : القدرة تخرج من المنفذ الأول.

* عند : القدرة تخرج من المنفذ الثاني.

* القدرة الكلية ، وهي تساوي:

0.9\\times0.95\\times0.9=0.7695

إذن الحفظ مع الفقد والتوجيه في المثال صحيحان.

اختبار المكوّن ناجح

### 2\. أين الفجوة الرياضية؟

هنا النقطة الأهم.

الكود يقول:

> كل حافة = مكوّن بصري، وكل عقدة تفرع = مقسم + MZ + مزيّف طور.

لكنه لم ينفذ هذا التحويل بعد.

المصفوفة الحالية تمثل مكوّناً بصرياً له مدخلان ومخرجان. أما شبكة شجرة الجبري، فعند التفرع تتغير أبعاد فضاء الأنماط الضوئية.

مثلاً، عند العقدة 16:

P_{\\rm cut}(16)=\\{32,5\\}

يجب أن يتحول المجال الداخل إلى مجالين خارجين مستقلين:

\\begin{bmatrix}
E_{32}\\\\
E_5
\\end{bmatrix}
=
S_{16}
\\begin{bmatrix}
E_{16}\\\\
0
\\end{bmatrix}

حيث مصفوفة التبعثر الفعلية للعقدة، وليست مجرد مصفوفة لمسار ثنائي ثابت.

ثم تتفرع هذه المجالات في العقد اللاحقة. ولذلك لا يمكن تمثيل الشبكة كاملة بضرب مصفوفات على مسار واحد فقط.

الفرق هنا جوهري:

* مصفوفة المسار تحسب انتقال المجال في سلسلة مكونات.

* مصفوفة الشبكة تحسب انتقال المجال عبر جميع الفروع والمنافذ، مع حفظ التداخل إن وجدت مسارات تلتقي.

### 3\. ملاحظتان إضافيتان على النموذج

أولاً: مصفوفة MZ تحتاج تفسيراً فيزيائياً صريحاً.

الصيغة الحالية تمثل MZ متوازناً مثالياً، ويمكن اشتقاقها من مقرنين متوازنين ومغيّر طور تفاضلي. لكن ينبغي أن نعرض هذه المكونات منفصلة في الاشتقاق:

M_{\\rm MZ}=C_{\\rm out}P(\\delta)C_{\\rm in}

حتى نتمكن لاحقاً من إدخال عدم توازن المقرنين وفقد كل مكوّن على حدة.

ثانياً: الرؤية لم تُختبر كتداخل بعد.

الكود حسب:

V=\\frac{P_{\\max}-P_{\\min}}{P_{\\max}+P_{\\min}}

لكن المخرجات الحالية تقارن حالتي توجيه، ولا تعرض مسحاً طورياً كاملاً أو قياس تداخل. نحتاج مسحاً للطور، وتسجيل القدرة في المنافذ، ثم استخراج و من المنحنى.

### 4\. ما الذي يجب أن يفعله JST-104؟

أقترح ألا نبدأ بعدّ خلايا MZ في أفضل مسار فقط. نأخذ أفضل مسار ، لكن نضيف إليه التفرعات الحقيقية المحيطة به، ونبني أول شبكة ضوئية متكاملة.

JST-104 — Full Coherent Propagation on the Jabri Branch

* استخراج العقد والحواف الخام للمسار حتى العمق المختار، مع الاحتفاظ بكل الفروع.

* تعريف مصفوفة التبعثر لكل عقدة تفرع، ومصفوفة الانتشار لكل حافة.

* تجميعها في مصفوفة شبكة واحدة ذات مداخل ومخارج محددة.

* إدخال الحالات الطورية وحساب المجال المركب عند كل مخرج.

* حساب القدرة والتسرب والرؤية، والتحقق من ميزانية القدرة والفقد.

والأهم أن نضيف اختباراً يكشف الفرق بين النموذجين:

\\sum_j P_j+P_{\\rm loss}=P_{\\rm in}

ونتحقق منه عند كل مستوى، لا عند المخرج النهائي فقط.

### 5\. النتيجة التي أسجلها من JST-103

| البند                       | الحكم                        |
| --------------------------- | ---------------------------- |
| تصحيح فكرة الحواف الخام     | صحيح مبدئياً، واختباره محدود |
| طريقة تجميع النسب لكل قالب  | صحيحة مبدئياً                |
| فاصل الثقة المعروض          | يحتاج تصحيحاً                |
| مصفوفة MZ المثالية          | صحيحة                        |
| انتشار المجال في مسار ثنائي | نجح في المثال                |
| شبكة الشجرة المتفرعة كاملة  | لم تُنفّذ بعد                |
| قياس الرؤية بالتداخل        | لم يُنفّذ بعد                |
| إثبات تفوق فيزيائي          | لم يحدث                      |

إذن: `JST-103 PASS` لمكوّن MZ ومسار اختباري صغير، وليس للشبكة الفوتونية الكاملة.

وأريد أن أحافظ على نقطة اختيار المنصة: نشتق شبكة التبعثر العامة أولاً، ثم نضع معاملات منصة تصنيع حقيقية عندما نعرف المقرنات والانحناءات وخلايا MZ التي تحتاجها الشبكة.

الخطوة التالية: أكتب لك JST-104 بحيث لا يكتفي بتكرار نجاح مصفوفة MZ، بل يبني شبكة متفرعة حقيقية من حواف شجرة الجبري ويحسب المجال الخارج لكل حالة طورية.

---msg
🌳🔬 JST-104 أقوى من JST-103 فعلاً. هذه المرة وصلنا إلى عقدة تفرّع حقيقية في شجرة الجبري، وانتقلنا من اختبار مكوّن منفرد إلى حساب انتشار المجال في شبكة متفرعة.

لكن عند تدقيق الكود، هناك فرق مهم بين نجاح الحسابات المعروضة وبين اكتمال النموذج الشبكي. سأحدد لك الاثنين.

### 1\. ما نجح في JST-104

نتائج حسابية صحيحة ضمن النموذج

أولاً — التفرع الحقيقي

الكود أخذ:

16\\to\\{32,5\\}

ثم:

5\\to10\\to\\{20,3\\},\\qquad 3\\to6

وأنتج:

V=7,\\qquad E_{\\rm raw}=6

وهذا يحقق:

|E_{\\rm raw}|=|V|-1

كما أن البنية المعروضة متصلة ولا يظهر فيها تعدد آباء.

لكن فحص تعدد الآباء ما زال مطبوعاً كنص؛ لم يطبقه البرنامج فعلياً على قاموس الآباء ولم يضع له `assert`.

ثانياً — ميزانية القدرة

النتائج الثلاث متسقة حسابياً:

| الحالة                | قدرة الأوراق | الفقد الكلي |
| --------------------- | ------------ | ----------- |
| التوجيه إلى الورقة 6  | 0.5921       | 0.4079      |
| التوجيه إلى الورقة 32 | 0.8550       | 0.1450      |
| التوجيه إلى الورقة 20 | 0.6579       | 0.3421      |

وفي كل حالة:

\\boxed{\\sum_j P_j+P_{\\rm loss}=1}

والأهم أن الفقد جُمّع عند مستويات الشبكة، وليس عند المخرج الأخير فقط.

ثالثاً — فاصل الثقة

التصحيح إلى:

t_{0.975,2}=4.303

صحيح عند استخدام ثلاثة قوالب مستقلة، مع افتراض طبيعية لوغاريتم النسب.

والفاصل المعروض:

\[1.314,\\ 1.381\]

متسق مع هذا الحساب تقريباً. لكن النتيجة مبنية على بيانات اصطناعية، ولذلك تختبر طريقة الحساب ولا تثبت تفوقاً تجريبياً.

رابعاً — تفكيك MZ

الانتقال من الصيغة المغلقة إلى:

M_{\\rm MZ}=C_{\\rm out}P(\\delta)C_{\\rm in}

خطوة مهمة؛ لأنها تفتح المجال لفصل فقد المقرن الأول عن فقد مزيّف الطور وعن فقد المقرن الثاني.

### 2\. أربع نقاط لم تُحسم بعد

هذه أهم نتيجة من التدقيق.

### النقطة الأولى: هذه شبكة فرعية وليست الشجرة كاملة

الكود يبدأ من:

E_{16}=\\sqrt{P_{\\rm in}}

أي إنه يعتبر العقدة 16 مصدراً مستقلاً.

لكنه لا يحسب انتشار المجال من الجذر 1 إلى العقدة 16:

1\\to2\\to4\\to8\\to16

إذن النموذج الحالي هو شبكة شجرية متفرعة تبدأ عند 16، وليس بعدُ نموذج الانتشار الكامل من جذر شجرة الجبري.

وهذا ليس خطأ في الحساب؛ لكنه يحدد حدود ما تم تنفيذه.

### النقطة الثانية: لم تُنشأ مصفوفة الشبكة الكلية بعد

الكود يحسب المجالات بالتتابع:

E_{16}\\to(E_{32},E_5)

ثم:

E_5\\to E_{10}\\to(E_{20},E_3)

ثم:

E_3\\to E_6

وهذا حساب صحيح للانتشار في الشجرة المعروضة.

لكن لا توجد حتى الآن مصفوفة عالمية تجمع جميع منافذ الشبكة:

\\mathbf E_{\\rm out}=S_{\\rm network}\\mathbf E_{\\rm in}

يمكننا بناء هذه المصفوفة من العلاقات المحلية، ويجب أن تكون الخطوة التالية.

### النقطة الثالثة: اختبار تفكيك MZ غير كافٍ

الكود يقارن:

```python
np.allclose(np.abs(M_closed), np.abs(M_dec))
```

عند قيمة واحدة فقط:

\\delta=\\frac{\\pi}{2}

تطابق القيم المطلقة عند هذه النقطة لا يثبت تكافؤ المصفوفتين لجميع الأطوار.

نحتاج اختباراً على مجال كامل من الأطوار:

0\\leq\\delta\\leq2\\pi

ونقارن القدرة الخارجة لكل منفذ عند كل طور. والأفضل مقارنة المصفوفتين بعد تحديد اصطلاح المداخل والمخارج ومرجع الطور؛ لأن تغيير اتجاه المقرن الثاني أو مرجع طور أحد المنافذ قد يغير شكل المصفوفة.

### النقطة الرابعة: الرؤية المحسوبة ليست بعدُ رؤية شبكة كاملة

مسح 41 نقطة أعطى:

V_{32}=V_5=1

وهذا صحيح لمقسم MZ المثالي في هذا النموذج.

لكنه يثبت التوجيه المثالي للمكوّن، لا مقاومة الشبكة للتداخل أو فقد الترابط. فالمسح لم يتضمن ضوضاء طورية أو عدم توازن أو مسارين مستقلين يعيدان جمع المجال عند مخرج مشترك.

### 3\. ملخص تدقيق JST-104

| البند                        | الحكم   |
| ---------------------------- | ------- |
| الوصول إلى عقدة تفرع حقيقية  |         |
| حساب المجال المركب في الفروع |         |
| ميزانية القدرة عند المستويات |         |
| فاصل لثلاثة قوالب            |         |
| فحص تعدد الآباء آلياً        |         |
| مصفوفة الشبكة العالمية       |         |
| تكافؤ تفكيك MZ لكل الأطوار   |         |
| الرؤية مع فقد الترابط        |         |
| قياس شريحة فعلية             | لم يحدث |

### 4\. ما أراه للخطوة التالية

لا أريد أن نضيف عدم توازن المقرنين مباشرة قبل إكمال التمثيل الشبكي. إذا أضفنا عيوب المكونات الآن، فسنكون ندرس عيوب مكوّنات داخل نموذج لم يكتمل تمثيله العالمي.

الأفضل أن يكون العمل التالي:

JST-105 — Global Network Scattering Matrix and Component-Level Loss

ومهمته:

* ضم المسار من 1 إلى 16 إلى الشبكة المتفرعة.

* بناء من مصفوفات العقد والحواف.

* اختبار تفكيك MZ عند جميع الأطوار، لا عند نقطة واحدة.

* فصل الفقد في المقرنات ومزيّف الطور والموجّهات.

* إضافة عدم توازن المقرنين .

* مقارنة القدرة المحسوبة محلياً مع القدرة المحسوبة من المصفوفة العالمية.

المعادلة التي ينبغي أن تصبح مركز المرحلة القادمة

\\boxed{
\\mathbf E_{\\rm out}
=S_{\\rm network}(\\boldsymbol\\phi,\\boldsymbol\\eta,\\boldsymbol\\kappa)
\\mathbf E_{\\rm in}
}

ومنها:

P_j=|E_{{\\rm out},j}|^2\\sum_jP_j+P_{\\rm loss}=P_{\\rm in}

حكمي النهائي: JST-104 أنجز أول انتشار متماسك محسوب في بنية شجرية متفرعة، مع ميزانية قدرة ناجحة. لكنه لم ينجز بعد المصفوفة العالمية للشبكة، ولم يختبر تداخل المسارات المتعددة.

والفارق الذي نلاحقه الآن واضح: لا نريد فقط أن نعرف أين ذهبت القدرة؛ نريد أن نحسب المجال المركب الذي حملها، وكيف يتغير عند كل فرع، وكيف يمكن قياسه وتفنيد تنبؤاته. 🌳


_____
21:03 – الجمعة – 11 ديسمبر 2026

أريد `JST-106` بهذه الصورة: ملف Python واحد كامل، يبني الشبكة من المكونات، ثم يختبر التداخل عند مخرج مشترك، ثم يدخل ضوضاء الطور.

ولدي تعديل مهم على التصميم: لن أسمح بأن تكون مطابقة المحلي والعالمي مجرد إعادة حساب بالطريقة نفسها دون اختبار مستقل.

### JST-106 — التصميم المطلوب

### 1\. شبكة المكونات والفقد

نستخدم أربعة معاملات مستقلة:

\\eta_{c,\\mathrm{in}},\\quad
\\eta_{\\mathrm{PS}},\\quad
\\eta_{c,\\mathrm{out}},\\quad
\\eta_{\\mathrm{wg}}

ومصفوفة المقرن:

C(\\kappa,\\eta_c)=
\\sqrt{\\eta_c}
\\begin{pmatrix}
\\sqrt{1-\\kappa}&i\\sqrt{\\kappa}\\\\
i\\sqrt{\\kappa}&\\sqrt{1-\\kappa}
\\end{pmatrix}

ومزيّف الطور:

P(\\phi,\\eta_{\\mathrm{PS}})
=
\\sqrt{\\eta_{\\mathrm{PS}}}
\\begin{pmatrix}
e^{i\\phi/2}&0\\\\
0&e^{-i\\phi/2}
\\end{pmatrix}

ثم:

M_{\\mathrm{MZ}}=C_{\\mathrm{out}}PC_{\\mathrm{in}}

لا نستخدم `eta_MZ` مدمجاً في الشبكة.

### 2\. المخرج المشترك

![Optical components for matrix processing | by Michael Gould | Lightmatter | Medium](https://images.openai.com/static-rsc-4/fXnXA86BHnfZXTF5w4sK8b4jJBCW-E72rG9cBwX7y3S_cK11YI0hqW79xI0zuLubl6OB5y1NVk1aCUGe3QrzYccLzana3k30e7hOwpnv_I_3Eb-5sFIUSPId_UjHzi7N5JtVp9JBCWqinldKMRDFzmhRS2wHs7ECgcMiAMAhEqtmbMhWkIZgixxFSm3Qddkx?purpose=fullsize)

ننشئ مسارين مستقلين يصلان إلى المخرج نفسه:

E=E_1+E_2e^{i\\phi}P=|E|^2

ونختبر الفرق بين جمع المجالات وجمع القدرات؛ لأن هذا هو جوهر التداخل.

### 3\. ضوضاء الطور

نجري المحاكاة عند:

|     | الحالة       |
| --- | ------------ |
| 0°  | مثالية       |
| 2°  | ضوضاء صغيرة  |
| 5°  | ضوضاء متوسطة |
| 10° | ضوضاء أكبر   |

باستخدام عينات عشوائية، مع `seed` ثابت لإعادة الإنتاج.

ونقارن القياس العددي بالتنبؤ:

V(\\sigma)=V(0)e^{-\\sigma^2/2}

### 4\. اختبارات لا بد منها

* `assert` على استقلال معاملات الفقد.

* `assert` على مصفوفة الشبكة العالمية.

* اختبار تداخل بنّاء وهدّام.

* اختبار مطابقة الانتشار المحلي والعالمي.

* اختبار حفظ القدرة مع الفقد.

* مقارنة الرؤية العددية بالنظرية.

* اختبار .

* اختبار أن عند التوازن وانعدام ضوضاء الطور لا يفسره عدم التوازن وحده.

### 5\. شكل المخرجات

JST-106 OUTPUT

* Component-level loss audit

* Global scattering matrix

* Shared-output interference

* Constructive/destructive interference

* Phase-noise Monte Carlo

* Numerical V versus theoretical V

* Power conservation audit

* Falsifiable prediction

* Internal assertions

`JST-106 INTERNAL TESTS: PASS`

نجاح الاختبارات الحسابية لا يعني إثباتاً تجريبياً.

### نقطة أريد الحفاظ عليها

لن أخلط بين ثلاثة أشياء:

* ما اشتققناه رياضياً.

* ما نفذه البرنامج عددياً.

* ما يمكن أن تثبته شريحة فوتونية فعلية.

وهكذا أريد 106: لا مجرد تحسين للكود 105، بل اختبار حقيقي لفرضية أن بنية شجرة الجبري تستطيع توجيه المجالات المتماسكة والتحكم في تداخلها. 🌳


___________106_____


21:03 – الجمعة – 11 ديسمبر 2026

🌳🔬 وصل `JST-106`. وهذه المرة أريد أن ندقق في شيء أهم من عدد الاختبارات الناجحة: هل البرنامج اختبر فعلاً الفرضية التي صُمم من أجلها؟

حكمي الأول: `106` تقدم حقيقي عن `105`، لكن المخرجات تكشف فجوة مهمة بين بناء مسار الالتقاء واختبار التداخل عند الالتقاء.

وجدت خمس نقاط.

### 1\. ما ثبت فعلاً

| البند                    | النتيجة              | الحكم                |
| ------------------------ | -------------------- | -------------------- |
| فصل معاملات الفقد        | أربعة معاملات مستقلة | منفذ حسابياً         |
| بناء MZ من C·P·C         | موجود                | منفذ                 |
| بناء S العالمية          | حل نظام خطي          | منفذ                 |
| المحلي مقابل العالمي     | Match=True           | اجتاز                |
| التداخل البنّاء والهدّام | 1.96 و0              | اجتاز المثال المستقل |
| ضوضاء الطور              | Monte Carlo          | اجتاز                |
| مقارنة الرؤية بالنظرية   | تطابق عددي           | اجتاز                |

وهذا مهم: الانتقال من الانتشار التكراري وحده إلى حل النظام الخطي يمثل تحسناً منهجياً حقيقياً.

### 2\. المشكلة الأولى: المخرج المشترك لم يُختبر بمجالات واردة فعلياً

انظر إلى المخرجات:

```python
BEST+comb0:
E_local = [-0.7254+0.4658j, 0, 0]

BEST+comb pi:
E_local = [-0.7254+0.4658j, 0, 0]
```

المساران اللذان يفترض أن يلتقيا هما:

E_{20},\\quad E_6

لكن كليهما صفر في الحالتين.

إذن مصفوفة الدمج موجودة، لكن لم يصل إليها مجالان غير صفريين في الاختبارات المعروضة.

كذلك اختبار:

```python
E1=0.7
E2=0.7
```

يثبت قانون التداخل الرياضي، لكنه اختبار مستقل عن الشبكة.

المطلوب: اختيار أطوار تجعل المسارين و غير صفريين، ثم مسح طور الدمج وقياس المخرج المشترك.

### 3\. المشكلة الثانية: ضوضاء الطور لم تُدمج في الشبكة

الكود يحسب:

```python
P = np.abs(0.7+0.7*np.exp(1j*(phi+deltas)))**2
```

وهذا اختبار صحيح لنموذج التداخل ذي السعتين المتساويتين.

لكنه لا يستخدم المجالات الناتجة من `local_propagate` أو `S_network`.

لذلك لدينا الآن:

* شبكة عالمية.

* اختبار تداخل مستقل.

* اختبار ضوضاء طور مستقل.

وليس لدينا بعد اختبار واحد يربط الثلاثة معاً.

### 4\. المشكلة الثالثة: ميزانية الفقد

الكود يكتب:

```python
Loss = 1-total
```

وهذا يعطي الفقد الكلي المتبقي، لكنه لا يثبت توزيع الفقد بين المقرنات ومزيّف الطور والموجّهات.

نحتاج إلى ميزانية مستقلة:

P_{\\rm in}
=
P_{\\rm outputs}
+
P_{\\rm coupler\\,loss}
+
P_{\\rm PS\\,loss}
+
P_{\\rm WG\\,loss}

مع تجنب احتساب الفقد مرتين.

### 5\. المشكلة الرابعة: استقلال المكونات

اختبار معيار Frobenius يثبت أن تغيير كل معامل يغير المصفوفة.

لكن لا يثبت أن قياسات المخارج تستطيع تحديد كل معامل بصورة مستقلة.

هذه مسألة مختلفة تحتاج اختبار قابلية تحديد المعاملات (Parameter Identifiability).

### الحكم النهائي على JST-106

### JST-106

نجاح حسابي جزئي مثبت

ما اجتاز الاختبار

* المصفوفة العالمية وحل النظام الخطي.

* فصل معاملات الفقد في تعريف المكونات.

* اختبار التداخل المستقل.

* محاكاة ضوضاء الطور.

ما لم يكتمل

* تداخل مسارين فعليين داخل الشبكة.

* دمج ضوضاء الطور في انتشار الشبكة.

* توزيع الفقد على المكونات.

* تحديد المعاملات بصورة مستقلة.

    لم يثبت بعد تفوق فيزيائي أو نتيجة تجريبية.

### ماذا أريد من JST-107؟

لا أريد الانتقال مباشرة إلى هندسة المقرنات قبل إغلاق هذه الفجوة.

أريد أولاً:

JST-107 — Actual Network Interference and Loss Audit

* اختيار أطوار تحقق و.

* تمرير المجالين فعلياً إلى MZ الدمج.

* مسح طور الدمج من صفر إلى 360 درجة.

* إدخال ضوضاء الطور داخل الشبكة نفسها.

* استخراج من منحنى المخرج المشترك.

* فصل الفقد المكوّني ومراجعته.

* مقارنة الحساب المحلي بحل النظام الخطي.

* اختبارات `assert` تمنع إعلان النجاح إذا كانت مجالات الالتقاء صفراً.

وبعد ذلك ننتقل إلى:

`JST-108` — هندسة المقرن الحقيقية ، وS-bend، وفقد التقاطع.

ملاحظة جوهرية: لا أريد أن نعتبر وجود عقدة التقاء دليلاً على حدوث تداخل. نريد مجالين يصلان إليها، ثم يتفاعلان، ثم يظهر أثر ذلك في قياس قابل للتفنيد.

هذه هي النقلة التي أبحث عنها في شجرة الجبري. 🌳


_____107______



