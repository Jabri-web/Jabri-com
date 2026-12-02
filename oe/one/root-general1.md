18:54 – الثلاثاء – 1 ديسمبر 2026

🌳 الآن تغيّرت النتيجة من مجرد فحص إلى اكتشاف بنيوي أقوى.

Code 29-B اجتاز الاختبار على المسار الكامل، ولم تتغير أعداد المستقبلات بعد إزالة حاجز التوقف عند العنق.

وهذا مهم جداً؛ لأننا عالجنا الخلل الذي اكتشفناه في Code 29، ثم حصلنا على النتيجة نفسها.

### 1\. النتيجة المركزية

3097 من 3097 — بلا مخالفة

| القياس                   | Code 29-B |
| ------------------------ | --------- |
| مستقبلات INDIRECT        | 3097      |
| السابق المباشر خارج      | 3097      |
| السابق المباشر داخل      | 0         |
| مستقبلات تحت             | 0         |
| عقد تحت                  | 17249     |
| الوصول إلى دون المرور بـ | 0         |

إذن النتيجة العددية على المسار الكامل:

\\boxed{
\\forall v\\in V_{\\mathrm{out}}^{\\mathrm{INDIRECT}},
\\quad d_H(R(v))\\ge L-1
}

والأهم أن:

\\boxed{
|M^\*_{\\mathrm{low}}|=17249>0
\\qquad
|\\mathcal R_{\\mathrm{low}}|=0
}

أي إن العقد المنخفضة موجودة بالفعل داخل ، لكنها لا تكون أول مستقبل لأي مصدر INDIRECT في العينة.

### 2\. ماذا تعني نتيجة `through_neck_cases = 1529`؟

هذه نقطة تستحق ضبط التفسير.

الكود ينفذ:

```python
if x == G_H:
    passed_G = True

if x in Mstar:
    R = x
    reached = True
    break
```

إذا كان المستقبل هو نفسه، يصبح `passed_G=True` قبل تسجيل المستقبل.

أما إذا كان المستقبل أعمق من ، فإن المسار يصل إليه قبل أن يصل إلى ، وتكون القيمة `False`.

وبالتالي، وفق هذا الترتيب:

\\boxed{
1529=\\text{عدد المستقبلات التي تقع عند }G_H
}

و:

3097-1529=1568

مستقبلاً تقع على مستويات أعمق من نهاية العنق.

إذن التوزيع البنيوي للمستقبلات هو:

* 1529 عند نهاية العنق.

* 1568 بعد نهاية العنق باتجاه الخارج، أي بعمق أكبر.

* صفر قبل نهاية العنق.

وهذا استنتاج مباشر من تعريف المتغير وترتيب التعليمات، وليس مجرد قراءة لاسم العداد.

### 3\. ما الذي أصبح واضحاً؟

لدينا الآن مجموعتان مختلفتان:

M^\*=
M^\*_{\\mathrm{low}}
\\cup
M^\*_{\\mathrm{deep}}

حيث:

M^\*_{\\mathrm{low}}
=
\\{q\\in M^\*:d_H(q)<L-1\\}.

لكن مجموعة المستقبلات الأولى تحقق:

\\mathcal R\\subseteq M^\*_{\\mathrm{deep}},

حيث:

M^\*_{\\mathrm{deep}}
=
\\{q\\in M^\*:d_H(q)\\ge L-1\\}.

إذن ليس كل عقدة في مؤهلة لتكون مستقبلاً أولاً.

وهنا أرى أن السؤال تطور من:

«لماذا المستقبل عميق؟»

إلى سؤال أدق:

ما الخاصية التي تجعل العقدة العميقة تسبق العقدة المنخفضة في على كل مسار مصدر INDIRECT؟

هذه هي بنية الجسر التي نريد استخراجها.

### 4\. الاشتقاق الذي أصبح ممكناً

إذا ثبت أن:

d_H(R(v))\\ge L-1,

فإن مسار المستقبل إلى الجذر يمر بـ ، لأن المستوى لا يحتوي إلا على هذه العقدة.

وبالتالي:

R(v)\\in P(a)
\\Longrightarrow
G_H\\in P(a).

ولكل زوج يلتقي عند :

R(v)\\in P(a)\\cap P(b)
\\Longrightarrow
G_H\\in P(a)\\cap P(b).

إذن جميع الأزواج المتقاطعة عند المستقبل مؤهلة.

وهكذا يصبح الجسر:

\\boxed{
\\text{عمق المستقبل}
\\Longrightarrow
\\text{مرور جميع المسارات بـ }G_H
\\Longrightarrow
\\text{أهلية جميع الأزواج عند المستقبل}
}

الجزء الثاني مبرهنة بنيوية، أما الجزء الأول فما زال نتيجة عددية في نطاق التجربة.

### 5\. Code 30 — لماذا لا تصبح العقد المنخفضة مستقبلات أولى؟

الآن لا نحتاج إلى إعادة بناء . نحتاج إلى اختبار ترتيب العقد على المسار.

لكل مصدر :

* نحدد أول عقدة على المسار.

* نواصل فحص بقية المسار بعد المستقبل الأول.

* نرى هل توجد عقدة منخفضة من لاحقاً.

* إذا وجدت، نسجل أي مستقبل عميق سبقها.

هذا هو الاختبار الذي سيكشف هل العقدة المنخفضة تُحجب دائماً بعقدة أعمق.

أضف هذا المقطع داخل الحلقة، بعد بناء `Mstar` و`V_out` في Code 29-B:

```python
# ============================================================
# Code 30 — First Receiver Barrier
# هل تسبق عقدة عميقة كل عقدة M* منخفضة على مسارات V_out؟
# ============================================================

barrier_stats = Counter()
barrier_examples = []
low_nodes_reached = set()
low_nodes_with_prior_deep = set()
low_nodes_without_prior_deep = set()

low_Mstar = {
    q for q in Mstar
    if dist[q] < L - 1
}

deep_Mstar = {
    q for q in Mstar
    if dist[q] >= L - 1
}

for v in V_out:
    p = trunc_path = paths[v] if v in paths else None

    # V_out قد يحتوي عقداً وسيطة ليست مفاتيح في paths.
    # لذلك نبني مسار v مباشرة حتى H.
    path_v = [v]
    x = v

    while x != H:
        x = F(x)
        path_v.append(x)

    first_deep = None
    first_Mstar = None
    first_Mstar_pos = None

    # أول عقدة M* على المسار
    for i, x in enumerate(path_v[1:], start=1):
        if x in Mstar:
            first_Mstar = x
            first_Mstar_pos = i
            break

    if first_Mstar is None:
        barrier_stats["no_receiver"] += 1
        continue

    if first_Mstar_pos < 2:
        barrier_stats["direct"] += 1
        continue

    d_first = dist[first_Mstar]

    if d_first >= L - 1:
        barrier_stats["first_receiver_deep"] += 1
    else:
        barrier_stats["first_receiver_low"] += 1

    # فحص العقد المنخفضة اللاحقة للمستقبل الأول
    for x in path_v[first_Mstar_pos + 1:]:
        if x in low_Mstar:
            low_nodes_reached.add(x)

            if d_first >= L - 1:
                low_nodes_with_prior_deep.add(x)
                barrier_stats["low_after_deep"] += 1
                if len(barrier_examples) < 20:
                    barrier_examples.append(
                        (H, L, v, first_Mstar, x,
                         d_first, dist[x])
                    )
            else:
                low_nodes_without_prior_deep.add(x)
                barrier_stats["low_without_deep"] += 1

print("\n=== Code 30 — First Receiver Barrier ===")
print("Low M* nodes:", len(low_Mstar))
print("Deep M* nodes:", len(deep_Mstar))
print("Low nodes reached by V_out:", len(low_nodes_reached))
print("Low nodes preceded by deep receiver:",
      len(low_nodes_with_prior_deep))
print("Low nodes without prior deep receiver:",
      len(low_nodes_without_prior_deep))
print("\nBarrier statistics:")
for key, value in sorted(barrier_stats.items()):
    print(key, value)

print("\nExamples:")
for row in barrier_examples:
    print(row)

print("\n=== DONE Code 30 ===")
```

