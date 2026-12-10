# JST-80 — Tail Decomposition by L7 Ancestor — Lemma 980-2
**Author:** Eng. Abdulla Mohammed Nasser Al-Jabri — Independent Researcher
**ORCID:** 0009-0003-3319-3822 | **Email:** jabri62018@gmail.com | **Website:** jabri-com.vercel.app | **Base:** Sana'a — Yemen
**Release:** JST-80-v1 — Paper 980 — inside JST v9.8.0 — Thursday, 10 December 2026
**Status:** PROVED (decomposition + bound) + NUMERICAL (contributions)
**Rule:** Computation is one thing. Interpretation is another. Proof is a third.
**From Sana'a to the World**


## Lemma JST-80 (Statement)

Let $L_7 = \{3,20,21,128\}$, $p_7(a)=1/4$ for each $a \in L_7$.
Let $Q_d = \sum_{v \in L_d} p_d(v)^2$, $Q_d^{(a)} = \sum_{anc_7(v)=a} p_d(v)^2$, $PR_d = 1/Q_d$.
Let $T(n)=n//2$ if $n$ even, else $3n+1$, and $b(u)=|P_{cut}(u)|$ with $P_{cut}(u)=\{2u\}\cup\{(u-1)/3 \text{ if } u\equiv 4\pmod 6\}$, 1 discarded at $u=4$.

Then:
1. **Decomposition:** $Q_d = Q_d^{(3)} + Q_d^{(20)} + Q_d^{(21)} + Q_d^{(128)}$.
2. **Fixed contributions:** $Q_d^{(3)} \ge 1/16$ and $Q_d^{(21)} \ge 1/16$.
4. **Bound:** $Q_d \ge 1/8$, hence $PR_d \le 8$ and $4 \le PR_\infty \le 8$.
5. **Limit decomposition:** $Q_\infty = 1/8 + Q_\infty^{(20)} + Q_\infty^{(128)}$ in proved form — existence of the limits, not their numerical values.

## Why this lemma, not a bigger claim

The lemma does NOT claim $Q_\infty^{(20)}$ or $Q_\infty^{(128)}$ go to zero.
It does NOT claim tree completeness $\bigcup L_d = \mathbb{N}^+$.
It does NOT claim Collatz.
It claims exactly what the proof proves: partition, two fixed contributions, bound, existence of limits.

## Precision — $P_{full}$ vs $P_{cut}$ vs `seen`

- $P_{full}(4)=\{8,1\}$ — the edge stays in the full rule; the cycle is NOT deleted.
- $P_{cut}$ is the layer-building mechanism (1 discarded at $u=4$).
- `seen` only prevents node duplication in layer building.

## Proof pointer

Full proof in `proof.md` / `proof-ar.md`. Code in `code.ipynb`. Independent re-run in `Reproduction.ipynb`.
Numerical check up to D=20: $L_7=\{3,20,21,128\}$, deleted=0, all asserts pass, $Q_{20}=0.132202$, $PR_{20}=7.5642$.

---
# JST-80 — تفكيك الذيل بحسب سلف الطبقة السابعة
**المؤلف:** م. عبدالله محمد ناصر الجبري — باحث مستقل
**ORCID:** 0009-0003-3319-3822 | **البريد:** jabri62018@gmail.com | **الموقع:** jabri-com.vercel.app | **القاعدة:** صنعاء — اليمن
**الإصدار:** JST-80-v1 — Paper 980 — ضمن JST v9.8.0 — الخميس، 10 ديسمبر 2026م
**الحالة:** PROVED (التفكيك + الحد) + NUMERICAL (المساهمات)
**القاعدة:** الحساب شيء، والتفسير شيء آخر، والبرهان شيء ثالث.
**من صنعاء إلى العالم**


## نص المبرهنة JST-80

$L_7 = \{3,20,21,128\}$، $p_7(a)=1/4$ لكل $a$.
$Q_d = \sum p_d^2$، $Q_d^{(a)} = \sum_{anc_7(v)=a} p_d^2$، $PR_d = 1/Q_d$.
1. **التفكيك:** $Q_d = Q_d^{(3)} + Q_d^{(20)} + Q_d^{(21)} + Q_d^{(128)}$.
2. **المساهمتان الثابتتان:** $Q_d^{(3)} \ge 1/16$ و $Q_d^{(21)} \ge 1/16$.
3. **الحد:** $Q_d \ge 1/8$، إذن $PR_d \le 8$، و $4 \le PR_\infty \le 8$.
4. **تفكيك النهاية:** $Q_\infty = 1/8 + Q_\infty^{(20)} + Q_\infty^{(128)}$ بالصيغة المثبتة.
