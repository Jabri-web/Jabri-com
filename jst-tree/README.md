# JST — شجرة الجبري
# Jabri Structural Theory — The Mirror-Tree Structural Framework

> **الإصدار:** `v9.4.0` — **نسخة الورقة:** `JST v1.4.2` — **الملف الرئيسي:** `jst-tree-en.tex`
> **التاريخ:** 6 ديسمبر 2026 — **من صنعاء — في نطاقنا.**

---

# القسم العلوي — عربي

## القاعدة الذهبية

> الحساب شيء، والتفسير شيء آخر، والبرهان شيء ثالث.
> ابقَ في نطاقك. كن مبدعاً فيه.

## المشكلة

هل يتغير شكل التفرع عندما ننتقل من عقدة إلى ابنها؟
وهل يمكن تمييز القطع `CUT` عن الاستمرار `NO CUT` بقاعدة واحدة قابلة للاختبار؟

## فلسفة الليلة — المرآة والشجرة

- `Core` = الطور = `θ + 1` = صورة عند `θ = 0` | `-1` = ظل عند `θ = π` | العودة عند `θ = 2π` هي `s''`، لا `s`.
- `X` قبل `V`: `X'` = مرآة `(X)`، و `V = dX/dt`.
- الشجرة: جذر — ساق — أغصان — تاج، ومرآتها `s''`: مرآة — أغصان — ساق — جذر.
- الرسم يصف ما بنيناه، ولا يثبت ما لم نبرهنه.
- التعريف يُجمّد، والرسم يستكشف، والبرهان يُكتسب.
- لا نمنح الشجرة صفة الاكتمال قبل البرهان.

## التعريفات المثبتة

- `d_direct(v)` = عدد الأبناء المباشرين.
- `d_effective(v)` = `0` إذا كان `d_direct ≤ 1`، وإلا `= d_direct` — نستبعد غير المتفرع.
- القاعدة: الحافة `u → v` هي `CUT` إذا كان `d(u) ≠ d(v)`، وإلا فهي `NO CUT`.

## العقدة 21 والقطع

- في الرسم الخام (18 حافة): العقدة `21` لها أبوان: `32` و `64` — هو رسم موجّه ذو التقاء، وليس شجرة بعد.
- في الرسم المصحح (17 حافة) في `JST-12`: نحذف الحافة غير القانونية `32 → 21`، لأن `T(21) = 64`.
- نحذف الحافة، لا العقدة. العقدة `1` باقية جذرا.
- `P_full(m) = {2m} ∪ {(m-1)/3}` إذا كان `m ≡ 4 (mod 6)`، وإلا `{2m}`.
- `P_cut(4) = {8}`، و `P_cut(m) = P_full(m)` عند `m ≠ 4`.

## ما ثبت

- `M1`: `|P_full(n)| = 2 ⟺ n ≡ 4 (mod 6)` — برهان جبري.
- `M2`: وحدانية الأب وحدود السوابق.
- `M4`: `h(v) = d` على الحوض `B1` فقط، حيث `h(n) = min{k ≥ 0 : T^k(n) = 1}`.
- `JST Lemma 1`: هوية المرآة، على النطاق المضبوط.
- `JST Lemma 2`: التغطية الدقيقة — الشجرة المقطوعة = الأعداد الواصلة إلى `1`.
- نظرية التكافؤ: `n ∈ L_d ⟺ h(n) = d`، و `⋃ L_d = B1`.

## ما تعلّق

- **M3: معلّق — SUSPENDED** — حتى يكتمل ترتيب الاعتماد:
  تعريف `h` ← `M4` ← `φ(u) = 2u` يقع فعلاً في `L_{d+1}` ← الحقن ← `M3`.
- الفحص العددي لصيغة أحجام الطبقات حتى العمق `24` يبقى تأكيداً مستقلاً، لا مصدر البرهان.

## ما هو عددي — بالنطاقات

- `JST-22-A`: لا تكرار حتى العمق `16` على `P_cut`.
- `JST-23`: لا تكرار حتى العمق `24`، عدد العقد `868`، و `max_h = 350` عند `n = 77031`، و `N = 100000`.
- `JST-24`: مطابقة العمق، `734` عدداً لها `h ≤ 24`.
- `JST-25`: تدقيق انحدار، `N = 20000`، لا فشل وصول، لا عكس سيئ.
- `Code132-B`: ستة أعماق.
- `JST-26`: فحوص `M1 / M2` العددية حتى `5000`، وتكرار `M3` حتى العمق `24`.
- `PASS` تعني اجتياز الاختبارات المحددة ضمن النطاق المعلن. لا تغني عن البرهان الرياضي المستقل.

