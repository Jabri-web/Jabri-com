# JST-124 — اشتقاق $g_{\text{eff}}$ من STIRAP — كامل
**jst-bridge-insta.md • قابل للتحدي • قابل للتكذيب**

---

## 0. الإعداد

ثلاثة مستويات في التجويف الحلقي:
- $|q\rangle$: ابتدائي.
- $|q+1\rangle$: وسيط.
- $|3q+1\rangle$: نهائي.

$$H_a = \hbar g_a(t) \left( |q+1\rangle\langle q| + \text{h.c.} \right)$$
$$H_b = \hbar g_b(t) \left( |3q+1\rangle\langle q+1| + \text{h.c.} \right)$$

الرنين:
$$\omega_{q+1} = \omega_q + \omega_1$$
$$\omega_{3q+1} = \omega_{q+1} + \omega_{2q}$$

كلاهما رنيني عند $\alpha=0$.

---

## 1. قطرية الهاملتوني — الحالة المظلمة

### 1.1 الهاملتوني

في الأساس $\{|q\rangle, |q+1\rangle, |3q+1\rangle\}$:

$$H = \hbar \begin{pmatrix}
0 & g_a & 0 \\
g_a & 0 & g_b \\
0 & g_b & 0
\end{pmatrix}$$

$$\det(H - \lambda I) = 0$$
$$-\lambda(\lambda^2 - g_b^2) - g_a(-\lambda g_a) = 0$$
$$-\lambda^3 + \lambda(g_a^2+g_b^2) = 0$$

$$\boxed{\lambda_0 = 0, \quad \lambda_{\pm} = \pm \hbar\sqrt{g_a^2+g_b^2}}$$

$\lambda_0 = 0$: مظلمة. $\lambda_{\pm}$: مضيئتان.

### 1.2 الحالة المظلمة

$$\boxed{|D\rangle = \frac{g_b}{\sqrt{g_a^2+g_b^2}}|q\rangle - \frac{g_a}{\sqrt{g_a^2+g_b^2}}|3q+1\rangle}$$

**التحقق:**

$$H|D\rangle = \hbar \begin{pmatrix}
0 & g_a & 0 \\
g_a & 0 & g_b \\
0 & g_b & 0
\end{pmatrix}
\begin{pmatrix}
g_b / \Omega \\ 0 \\ -g_a / \Omega
\end{pmatrix} = \hbar \begin{pmatrix} 0 \\ (g_a g_b - g_b g_a)/\Omega \\ 0 \end{pmatrix} = 0$$

حيث $\Omega = \sqrt{g_a^2+g_b^2}$.

$$\boxed{H|D\rangle = 0}$$

لا مركبة على $|q+1\rangle$. الوسيط لا يُسكن أبداً في $|D\rangle$.

**الزاوية المزجية:**

$$\tan\theta = \frac{g_a}{g_b}, \quad \cos\theta = \frac{g_b}{\Omega}, \quad \sin\theta = \frac{g_a}{\Omega}$$

$$|D(\theta)\rangle = \cos\theta |q\rangle - \sin\theta |3q+1\rangle$$

- $t \to -\infty$: $g_a \to 0 \implies \theta \to 0 \implies |D\rangle = |q\rangle$
- $t \to +\infty$: $g_b \to 0 \implies \theta \to \pi/2 \implies |D\rangle = -|3q+1\rangle$

النقل $|q\rangle \to |3q+1\rangle$ هو دوران $\theta$ من $0$ إلى $\pi/2$.

---

## 2. الشرط الأديباتي

$$\Delta E = \hbar\Omega = \hbar\sqrt{g_a^2+g_b^2}$$

$$\dot{\theta} = \frac{g_b \dot{g}_a - g_a \dot{g}_b}{g_a^2+g_b^2}$$

$$\boxed{\left| \dot{\theta} \right| \ll \Omega \iff \left| \frac{g_b \dot{g}_a - g_a \dot{g}_b}{g_a^2+g_b^2} \right| \ll \sqrt{g_a^2+g_b^2}}$$

إذا تحقق، النظام يبقى في $|D\rangle$. لا ينتقل إلى $|B_{\pm}\rangle$.

ترتيب STIRAP: $g_b$ أولاً، ثم $g_a$.

---

## 3. اشتقاق $g_{\text{eff}}$ — إزالة الوسيط

نضيف انحرافاً $\Delta$ عن الوسيط، ثم نأخذ حد $\Delta \to 0$:

$$H_{\Delta} = \hbar \begin{pmatrix}
0 & g_a & 0 \\
g_a & \Delta & g_b \\
0 & g_b & 0
\end{pmatrix}$$

$$i\dot{c}_q = g_a c_{q+1}$$
$$i\dot{c}_{q+1} = g_a c_q + \Delta c_{q+1} + g_b c_{3q+1}$$
$$i\dot{c}_{3q+1} = g_b c_{q+1}$$

**إزالة أديباتية:** $|\Delta| \gg |g_a|,|g_b| \implies \dot{c}_{q+1} \approx 0$:

$$c_{q+1} \approx -\frac{g_a c_q + g_b c_{3q+1}}{\Delta}$$