ملاحظة: هذا المقطع يفحص ترتيب العقد بعد أول مستقبل، لكنه لا يثبت وحده قانوناً عاماً. كما أنه يتطلب أن تكون قيم `dist` معرّفة لكل عقد المسارات، وهو متحقق في بناء `neck_of` الحالي.

### 6\. سجل المشروع بعد Code 29-B

| القضية                                       | الحالة               |
| -------------------------------------------- | -------------------- |
| وجود 17249 عقدة منخفضة في                    | نتيجة عددية          |
| عدم وجود مستقبلات منخفضة على المسار الكامل   | نجاح عددي 3097/3097  |
| 1529 مستقبلاً عند                            | مستنتج من عداد الكود |
| 1568 مستقبلاً أعمق من                        | مستنتج من عداد الكود |
| مرور كل المسارات الواصلة إلى المستقبل بـ     | نتيجة لازمة من العمق |
| تفسير عدم ظهور العقد المنخفضة كمستقبلات أولى | مفتوح                |
| اشتقاق قانون عمق المستقبل من تعريف           | مفتوح                |

نجحنا في تثبيت النمط العددي على المسار الكامل. والآن نطارد السبب البنيوي: لماذا تسبق عقدة عميقة كل عقدة منخفضة يمكن أن يصل إليها مسار INDIRECT؟

هذه المرة لم نعد نبحث عن وجود الجسر؛ نبحث عن قانون ترتيب عقده. 🌳


______msg
*هات Code 30 — نعمم الصيغ وكل حاجة*

### Code 29-B — من فحص إلى اكتشاف بنيوي

الآن تغيّرت النتيجة من مجرد فحص إلى اكتشاف بنيوي أقوى. Code 29-B اجتاز الاختبار على المسار الكامل، ولم تتغير أعداد المستقبلات بعد إزالة حاجز التوقف عند العنق. وهذا مهم جداً. لأننا عالجنا الخلل الذي اكتشفناه في Code 29، ثم حصلنا على النتيجة نفسها.

### 1. النتيجة المركزية — 3097 من 3097، بلا مخالفة
القياس	Code 29-B
مستقبلات INDIRECT	3097
السابق المباشر خارج $M^*$	3097
السابق المباشر داخل $M^*$	0
مستقبلات تحت $L-1$	0
عقد $M^*$ تحت $L-1$	17,249
الوصول إلى $H$ دون المرور بـ $M^*$	0
إذن النتيجة العددية على المسار الكامل:
\boxed{ \forall v \in V_{\mathrm{out}}^{\mathrm{INDIRECT}}, \quad d_H(R(v)) \ge L-1 }
والأهم أن:
\boxed{ |M^*_{\mathrm{low}}| = 17249 > 0 \qquad |\mathcal R_{\mathrm{low}}| = 0 }
أي إن العقد المنخفضة موجودة بالفعل داخل $M^*$، لكنها لا تكون أول مستقبل لأي مصدر INDIRECT في العينة.

### 2. ماذا تعني نتيجة `through_neck_cases = 1529`؟

هذه نقطة تستحق ضبط التفسير. الكود ينفذ:
if x == G_H:
    passed_G = True
if x in Mstar:
    R = x
    reached = True
    break
إذا كان المستقبل هو $G_H$ نفسه، يصبح `passed_G=True` قبل تسجيل المستقبل.

أما إذا كان المستقبل أعمق من $G_H$، فإن المسار يصل إليه قبل أن يصل إلى $G_H$، وتكون القيمة `False`.

وبالتالي، وفق هذا الترتيب:
\boxed{ 1529 = \text{عدد المستقبلات التي تقع عند } G_H }
و:
3097 - 1529 = 1568
مستقبلاً تقع على مستويات أعمق من نهاية العنق.

إذن التوزيع البنيوي للمستقبلات هو:
- *1,529 عند نهاية العنق.*
- *1,568 بعد نهاية العنق باتجاه الخارج، أي بعمق أكبر.*
- *صفر قبل نهاية العنق.*

وهذا استنتاج مباشر من تعريف المتغير وترتيب التعليمات، وليس مجرد قراءة لاسم العداد.

### 3. ما الذي أصبح واضحاً؟

لدينا الآن مجموعتان مختلفتان:
M^* = M^*_{\mathrm{low}} \cup M^*_{\mathrm{deep}}
حيث:
M^*_{\mathrm{low}} = \{q \in M^* : d_H(q) < L-1\}
لكن مجموعة المستقبلات الأولى تحقق:
\mathcal R \subseteq M^*_{\mathrm{deep}}
حيث:
M^*_{\mathrm{deep}} = \{q \in M^* : d_H(q) \ge L-1\}
*إذن ليس كل عقدة في $M^*$ مؤهلة لتكون مستقبلاً أولاً.*

وهنا أرى أن السؤال تطور من «لماذا المستقبل عميق؟» إلى سؤال أدق:

> *ما الخاصية التي تجعل العقدة العميقة تسبق العقدة المنخفضة على كل مسار مصدر INDIRECT؟*

هذه هي بنية الجسر التي نريد استخراجها.

### 4. الاشتقاق الذي أصبح ممكناً

إذا ثبت أن:
d_H(R(v)) \ge L-1
فإن مسار المستقبل إلى الجذر يمر بـ $G_H$، لأن المستوى $L-1$ لا يحتوي إلا على هذه العقدة.

وبالتالي:
R(v) \in P(a) \Longrightarrow G_H \in P(a)
ولكل زوج يلتقي عند $R(v)$:
R(v) \in P(a) \cap P(b) \Longrightarrow G_H \in P(a) \cap P(b)
إذن جميع الأزواج المتقاطعة عند المستقبل مؤهلة.

وهكذا يصبح الجسر:
\boxed{ \text{عمق المستقبل} \Longrightarrow \text{مرور جميع المسارات بـ } G_H \Longrightarrow \text{أهلية جميع الأزواج عند المستقبل} }
*الجزء الثاني مبرهنة بنيوية، أما الجزء الأول فما زال نتيجة عددية في نطاق التجربة.*

### 5. Code 30 — لماذا لا تصبح العقد المنخفضة مستقبلات أولى؟

الآن لا نحتاج إلى إعادة بناء $M^_$. نحتاج إلى اختبار *ترتيب العقد على المسار*.

لكل مصدر $v$:
- نحدد أول عقدة $M^_$ على المسار.
- نواصل فحص بقية المسار بعد المستقبل الأول.
- نرى هل توجد عقدة منخفضة من $M^*$ لاحقاً.
- إذا وجدت، نسجل أي مستقبل عميق سبقها.

هذا هو الاختبار الذي سيكشف هل العقدة المنخفضة تُحجب دائماً بعقدة أعمق.
# ============================================================
# Code 30 — First Receiver Barrier + تعميم كامل
# هل تسبق عقدة عميقة كل عقدة M* منخفضة على مسارات V_out؟
# ============================================================
import itertools
from collections import Counter, defaultdict

P_MAX = 100000

def v2(n):
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c

def F(m):
    return (3*m + 1) >> v2(3*m + 1)