## JST-21 — الصيغة المعتمدة

> `JST-21: FAIL` على الرسم العكسي الكامل، كاشفاً التكرار المرتبط بالدورة. البناء المقطوع المصحح يُتحقق منه لاحقاً في `JST-22` و `JST-22-A`.

- الفشل ليس عيباً نخفيه. هو جزء من تاريخ اكتشاف لماذا نحتاج القطع.
- على `P_full`: `FAIL` — تكرارات `[(1, 0, 3)]` — كاشف دورة.
- على `P_cut`: `PASS` — لا تكرار.

## النموذج الفيزيائي

- **نظري — نموذج مقترح فقط، غير مختبر — THEORETICAL**
- `Q(d) = N0 · η^d`
- الصيغة القديمة `Q(d) = N0 · |L_d| · η^d` مرفوضة في النموذج المعلن.
- لا تجربة، لا قياس، لا بيانات.
- لا طاقة محفوظة، لا إنتروبيا، لا طيف كمومي، لا هاملتوني.

## أسئلة مفتوحة — في نطاقنا فقط

- هل يمتد حد النسبة إلى بذور أخرى خارج العائلات الأربع؟
- هل تبقى `16` في المرتبة الأولى للأعماق `25` إلى `40`؟
- هل تمتد `Lemma C` إلى العائلة التالية بعد `a = 61`؟
- ماذا يقيس النموذج البصري المتفرع عندما يُبنى للأعماق `16` إلى `24`؟
- هل يمكن تمديد `Code132-B` من ستة أعماق إلى الأعماق `16` إلى `24`؟
- هل يبقى المستويان `(0,2)` و `(2,0)` ثابتين على شجرة جديدة لم تُستخدم في `JST-4B`؟

## خارج نطاقنا — متروك لأصحابه

- اكتمال الحوض `⋃ L_d = ℕ⁺`
- حدسية كولاتز
- وحدانية الدورة

## لماذا إنجليزي فقط؟

هذا الإصدار ينشر النسخة الإنجليزية فقط. النسخة العربية مؤجلة إلى ملف مستقل، بعد تثبيت النسخة الإنجليزية. هذا يتجنب فشل البناء `polyglossia + Amiri + RTL + tabularx + listings` الذي أوقف الترجمة عند صفحتين في المسودة ثنائية اللغة.

## ما أُصلح في `v1.4.2`

- إصلاح البناء: `tcolorbox` بدون خيار `breakable` في الحزمة، و `polyglossia` محذوفة في النسخة الإنجليزية.
- توحيد النسخة: `JST v1.4.2` في كل مكان، بلا انجراف `v8 Final / v9.4.0` داخل الورقة.
- `JST-5` و `JST-6`: موجودان، بمخرجات كاملة.
- `M4`: معرّف على `B1` فقط.
- `Lemma 2`: `⋃ L_d = B1` مثبت، و `= ℕ⁺` مفتوح خارج النطاق.
- خطأ `BigInt` مسجّل: `3n*n+1n` و `2n*n` في `JST-17 v3/v4`، والإصلاح محصور في الموضعين.
- `JST-4B` إلى `JST-7` موسومة `RAW GRAPH AUDIT` (18 حافة)، مصححة في `JST-12` (17 حافة).

## ملفات هذا المجلد

- `jst-tree-en.tex` — الورقة الرئيسية، إنجليزي فقط.
- `jst-tree.html` — نسخة الويب.
- `jst-theory.html` — صفحة النظرية.
- `jst-index.html` — الفهرس.
- `jst_full_reproduction.py` — سكربت إعادة الإنتاج.
- `jst-reproduction.html` — الكود الكامل والمخرجات.
- الصور: `jabri-tree.png`، `oe-tree1.png`، `oe-tree2.png`، `oe-tree3.png`، `oe-tree4.png`، `jst-tree6.png`
- كل الملفات أعلاه تُحمَّل من نفس المجلد `/jst-tree/` — لا روابط خارجية للملفات.

## سجل النشر — `v9.4.0`