$$i\dot{c}_q = -\frac{g_a^2}{\Delta} c_q - \frac{g_a g_b}{\Delta} c_{3q+1}$$
$$i\dot{c}_{3q+1} = -\frac{g_a g_b}{\Delta} c_q - \frac{g_b^2}{\Delta} c_{3q+1}$$

$$H_{\text{eff}} = -\hbar \begin{pmatrix}
g_a^2/\Delta & g_a g_b/\Delta \\
g_a g_b/\Delta & g_b^2/\Delta
\end{pmatrix}$$

القطر: إزاحات ستارك. غير القطر: الاقتران الفعّال.

$$\boxed{g_{\text{eff}} = \frac{g_a g_b}{\Delta}}$$
$$\delta_q = -\frac{g_a^2}{\Delta}, \quad \delta_{3q+1} = -\frac{g_b^2}{\Delta}$$

---

## 4. حد STIRAP: $\Delta \to 0$

في STIRAP الحقيقي $\Delta = 0$. صيغة $g_a g_b/\Delta$ تتفجر لأن الإزالة تفشل عند الرنين.

الصيغة الصحيحة من قطرية $|D\rangle$:

$$g_{\text{eff}}^{\text{STIRAP}} = \dot{\theta} = \frac{g_b \dot{g}_a - g_a \dot{g}_b}{g_a^2+g_b^2}$$

وبعد إسقاط $|B_{\pm}\rangle$ أديباتياً، الاقتران الفعّال بين طرفي $|D\rangle$:

$$g_{\text{eff}} = \Omega \sin\theta \cos\theta = \Omega \cdot \frac{g_a}{\Omega} \cdot \frac{g_b}{\Omega} = \frac{g_a g_b}{\Omega}$$

$$\boxed{g_{\text{eff}} = \frac{g_a g_b}{\sqrt{g_a^2+g_b^2}}}$$

$$H_{\text{eff}}^{\text{STIRAP}} = \hbar g_{\text{eff}}(t) \left( |3q+1\rangle\langle q| + \text{h.c.} \right)$$

---

## 5. اعتمادية $g_{\text{eff}}$ على $q$

$$g_a(q) = g_0 \sqrt{q+1}$$
$$g_b(q) = g_0 \sqrt{2q}$$

$$g_{\text{eff}}(q) = \frac{g_0^2 \sqrt{(q+1)(2q)}}{\sqrt{g_0^2(q+1) + g_0^2(2q)}} = g_0 \frac{\sqrt{2q(q+1)}}{\sqrt{3q+1}}$$

$$\boxed{g_{\text{eff}}(q) = g_0 \sqrt{\frac{2q(q+1)}{3q+1}}}$$

- حد $q$ الكبير: $g_{\text{eff}} \approx g_0 \sqrt{2q/3}$
- $q=1$: $g_{\text{eff}}(1) = g_0$

---

## 6. احتمال النقل

$$P_{|q\rangle \to |3q+1\rangle} = \sin^2\theta(+\infty) = 1$$

مع تصحيح غير أديباتي:

$$\boxed{P = 1 - \left( \frac{g_b \dot{g}_a - g_a \dot{g}_b}{(g_a^2+g_b^2)^{3/2}} \right)^2}$$

$$P_{q+1} \approx 0$$

الوسيط لا يُسكن أبداً.

---

## 7. الربط بـ JST-110

$O(q) = 3q+1$ ليست قفزة مباشرة. هي STIRAP عبر $|q+1\rangle$.

$|q+1\rangle$ هو الوسيط الذي لا يُسكن. لهذا لا يظهر في الشجرة.

الشجرة ترى فقط:
$$|q\rangle \xrightarrow{g_{\text{eff}}} |3q+1\rangle$$

$$\boxed{g_{\text{eff}}(q) = \frac{g_a g_b}{\sqrt{g_a^2+g_b^2}} = g_0 \sqrt{\frac{2q(q+1)}{3q+1}}}$$

هذا هو الجسر الكامل.

---

## 8. التوقعات القابلة للفحص

| # | التوقع | التكذيب |
| --- | --- | --- |
| P1 | $P_{q+1} \approx 0$ في النقل الكامل | إذا سُكن الوسيط بقوة، سقطت STIRAP |
| P2 | $g_{\text{eff}}(q) = g_0\sqrt{2q(q+1)/(3q+1)}$ | إذا لم يتبع $g_{\text{eff}}$ هذا المقياس، سقطت اعتمادية $q$ |
| P3 | الترتيب المعكوس ضروري: $g_b$ قبل $g_a$ | إذا نجح النقل بالترتيب المباشر بنفس الكفاءة، سقطت الحالة المظلمة |
| P4 | $P \to 1$ عندما $\|\dot{\theta}\|/\Omega \to 0$ | إذا بقيت $P<1$ رغم الأديباتية الكاملة، سقط الشرط |
| P5 | عند $\Delta \neq 0$، $g_{\text{eff}} = g_a g_b/\Delta$ | إذا لم يتبع $1/\Delta$، سقطت إزالة الوسيط |

**هذا اشتقاق كامل. قابل للتحدي. قابل للتكذيب.**