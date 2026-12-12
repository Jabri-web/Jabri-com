# JST — Jabri Structural Theory
# نظرية الجبري البنيوية

> **Accepted with Distinction… or Under Repair!**
> **مقبول بتقدير امتياز… أو تحت الإصلاح!**

> **Computation is one thing, interpretation is another, proof is a third.**
> **الحساب شيء، والتفسير شيء آخر، والبرهان شيء ثالث.**

---

## English | العربية

This README is the single entry point for 4 versions:
هذا الملف هو نقطة الدخول الواحدة لـ 4 نسخ:

| Version | النسخة | File | الملف | Status | الحالة |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **JST-Tree** | **شجرة الجبري** | `jst-tree.html` / `jst-tree.tex` | شجرة كولاتز الجذرية | PROVED + NUMERICAL | مثبت + عددي |
| **What-Tree** | **ما الشجرة؟** | `what-tree.html` / `what-tree.tex` | ما هي الشجرة؟ | PROVED | مثبت |
| **What-Story** | **ما القصة؟** | `what-story.html` / `what-story.tex` | قصة الرحلة | THEORETICAL | نظري |
| **What-Theory** | **ما النظرية؟** | `what-theory.html` / `what-theory.tex` | نظرية AB الكاملة | PROVED + OPEN | مثبت + مفتوح |

---

## 1. What is JST? | ما هي JST؟

### English
**JST — Jabri Structural Theory** studies structural probability on the rooted Collatz tree.

- **Root:** `1`
- **Forward map:** `T(n) = n/2` if `n` even, `3n+1` if `n` odd
- **Cut predecessors:** `P_cut(n) = {2n} ∪ {(n-1)/3 if n ≡ 4 (mod 6)}`, with `1` removed from `P_cut(4)` to break the cycle `4 → 2 → 1 → 4`
- **Layers:** `L_0 = {1}`, `L_{d+1} = ( ∪ P_cut(L_d) ) \ ( ∪_{j≤d} L_j )`
- **Arrival time:** `τ(u) = min{k ≥ 0 : T^k(u) = 1}`, if it exists

### العربية
**نظرية الجبري البنيوية JST** تدرس الاحتمال البنيوي على شجرة كولاتز الجذرية.

- **الجذر:** `1`
- **التحويل الأمامي:** `T(n) = n/2` إذا كان `n` زوجياً، و `3n+1` إذا كان فردياً
- **السوابق المقطوعة:** `P_cut(n) = {2n} ∪ {(n-1)/3 إذا n ≡ 4 (mod 6)}`، مع حذف `1` من `P_cut(4)` لكسر الحلقة `4 → 2 → 1 → 4`
- **الطبقات:** `L_0 = {1}`، `L_{d+1} = ( ∪ P_cut(L_d) ) \ ( ∪_{j≤d} L_j )`
- **زمن الوصول:** `τ(u) = min{k ≥ 0 : T^k(u) = 1}`، إذا وُجد

---

## 2. The 4 Versions | النسخ الأربع

### 2.1 JST-Tree | شجرة الجبري

**English:** The interactive tree. Up and down — from root to crown, from crown to root.
- Build layers up to `D = 8, 10, 12`
- Path for any `n` — e.g. `27` → `111` steps
- 3 independent certificates for the same journey: `T-descent`, `P_full-ascent`, `AB-affine`
- Cycle witness: `P_full(4) = {8, 1}` — never deleted, only `seen` prevents re-insertion

**العربية:** الشجرة التفاعلية. صعوداً وهبوطاً — من الجذر إلى التاج، ومن التاج إلى الجذر.
- بناء الطبقات حتى `D = 8, 10, 12`
- مسار أي `n` — مثال `27` → `111` خطوة
- 3 شهادات مستقلة لنفس الرحلة: هبوط `T`، صعود `P_full`، تآلفي `AB`
- شاهد الدورة: `P_full(4) = {8, 1}` — لا تُحذف أبداً، و `seen` يمنع إعادة الإدراج فقط

**Files | الملفات:**
- `jst-tree.png` — Tree L7 basins
- `jst-tree2.png` — Qd decomposition
- `jst-tree3.png` — Contribution per basin

### 2.2 What-Tree | ما الشجرة؟

**English:** What is the tree? A rooted tree where every node has a unique parent `T(u)`, and at most 2 children in `P_cut`.
- `BFS = TAU`: `L_d^BFS = {u : τ(u) = d}` on elements with finite τ — PROVED (JST-68)
- `Reverse Lemma`: `u ∈ P_cut(T(u))` for all `u ≠ 1` — PROVED (JST-65)
- `M3`: `|L_{d+1}| ≥ |L_d|` under adopted definitions — PROVED (JST-66/67)
- `Completeness`: `∪ L_d = ℕ⁺` — OPEN

**العربية:** ما هي الشجرة؟ شجرة جذرية لكل عقدة فيها أب وحيد `T(u)`، وابنان على الأكثر في `P_cut`.
- `BFS = TAU`: `L_d^BFS = {u : τ(u) = d}` على العناصر ذات τ منتهٍ — مثبت (JST-68)
- `لمّة العكس`: `u ∈ P_cut(T(u))` لكل `u ≠ 1` — مثبت (JST-65)
- `M3`: `|L_{d+1}| ≥ |L_d|` ضمن التعريفات المعتمدة — مثبت (JST-66/67)
- `الاكتمال`: `∪ L_d = ℕ⁺` — مفتوح OPEN

