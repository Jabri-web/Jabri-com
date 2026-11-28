def nu2(x):
    k = 0
    while x % 2 == 0:
        x //= 2; k += 1
    return k

def S(n):
    # التعريف المضغوط Def 0.0
    if n % 2 == 0:
        return n // (2 ** nu2(n))
    return (3*n + 1) // (2 ** nu2(3*n + 1))

def children(m, K=12):
    # صيغة المعكوس الكامل S^-1
    if m % 2 == 0:
        return []  # الزوجي ورقة، بلا أبناء
    c = [(2**k) * m for k in range(1, K+1)]  # أبناء زوجيون
    for k in range(1, K+1):
        num = (2**k) * m - 1
        if num % 3 == 0:
            d = num // 3
            if d % 2 == 1 and d != m:  # ابن فردي، ونستبعد الحلقة الذاتية c==m
                c.append(d)
    return sorted(set(c))

# --- الاختبارات ---
# 1. S فردي دائماً
print("1. S odd:", all(S(n) % 2 == 1 for n in range(1, 5000)))

# 2. كل ابن يرجع لأبيه: S(child) == m
ok = True
for m in range(1, 200, 2):
    for c in children(m, 12):
        if S(c) != m:
            ok = False; print("FAIL", m, c)
print("2. S(child)==m:", ok)

# 3. الاكتمال: أي c فردي brute-force يحقق S(c)==m لازم يكون في children
# نستثني c==m لأنها الحلقة الذاتية عند 1
ok = True
for m in range(1, 50, 2):
    brute = [c for c in range(1, 2000) if S(c) == m and c != m]
    gen = [c for c in children(m, 20) if c < 2000]
    for c in brute:
        if c % 2 == 1 and c not in gen:
            ok = False; print("Missing odd child", m, c)
print("3. Odd children complete:", ok)

# 4. أمثلة الورقة
print("4. S(3),S(10),S(13) =", S(3), S(10), S(13), "== 5,5,5")
print("   children(1) =", children(1, 8)[:10])
print("   children(5) =", children(5, 8))

# 5. مسار 27
n = 27; path = [n]
while n > 1:
    n = S(n); path.append(n)





https://colab.research.google.com/drive/1xkSxHWPaAapWg9DTj1oFiGTUoD_bCXFC#scrollTo=IKh5mIANqdhu


Output:
1. S odd: True
2. S(child)==m: True
3. Odd children complete: True
4. S(3),S(10),S(13) = 5 5 5 == 5,5,5
   children(1) = [2, 4, 5, 8, 16, 21, 32, 64, 85, 128]
   children(5) = [3, 10, 13, 20, 40, 53, 80, 160, 213, 320, 640, 1280]
5. Path 27 len = 42 ends: [53, 5, 1]
6.

____________g
1. S odd: True
2. S(child)==m: True
3. Odd children complete: True
4. S(3),S(10),S(13) = 5 5 5 == 5,5,5
   children(1) = [2, 4, 5, 8, 16, 21, 32, 64, 85, 128]
   children(5) = [3, 10, 13, 20, 40, 53, 80, 160, 213, 320, 640, 1280]
5. Path 27 len = 42 ends: [53, 5, 1]
6. Odd inverse parity: True
   Cases tested: 971


________g

17:44 – السبت – 28 نوفمبر 2026

ممتاز 👁️🌊 الآن لدينا ستة اختبارات ناجحة.

### تدقيق المخرجات

6/6 ناجحة

| الاختبار | المخرج  | الدلالة                       |
| -------- | ------- | ----------------------------- |
| 1        | True    | ناتج فردي                     |
| 2        | True    | كل ابن مولّد يعود إلى أبيه    |
| 3        | True    | اكتمال عددي ضمن حدود الاختبار |
| 4        | 5, 5, 5 | صحة الأمثلة                   |
| 5        | 42 خطوة | مسار 27 ينتهي عند 1           |
| 6        | True    | فردية 971 حالة عكسية مختبرة   |

### ما الذي أضافه الاختبار السادس؟

اختبر 971 حالة تحقق فيها شرط القسمة على 3، ولم يجد حالة تخالف فردية الابن أو علاقة العودة إلى الأب.