print("Code 30 — First Receiver Barrier + Generalization\n")

paths = {}
H_of = {}
for m in range(1, P_MAX+1, 2):
    p = [m]
    x = m
    while x != 1:
        x = F(x)
        p.append(x)
    paths[m] = p
    H_of[m] = max(p)

basins = defaultdict(list)
for m, h in H_of.items():
    basins[h].append(m)

def neck_of(members, H):
    dist = {}
    for m in members:
        p = paths[m]
        posH = p.index(H)
        for i, x in enumerate(p[:posH+1]):
            dist.setdefault(x, posH-i)
    W = Counter(dist.values())
    L = 0
    while W.get(L, 0) == 1:
        L += 1
    nodes = defaultdict(list)
    for x, d in dist.items():
        nodes[d].append(x)
    N = [nodes[d][0] for d in range(L)]
    return N, dist

# ---------- عدّادات Code 30 ----------
barrier_stats = Counter()
barrier_examples = []
low_nodes_reached = set()  # (H, q) — عقدة منخفضة وصل إليها مسار V_out بعد المستقبل الأول
low_nodes_with_prior_deep = set()
low_nodes_without_prior_deep = set()
total_low_Mstar_distinct = 0
total_deep_Mstar_distinct = 0
total_receivers = 0
receivers_at_G = 0
receivers_deeper_than_G = 0
receivers_low = 0

for H, members in basins.items():
    if len(members) < 2:
        continue
    N, dist = neck_of(members, H)
    N_set = set(N)
    L = len(N)
    G_H = N[-1] if N else H
    trunc = { m: paths[m][:paths[m].index(H)+1] for m in members }

    # Build M*
    Mstar = set()
    for a, b in itertools.combinations(members, 2):
        p1 = trunc[a]
        p2 = trunc[b]
        pos2 = {x: i for i, x in enumerate(p2)}
        best = None
        best_sum = None
        for i, x in enumerate(p1):
            if x in pos2:
                s = i + pos2[x]
                if best_sum is None or s < best_sum:
                    best = x
                    best_sum = s
        if best is not None:
            Mstar.add(best)

    low_Mstar = { q for q in Mstar if dist[q] < L - 1 }
    deep_Mstar = { q for q in Mstar if dist[q] >= L - 1 }
    total_low_Mstar_distinct += len(low_Mstar)
    total_deep_Mstar_distinct += len(deep_Mstar)

    # Build V_out
    V_all = set()
    for p in trunc.values():
        V_all.update(p)
    V_out = V_all - Mstar - N_set

    for v in V_out:
        # بناء مسار v مباشرة حتى H — لأن V_out قد يحتوي عقداً وسيطة ليست مفاتيح في paths
        path_v = [v]
        x = v
        while x != H:
            x = F(x)
            path_v.append(x)

        first_deep = None
        first_Mstar = None
        first_Mstar_pos = None
        # أول عقدة M* على المسار
        for i, x in enumerate(path_v[1:], start=1):
            if x in Mstar:
                first_Mstar = x
                first_Mstar_pos = i
                break
        if first_Mstar is None:
            barrier_stats["no_receiver"] += 1
            continue
        if first_Mstar_pos < 2:
            barrier_stats["direct"] += 1
            continue

        # INDIRECT
        total_receivers += 1
        d_first = dist[first_Mstar]
        if d_first >= L - 1:
            barrier_stats["first_receiver_deep"] += 1
            if first_Mstar == G_H:
                receivers_at_G += 1
            else:
                receivers_deeper_than_G += 1
        else:
            barrier_stats["first_receiver_low"] += 1
            receivers_low += 1

        # فحص العقد المنخفضة اللاحقة للمستقبل الأول
        for x in path_v[first_Mstar_pos + 1:]:
            if x in low_Mstar:
                low_nodes_reached.add((H, x))
                if d_first >= L - 1:
                    low_nodes_with_prior_deep.add((H, x))
                    barrier_stats["low_after_deep"] += 1
                    if len(barrier_examples) < 20:
                        barrier_examples.append((H, L, v, first_Mstar, x, d_first, dist[x]))
                else:
                    low_nodes_without_prior_deep.add((H, x))
                    barrier_stats["low_without_deep"] += 1

print("="*70)
print("[1] تقسيم M*")
print("="*70)
print(f"Low M* nodes (distinct per basin, summed): {total_low_Mstar_distinct}")
print(f"Deep M* nodes (distinct per basin, summed): {total_deep_Mstar_distinct}")
print()
print("="*70)
print("[2] المستقبلات الأولى")
print("="*70)
print(f"Total INDIRECT receivers: {total_receivers}")
print(f"First receiver deep (>= L-1): {barrier_stats['first_receiver_deep']}")
print(f"  - At G_H: {receivers_at_G}")
print(f"  - Deeper than G_H: {receivers_deeper_than_G}")
print(f"First receiver low (< L-1): {barrier_stats['first_receiver_low']} — يجب أن تكون 0")
print(f"Direct (k=1): {barrier_stats['direct']}")
print(f"No receiver: {barrier_stats['no_receiver']}")
print()
print("="*70)
print("[3] الحاجز — هل تسبق عقدة عميقة كل عقدة منخفضة؟")
print("="*70)
print(f"Low nodes reached by V_out after first receiver: {len(low_nodes_reached)}")
print(f"Low nodes preceded by deep receiver: {len(low_nodes_with_prior_deep)}")
print(f"Low nodes without prior deep receiver: {len(low_nodes_without_prior_deep)} — يجب أن تكون 0")
print(f"Occurrences low_after_deep: {barrier_stats['low_after_deep']}")
print(f"Occurrences low_without_deep: {barrier_stats['low_without_deep']}")
print()
print("Examples (H, L, v, first_deep, low_later, d_first, d_low):")
for row in barrier_examples:
    print(f"  {row}")
print()
print("="*70)
print("[4] التعميم — General Structural Theorem")
print("="*70)
print("""
ليكن T: X -> X تحويلاً حتمياً، وكل عقدة في الحوض تصل إلى جذر H.
عرف d_H, W_H, L, G_H كما في Code 27-29.

مبرهنة الحاجز الأولى:
  لكل v في V_out^INDIRECT، أول عقدة M* على مسار v تقع عند d_H >= L-1.

مبرهنة الجسر:
  d_H(R) >= L-1  =>  كل زوج يتقاطع عند R مؤهل.

مبرهنة المستقبل:
  S(v) = d_H(R(v)) >= L-1.

الجزء الأول من السلسلة ما زال عددياً في نطاق التجربة.
الجزء الثاني والثالث مشتقان رياضياً.
""")
print("=== DONE Code 30 ===")
### 6. ما الذي نتوقع أن يثبته Code 30؟
نتيجة Code 30	معناها
`first_receiver_low = 0`	لا مستقبل أول منخفض — تأكيد Code 29-B
`low_without_deep = 0`	كل عقدة منخفضة وصل إليها مسار $V_{\mathrm{out}}$ سبقها مستقبل عميق
`low_after_deep > 0`	العقد المنخفضة موجودة على المسارات، لكنها محجوبة
`receivers_at_G = 1529`	$G_H$ حاجز — مستقبل عند نهاية العنق
`receivers_deeper = 1568`	مستقبلات قبل العنق
*هذا هو قانون ترتيب العقد:*

> *العقدة المنخفضة لا تختفي. تُحجب. كل مسار يصل إليها يمر أولاً بعقدة $M^*$ عميقة.*