### 2.3 What-Story | ما القصة؟

**English:** What is the story? A journey from root to crown — and back.
> **Go from the root of Jabri's tree to its crown…**
> **You will surely return to its root, or scatter in space!**

- Every step must have a correct origin
- Every channel must satisfy its condition
- Every path must have a rebuildable record
- AB does not allow cheating on the way

**العربية:** ما القصة؟ رحلة من الجذر إلى التاج — والعودة.
> **اذهب من جذر شجرة الجبري إلى تاجها…**
> **ستعود حتماً لجذرها، أو تتبعثر في الفضاء!**

- كل خطوة يجب أن يكون لها أصل صحيح
- كل قناة يجب أن تستوفي شرطها
- كل مسار يجب أن يكون له سجل قابل لإعادة البناء
- AB لا تسمح بالغش في الطريق

### 2.4 What-Theory | ما النظرية؟

**English:** What is the theory? **AB Theory — DNA Words.**

Word `W = w1…wL`, `wi ∈ {E,O}`, read from root to member:
- `E(x) = 2x`
- `O(x) = (x-1)/3` — allowed only if `x ∈ ℤ_{>0}` and `x ≡ 4 (mod 6)`
- `Φ_W(x) = A(W)·x + B(W)`
- `A(W) = 2^e / 3^o` — depends on counts, not order
- `B(W) = - Σ_{j: wj=O} 2^{E_{>j}} / 3^{O_{>j}+1}`
- `R(W) = A(W) + B(W)` — the member at the root

**Full Acceptance:** `R_k ∈ ℤ_{>0}` for all `k`, and `R_{j-1} ≡ 4 (mod 6)` for every `j` where `w_j = O`.

**Example:** `EEEEO → A=16/3, B=-1/3, A+B=5`

**العربية:** ما النظرية؟ **نظرية AB — كلمات DNA.**

كلمة `W = w1…wL`، `wi ∈ {E,O}`، تُقرأ من الجذر إلى العضو:
- `E(x) = 2x`
- `O(x) = (x-1)/3` — مقبولة فقط إذا كان `x ∈ ℤ_{>0}` و `x ≡ 4 (mod 6)`
- `Φ_W(x) = A(W)·x + B(W)`
- `A(W) = 2^e / 3^o` — يعتمد على عدد القنوات، لا على ترتيبها
- `B(W) = - Σ_{j: wj=O} 2^{E_{>j}} / 3^{O_{>j}+1}`
- `R(W) = A(W) + B(W)` — العضو عند الجذر

**القبول الكامل:** `R_k ∈ ℤ_{>0}` لكل `k`، و `R_{j-1} ≡ 4 (mod 6)` لكل `j` حيث `w_j = O`.

**مثال:** `EEEEO → A=16/3, B=-1/3, A+B=5`

---

## 3. Status Table | جدول الحالة

| Item | البند | Status | الحكم |
| :--- | :--- | :--- | :--- |
| `P_full` definition | تعريف `P_full` | PROVED | ثبت |
| `seen` prevents re-insertion, edge stays in `P_full(4)={8,1}` | `seen` يمنع إعادة الإدراج، والحافة باقية | PROVED | ثبت |
| M1 — Predecessor characterization | M1 — توصيف السوابق | PROVED | ثبت |
| M2 — Branching bound `\|L_d\| ≤ 2^d` | M2 — حد التفرع | PROVED | ثبت |
| M3 — Monotonicity `\|L_{d+1}\| ≥ \|L_d\|` | M3 — الرتابة | PROVED | ثبت |
| M4 — `h(v)=d` on `L_d` | M4 — العمق | PROVED | ثبت |
| Lemma 2 — Forward/Reverse equivalence | Lemma 2 — التكافؤ | PROVED | ثبت |
| Separation Theorem | مبرهنة الفصل | PROVED | ثبت — تكافؤ، لا تثبت أي طرف |
| JST-80 — `Q_d ≥ 1/8`, `PR_d ≤ 8` | JST-80 — الحد `PR ≤ 8` | PROVED | ثبت |
| JST-79 — `PR_∞ ≈ 7.615` | JST-79 — القيمة العددية | NUMERICAL | عددي |
| Physical Model v5 | النموذج الفيزيائي v5 | THEORETICAL | نظري |
| **Every `n ∈ ℕ⁺` reaches 1** | **وصول كل `n` إلى 1** | **OPEN** | **حدسية كولاتز** |
| **`∪ L_d = ℕ⁺`** | **اكتمال الشجرة** | **OPEN** | **اكتمال الشجرة** |

---

## 4. Quick Start | البداية السريعة

### English
```bash
# 1. Open the tree
open jst-tree.html

# 2. Open the theory
open what-theory.html

# 3. Run the code (Python 3, no external libs)
python3 ab_audit.py

# 4. Compile TeX (XeLaTeX)
xelatex jst-80paper980ar.tex
xelatex jst-70paper970ar.tex