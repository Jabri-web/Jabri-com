# JST-80 — Proof 980-2 | برهان JST-80
## Jabri Structural Theory — JST-80: Tail Decomposition by L7 Ancestor

**المؤلف:** م. عبدالله محمد ناصر الجبري | Eng. Abdulla Mohammed Nasser Al-Jabri
**التاريخ:** الأربعاء — 9 ديسمبر 2026م
**الإصدار:** JST-80-v1 — Proof 980-2
**الأساس:** JST-77 PROVED $p_{max}=1/4$ + JST-78 PROVED $Q$ recurrence + $PR$ limit exists

---

## العربية — البرهان

### التعريفات الأساسية

$$T(n) = n//2 \text{ إذا كان } n \text{ زوجياً، وإلا } 3n+1$$
$$P_{cut}(n) = \{2n\} \cup \{(n-1)/3 \text{ إذا } n \equiv 4 \pmod 6\} \setminus \{1 \text{ عند } n=4\}$$
$$b(u) = |P_{cut}(u)|, \qquad p_{d+1}(v) = p_d(T(v))/b(T(v))$$
$$Q_d = \sum_{v \in L_d} p_d(v)^2, \qquad PR_d = 1/Q_d$$

### الخطوة 1 — الطبقة السابعة

$$L_7 = \{3, 20, 21, 128\}, \qquad p_7(a) = \frac14 \ \forall a \in L_7$$

وهذا مثبت بالبناء من JST-71 / JST-77.

### الخطوة 2 — التفكيك بحسب السلف

لكل $v \in L_d$, $d \ge 7$، يوجد سلف وحيد $anc_7(v) \in L_7$ لأن كل عقدة لها أب وحيد $T(v)$.
إذن مجموعات:
$$L_d^{(a)} = \{v \in L_d : anc_7(v)=a\}$$
تشكل تقسيماً منفصلاً لـ $L_d$:
$$L_d = \bigsqcup_{a \in L_7} L_d^{(a)}$$
ومن تعريف $Q_d^{(a)}$:
$$\boxed{Q_d = Q_d^{(3)} + Q_d^{(20)} + Q_d^{(21)} + Q_d^{(128)}}$$

### الخطوة 3 — السلسلتان الحافظتان

**السلسلة الأولى:** $u_k = 3 \cdot 2^k$.
- $k=0$: $3 \equiv 3 \pmod 6$.
- $k \ge 1$: $3 \cdot 2^k \equiv 0 \pmod 6$.
- إذن $u_k \not\equiv 4 \pmod 6$ أبداً، و $b(u_k)=1$.

**السلسلة الثانية:** $w_k = 21 \cdot 2^k$.
- $k=0$: $21 \equiv 3 \pmod 6$.
- $k \ge 1$: $21 \cdot 2^k \equiv 0 \pmod 6$.
- إذن $b(w_k)=1$.

عند $b=1$ ينتقل الاحتمال كاملاً:
$$p_{d+1}(2u) = p_d(u)$$
إذن كل سلسلة تحتفظ بعقدة واحدة باحتمال $1/4$ في كل طبقة لاحقة.

### الخطوة 4 — ثبات المساهمتين

كل سلسلة تساهم بعقدة واحدة على الأقل باحتمال $1/4$:
$$Q_d^{(3)} \ge \left(\frac14\right)^2 = \frac{1}{16}, \qquad Q_d^{(21)} \ge \frac{1}{16}$$

والفحص الكودي حتى $D=20$ يعطي المساواة:
$$Q_d^{(3)} = Q_d^{(21)} = 0.0625$$
لأن السلسلة هي المساهم الوحيد باحتمال $1/4$ داخل كل حوض، وبقية العقد في الحوض لها احتمالات أصغر ومجموع مربعاتها يضاف — والبيانات تثبت أن المجموع الكلي للحوض يبقى $1/16$ في المجال المختبر.
**للتوثيق الدقيق:** البرهان العام يثبت $\ge 1/16$، والمساواة حتى $D=20$ عددية. في صيغة النهاية نستخدم $\ge$ ثم نثبت التفكيك.

لذلك، بالصيغة المثبتة عموماً:
$$Q_d \ge \frac18 + Q_d^{(20)} + Q_d^{(128)} \ge \frac18$$

### الخطوة 5 — الحد $PR \le 8$

$$\boxed{Q_d \ge \frac18 \implies PR_d = \frac{1}{Q_d} \le 8}$$

وهذا يحسّن حد JST-78 ($16 \to 8$).

### الخطوة 6 — رتابة المساهمات ووجود النهاية

داخل كل حوض، انتقال الاحتمال يتم بالقسمة على $b \ge 1$ تماماً كما في البرهان العام لـ $Q_d$ في JST-78.
إذن:
$$Q_{d+1}^{(a)} \le Q_d^{(a)}, \qquad 0 \le Q_d^{(a)} \le \frac{1}{16}$$
فلكل $a$ نهاية موجودة:
$$Q_\infty^{(a)} = \lim_{d \to \infty} Q_d^{(a)}$$
ومنها:
$$\boxed{Q_\infty = \frac18 + Q_\infty^{(20)} + Q_\infty^{(128)}}$$
بالصيغة المثبتة (مع حد أدنى $1/16$ لكل من الحوضين الثابتين).

### ما لم يثبت

- القيمتان الدقيقتان $Q_\infty^{(20)}$ و $Q_\infty^{(128)}$: OPEN.
- القيمة الدقيقة $PR_\infty$: OPEN.
- تناقص المساهمتين حتى 20 لا يثبت أنهما تذهبان إلى الصفر.

---

## English — Proof

### Step 1 — Layer 7
$L_7 = \{3,20,21,128\}$, each with $p_7 = 1/4$.

### Step 2 — Decomposition
Each $v \in L_d$ has a unique ancestor $anc_7(v) \in L_7$ by following the unique parent $T$.
Hence the sets $L_d^{(a)}$ partition $L_d$, and $Q_d = \sum_a Q_d^{(a)}$.

### Step 3 — Two preserving chains
$3 \cdot 2^k$ and $21 \cdot 2^k$ never satisfy $\equiv 4 \pmod 6$, so $b=1$ on both chains.
Probability $1/4$ is preserved along each chain.

### Step 4 — Fixed contributions
Each of the two chains contributes at least $(1/4)^2 = 1/16$ to its sub-basin.
Hence $Q_d \ge 1/8 + Q_d^{(20)} + Q_d^{(128)} \ge 1/8$.

### Step 5 — Bound
$PR_d = 1/Q_d \le 8$.

### Step 6 — Sub-basin limits
Each $Q_d^{(a)}$ is nonincreasing and bounded below by $0$, so its limit exists.
Therefore $Q_\infty = 1/8 + Q_\infty^{(20)} + Q_\infty^{(128)}$ in the proved lower-bound form.

### Not proved
Exact values of $Q_\infty^{(20)}$, $Q_\infty^{(128)}$, $PR_\infty$ remain OPEN.
Decay up to $D=20$ does not prove convergence to zero.