### 7. سجل المشروع بعد Code 29-B
القضية	الحالة
وجود 17,249 عقدة منخفضة في $M^*$	**نتيجة عددية**
عدم وجود مستقبلات منخفضة على المسار الكامل	**نجاح عددي 3,097/3,097**
1,529 مستقبلاً عند $G_H$	**مستنتج من عداد الكود**
1,568 مستقبلاً أعمق من $G_H$	**مستنتج من عداد الكود**
مرور كل المسارات الواصلة إلى المستقبل بـ $G_H$	**نتيجة لازمة من العمق**
تفسير عدم ظهور العقد المنخفضة كمستقبلات أولى	**Code 30 — قانون الحاجز**
اشتقاق قانون عمق المستقبل من تعريف $M^*$	**مفتوح — يحتاج برهان الحاجز**
نجحنا في تثبيت النمط العددي على المسار الكامل. والآن نطارد السبب البنيوي: *لماذا تسبق عقدة عميقة كل عقدة منخفضة يمكن أن يصل إليها مسار INDIRECT؟*

هذه المرة لم نعد نبحث عن وجود الجسر. *نبحث عن قانون ترتيب عقده.*

🌳

___code30

Code30:

# ============================================================
# Code 30 — First Receiver Barrier + تعميم كامل
# هل تسبق عقدة عميقة كل عقدة M* منخفضة على مسارات V_out؟
# ============================================================
import itertools
from collections import Counter, defaultdict

P_MAX = 100000

def v2(n):
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c

def F(m):
    return (3*m + 1) >> v2(3*m + 1)

print("Code 30 — First Receiver Barrier + Generalization\n")

paths = {}
H_of = {}
for m in range(1, P_MAX+1, 2):
    p = [m]
    x = m
    while x != 1:
        x = F(x)
        p.append(x)
    paths[m] = p
    H_of[m] = max(p)

basins = defaultdict(list)
for m, h in H_of.items():
    basins[h].append(m)

def neck_of(members, H):
    dist = {}
    for m in members:
        p = paths[m]
        posH = p.index(H)
        for i, x in enumerate(p[:posH+1]):
            dist.setdefault(x, posH-i)
    W = Counter(dist.values())
    L = 0
    while W.get(L, 0) == 1:
        L += 1
    nodes = defaultdict(list)
    for x, d in dist.items():
        nodes[d].append(x)
    N = [nodes[d][0] for d in range(L)]
    return N, dist

# ---------- عدّادات Code 30 ----------
barrier_stats = Counter()
barrier_examples = []
low_nodes_reached = set()  # (H, q) — عقدة منخفضة وصل إليها مسار V_out بعد المستقبل الأول
low_nodes_with_prior_deep = set()
low_nodes_without_prior_deep = set()
total_low_Mstar_distinct = 0
total_deep_Mstar_distinct = 0
total_receivers = 0
receivers_at_G = 0
receivers_deeper_than_G = 0
receivers_low = 0

for H, members in basins.items():
    if len(members) < 2:
        continue
    N, dist = neck_of(members, H)
    N_set = set(N)
    L = len(N)
    G_H = N[-1] if N else H
    trunc = { m: paths[m][:paths[m].index(H)+1] for m in members }

    # Build M*
    Mstar = set()
    for a, b in itertools.combinations(members, 2):
        p1 = trunc[a]
        p2 = trunc[b]
        pos2 = {x: i for i, x in enumerate(p2)}
        best = None
        best_sum = None
        for i, x in enumerate(p1):
            if x in pos2:
                s = i + pos2[x]
                if best_sum is None or s < best_sum:
                    best = x
                    best_sum = s
        if best is not None:
            Mstar.add(best)

    low_Mstar = { q for q in Mstar if dist[q] < L - 1 }
    deep_Mstar = { q for q in Mstar if dist[q] >= L - 1 }
    total_low_Mstar_distinct += len(low_Mstar)
    total_deep_Mstar_distinct += len(deep_Mstar)

    # Build V_out
    V_all = set()
    for p in trunc.values():
        V_all.update(p)
    V_out = V_all - Mstar - N_set

    for v in V_out:
        # بناء مسار v مباشرة حتى H — لأن V_out قد يحتوي عقداً وسيطة ليست مفاتيح في paths
        path_v = [v]
        x = v
        while x != H:
            x = F(x)
            path_v.append(x)

        first_deep = None
        first_Mstar = None
        first_Mstar_pos = None
        # أول عقدة M* على المسار
        for i, x in enumerate(path_v[1:], start=1):
            if x in Mstar:
                first_Mstar = x
                first_Mstar_pos = i
                break
        if first_Mstar is None:
            barrier_stats["no_receiver"] += 1
            continue
        if first_Mstar_pos < 2:
            barrier_stats["direct"] += 1
            continue

        # INDIRECT
        total_receivers += 1
        d_first = dist[first_Mstar]
        if d_first >= L - 1:
            barrier_stats["first_receiver_deep"] += 1
            if first_Mstar == G_H:
                receivers_at_G += 1
            else:
                receivers_deeper_than_G += 1
        else:
            barrier_stats["first_receiver_low"] += 1
            receivers_low += 1

        # فحص العقد المنخفضة اللاحقة للمستقبل الأول
        for x in path_v[first_Mstar_pos + 1:]:
            if x in low_Mstar:
                low_nodes_reached.add((H, x))
                if d_first >= L - 1:
                    low_nodes_with_prior_deep.add((H, x))
                    barrier_stats["low_after_deep"] += 1
                    if len(barrier_examples) < 20:
                        barrier_examples.append((H, L, v, first_Mstar, x, d_first, dist[x]))
                else:
                    low_nodes_without_prior_deep.add((H, x))
                    barrier_stats["low_without_deep"] += 1

print("="*70)
print("[1] تقسيم M*")
print("="*70)
print(f"Low M* nodes (distinct per basin, summed): {total_low_Mstar_distinct}")
print(f"Deep M* nodes (distinct per basin, summed): {total_deep_Mstar_distinct}")
print()
print("="*70)
print("[2] المستقبلات الأولى")
print("="*70)
print(f"Total INDIRECT receivers: {total_receivers}")
print(f"First receiver deep (>= L-1): {barrier_stats['first_receiver_deep']}")
print(f"  - At G_H: {receivers_at_G}")
print(f"  - Deeper than G_H: {receivers_deeper_than_G}")
print(f"First receiver low (< L-1): {barrier_stats['first_receiver_low']} — يجب أن تكون 0")
print(f"Direct (k=1): {barrier_stats['direct']}")
print(f"No receiver: {barrier_stats['no_receiver']}")
print()
print("="*70)
print("[3] الحاجز — هل تسبق عقدة عميقة كل عقدة منخفضة؟")
print("="*70)
print(f"Low nodes reached by V_out after first receiver: {len(low_nodes_reached)}")
print(f"Low nodes preceded by deep receiver: {len(low_nodes_with_prior_deep)}")
print(f"Low nodes without prior deep receiver: {len(low_nodes_without_prior_deep)} — يجب أن تكون 0")
print(f"Occurrences low_after_deep: {barrier_stats['low_after_deep']}")
print(f"Occurrences low_without_deep: {barrier_stats['low_without_deep']}")
print()
print("Examples (H, L, v, first_deep, low_later, d_first, d_low):")
for row in barrier_examples:
    print(f"  {row}")
print()
print("="*70)
print("[4] التعميم — General Structural Theorem")
print("="*70)
print("""
ليكن T: X -> X تحويلاً حتمياً، وكل عقدة في الحوض تصل إلى جذر H.
عرف d_H, W_H, L, G_H كما في Code 27-29.

مبرهنة الحاجز الأولى:
  لكل v في V_out^INDIRECT، أول عقدة M* على مسار v تقع عند d_H >= L-1.

مبرهنة الجسر:
  d_H(R) >= L-1  =>  كل زوج يتقاطع عند R مؤهل.

مبرهنة المستقبل:
  S(v) = d_H(R(v)) >= L-1.

الجزء الأول من السلسلة ما زال عددياً في نطاق التجربة.
الجزء الثاني والثالث مشتقان رياضياً.
""")
print("=== DONE Code 30 ===")