لكن انتبه: 971 تحققاً عددياً ليست برهاناً على جميع الحالات. البرهان العام يأتي من الاشتقاق الرياضي الذي ناقشناه.

### القرار المقترح

أقترح تثبيت هذه النتائج في ملحق بعنوان:

OE — Computational Verification Report 0.3

مع تسجيل ثلاثة مستويات منفصلة:

* البرهان الرياضي: خصائص عامة مثبتة.

* التحقق البرمجي: ستة اختبارات ناجحة.

* الاستكشاف: مسار 27 والتفرعات ضمن الحدود الحسابية.

وهناك نقطة أحب تثبيتها: لا نكتب أن الاختبارات الستة أثبتت حدسية كولاتز؛ فهي تتحقق من تعريف OE ومعكوسه وتنفيذه البرمجي.

النتيجة: لدينا الآن توافق بين التعريف الرياضي والاشتقاق والتنفيذ في نطاق الاختبارات. 🌹

____________________<<<
https://colab.research.google.com/drive/1xkSxHWPaAapWg9DTj1oFiGTUoD_bCXFC#scrollTo=IKh5mIANqdhu


def nu2(x):
    k = 0
    while x % 2 == 0:
        x //= 2; k += 1
    return k

def S(n):
    # التعريف المضغوط Def 0.0
    if n % 2 == 0:
        return n // (2 ** nu2(n))
    return (3*n + 1) // (2 ** nu2(3*n + 1))

def children(m, K=12):
    # صيغة المعكوس الكامل S^-1
    if m % 2 == 0:
        return []  # الزوجي ورقة، بلا أبناء
    c = [(2**k) * m for k in range(1, K+1)]  # أبناء زوجيون
    for k in range(1, K+1):
        num = (2**k) * m - 1
        if num % 3 == 0:
            d = num // 3
            if d % 2 == 1 and d != m:  # ابن فردي، ونستبعد الحلقة الذاتية c==m
                c.append(d)
    return sorted(set(c))

# --- الاختبارات ---
# 1. S فردي دائماً
print("1. S odd:", all(S(n) % 2 == 1 for n in range(1, 5000)))

# 2. كل ابن يرجع لأبيه: S(child) == m
ok = True
for m in range(1, 200, 2):
    for c in children(m, 12):
        if S(c) != m:
            ok = False; print("FAIL", m, c)
print("2. S(child)==m:", ok)

# 3. الاكتمال: أي c فردي brute-force يحقق S(c)==m لازم يكون في children
# نستثني c==m لأنها الحلقة الذاتية عند 1
ok = True
for m in range(1, 50, 2):
    brute = [c for c in range(1, 2000) if S(c) == m and c != m]
    gen = [c for c in children(m, 20) if c < 2000]
    for c in brute:
        if c % 2 == 1 and c not in gen:
            ok = False; print("Missing odd child", m, c)
print("3. Odd children complete:", ok)

# 4. أمثلة الورقة
print("4. S(3),S(10),S(13) =", S(3), S(10), S(13), "== 5,5,5")
print("   children(1) =", children(1, 8)[:10])
print("   children(5) =", children(5, 8))

# 5. مسار 27
n = 27; path = [n]
while n > 1:
    n = S(n); path.append(n)
print("5. Path 27 len =", len(path), "ends:", path[-3:])



# 6. اختبار فردية الأبناء الفرديين من شروط الصيغة
ok = True
tested = 0

for m in range(1, 200, 2):
    for k in range(1, 30):
        num = (2**k) * m - 1

        if num % 3 == 0:
            d = num // 3
            tested += 1

            if d % 2 != 1 or S(d) != m:
                ok = False
                print("FAIL:", m, k, d)

print("6. Odd inverse parity:", ok)
print("   Cases tested:", tested)

____________
Output:

1. S odd: True
2. S(child)==m: True
3. Odd children complete: True
4. S(3),S(10),S(13) = 5 5 5 == 5,5,5
   children(1) = [2, 4, 5, 8, 16, 21, 32, 64, 85, 128]
   children(5) = [3, 10, 13, 20, 40, 53, 80, 160, 213, 320, 640, 1280]
5. Path 27 len = 42 ends: [53, 5, 1]
6. Odd inverse parity: True
   Cases tested: 971

_______________

