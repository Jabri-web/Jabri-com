# JST-80 — Lemma 980-2 | لِمّة JST-80
## Jabri Structural Theory — JST-80: Tail Decomposition by L7 Ancestor

**المؤلف:** م. عبدالله محمد ناصر الجبري | Eng. Abdulla Mohammed Nasser Al-Jabri
**التاريخ:** الأربعاء — 9 ديسمبر 2026م
**الإصدار:** JST-80-v1 — Lemma 980-2
**الحالة:** PROVED (decomposition + bound) + NUMERICAL (contribs)

---

## العربية أولاً

### 1. المشكلة

بعد JST-77 (ثبات $p_{max}=1/4$) و JST-78 (وجود نهاية $PR$)، بقي السؤال:
من أين يأتي مقدار $Q_d$ فوق الحد $1/8$؟

JST-80 يجيب بالتفكيك بحسب السلف في الطبقة السابعة.

### 2. التعريفات

$$L_7 = \{3, 20, 21, 128\}, \qquad p_7(a) = \frac14$$

لكل $v \in L_d$, $d \ge 7$، نعرّف سلفه $anc_7(v) \in L_7$ بتتبع الأب الوحيد $T$ حتى الطبقة 7.

$$Q_d = \sum_{v \in L_d} p_d(v)^2, \qquad Q_d^{(a)} = \sum_{v:\, anc_7(v)=a} p_d(v)^2$$

### 3. اللمة

**Lemma 80-1 (التفكيك):**
$$Q_d = Q_d^{(3)} + Q_d^{(20)} + Q_d^{(21)} + Q_d^{(128)}$$

**Lemma 80-2 (الثبات):**
$$Q_d^{(3)} = Q_d^{(21)} = \frac{1}{16} \quad \forall d \ge 7$$

**Lemma 80-3 (الرتابة الفرعية):**
$$Q_{d+1}^{(a)} \le Q_d^{(a)} \quad \forall a \in L_7$$

**Lemma 80-4 (الحد):**
$$Q_d \ge \frac18, \qquad PR_d \le 8$$

**Lemma 80-5 (تفكيك النهاية):**
$$Q_\infty = \frac18 + Q_\infty^{(20)} + Q_\infty^{(128)}$$

### 4. التصنيف

| الادعاء | الحالة |
|---|---|
| التفكيك | PROVED |
| ثبات مساهمتي 3 و 21 | PROVED |
| $Q_d \ge 1/8$ | PROVED |
| $PR_d \le 8$ | PROVED |
| وجود نهاية كل مساهمة | PROVED |
| قيم المساهمات حتى 20 | NUMERICAL |
| $Q_\infty^{(20)}$, $Q_\infty^{(128)}$ | OPEN |
| قيمة $PR_\infty$ | OPEN |

---

## English

### 1. Problem

After JST-77 ($p_{max}=1/4$) and JST-78 (existence of $\lim PR$), the remaining question is:
where does the excess of $Q_d$ above $1/8$ come from?

JST-80 answers by decomposition by ancestor in layer 7.

### 2. Definitions

$$L_7 = \{3, 20, 21, 128\}, \qquad p_7(a) = \frac14$$

For $v \in L_d$, $d \ge 7$, $anc_7(v)$ is obtained by following the unique parent $T$ back to layer 7.

### 3. Lemma

**Lemma 80-1 (Decomposition):** $Q_d = \sum_{a \in L_7} Q_d^{(a)}$.
**Lemma 80-2 (Persistence):** $Q_d^{(3)} = Q_d^{(21)} = 1/16$ for all $d \ge 7$.
**Lemma 80-3 (Sub-basin monotonicity):** $Q_{d+1}^{(a)} \le Q_d^{(a)}$.
**Lemma 80-4 (Bound):** $Q_d \ge 1/8$, $PR_d \le 8$.
**Lemma 80-5 (Limit decomposition):** $Q_\infty = 1/8 + Q_\infty^{(20)} + Q_\infty^{(128)}$.

### 4. Classification

Same as Arabic table above. Numerical values up to $D=20$ are verification only.
The exact values of $Q_\infty^{(20)}$, $Q_\infty^{(128)}$ and $PR_\infty$ remain OPEN.