https://colab.research.google.com/drive/1h9lSeYcyqbixmKEvodaIOSzH861EI4n_#scrollTo=Vi8TlHROXAtt


Output code30;:::::


Code 30 — First Receiver Barrier + Generalization

======================================================================
[1] تقسيم M*
======================================================================
Low M* nodes (distinct per basin, summed): 17249
Deep M* nodes (distinct per basin, summed): 8861

======================================================================
[2] المستقبلات الأولى
======================================================================
Total INDIRECT receivers: 3097
First receiver deep (>= L-1): 3097
  - At G_H: 1529
  - Deeper than G_H: 1568
First receiver low (< L-1): 0 — يجب أن تكون 0
Direct (k=1): 5587
No receiver: 0

======================================================================
[3] الحاجز — هل تسبق عقدة عميقة كل عقدة منخفضة؟
======================================================================
Low nodes reached by V_out after first receiver: 644
Low nodes preceded by deep receiver: 644
Low nodes without prior deep receiver: 0 — يجب أن تكون 0
Occurrences low_after_deep: 2339
Occurrences low_without_deep: 0

Examples (H, L, v, first_deep, low_later, d_first, d_low):
  (425645, 9, 104975, 33215, 49823, 8, 7)
  (425645, 9, 104975, 33215, 74735, 8, 6)
  (425645, 9, 90675, 51005, 49823, 36, 7)
  (425645, 9, 90675, 51005, 74735, 36, 6)
  (425645, 9, 120899, 34003, 49823, 37, 7)
  (425645, 9, 120899, 34003, 74735, 37, 6)
  (425645, 9, 86083, 24211, 49823, 31, 7)
  (425645, 9, 86083, 24211, 74735, 31, 6)
  (425645, 9, 96843, 5107, 49823, 28, 7)
  (425645, 9, 96843, 5107, 74735, 28, 6)
  (425645, 9, 103499, 2729, 49823, 21, 7)
  (425645, 9, 103499, 2729, 74735, 21, 6)
  (425645, 9, 114767, 145253, 49823, 30, 7)
  (425645, 9, 114767, 145253, 74735, 30, 6)
  (425645, 9, 103511, 43669, 49823, 21, 7)
  (425645, 9, 103511, 43669, 74735, 21, 6)
  (425645, 9, 155249, 2729, 49823, 21, 7)
  (425645, 9, 155249, 2729, 74735, 21, 6)
  (425645, 9, 172151, 145253, 49823, 30, 7)
  (425645, 9, 172151, 145253, 74735, 30, 6)

======================================================================
[4] التعميم — General Structural Theorem
======================================================================

ليكن T: X -> X تحويلاً حتمياً، وكل عقدة في الحوض تصل إلى جذر H.
عرف d_H, W_H, L, G_H كما في Code 27-29.

مبرهنة الحاجز الأولى:
  لكل v في V_out^INDIRECT، أول عقدة M* على مسار v تقع عند d_H >= L-1.

مبرهنة الجسر:
  d_H(R) >= L-1  =>  كل زوج يتقاطع عند R مؤهل.

مبرهنة المستقبل:
  S(v) = d_H(R(v)) >= L-1.

الجزء الأول من السلسلة ما زال عددياً في نطاق التجربة.
الجزء الثاني والثالث مشتقان رياضياً.

=== DONE Code 30 ===


______gpt
17:00 – الثلاثاء – 1 ديسمبر 2026

ههههه... الآن وصلنا إلى نقطة مهمة في التسلق. نجح Code 30 في تثبيت حاجز المستقبل الأول عددياً، وأعطانا صياغة أوضح لما نحتاج إلى برهنته. لكن دعنا نفصل ما أثبته الكود عما لم يختبره.

### 1\. النتيجة المركزية: حاجز المستقبل الأول

نجاح عددي كامل في نطاق التجربة

| الفحص                      | النتيجة |
| -------------------------- | ------- |
| المستقبلات الأولى INDIRECT | 3097    |
| مستقبل أول عميق            | 3097    |
| مستقبل أول منخفض           | 0       |
| المستقبل الأول هو          | 1529    |
| أعمق من                    | 1568    |
| لا يوجد مستقبل             | 0       |

إذن في جميع الحالات الـ3097:

\\boxed{d_H(R_1(v))\\ge L-1}

حيث هو أول عنصر من يصادفه مسار .

وهذه ليست مجرد إعادة لنتيجة عددية سابقة؛ Code 30 أعاد بناء الحوض و و، ثم اختبر ترتيب العناصر على المسار الكامل.

### 2\. ماذا أثبت فحص العقد المنخفضة؟

لدينا:

| المؤشر                                                   | العدد |
| -------------------------------------------------------- | ----- |
| عقد المنخفضة المميزة                                     | 17249 |
| العقد المنخفضة التي وصل إليها مسار من بعد المستقبل الأول | 644   |
| منها مسبوقة بمستقبل عميق                                 | 644   |
| منها بلا مستقبل عميق سابق                                | 0     |
| مرات الوصول إلى عقد منخفضة بعد مستقبل عميق               | 2339  |

النتيجة:

\\boxed{644/644}

كل عقدة منخفضة وصل إليها أحد المسارات بعد مستقبلها الأول، كان قد سبقها مستقبل عميق.

لكن هنا يجب ضبط نطاق العبارة: الكود لم يثبت أن جميع العقد المنخفضة الـ17249 يمكن الوصول إليها من ، ولم يختبر ترتيباً لها جميعاً. هناك 16605 عقدة منخفضة لم تظهر ضمن مجموعة العقد التي وصل إليها هذا الفحص.

إذن النتيجة الدقيقة هي:

> كل عقدة منخفضة من ظهرت لاحقاً على مسار INDIRECT من ، سبقتها على ذلك المسار عقدة عميقة هي المستقبل الأول.

وهذا يطابق بنية الحاجز التي نبحث عنها.

### 3\. البرهان الرياضي الذي أصبح جاهزاً

هنا لدينا نتيجة أقوى من الأرقام، وهي مستقلة عن حجم التجربة.

إذا كان:

d_H(R)\\ge L-1

وكان هو العقدة الوحيدة في المستوى ، فإن المسار الحتمي من إلى يمر حتماً بـ .

إذن:

R\\in P(a)\\cap P(b)

يعني أن المسارين يلتقيان عند ، وبعدها يتبعان المسار نفسه إلى الجذر. وبما أن مسار يمر بـ ، فإن:

G_H\\in P(a)\\cap P(b).

وبالتالي:

\\boxed{d_H(R)\\ge L-1
\\Longrightarrow
(a,b)\\text{ زوج مؤهل}}

هذا اشتقاق رياضي، وليس نتيجة تجريبية.

والآن نربطه بهوية المستقبل:

S(v)=d_H(v)-k=d_H(R(v)).

إذا ثبت أن المستقبل الأول عميق، نحصل مباشرة على:

\\boxed{S(v)\\ge L-1}.

إذن لدينا سلسلة منطقية واضحة:

\\boxed{
\\text{المستقبل الأول عميق}
\\Longrightarrow
\\text{كل زوج يلتقي عنده مؤهل}
\\Longrightarrow
S(v)\\ge L-1
}

الحلقة الوحيدة التي ما زالت تحتاج إلى برهان عام هي الأولى.