1. **مستودع GitHub:** https://github.com/Jabri-web/Jabri_Checkout
2. **الإصدار:** https://github.com/Jabri-web/Jabri_Checkout/releases/tag/v9.4.0
3. **سجل Zenodo:** https://zenodo.org/records/24900465
4. **DOI:** https://doi.org/10.5281/zenodo.24900465
5. **OpenAIRE:** https://explore.openaire.eu/search/result?pid=10.5281%2Fzenodo.24900465

> تنبيه: صيغة `Zenodo` تظهر 29 اسماً لأنها سحبت مساهمي `GitHub` تلقائياً. هؤلاء ليسوا مؤلفي ورقة `JST`. مؤلف الورقة هو `Abdulla Al-Jabri` فقط. و `DOI` أعلاه هو `DOI` سجل السوفتوير `v9.4.0`، وليس `DOI` مخصصاً لورقة `JST` وحدها.

**للاستشهاد بالورقة:**

> Jabri, A. (2026). *JST - Jabri Tree: Branching, Cut, and Equivalence: From the Given Graph to the Cut Tree.* Version JST v1.4.2. Release v9.4.0. Zenodo. https://doi.org/10.5281/zenodo.24900465

**للاستشهاد بالسوفتوير:**

> Jabri-web/Jabri_Checkout: v9.4.0 - JST. Jabri Structural Theory (Version v9.4.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.24900465

---

---

## JST — الشجرة شاهدة على بنيتها
### Tree Self-Description Protocol

> لا نثق في الشجرة لأنها أعلنت أنها سليمة؛ نثق في الشهادة بقدر ما يستطيع مدقق مستقل إعادة فحصها.

**البروتوكول في ثلاث خطوات:**
1. **الإنتاج:** تطبيق القواعد ينتج شجرة `T`.
2. **الوصف الذاتي:** `T` تصدر `Certificate(T)` — أرقاماً وقوائم، لا أحكاماً.
3. **التحقق المستقل:** مدقق مستقل يعيد حساب `Certificate(T)` من `T` نفسها. التطابق = قبول. الاختلاف = رفض.

| الخاصية | ما تصفه الشجرة |
| --- | --- |
| `Domain` | مجال الشجرة |
| `Vertices` | عدد العقد |
| `Edges` | عدد الحواف |
| `Roots` | الجذور |
| `Parents` | علاقات الأبوة |
| `Children` | علاقات الأبناء |
| `Basins` | الأحواض |
| `Depth` | العمق |
| `Leaves` | الأوراق |
| `Cycles` | الدورات |
| `Components` | المكونات المتصلة |
| `Pruning` | الحواف التي قُلّمت |
| `Status` | حالة سلامة البنية |

**`JST Tree Certificate` — نموذج تصوري، ليس نتيجة تنفيذ فعلية:**
- `Vertices = N` — `Edges = E` — `Basins = B` — `Cycles = C` — `Multiple-parent nodes = M`

**الهوية:** هوية الشجرة `ID(T)` دالة على الثلاثي `(V, E, Pruning)`. أي تغيير في عقدة واحدة، أو حافة واحدة، أو حافة مقلّمة واحدة، يعطي هوية جديدة وشهادة جديدة.

## JST Density — من الكثافة المحلية إلى الكثافة الكونية

تشبيه كثافة هيغز هنا استعارة تفسيرية، وليس ادعاءً فيزيائياً. نحن لا ندّعي أن `JST` تثبت هيغز، ولا أن هيغز تثبت `JST`.

**1. كثافة التفرع:**
`ρ_branch(d) = |{v in L_d : d_effective(v) > 0}| / |L_d|`

**2. كثافة القطع:**
`ρ_cut(d) = |Pruning ∩ L_d| / |E_d|`

**3. كثافة البذور:**
`ρ_prime(d) = |{v in L_d : v is prime}| / |L_d|`

**التحول:** كثافة التفرع المحلية في عقدة → كثافة الطبقة → كثافة الشجرة كلها → كثافة الحوض `B1`.

**`prime` هو البذرة، لا الضوء.** الضوء هو فعل التطبيق. البذرة تحمل داخلها إمكانات الفروع كلها.

**الصيغة التأسيسية المعتمدة:**
> الشجرة البنيوية في `JST` نظام تحويلي منتج ومتفاعل، وليست رسماً ساكناً. تنشأ فروعها من تطبيق قواعد التحويل، وتمثل طبقاتها نواتج العمليات السابقة، ويُستخدم التقليم لضبط العلاقات غير القانونية والمحافظة على سلامة البنية. أما تشبيه البناء الضوئي فهو استعارة تفسيرية تصف الإنتاج والنمو، وليس ادعاءً بوجود عملية بيولوجية فعلية.

---

# Lower Section — English

## Golden Rule

> Computation is one thing, interpretation is another, proof is a third.
> Stay in your domain. Be creative in it.

## Problem

Does the branching shape change when we move from a node to its child?
Can `CUT` be distinguished from `NO CUT` by one testable rule?

## Tonight's Philosophy — Mirror and Tree

- `Core` = phase = `θ + 1` = image at `θ = 0` | `-1` = shadow at `θ = π` | return at `θ = 2π` is `s''`, not `s`.
- `X` before `V`: `X'` = mirror `(X)`, and `V = dX/dt`.
- Tree: root — trunk — branches — crown, and its mirror `s''`: mirror — branches — trunk — root.
- The drawing describes what we built, it does not prove what we did not prove.
- Definition is frozen, drawing explores, proof is earned.
- Do not grant the tree completeness before proof.

## Fixed Definitions

- `d_direct(v)` = number of direct children.
- `d_effective(v)` = `0` if `d_direct ≤ 1`, else `= d_direct` — exclude non-branching.
- Rule: edge `u → v` is `CUT` if `d(u) ≠ d(v)`, else `NO CUT`.

## Node 21 and the Cut

- In the raw graph (18 edges): node `21` has two parents: `32` and `64` — a directed merging graph, not yet a tree.
- In the corrected graph (17 edges) in `JST-12`: delete the illegal edge `32 → 21`, because `T(21) = 64`.
- Delete the edge, not the node. Node `1` stays as root.
- `P_full(m) = {2m} ∪ {(m-1)/3}` if `m ≡ 4 (mod 6)`, else `{2m}`.
- `P_cut(4) = {8}`, and `P_cut(m) = P_full(m)` for `m ≠ 4`.

## What Is Proved

- `M1`: `|P_full(n)| = 2 ⟺ n ≡ 4 (mod 6)` — algebraic proof.
- `M2`: Unique parent and predecessor bounds.
- `M4`: `h(v) = d` on the basin `B1` only, where `h(n) = min{k ≥ 0 : T^k(n) = 1}`.
- `JST Lemma 1`: Mirror Identity, on the controlled domain.
- `JST Lemma 2`: Exact coverage — cut tree = numbers reaching `1`.
- Equivalence Theorem: `n ∈ L_d ⟺ h(n) = d`, and `⋃ L_d = B1`.

## What Is Suspended

- **M3: SUSPENDED** — until the approval order is completed:
  definition of `h` → `M4` → `φ(u) = 2u` actually lies in `L_{d+1}` → injectivity → `M3`.
- Numerical check of the layer-size formula up to depth `24` remains independent confirmation, not the source of proof.

## What Is Numerical — With Ranges

- `JST-22-A`: No duplication up to depth `16` on `P_cut`.
- `JST-23`: No duplication up to depth `24`, `868` nodes, `max_h = 350` at `n = 77031`, `N = 100000`.
- `JST-24`: Depth matching, `734` numbers with `h ≤ 24`.
- `JST-25`: Regression audit, `N = 20000`, no arrival failure, no bad reverse.
- `Code132-B`: Six depths.
- `JST-26`: `M1 / M2` numerical checks up to `5000`, `M3` recurrence up to depth `24`.
- `PASS` means passing the specified tests within the stated scope. It does not replace independent mathematical proofs.

## JST-21 — Approved Wording

> `JST-21: FAIL` on the full inverse graph, exposing the cycle-related duplicate. The corrected cut construction is subsequently validated in `JST-22` and `JST-22-A`.

- The failure is not a defect to hide. It is part of the history of discovering why the cut is needed.
- On `P_full`: `FAIL` — Duplicates `[(1, 0, 3)]` — cycle detector.
- On `P_cut`: `PASS` — no duplication.

## Physical Model

- **THEORETICAL — proposed model only, not tested**
- `Q(d) = N0 · η^d`
- Old formula `Q(d) = N0 · |L_d| · η^d` is rejected in the stated model.
- No experiment, no measurement, no data are reported.
- No conserved energy, no entropy, no quantum spectrum, no Hamiltonian.

## Open Questions — In Our Domain Only

- Does the ratio bound extend to other seeds beyond the four families?
- Does `16` remain in first place for depths `25` to `40`?
- Does `Lemma C` extend to the next family after `a = 61`?
- What does the optical branching network measure when built for depths `16` to `24`?
- Can `Code132-B` be extended from six depths to depths `16` to `24`?
- Do Levels `(0,2)` and `(2,0)` stay fixed on a new tree not used in `JST-4B`?

## Outside Our Domain — Left to Its Owners

- Basin completeness `⋃ L_d = ℕ⁺`
- Collatz conjecture
- Uniqueness of the cycle

## Why English Only?

This release publishes the English edition only. The Arabic edition is deferred to a separate file, after the English edition is fixed. This avoids the `polyglossia + Amiri + RTL + tabularx + listings` build failure that stopped compilation at 2 pages in the bilingual draft.

## Fixed in v1.4.2

- Build fix: `tcolorbox` without `breakable` package option, `polyglossia` removed in English edition.
- Version unified: `JST v1.4.2` everywhere, no `v8 Final / v9.4.0` drift inside the paper.
- `JST-5` and `JST-6`: they exist, with complete outputs.
- `M4`: defined on `B1` only.
- `Lemma 2`: `⋃ L_d = B1` proved, `= ℕ⁺` open outside domain.
- BigInt bug recorded: `3n*n+1n` and `2n*n` in `JST-17 v3/v4`, fix limited to the two locations.
- `JST-4B` to `JST-7` marked as `RAW GRAPH AUDIT` (18 edges), corrected in `JST-12` (17 edges).

## Files in This Folder

- `jst-tree-en.tex` — main paper, English only.
- `jst-tree.html` — web version.
- `jst-theory.html` — theory page.
- `jst-index.html` — index.
- `jst_full_reproduction.py` — reproduction script.
- `jst-reproduction.html` — full code and outputs.
- Figures: `jabri-tree.png`, `oe-tree1.png`, `oe-tree2.png`, `oe-tree3.png`, `oe-tree4.png`, `jst-tree6.png`
- All files above are loaded from the same folder `/jst-tree/` — no external file links.

## Publication Record — `v9.4.0`

1. **GitHub repo:** https://github.com/Jabri-web/Jabri_Checkout
2. **Release:** https://github.com/Jabri-web/Jabri_Checkout/releases/tag/v9.4.0
3. **Zenodo record:** https://zenodo.org/records/24900465
4. **DOI:** https://doi.org/10.5281/zenodo.24900465
5. **OpenAIRE:** https://explore.openaire.eu/search/result?pid=10.5281%2Fzenodo.24900465

> Note: Zenodo shows 29 names because it auto-imported GitHub contributors. They are not authors of the JST paper. The paper author is `Abdulla Al-Jabri` only. The DOI above is the DOI of the `v9.4.0` software record, not a dedicated DOI for the JST paper alone.

**Cite this paper:**

> Jabri, A. (2026). *JST - Jabri Tree: Branching, Cut, and Equivalence: From the Given Graph to the Cut Tree.* Version JST v1.4.2. Release v9.4.0. Zenodo. https://doi.org/10.5281/zenodo.24900465

**Cite the software:**

> Jabri-web/Jabri_Checkout: v9.4.0 - JST. Jabri Structural Theory (Version v9.4.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.24900465

---

From Sanaa — in our domain.
Eng. Abdulla Al-Jabri
© 2026 Abdulla Mohammed Nasser Al-Jabri — All Rights Reserved
Sinbad Unified Theory: Z + C + A = 1


---

## JST — Tree Self-Description Protocol

> We do not trust the tree because it declared itself sound; we trust the certificate as much as an independent verifier can re-check it.

**Protocol in three steps:**
1. **Production:** applying rules produces a tree `T`.
2. **Self-description:** `T` issues `Certificate(T)` — numbers and lists, not judgments.
3. **Independent verification:** an independent verifier recomputes `Certificate(T)` from `T` itself. Match = accept. Mismatch = reject.

| Property | What the tree describes |
| --- | --- |
| `Domain` | Tree domain |
| `Vertices` | Number of nodes |
| `Edges` | Number of edges |
| `Roots` | Roots |
| `Parents` | Parent relations |
| `Children` | Children relations |
| `Basins` | Basins |
| `Depth` | Depth |
| `Leaves` | Leaves |
| `Cycles` | Cycles |
| `Components` | Connected components |
| `Pruning` | Pruned edges |
| `Status` | Structural soundness status |

**`JST Tree Certificate` — illustrative model, not an actual execution result:**
- `Vertices = N` — `Edges = E` — `Basins = B` — `Cycles = C` — `Multiple-parent nodes = M`

**Identity:** Tree identity `ID(T)` is a function of the triple `(V, E, Pruning)`. Any change in one node, one edge, or one pruned edge gives a new identity and a new certificate.

## JST Density — From Local Density to Universal Density

The Higgs-density analogy here is an interpretive metaphor, not a physics claim. We do not claim `JST` proves Higgs, nor that Higgs proves `JST`.

**1. Branching density:**
`ρ_branch(d) = |{v in L_d : d_effective(v) > 0}| / |L_d|`

**2. Cut density:**
`ρ_cut(d) = |Pruning ∩ L_d| / |E_d|`

**3. Seed density:**
`ρ_prime(d) = |{v in L_d : v is prime}| / |L_d|`

**Transformation:** local branching density in a node → layer density → whole-tree density → basin `B1` density.

**`prime` is the seed, not the light.** Light is the act of applying. The seed carries inside it the potentials of all branches.

**Approved foundational formulation:**
> The structural tree in `JST` is a productive, interactive transformational system, not a static drawing. Its branches arise from applying transformation rules, its layers represent the outputs of previous operations, and pruning is used to regulate illegal relations and preserve structural soundness. The photosynthesis analogy is an interpretive metaphor describing production and growth, not a claim of an actual biological process.

---

## JST-27-B4 — Frozen Audit Ledger (مراجعة)

### ما نجح في B4
- B4-0: PASS / PASS — الأساس سليم.
- B4-1: V9 كشف أن `4` يجب أن تنتج `[1, 8]` والرسم فيه `[8]` فقط — سجل فارغ مزور.
- B4-2: V9 كشف أن `(8,16)` مدعاة التقليم لكنها موجودة — حتى مع شهادة مزورة وبصمة معاد حسابها.
- B4-3: DFS + Union-Find كشفا الدورة `(1, 2, 4, 1)`.
- B4-4: كشف العقد المنفصلة `999999 / 1999998`.
- B4-5: `S0_unknown_endpoint` بدل `KeyError`.

### الملاحظات الثلاث — لا نلغي النجاح، ولا نعممه
1. **B4-1 و B4-2 لا يثبتان وحدهما سياسة التقليم المرجعية.** فحص `CANONICAL_PRUNING` كان في `run_case` فقط، مطبوعاً لا داخل نتيجة التحقق.
2. **المدقق الثاني ليس مدقق قاعدة إنتاج.** اختلافه مع الأول في B4-1 و B4-2 متوقع، لأن نطاقيهما مختلفان. الاتفاق مطلوب في الاختبارات البنيوية المشتركة فقط.
3. **B4-4 لا يفحص حد العمق فعلياً.** العقد غير القابلة للوصول لا تدخل `depth_bfs`، فلا يصدر `V6_depth_exceeds` لها. `depth_max` حد بناء معلن، وليس تحققاً من عمق معاد حسابه.

| نوع التحقق | المدقق الأول | المدقق الثاني |
| --- | --- | --- |
| صحة الحواف وفق T | نعم | نعم |
| عدد الآباء | نعم | نعم |
| كشف الدورات | DFS موجه | Union-Find غير موجه |
| الاتصال | نعم | نعم |
| قاعدة الإنتاج | نعم | لا |
| سجل التقليم | نعم | لا |
| بصمة الشهادة | نعم | لا |

### المستويات الثلاثة — فصل نهائي
- **Structural:** هل الرسم شجرة؟
- **Rule consistency:** هل الرسم يطابق بعد تطبيق سجل التقليم المرسل؟
- **Policy integrity:** هل سجل التقليم المرسل يطابق السياسة المرجعية المعتمدة؟

### V11 المقترح — يصير جزءاً من نتيجة التحقق، لا رسالة مطبوعة
```python
def verify_canonical_pruning(pruning_claimed):
    if set(pruning_claimed) != CANONICAL_PRUNING:
        return False, [("V11_canonical_pruning_mismatch",
             sorted(pruning_claimed), sorted(CANONICAL_PRUNING))]
    return True, []
```
ملاحظة: هذا الفحص يعتمد على أن `CANONICAL_PRUNING` ثابت موثوق في نسخة المدقق. إذا استطاع المهاجم تعديل السياسة نفسها، لا تكفي المقارنة الداخلية؛ نحتاج تثبيت السياسة في مواصفة مستقلة ذات إصدار وبصمة مرجعية موثقة، أو مراجعتها خارجياً. لا نخلط بين بصمة الشهادة، وبصمة السياسة، وصحة الرسم، وصحة قاعدة التوليد.

### سجل الحالة بعد B4

| البند | الحالة |
| --- | --- |
| M1 — توصيف السوابق | PROVED وفق البرهان المستقل |
| M2 — حد التفرع | PROVED وفق البرهان المستقل |
| V1–V8 — الفحص البنيوي | NUMERICAL ضمن D=16 |
| V9 — مطابقة قاعدة الإنتاج | NUMERICAL PASS |
| V10 — اتساق الشهادة والبصمة | NUMERICAL PASS |
| B4-1/2 — كشف فساد سجل التقليم | NUMERICAL PASS |
| S0–S5 — المدقق الثاني | NUMERICAL PASS |
| V11 — مطابقة السياسة المرجعية | OPEN |
| اكتمال الشجرة على N+ | OPEN |
| حدس كولاتز العام | OPEN |
| M3 | OPEN |
| الكثافة الكونية | FROZEN |

تنبيه توثيقي: عبارة «20 قسماً من PROVED» لا تثبت بذاتها أن الأقسام العشرين كلها براهين مستقلة. نحتاج فهرساً لكل قسم يربط نص القضية بفرضياتها واشتقاقها وبرهانها. لا نغيّر حالة M1 و M2، لكن لا نعممها.

### القرار: لا ننتقل إلى الكثافة بعد
**المرحلة التالية: JST-27-B5 — Canonical Policy Integrity and Domain Boundary Audit**
نطاقها ضيق:
- إضافة V11 لسياسة التقليم المرجعية.
- فصل نتائج المدقق البنيوي عن مدقق قاعدة الإنتاج.
- اختبار تغيير السياسة المرجعية نفسها، لا سجلها فقط.
- فحص العقد خارج المجال مع اكتشاف واضح لخرق حد العمق.
- إعادة تشغيل حالات B4 الست دون حذف أي حالة.

> الشهادة تصف، والبنية تشهد، والمدقق يتحقق، والسياسة تُراجع، والبرهان يحكم.

### JST-27-B4 — Frozen Audit Ledger (Review) — English

- B4 closes numerical rule-consistency for the claimed pruning log, not full canonical policy integrity.
- Three levels kept separate: Structural / Rule consistency / Policy integrity.
- Verifier 2 is not a production-rule verifier. Agreement is required only on shared structural tests.
- B4-4 did not directly test depth bound: unreachable nodes do not enter `depth_bfs`.
- V11 is OPEN. M3 is OPEN. Basin completeness on N+ is OPEN. Collatz is OPEN. Universal density is FROZEN.
- B4 is numerical closure of part of pruning safety, not a proof of tree completeness, nor a proof of Collatz.

> The certificate describes, the structure testifies, the verifier checks, the policy is reviewed, and the proof rules.

---

## JST-27-B5 — Canonical Policy Integrity and Domain Boundary Audit

### ما أغلقه B5
- **V11 صار جزءاً من النتيجة** — لا رسالة مطبوعة. `Verify_B5` يعيد ثلاثة أحكام منفصلة: `Structural / Rule / Policy` + `ALL`.
- **بصمة السياسة المنشورة** — `POLICY_SPEC` مع `POLICY_HASH_PUBLISHED`. تغيير السياسة نفسها يكشفه `V11_policy_spec_tampered`.
- **فصل نطاق المدقق الثاني** — `Verify_Second` بنيوي فقط، مقصود ومصنف. لا قاعدة، لا تقليم، لا بصمة.

### قراءة الحالات — إعادة تشغيل B4 الست + حالتان جديدتان

- **B5-0 Canonical:** `ALL=PASS | Struct=PASS | Rule=PASS | Policy=PASS | V2=PASS` — المرجع سليم.
- **B5-1 Empty:** `Struct=PASS | Rule=FAIL (V9) | Policy=FAIL (V11) | V2=PASS` — الفصل يعمل: الرسم شجرة، لكن القاعدة والسياسة مكسورتان.
- **B5-2 Forged:** `Struct=PASS | Rule=FAIL | Policy=FAIL | V2=PASS` — حتى مع بصمة معاد حسابها، `V9` + `V11` يكشفان التزوير.
- **B5-3 Cycle:** `Struct=FAIL | Rule=PASS | Policy=FAIL | V2=FAIL` — الدورة `(1,2,4,1)` كُشفت بنيوياً. ملاحظة: `Policy=FAIL` هنا لأن السجل المدعى `set()` ≠ `CANONICAL`، لا لأن الدورة نفسها سياسة. الفصل بين المستويات محفوظ.
- **B5-4 Out-of-domain:** `Struct=FAIL | Rule=FAIL (V10) | Policy=PASS | V2=FAIL` — العقد المنفصلة كُشفت.
- **B5-5 Unknown endpoint:** `Struct=FAIL | Rule=FAIL | Policy=PASS | V2=FAIL (S0)` — لا `KeyError`.
- **B5-6 Tampered POLICY_SPEC:** `Struct=PASS | Rule=PASS | Policy=FAIL (V11_policy_spec_tampered)` — **أهم حالة في B5.** تغيير السياسة نفسها مكشوف رغم أن الرسم والقاعدة سليمان. هذا يثبت أن بصمة السياسة ليست زينة، بل باب ثالث مستقل.
- **B5-7 Depth boundary:** `ALL=FAIL` — كُشف، لكن بملاحظة تصحيحية أدناه.

### ملاحظة تصحيحية على B5-7 — لا تلغي النتيجة، لكن يجب تثبيتها
الاختبار قصد أن يضيف `(29,58)` و `(58,116)` كعمق 17 و 18 > `D=16`.
المخرجات تكشف مشكلة في بناء الاختبار نفسه:
- `V2` أعاد `S0_unknown_endpoint (29,58)` — أي أن `29` نفسها ليست في `nodes0` حتى `D=16`.
- `V6_domain_unreached (58, 1)` أعاد عمق سلسلة `1`، لا `17`، لأن السلسلة انقطعت عند `29` غير الموجودة.
النتيجة الكلية `FAIL` صحيحة، لكنها جاءت عبر `S0 / V4`، لا عبر اختبار نظيف لخرق حد العمق.
**التصحيح المطلوب في B5-7-fix:** اختيار عقدة حدودية فعلية من `cert0["boundary_leaves_first10"]`، ثم تمديدها بحافتين، ثم التحقق أن `V6_depth_exceeds` يصدر بعمق `17` و `18` الحقيقيين.

### سجل الحالة بعد B5

| البند | الحالة |
| --- | --- |
| M1 — توصيف السوابق | PROVED وفق البرهان المستقل |
| M2 — حد التفرع | PROVED وفق البرهان المستقل |
| V1–V8 — Structural | NUMERICAL ضمن D=16 |
| V9–V10 — Rule consistency | NUMERICAL PASS |
| V11 — Policy integrity | NUMERICAL PASS — جزء من النتيجة |
| V11-policy-spec-tampered | NUMERICAL PASS |
| Domain boundary | NUMERICAL PASS — مع تصحيح B5-7-fix المطلوب |
| M3 | OPEN |
| اكتمال الشجرة على N+ | OPEN |
| حدس كولاتز العام | OPEN |
| الكثافة الكونية | FROZEN — بعد B5 |

تنبيه: «مثبت رياضياً = 20 قسماً» لا تعني أن الأقسام العشرين كلها PROVED. نحتاج فهرساً لكل قسم يربط القضية بفرضياتها واشتقاقها وبرهانها. لا نعمم M1 و M2.

### القرار: بروتوكول التحقق المحدود يُجمّد بعد B5-7-fix
لا ننتقل إلى الكثافة قبل إصلاح اختبار حد العمق. بعد `B5-7-fix`، نجمّد `Structural / Rule / Policy` كثلاثة أبواب، ونقرر هل نحتاج `B6` أم ننتقل إلى الكثافة.

> الشهادة تصف، والبنية تشهد، والمدقق يتحقق، والسياسة تُراجع، والبرهان يحكم.

### JST-27-B5 — English
- B5 closes V11 as part of the verdict, adds published policy hash, and separates three verdicts.
- B5-6 proves tampering with POLICY_SPEC itself is detected even when graph and rule are sound.
- B5-7 needs a fix: pick a real boundary leaf from the certificate before extending depth. Result stays FAIL, but via S0/V4, not a clean depth-exceedance test.
- M3, N+ completeness, Collatz remain OPEN. Universal density remains FROZEN after B5.