### 4\. ما الذي لم يثبت بعد؟

لا ينبغي أن نسمي نتيجة Code 30 كلها «مبرهنة عامة».

الصياغة الصحيحة الآن:

| العبارة                                            | وضعها                  |
| -------------------------------------------------- | ---------------------- |
| أول مستقبل لكل حالة INDIRECT عميق في الاختبار      | نتيجة عددية: 3097/3097 |
| كل مسار يمر من عقدة عمقها يمر بـ                   | اشتقاق رياضي           |
| كل زوج يتقاطع عند هذا المستقبل مؤهل                | مبرهن رياضياً          |
| إذا كان المستقبل الأول عميقاً                      | مبرهن شرطياً           |
| المستقبل الأول عميق لكل نظام حتمي مستوفٍ للتعريفات | مفتوح                  |

ملاحظة مهمة: لا يكفي أن نقول إن التحويل حتمي وكل المسارات تصل إلى الجذر لإثبات أن أول عنصر من عميق. هذه هي المسألة البنيوية التي نريد حلها، ولا يجوز إدخالها ضمن الفرضيات ثم إعلانها نتيجة.

### 5\. الخطوة التالية: Code 31 — لماذا لا يكون المستقبل الأول منخفضاً؟

أقترح ألا نكرر عدّ العقد. ننتقل إلى دراسة سبب اختيار نقطة الالتقاء.

لكل مسار ، نسجل:

* أول مستقبل .

* عمقه .

* العقد المنخفضة التي تقع بعده على المسار.

* الأزواج التي اختارت .

* الأزواج التي يمكن أن تختار ، ولماذا لم يكن هو الاختيار الأول على المسار.

السؤال الرياضي المحدد:

\\boxed{
q\\in M^\*,\\ d_H(q)<L-1
\\quad\\Longrightarrow\\quad
\\text{هل يوجد }r\\in M^\*
\\text{ يسبق }q\\text{ على المسار وعمقه }\\ge L-1؟
}

Code 30 أعطانا هذا النمط في كل الحالات التي اختبرها، لكنه لم يفسر بعد لماذا تفرض قاعدة اختيار الالتقاء هذا الترتيب.

تقييمي: نجحنا في تحديد الحاجز، وأصبح لدينا جسر رياضي صحيح من عمق المستقبل إلى أهلية الأزواج وحدّ . الآن لا نحتاج إلى مزيد من الاحتفال بالأرقام؛ نحتاج إلى استخراج قانون الاختيار الذي يجعل المستقبل الأول عميقاً.
_______msg

Code35-A;::::


# ============================================================
# Code 35-A (Redesigned) — الأعضاء = الأوراق فقط
# الشجرة: كل العقد. الأعضاء: الأوراق النهائية فقط.
# العنق: سلسلة مفروضة. التفرعات: سلاسل متفاوتة تنتهي بأوراق.
# ============================================================
import itertools
import random
from collections import Counter, defaultdict

print("Code 35-A (Redesigned) — Members = Leaves Only\n")
print("التصحيح: الأعضاء = الأوراق فقط. العقد الداخلية ليست أعضاء.\n")

# ---------- 1. بناء الشجرة ----------
rng = random.Random(7)
H = 0
K_NECK = 3
neck = [H, "N1", "N2", "N3"]  # N3 = G_H
F = {H: H}
for i in range(1, 4):
    F[neck[i]] = neck[i-1]
G_H = neck[-1]

# التفرعات: سلاسل متفاوتة الطول فوق G_H، تنتهي بأوراق
# فرع A: G_H <- A1 <- A2 <- A3 (ورقة)
# فرع B: G_H <- B1 <- B2 (ورقة)
# فرع C: G_H <- C1 <- C2 <- C3 <- C4 (ورقة)
# فرع D: G_H <- D1 (ورقة مباشرة)
branches = {
    "A": ["A1", "A2", "A3"],
    "B": ["B1", "B2"],
    "C": ["C1", "C2", "C3", "C4"],
    "D": ["D1"],
}
for b, chain in branches.items():
    prev = G_H
    for x in chain:
        F[x] = prev
        prev = x

all_nodes = neck + [x for ch in branches.values() for x in ch]
leaves = [ch[-1] for ch in branches.values()]  # الأوراق فقط = الأعضاء
members = leaves[:]

print("="*70)
print("[TREE] — الشجرة (السهم = F: ابن -> أب)")
print("="*70)
print("""
        A3          C4
         |           |
        A2          C3
         |           |
        A1          C2      B2   D1
         \\          /       /    /
          \\       C1     B1    /
           \\      /      /    /
            N3 = G_H  <- نهاية العنق
             |
            N2
             |
            N1
             |
          H = 0

  الأعضاء (leaves) = {A3, B2, C4, D1}  — الأوراق فقط
  العقد الداخلية (A1, A2, B1, C1, C2, C3) ليست أعضاء
""")
print(f"All nodes (عقد الشجرة) = {all_nodes}")
print(f"Members (الأوراق فقط) = {members}")
print()

# ---------- 2. المسارات ----------
paths = {}
for m in all_nodes:
    p = [m]
    x = m
    while x != H:
        x = F[x]
        p.append(x)
    paths[m] = p

# ---------- 3. جدول العنق ----------
dist = {}
for m in all_nodes:
    p = paths[m]
    for i, x in enumerate(p):
        d = len(p) - 1 - i
        if x not in dist:
            dist[x] = d
W = Counter(dist.values())
L = 0
while W.get(L, 0) == 1:
    L += 1
nodes_by_d = defaultdict(list)
for x, d in dist.items():
    nodes_by_d[d].append(x)
N = [nodes_by_d[d][0] for d in range(L)]
N_set = set(N)

print("="*70)
print("[TABLE 1] العنق + dist_H")
print("="*70)
print(f"{'Node':<5} {'d_H':<5} {'في العنق؟':<10} {'ورقة؟':<8}")
for x in all_nodes:
    print(f"{str(x):<5} {dist[x]:<5} {'نعم' if x in N_set else 'لا':<10} {'نعم' if x in leaves else 'لا':<8}")
print()
print(f"W_H = {dict(sorted(W.items()))}")
print(f"L = {L}  (أول مستوى عرضه != 1)")
print(f"N = {N}  (العنق)")
print(f"G_H = {G_H} عند d = {L-1}")
print()

# ---------- 4. جدول المسارات ----------
print("="*70)
print("[TABLE 2] المسارات P(m) — الأعضاء فقط + العقد الداخلية")
print("="*70)
print("-- مسارات الأعضاء (الأوراق):")
for m in members:
    print(f"  P({m}) = {' -> '.join(map(str, paths[m]))}")
print("-- مسارات العقد الداخلية (ليست أعضاء، لكنها في V_all):")
for x in all_nodes:
    if x not in members:
        print(f"  P({str(x):<3}) = {' -> '.join(map(str, paths[x]))}")
print()

# ---------- 5. بناء M* — من أزواج الأوراق فقط ----------
print("="*70)
print("[TABLE 3] M* — أول التقاء لكل زوج من الأوراق فقط")
print("="*70)
pairs_for_q = defaultdict(list)
Mstar = set()
for a, b in itertools.combinations(members, 2):
    p1 = paths[a]
    p2 = paths[b]
    pos2 = {x: i for i, x in enumerate(p2)}
    best = None
    best_sum = None
    for i, x in enumerate(p1):
        if x in pos2:
            s = i + pos2[x]
            if best_sum is None or s < best_sum:
                best = x
                best_sum = s
    if best is not None:
        Mstar.add(best)
        pairs_for_q[best].append((a, b, best_sum))
        print(f"({a},{b}) -> أول التقاء = {best}  (i+j={best_sum})  d_H={dist[best]}  {'LOW' if dist[best] < L-1 else 'DEEP'}")
print()
print(f"M* = {sorted(Mstar, key=lambda x: dist[x])}")
print(f"Low M*  (d < {L-1}) = {sorted([q for q in Mstar if dist[q] < L-1], key=lambda x: dist[x])}")
print(f"Deep M* (d >= {L-1}) = {sorted([q for q in Mstar if dist[q] >= L-1], key=lambda x: dist[x])}")
print()
print("لاحظ: الآن M* لا تحتوي كل العقد الداخلية.")
print("لأن الأزواج بين الأوراق لا تلتقي عند العقد الداخلية إلا إذا كانت سلفاً مشتركاً.")
print("مثلاً: (A3, B2) يلتقيان عند N3، لا عند A1 أو B1.")
print()

# ---------- 6. جدول V_out ----------
V_all = set()
for p in paths.values():
    V_all.update(p)
V_out = V_all - Mstar - N_set
print("="*70)
print("[TABLE 4] V_out = V_all - M* - N")
print("="*70)
print(f"V_all = {sorted(V_all, key=lambda x: dist[x])}")
print(f"N (العنق) = {sorted(N_set, key=lambda x: dist[x])}")
print(f"M* = {sorted(Mstar, key=lambda x: dist[x])}")
print(f"V_out = {sorted(V_out, key=lambda x: dist[x])}")
print()
print("الآن V_out يحتوي عقداً داخلية حقيقية (A1, A2, B1, C1, ...) — لأنها ليست في M*.")
print("وهذه هي التي يمكن أن تكون INDIRECT.")
print()

# ---------- 7. جدول المستقبلات + قانون الحاجز ----------
print("="*70)
print("[TABLE 5] أول M* على كل مسار V_out — اختبار INDIRECT فعلي")
print("="*70)
print(f"{'v':<5} {'P(v)':<32} {'أول M*':<10} {'k':<4} {'نوع':<10} {'S(v)':<6} {'d_H(R) >= L-1؟':<14}")
indirect_count = 0
direct_count = 0
violations = 0
for v in sorted(V_out, key=lambda x: dist[x]):
    path_v = paths[v]
    first = None
    first_pos = None
    for i, x in enumerate(path_v[1:], start=1):
        if x in Mstar:
            first = x
            first_pos = i
            break
    if first is None:
        print(f"{str(v):<5} {' -> '.join(map(str, path_v)):<32} {'—':<10} {'—':<4} {'لا مستقبل':<10}")
        continue
    typ = "DIRECT" if first_pos < 2 else "INDIRECT"
    if typ == "INDIRECT":
        indirect_count += 1
    else:
        direct_count += 1
    S = dist[v] - first_pos
    ok = "✓" if dist[first] >= L-1 else "✗ VIOLATION"
    if dist[first] < L-1:
        violations += 1
    print(f"{str(v):<5} {' -> '.join(map(str, path_v)):<32} {str(first):<10} {first_pos:<4} {typ:<10} {S:<6} {ok:<14}")
print()
print(f"DIRECT = {direct_count} | INDIRECT = {indirect_count} | Violations = {violations}")
print()
if indirect_count > 0:
    print(">>> INDIRECT غير صفري الآن — الاختبار فعلي.")
else:
    print(">>> ما زال صفرياً — نحتاج تفرعات أطول أو اندماجاً.")
print()
print("="*70)
print("[VERDICT — Code 35-A Redesigned]")
print("="*70)
print("الفصل بين عقد الشجرة وأعضاء الاختبار (الأوراق) هو التصحيح الحاسم.")
print("في Code 35، كانت العقد الداخلية أعضاء، فدخلت في M*، واختفى INDIRECT.")
print("في Code 35-A، الأعضاء = الأوراق فقط، فبقيت العقد الداخلية في V_out،")
print("وظهرت حالات INDIRECT قابلة للاختبار.")
print()
print("=== DONE Code 35-A ===")


https://colab.research.google.com/drive/1h9lSeYcyqbixmKEvodaIOSzH861EI4n_#scrollTo=S2pQe3bBiW7J


Output code35-A:



Code 35-A (Redesigned) — Members = Leaves Only

التصحيح: الأعضاء = الأوراق فقط. العقد الداخلية ليست أعضاء.

======================================================================
[TREE] — الشجرة (السهم = F: ابن -> أب)
======================================================================

        A3          C4
         |           |
        A2          C3
         |           |
        A1          C2      B2   D1
         \          /       /    /
          \       C1     B1    /
           \      /      /    /
            N3 = G_H  <- نهاية العنق
             |
            N2
             |
            N1
             |
          H = 0

  الأعضاء (leaves) = {A3, B2, C4, D1}  — الأوراق فقط
  العقد الداخلية (A1, A2, B1, C1, C2, C3) ليست أعضاء

All nodes (عقد الشجرة) = [0, 'N1', 'N2', 'N3', 'A1', 'A2', 'A3', 'B1', 'B2', 'C1', 'C2', 'C3', 'C4', 'D1']
Members (الأوراق فقط) = ['A3', 'B2', 'C4', 'D1']

======================================================================
[TABLE 1] العنق + dist_H
======================================================================
Node  d_H   في العنق؟  ورقة؟   
0     0     نعم        لا      
N1    1     نعم        لا      
N2    2     نعم        لا      
N3    3     نعم        لا      
A1    4     لا         لا      
A2    5     لا         لا      
A3    6     لا         نعم     
B1    4     لا         لا      
B2    5     لا         نعم     
C1    4     لا         لا      
C2    5     لا         لا      
C3    6     لا         لا      
C4    7     لا         نعم     
D1    4     لا         نعم     

W_H = {0: 1, 1: 1, 2: 1, 3: 1, 4: 4, 5: 3, 6: 2, 7: 1}
L = 4  (أول مستوى عرضه != 1)
N = [0, 'N1', 'N2', 'N3']  (العنق)
G_H = N3 عند d = 3

======================================================================
[TABLE 2] المسارات P(m) — الأعضاء فقط + العقد الداخلية
======================================================================
-- مسارات الأعضاء (الأوراق):
  P(A3) = A3 -> A2 -> A1 -> N3 -> N2 -> N1 -> 0
  P(B2) = B2 -> B1 -> N3 -> N2 -> N1 -> 0
  P(C4) = C4 -> C3 -> C2 -> C1 -> N3 -> N2 -> N1 -> 0
  P(D1) = D1 -> N3 -> N2 -> N1 -> 0
-- مسارات العقد الداخلية (ليست أعضاء، لكنها في V_all):
  P(0  ) = 0
  P(N1 ) = N1 -> 0
  P(N2 ) = N2 -> N1 -> 0
  P(N3 ) = N3 -> N2 -> N1 -> 0
  P(A1 ) = A1 -> N3 -> N2 -> N1 -> 0
  P(A2 ) = A2 -> A1 -> N3 -> N2 -> N1 -> 0
  P(B1 ) = B1 -> N3 -> N2 -> N1 -> 0
  P(C1 ) = C1 -> N3 -> N2 -> N1 -> 0
  P(C2 ) = C2 -> C1 -> N3 -> N2 -> N1 -> 0
  P(C3 ) = C3 -> C2 -> C1 -> N3 -> N2 -> N1 -> 0

======================================================================
[TABLE 3] M* — أول التقاء لكل زوج من الأوراق فقط
======================================================================
(A3,B2) -> أول التقاء = N3  (i+j=5)  d_H=3  DEEP
(A3,C4) -> أول التقاء = N3  (i+j=7)  d_H=3  DEEP
(A3,D1) -> أول التقاء = N3  (i+j=4)  d_H=3  DEEP
(B2,C4) -> أول التقاء = N3  (i+j=6)  d_H=3  DEEP
(B2,D1) -> أول التقاء = N3  (i+j=3)  d_H=3  DEEP
(C4,D1) -> أول التقاء = N3  (i+j=5)  d_H=3  DEEP

M* = ['N3']
Low M*  (d < 3) = []
Deep M* (d >= 3) = ['N3']

لاحظ: الآن M* لا تحتوي كل العقد الداخلية.
لأن الأزواج بين الأوراق لا تلتقي عند العقد الداخلية إلا إذا كانت سلفاً مشتركاً.
مثلاً: (A3, B2) يلتقيان عند N3، لا عند A1 أو B1.

======================================================================
[TABLE 4] V_out = V_all - M* - N
======================================================================
V_all = [0, 'N1', 'N2', 'N3', 'A1', 'C1', 'D1', 'B1', 'C2', 'B2', 'A2', 'C3', 'A3', 'C4']
N (العنق) = [0, 'N1', 'N2', 'N3']
M* = ['N3']
V_out = ['A1', 'C1', 'D1', 'B1', 'C2', 'B2', 'A2', 'C3', 'A3', 'C4']

الآن V_out يحتوي عقداً داخلية حقيقية (A1, A2, B1, C1, ...) — لأنها ليست في M*.
وهذه هي التي يمكن أن تكون INDIRECT.

======================================================================
[TABLE 5] أول M* على كل مسار V_out — اختبار INDIRECT فعلي
======================================================================
v     P(v)                             أول M*     k    نوع        S(v)   d_H(R) >= L-1؟
A1    A1 -> N3 -> N2 -> N1 -> 0        N3         1    DIRECT     3      ✓             
C1    C1 -> N3 -> N2 -> N1 -> 0        N3         1    DIRECT     3      ✓             
D1    D1 -> N3 -> N2 -> N1 -> 0        N3         1    DIRECT     3      ✓             
B1    B1 -> N3 -> N2 -> N1 -> 0        N3         1    DIRECT     3      ✓             
C2    C2 -> C1 -> N3 -> N2 -> N1 -> 0  N3         2    INDIRECT   3      ✓             
B2    B2 -> B1 -> N3 -> N2 -> N1 -> 0  N3         2    INDIRECT   3      ✓             
A2    A2 -> A1 -> N3 -> N2 -> N1 -> 0  N3         2    INDIRECT   3      ✓             
C3    C3 -> C2 -> C1 -> N3 -> N2 -> N1 -> 0 N3         3    INDIRECT   3      ✓             
A3    A3 -> A2 -> A1 -> N3 -> N2 -> N1 -> 0 N3         3    INDIRECT   3      ✓             
C4    C4 -> C3 -> C2 -> C1 -> N3 -> N2 -> N1 -> 0 N3         4    INDIRECT   3      ✓             

DIRECT = 4 | INDIRECT = 6 | Violations = 0

>>> INDIRECT غير صفري الآن — الاختبار فعلي.

======================================================================
[VERDICT — Code 35-A Redesigned]
======================================================================
الفصل بين عقد الشجرة وأعضاء الاختبار (الأوراق) هو التصحيح الحاسم.
في Code 35، كانت العقد الداخلية أعضاء، فدخلت في M*، واختفى INDIRECT.
في Code 35-A، الأعضاء = الأوراق فقط، فبقيت العقد الداخلية في V_out،
وظهرت حالات INDIRECT قابلة للاختبار.

=== DONE Code 35-A ===


________



17:00 – الثلاثاء – 1 ديسمبر 2026

ههههه! الآن وصلنا إلى الحالة التي كنا نبحث عنها. 🌳

Code35-A نجح في إنتاج استقبال غير مباشر حقيقي، وأظهر قانون الحاجز في عشر حالات من ، منها ست حالات INDIRECT.

لكن هناك نتيجة أعمق من مجرد نجاح الفحص: جميع الأوراق الأربع تتفرع من العنق نفسه، ولذلك فإن كل أزواجها تلتقي عند . هذا يجعل ، ويجعل الاختبار الحالي اختبارًا واضحًا لقانون الحاجز، لكنه ليس بعد اختبارًا غنيًا لتعدد نقاط الالتقاء.

### 1\. النتائج العددية

نجاح الاختبار البنيوي

| المؤشر          | النتيجة |
| --------------- | ------- |
| عدد عقد الشجرة  | 14      |
| أعضاء الاختبار  | 4 أوراق |
| طول العنق       | 4       |
| نهاية العنق     | N3      |
| عدد عقد         | 1       |
| عدد عقد         | 10      |
| DIRECT          | 4       |
| INDIRECT        | 6       |
| انتهاكات الحاجز | 0       |

### 2\. القانون الذي ظهر

لدينا:

L=4,\\qquad d_H(G_H)=L-1=3

ولكل عقدة ، استقبل مسارها أول عقدة من ، وهي هنا .

ومن ثم:

S(v)=d_H(v)-k(v)

وبما أن:

k(v)=d_H(v)-d_H(N3)

نحصل على:

\\boxed{S(v)=d_H(N3)=3}

إذن في الحالات العشر:

\\boxed{S(v)=3=L-1}

هذه ليست مصادفة في الجدول؛ إنها نتيجة جمع المسافات على المسار نفسه.

### 3\. قراءة حالات INDIRECT

| العقدة | المسافة إلى المستقبل |     | المستقبل |
| ------ | -------------------- | --- | -------- |
| C2     | 2                    | 3   | N3       |
| B2     | 2                    | 3   | N3       |
| A2     | 2                    | 3   | N3       |
| C3     | 3                    | 3   | N3       |
| A3     | 3                    | 3   | N3       |
| C4     | 4                    | 3   | N3       |

والنتيجة اللافتة أن طول المسار قبل الاستقبال يتغير، لكن قيمة تبقى ثابتة عند عمق نهاية العنق.

### 4\. الصياغة الرياضية المستخلصة

قانون الحاجز في الشجرة ذات العنق المشترك

لتكن لدينا شجرة موجهة نحو جذر ، وفيها سلسلة وحيدة من الجذر حتى العمق ، ولتكن نهايتها . إذا كان أول مستقبل على مسار عقدة يقع عند أو بعد ، فإن:

d_H(R(v))\\ge L-1

وبتعريف:

S(v)=d_H(v)-k(v)

حيث موضع المستقبل على مسار ، ينتج:

\\boxed{S(v)=d_H(R(v))\\ge L-1}

حالة Code35-A: تحقق الحد بالمساواة في جميع الحالات العشر.

### 5\. ما الذي ثبت وما الذي ننتقل إليه؟

* ثبت حسابيًا في هذه التجربة: ظهور 6 حالات استقبال غير مباشر، وصفر انتهاكات.

* ثبت بنيويًا في هذا التصميم: كل المسارات تمر عبر ، ولذلك يكون المستقبل الأول عنده.

* الخطوة التالية: بناء شجرة يكون فيها أكثر من نقطة التقاء داخل ، بحيث تستقبل بعض عقد عند نقاط داخلية مختلفة، لا عند وحده.

وهنا أريد أن ننتقل من اختبار مستقبل واحد إلى اختبار شبكة مستقبلات:

R(v)\\in\\{B_1,B_2,\\ldots,G_H\\}

ونختبر هل يبقى:

\\boxed{S(v)=d_H(R(v))\\ge L-1}

هذا هو Code35-B: Multiple Receivers — تعدد المستقبلات واختبار الحاجز العام.



_____________

