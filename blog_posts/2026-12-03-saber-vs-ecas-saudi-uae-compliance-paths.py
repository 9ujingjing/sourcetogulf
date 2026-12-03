# -*- coding: utf-8 -*-
"""
每日博客 · 2026-12-03 · saber-vs-ecas-saudi-uae-compliance-paths
主题：沙特 SABER vs 阿联酋 ECAS——同一批货两个国家的合规路径差异（决策类）
事实锚点（可溯源）：
- SABER：SASO 运营的在线符合性平台，进口强制自 2018 年 7 月起（SASO/Traqo 2026-10 汇编）；
  PCoC 按型号 1 年有效；SCoC 一批一证，有效期由 60 天延长至 90 天（Traqo 2026-10、TGL 2026）；
  官方平台费 PC 500 里亚尔 / SC 350 里亚尔（不含 15% VAT），非管制产品自声明免费；
  2025-01-01 起 SC 须在货到港前取得；2025-10-01 起非管制产品也须 SC；
  Fasah 报关单须在货到前至少 48 小时提交（美国商务部国别指南）；
  不合格货物复运出境或就地销毁，费用由进口商承担。
- ECAS：MoIAT（原 ESMA）强制符合性计划，CoC 有效期 1 年、到期前 30 天续证，
  证书持有人须为阿联酋本地公司（本地代表），流程约 4-5 周，
  2025-03-15 起新出货强制新版 ECAS 标志、2025-09-15 起存量也强制（多项认证机构通告一致）；
  ECAS 只覆盖受管制品类（电器、能效产品等），一般消费品无逐批符合性证书要求；
  标签须阿语或阿英双语，仅英文不被认可。
无编造费用/运价数字；不写供应商与客户名；无 superlative 自夸。
"""

POST = {
    'slug': 'saber-vs-ecas-saudi-uae-compliance-paths',
    'date': '2026-12-03',
    'title_en': 'Saudi SABER vs UAE ECAS: One Batch, Two Compliance Paths (2026)',
    'desc_en': 'The same carton faces two different rulebooks. Saudi Arabia requires a shipment certificate for every batch via SABER (SAR 350 per batch, all products since October 2025) on top of a one-year product certificate. The UAE certifies regulated categories once a year under ECAS (MoIAT) with no per-shipment certificate for general goods. A side-by-side decision guide.',
    'title_ar': 'سابر السعودي مقابل إيكاس الإماراتي: دفعة واحدة، مسارا امتثال (2026)',
    'desc_ar': 'الصندوق نفسه يواجه كتابي قواعد مختلفين. السعودية تشترط شهادة شحنة لكل دفعة عبر سابر (350 ريالاً لكل دفعة، لكل المنتجات منذ أكتوبر 2025) فوق شهادة منتج سنوية. الإمارات تمنح شهادة سنوية للفئات الخاضعة فقط عبر إيكاس (وزارة الصناعة والتكنولوجيا المتقدمة) بلا شهادة شحنة للسلع العامة. دليل قرار جنباً إلى جنب.',
    'card_en': 'Saudi SABER vs UAE ECAS: One Batch, Two Compliance Paths',
    'card_ar': 'سابر السعودي مقابل إيكاس الإماراتي: دفعة واحدة، مسارا امتثال',
    'card_tag_en': 'Compliance decisions',
    'card_tag_ar': 'قرارات الامتثال',
    'card_cat_en': 'Certification &amp; customs',
    'card_cat_ar': 'الشهادات والجمارك',
    'card_desc_en': 'SABER: a shipment certificate for every batch, all products since Oct 2025. ECAS: one yearly certificate for regulated categories only. The side-by-side path comparison for Gulf small buyers.',
    'card_desc_ar': 'سابر: شهادة شحنة لكل دفعة، لكل المنتجات منذ أكتوبر 2025. إيكاس: شهادة سنوية للفئات الخاضعة فقط. مقارنة المسارين جنباً إلى جنب لمشتري الخليج الصغار.',

    'faq_en': [
        ('Does every product I ship to Saudi Arabia need SABER paperwork?',
         'Yes — and since 1 October 2025 this covers every product, regulated or not. Regulated products need a one-year Product Certificate of Conformity (SAR 500 platform fee) issued through a SASO-approved body, plus a Shipment Certificate (SAR 350) for each batch. Non-regulated products skip the product certificate and use a free self-declaration instead, but still need the SAR 350 shipment certificate for every single consignment.'),
        ('Does every product imported into the UAE need ECAS certification?',
         'No. ECAS under the Ministry of Industry and Advanced Technology applies only to regulated categories — electrical products, household appliances with energy-efficiency rules, and similar lists. General goods such as apparel, home textiles or housewares have no per-shipment conformity certificate requirement at all. What applies to all consumer goods regardless of category is labelling: Arabic-only or Arabic-and-English labels; English-only is not accepted.'),
        ('Who actually holds the certificates in each country?',
         'In Saudi Arabia, the Saudi importer with a commercial registration opens the SABER account and files the applications — a Chinese exporter cannot register alone, though it supplies test reports and product files. In the UAE, the ECAS certificate must be held by a UAE-registered company acting as local representative, typically the importer. In both markets, certification planning should start before production, not after packing.'),
        ('How long is a Saudi shipment certificate valid, and when must it exist?',
         'The shipment certificate is issued per batch and is now valid 90 days, extended from the earlier 60. It must be in hand before the customs declaration is filed — Saudi practice is to file through Fasah at least 48 hours before the goods arrive — and since January 2025 undertakings promising a later certificate are no longer accepted. A 25-35 day sea transit fits inside 90 days only if the certificate is filed around sailing time.'),
        ('What actually happens if goods arrive without the paperwork?',
         'In Saudi Arabia, goods that fail or lack conformity documents are re-exported to origin or destroyed at the importer\'s expense — the shipment certificate is verified automatically against the customs system on arrival. In the UAE, regulated products without a valid ECAS certificate or carrying the old (pre-2025) ECAS mark can be held at clearance. Both outcomes cost more than the certificates themselves, which is why compliance is sequenced before shipping, not after.'),
    ],
    'faq_ar': [
        ('هل كل منتج أشحنه إلى السعودية يحتاج أوراق سابر؟',
         'نعم — ومنذ 1 أكتوبر 2025 يشمل ذلك كل منتج، خاضعاً للتنظيم أو لا. المنتجات الخاضعة تحتاج شهادة مطابقة منتج سنوية (رسوم المنصة 500 ريال) تصدر عبر جهة معتمدة من الهيئة السعودية للمواصفات، إضافة إلى شهادة شحنة (350 ريالاً) لكل دفعة. المنتجات غير الخاضعة تتجاوز شهادة المنتج وتستخدم إقراراً ذاتياً مجانياً، لكنها ما زالت تحتاج شهادة الشحنة بقيمة 350 ريالاً لكل شحنة على حدة.'),
        ('هل كل منتج يُستورد إلى الإمارات يحتاج شهادة إيكاس؟',
         'لا. إيكاس التابع لوزارة الصناعة والتكنولوجيا المتقدمة ينطبق على الفئات الخاضعة فقط — المنتجات الكهربائية والأجهزة المنزلية الخاضعة لقواعد كفاءة الطاقة وقوائم مماثلة. السلع العامة مثل الملابس والمنسوجات المنزلية وأدوات البيت ليست مطالبة إطلاقاً بشهادة مطابقة لكل شحنة. ما ينطبق على كل السلع الاستهلاكية بغض النظر عن الفئة هو وضع العلامات: ملصقات بالعربية وحدها أو بالعربية والإنجليزية معاً؛ الإنجليزية وحدها غير مقبولة.'),
        ('من يحمل الشهادات فعلياً في كل بلد؟',
         'في السعودية، المستورد السعودي الحائز على سجل تجاري يفتح حساب سابر ويدع الطلبات — المُصدِّر الصيني لا يستطيع التسجيل وحده، لكنه يوفر تقارير الاختبار وملفات المنتج. في الإمارات، يجب أن تكون شهادة إيكاس باسم شركة مسجلة في الإمارات تعمل ممثلاً محلياً، وعادةً يكون المستورد. في السوقين، تخطيط الشهادات يجب أن يبدأ قبل الإنتاج لا بعد التغليف.'),
        ('ما مدة صلاحية شهادة الشحنة السعودية، ومتى يجب أن تكون جاهزة؟',
         'شهادة الشحنة تصدر لكل دفعة وصلاحيتها الآن 90 يوماً، بعد التمديد من 60 يوماً سابقاً. يجب أن تكون بين يديك قبل إيداع البيان الجمركي — والمعتاد السعودي الإيداع عبر نظام فصح قبل وصول البضاعة بـ 48 ساعة على الأقل — ومنذ يناير 2025 لم تعد خطابات الالتزام بوعد شهادة لاحقة مقبولة. نقل بحري 25-35 يوماً يتسع داخل 90 يوماً فقط إذا أودعت الشهادة حول موعد الإبحار.'),
        ('ماذا يحدث فعلياً إذا وصلت البضاعة دون الأوراق؟',
         'في السعودية، البضاعة المخالفة أو الناقصة وثائق المطابقة تُعاد إلى بلد المنشأ أو تُدمَّر على نفقة المستورد — وتُدقق شهادة الشحنة تلقائياً مقابل نظام الجمارك عند الوصول. في الإمارات، المنتجات الخاضعة دون شهادة إيكاس سارية أو حاملة شعار إيكاس القديم (قبل 2025) قد تُحجز عند التخليص. كلتا النتيجتين تكلفتان أكثر من الشهادات نفسها، ولهذا يُرتَّب الامتثال قبل الشحن لا بعده.'),
    ],

    'body_en': '''
<section class="sec hero-sec"><div class="wrap">
<span class="kicker">Compliance decisions &middot; Updated Dec 2026</span>
<h1>Saudi SABER vs UAE ECAS: One Batch, Two Compliance Paths</h1>
<p class="lead">The same carton leaving Guangzhou faces two different rulebooks. Into <b>Saudi Arabia</b>, every consignment needs a shipment certificate issued through <b>SABER</b> before customs &mdash; and since 1 October 2025 that applies to every product, regulated or not, on top of a one-year product certificate for regulated categories. Into the <b>UAE</b>, there is no per-shipment conformity certificate for general goods: <b>ECAS</b> certification under the Ministry of Industry and Advanced Technology (MoIAT) applies once a year, and only to regulated categories such as electrical and energy-labelled products. Same goods, same week &mdash; two completely different paperwork calendars, and the cost difference is measured in weeks of delay, not just fees.</p>
<p class="sub">By <b>Robin Gu</b>, Founder &middot; SourceToGulf &middot; Updated 3 Dec 2026</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20Which%20compliance%20path%20does%20my%20product%20need%20-%20SABER%20or%20ECAS%3F" target="_blank" rel="noopener">💬 Ask which path my product needs</a>
<a class="btn-ghost" href="/blog/saber-2026-saudi-buyers-playbook.html">Open the SABER 2026 playbook →</a>
</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>The two rulebooks at a glance</h2></div>
<p>Both systems exist for the same reason &mdash; keep non-conforming goods out &mdash; but they are built differently. SABER is a <b>per-shipment</b> gate; ECAS is a <b>per-product-category</b> licence:</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Dimension</th><th style="padding:10px 12px;text-align:left">Saudi Arabia — SABER</th><th style="padding:10px 12px;text-align:left">UAE — ECAS</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>Operator</b></td><td style="padding:10px 12px">SASO, via the SABER online platform (mandatory for imports since July 2018)</td><td style="padding:10px 12px">Ministry of Industry and Advanced Technology (MoIAT, formerly ESMA)</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>Scope</b></td><td style="padding:10px 12px"><b>All products</b> need a shipment certificate per batch since 1 Oct 2025; regulated categories add a product certificate</td><td style="padding:10px 12px"><b>Regulated categories only</b> (electrical, energy-labelled appliances, etc.); general goods exempt from conformity certificates</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>Certificate structure</b></td><td style="padding:10px 12px">Product Certificate of Conformity (per model, 1 year) + Shipment Certificate (per batch, now 90 days)</td><td style="padding:10px 12px">One ECAS Certificate of Conformity per product, valid <b>1 year</b>, renewed 30 days before expiry</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>Who files / holds it</b></td><td style="padding:10px 12px">The Saudi importer (CR holder) opens the SABER account and files</td><td style="padding:10px 12px">A UAE-registered local representative (usually the importer) holds the certificate</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>Published platform fees</b></td><td style="padding:10px 12px">SAR 500 per product certificate + SAR 350 per shipment certificate, excluding VAT; self-declaration free for non-regulated imports</td><td style="padding:10px 12px">Fee schedule published by MoIAT; approved bodies quote testing and audit separately</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>Marking</b></td><td style="padding:10px 12px">Arabic or Arabic + English labels; from 1 Oct 2026 several technical regulations also require the supplier name and CR number on the product</td><td style="padding:10px 12px">Arabic + English labels (English-only rejected); new ECAS mark mandatory on shipments from 15 Mar 2025 and on existing stock from 15 Sep 2025</td></tr>
</tbody></table>
<p>The structural difference is the whole story: in Saudi Arabia the paperwork travels <b>with every batch</b>; in the UAE it is attached to the <b>product authorisation</b> and does not repeat per shipment.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>Saudi Arabia: the certificate travels with every batch</h2></div>
<p>SABER is the platform, not the certificate. The sequence for one regulated product:</p>
<ol class="bullets">
<li><b>Importer registration.</b> Only a Saudi importer with a commercial registration (CR) can open the SABER account and file. The exporter supplies test reports, product photos, Arabic labels and technical files; it cannot register alone.</li>
<li><b>Product Certificate of Conformity (PC).</b> Filed per model through a SASO-approved certification body against the relevant Saudi technical regulation &mdash; with GCC-type products needing the G-Mark and certain electronics routed through IECEE first. Valid one year and reusable for repeated shipments of the same model. Platform fee: SAR 500 (excl. VAT).</li>
<li><b>Shipment Certificate (SC), per batch.</b> Generated against a valid PC with the invoice, packing list and bill of lading; SAR 350 per batch (excl. VAT). It must be in hand <b>before</b> the customs declaration &mdash; since January 2025, undertakings promising a later certificate are not accepted, and the declaration itself is filed through Fasah at least 48 hours before arrival.</li>
<li><b>Non-regulated products.</b> Skip the PC: a free self-declaration replaces it. But since 1 October 2025 the SAR 350 shipment certificate is still required for <b>every</b> consignment, regulated or not.</li>
</ol>
<p>Two timing facts worth memorising: the shipment certificate is now valid <b>90 days</b> (extended from 60), so a 25&ndash;35 day sea transit fits only if it is filed around sailing time; and goods that fail conformity are re-exported or destroyed at the importer&rsquo;s expense. The full sequence, step by step, is in the <a href="/blog/saber-2026-saudi-buyers-playbook.html">SABER 2026 playbook</a> and the <a href="/saudi-arabia-import-guide-from-china.html">Saudi Arabia import guide</a>.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>UAE: category licensing, not shipment licensing</h2></div>
<p>The UAE model inverts the logic. For most general goods &mdash; apparel, home textiles, housewares, accessories &mdash; there is <b>no per-shipment conformity certificate</b> at all. Clearance runs on the commercial invoice, certificate of origin and accurate HS classification, with duty at 5% on CIF and VAT at 5%.</p>
<p>What the UAE does enforce, category by category, is <b>ECAS</b>:</p>
<ul class="bullets">
<li><b>Scope:</b> regulated product lists &mdash; electrical products, household appliances under energy-efficiency rules, and similar categories. If your product is on the list, an ECAS Certificate of Conformity is mandatory before market entry; if it is not, no conformity certificate applies.</li>
<li><b>Validity:</b> one year per product, renewed 30 days before expiry &mdash; an annual budget item, not a per-batch one.</li>
<li><b>Holder:</b> a UAE-registered company (the importer or an appointed local representative) must hold the certificate; foreign exporters cannot.</li>
<li><b>Timing:</b> testing and review run roughly 4&ndash;5 weeks, so certification is a pre-production decision, not a post-production errand.</li>
<li><b>Marking:</b> the new ECAS mark became mandatory on shipments from 15 March 2025, and even stock already in the country had to switch by 15 September 2025 &mdash; old-mark goods risk being held.</li>
<li><b>Labels &amp; manuals:</b> Arabic plus English, bilingual; Arabic-only is acceptable for some items but English-only is not.</li>
</ul>
<p>For energy-labelled appliances the ECAS certificate also carries the efficiency registration and label class &mdash; a second reason the HS code must be right before testing starts. The country-level picture is in the <a href="/uae-import-guide-from-china.html">UAE import guide</a>.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>Where goods actually get stopped</h2></div>
<p>The failure modes are mirror images:</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Failure</th><th style="padding:10px 12px;text-align:left">Saudi (SABER)</th><th style="padding:10px 12px;text-align:left">UAE (ECAS)</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Wrong HS code</td><td style="padding:10px 12px">Wrong technical regulation selected, wrong certificate, batch rejected</td><td style="padding:10px 12px">Wrong standard tested, testing wasted, clearance delayed</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">Certificate timing</td><td style="padding:10px 12px">SC filed after sailing or after arrival &rarr; no clearance; storage starts running</td><td style="padding:10px 12px">ECAS CoC expired (annual renewal missed) &rarr; regulated goods held</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Labeling</td><td style="padding:10px 12px">No Arabic, missing origin or warnings &rarr; held at port</td><td style="padding:10px 12px">English-only labels or old pre-2025 ECAS mark &rarr; held or relabelled</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">Worst case</td><td style="padding:10px 12px">Re-export to origin or destruction at importer&rsquo;s expense</td><td style="padding:10px 12px">Regulated goods refused entry until certificated and correctly marked</td></tr>
</tbody></table>
<p>In both markets the same principle holds: certificates are a <b>pre-production</b> decision. They depend on the HS code, the technical regulation and the label artwork &mdash; all three of which are fixed before goods are packed, and all three of which are expensive to change afterwards.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>Sequencing one order across both markets</h2></div>
<p>For a buyer shipping the same product line into Riyadh and Dubai, the sequence that keeps both borders open:</p>
<ol class="bullets">
<li><b>Classify first.</b> Confirm the HS code once, then check both lists: is it a SABER-regulated category in Saudi, and is it on an ECAS-regulated list in the UAE? The answers are frequently different for the same product.</li>
<li><b>Certify the product before producing it.</b> The Saudi PC (1 year) and the UAE ECAS CoC (1 year) are both model-based and reusable &mdash; do the testing once, ship many times.</li>
<li><b>Budget the per-batch delta.</b> Every Saudi consignment carries the SAR 350 shipment certificate inside its 90-day window; UAE consignments of non-regulated goods carry no per-batch certificate at all. Over ten shipments, that is a structural cost difference to price in, not discover later.</li>
<li><b>File Saudi SC around sailing, not after.</b> With Fasah declarations due 48 hours before arrival and a 90-day certificate validity, sailing-time filing is the safe default.</li>
<li><b>Lock bilingual labels in both markets.</b> Arabic or Arabic + English in Saudi; Arabic + English in the UAE &mdash; one artwork review covers both if it is done before printing.</li>
</ol>
<p>Compliance cost is part of landed cost. Price it with everything else in the <a href="/gulf-landed-cost-calculator.html">GCC landed-cost calculator</a>, and see where certification sits between FOB and your door in the <a href="/blog/landed-cost-china-to-gulf-explained.html">landed-cost guide</a>. If your category needs mandatory certification and no viable compliance path exists, that is a scope line &mdash; an honest sourcing partner will tell you before the deposit, not after the goods sail.</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20Check%20my%20product%20against%20SABER%20and%20ECAS%20before%20I%20order." target="_blank" rel="noopener">💬 Check my product against both systems</a>
</div>
</div></section>
''',

    'body_ar': '''
<section class="sec hero-sec"><div class="wrap">
<span class="kicker">قرارات الامتثال &middot; محدّث ديسمبر 2026</span>
<h1>سابر السعودي مقابل إيكاس الإماراتي: دفعة واحدة، مسارا امتثال</h1>
<p class="lead">الصندوق نفسه المغادر من قوانغتشو يواجه كتابي قواعد مختلفين. إلى <b>السعودية</b>، كل شحنة تحتاج شهادة شحنة تصدر عبر <b>سابر</b> قبل الجمارك — ومنذ 1 أكتوبر 2025 ينطبق ذلك على كل منتج، خاضعاً للتنظيم أو لا، فوق شهادة منتج سنوية للفئات الخاضعة. إلى <b>الإمارات</b>، لا توجد شهادة مطابقة لكل شحنة للسلع العامة: شهادة <b>إيكاس</b> التابعة لوزارة الصناعة والتكنولوجيا المتقدمة تنطبق مرة واحدة سنوياً، وعلى الفئات الخاضعة فقط مثل المنتجات الكهربائية والمنتجات ذات ملصق كفاءة الطاقة. سلع نفسها، أسبوع نفسه — ورفقا أوراقيان مختلفان تماماً، والفرق في التكلفة يُقاس بأسابيع التأخير لا بالرسوم وحدها.</p>
<p class="sub">بقلم <b>روبن قو</b>، المؤسِّسة &middot; SourceToGulf &middot; محدّث 3 ديسمبر 2026</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20Which%20compliance%20path%20does%20my%20product%20need%20-%20SABER%20or%20ECAS%3F" target="_blank" rel="noopener">💬 استشر المسار الذي يحتاجه منتجي</a>
<a class="btn-ghost" href="/blog/saber-2026-saudi-buyers-playbook.html">افتح دليل سابر 2026 ←</a>
</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>كتابا القواعد في نظرة واحدة</h2></div>
<p>كلا النظامين موجود للسبب نفسه — إبقاء السلع غير المطابقة خارجاً — لكنهما مبنيان بشكل مختلف. سابر بوابة <b>لكل شحنة</b>؛ إيكاس رخصة <b>لفئة المنتج</b>:</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:right">البُعد</th><th style="padding:10px 12px;text-align:right">السعودية — سابر</th><th style="padding:10px 12px;text-align:right">الإمارات — إيكاس</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>الجهة المشغّلة</b></td><td style="padding:10px 12px">الهيئة السعودية للمواصفات عبر منصة سابر الإلكترونية (إلزامية للواردات منذ يوليو 2018)</td><td style="padding:10px 12px">وزارة الصناعة والتكنولوجيا المتقدمة (المعروفة سابقاً بهيئة المواصفات الإماراتية)</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>النطاق</b></td><td style="padding:10px 12px"><b>كل المنتجات</b> تحتاج شهادة شحنة لكل دفعة منذ 1 أكتوبر 2025؛ والفئات الخاضعة تضيف شهادة منتج</td><td style="padding:10px 12px"><b>الفئات الخاضعة فقط</b> (الكهربائية، الأجهزة ذات ملصق الطاقة، وغيرها)؛ السلع العامة معفاة من شهادات المطابقة</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>بنية الشهادات</b></td><td style="padding:10px 12px">شهادة مطابقة منتج (لكل طراز، سنة واحدة) + شهادة شحنة (لكل دفعة، الآن 90 يوماً)</td><td style="padding:10px 12px">شهادة مطابقة إيكاس واحدة لكل منتج، صالحة <b>سنة واحدة</b>، تُجدَّد قبل الانتهاء بـ 30 يوماً</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>من يدع ويحمل الشهادة</b></td><td style="padding:10px 12px">المستورد السعودي (حامل السجل التجاري) يفتح حساب سابر ويدع الطلبات</td><td style="padding:10px 12px">ممثل محلي مسجّل في الإمارات (عادةً المستورد) يحمل الشهادة</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>رسوم المنصة المنشورة</b></td><td style="padding:10px 12px">500 ريال لكل شهادة منتج + 350 ريالاً لكل شهادة شحنة، دون ضريبة القيمة المضافة؛ الإقرار الذاتي مجاني للواردات غير الخاضعة</td><td style="padding:10px 12px">جدول الرسوم منشور من الوزارة؛ الجهات المعتمدة تسعّر الاختبار والتدقيق على حدة</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>وضع العلامات</b></td><td style="padding:10px 12px">ملصقات عربية أو عربية + إنجليزية؛ ومنذ 1 أكتوبر 2026 عدة لوائح فنية تشترط أيضاً اسم المزوّد ورقم السجل التجاري على المنتج</td><td style="padding:10px 12px">ملصقات عربية + إنجليزية (الإنجليزية وحدها مرفوضة)؛ شعار إيكاس الجديد إلزامي على الشحنات من 15 مارس 2025 وعلى المخزون القائم من 15 سبتمبر 2025</td></tr>
</tbody></table>
<p>الفرق البنيوي هو القصة كلها: في السعودية الأوراق تسافر <b>مع كل دفعة</b>؛ في الإمارات ترتبط <b>بتصريح المنتج</b> ولا تتكرر لكل شحنة.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>السعودية: الشهادة تسافر مع كل دفعة</h2></div>
<p>سابر منصة وليست شهادة. التسلسل لمنتج خاضع واحد:</p>
<ol class="bullets">
<li><b>تسجيل المستورد.</b> المستورد السعودي وحده الحائز على سجل تجاري يمكنه فتح حساب سابر والإيداع. المُصدِّر يوفر تقارير الاختبار وصور المنتج والملصقات العربية والملفات الفنية؛ لا يستطيع التسجيل وحده.</li>
<li><b>شهادة مطابقة المنتج (PC).</b> تُودع لكل طراز عبر جهة منح اعتماد معتمدة من الهيئة السعودية مقابل اللائحة الفنية السعودية ذات الصلة — مع حاجة منتجات نوع الخليج إلى علامة G أولاً، وبعض الإلكترونيات يمر عبر إيسي. صالحة سنة واحدة وقابلة لإعادة الاستخدام لشحنات متكررة للطراز نفسه. رسوم المنصة: 500 ريال (دون الضريبة).</li>
<li><b>شهادة الشحنة (SC)، لكل دفعة.</b> تُنشأ مقابل PC سارية مع الفاتورة وقائمة التعبئة وبوليصة الشحن؛ 350 ريالاً لكل دفعة (دون الضريبة). يجب أن تكون بين يديك <b>قبل</b> البيان الجمركي — ومنذ يناير 2025 لم تعد خطابات الالتزام بوعد شهادة لاحقة مقبولة، والبيان نفسه يُودع عبر نظام فصح قبل الوصول بـ 48 ساعة على الأقل.</li>
<li><b>المنتجات غير الخاضعة.</b> تتجاوز شهادة المنتج: إقرار ذاتي مجاني يحل محلها. لكن منذ 1 أكتوبر 2025 تظل شهادة الشحنة بقيمة 350 ريالاً مطلوبة <b>لكل</b> شحنة، خاضعةً كانت أم لا.</li>
</ol>
<p>حقيقتان زمنيتان تستحقان الحفظ: شهادة الشحنة صلاحيتها الآن <b>90 يوماً</b> (بعد التمديد من 60)، لذا نقل بحري 25-35 يوماً يتسع فقط إذا أودعت الشهادة حول موعد الإبحار؛ والبضاعة المخالفة للمطابقة تُعاد إلى المنشأ أو تُدمَّر على نفقة المستورد. التسلسل الكامل خطوة بخطوة في <a href="/blog/saber-2026-saudi-buyers-playbook.html">دليل سابر 2026</a> و<a href="/saudi-arabia-import-guide-from-china.html">دليل الاستيراد السعودي</a>.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>الإمارات: ترخيص فئات لا ترخيص شحنات</h2></div>
<p>النموذج الإماراتي يعكس المنطق. لمعظم السلع العامة — الملابس والمنسوجات المنزلية وأدوات البيت والإكسسوارات — لا توجد <b>أي شهادة مطابقة لكل شحنة</b>. التخليص يسير على الفاتورة التجارية وشهادة المنشأ والتصنيف الجمركي الدقيق، برسوم 5% على قيمة CIF وضريبة قيمة مضافة 5%.</p>
<p>ما تفرضه الإمارات فعلياً، فئةً فئةً، هو <b>إيكاس</b>:</p>
<ul class="bullets">
<li><b>النطاق:</b> قوائم المنتجات الخاضعة — المنتجات الكهربائية والأجهزة المنزلية الخاضعة لقواعد كفاءة الطاقة وفئات مماثلة. إذا كان منتجك على القائمة فشهادة مطابقة إيكاس إلزامية قبل دخول السوق؛ وإذا لم يكن فلا تنطبق شهادة مطابقة.</li>
<li><b>الصلاحية:</b> سنة واحدة لكل منتج، وتجديد قبل الانتهاء بـ 30 يوماً — بند ميزانية سنوي لا بند لكل دفعة.</li>
<li><b>الحامل:</b> شركة مسجلة في الإمارات (المستورد أو ممثل محلي معيَّن) يجب أن تحمل الشهادة؛ المصدِّرون الأجانب لا يستطيعون.</li>
<li><b>التوقيت:</b> الاختبار والمراجعة يستغرقان نحو 4-5 أسابيع، لذا التصديق قرار ما قبل الإنتاج لا مهمة ما بعده.</li>
<li><b>العلامة:</b> شعار إيكاس الجديد صار إلزامياً على الشحنات من 15 مارس 2025، وحتى المخزون الموجود مسبقاً في البلد كان عليه التحوّل بحلول 15 سبتمبر 2025 — والسلع بالشعار القديم معرّضة للحجز.</li>
<li><b>الملصقات والأدلة:</b> عربية + إنجليزية، ثنائية اللغة؛ العربية وحدها مقبولة لبعض الأصناف لكن الإنجليزية وحدها لا.</li>
</ul>
<p>للأجهزة ذات ملصق كفاءة الطاقة، تحمل شهادة إيكاس أيضاً تسجيل الكفاءة وفئة الملصق — سبب ثانٍ لضرورة صحة الرمز الجمركي قبل بدء الاختبار. الصورة على مستوى الدولة في <a href="/uae-import-guide-from-china.html">دليل الاستيراد الإماراتي</a>.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>أين تُحجز البضاعة فعلياً</h2></div>
<p>أنماط الفشل صورة مرآة لبعضها:</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:right">الفشل</th><th style="padding:10px 12px;text-align:right">السعودية (سابر)</th><th style="padding:10px 12px;text-align:right">الإمارات (إيكاس)</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">رمز جمركي خاطئ</td><td style="padding:10px 12px">لائحة فنية خاطئة، شهادة خاطئة، رفض الدفعة</td><td style="padding:10px 12px">اختبار معيار خاطئ، إهدار الاختبار، تأخر التخليص</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">توقيت الشهادات</td><td style="padding:10px 12px">شهادة شحنة بعد الإبحار أو بعد الوصول ← لا تخليص؛ يبدأ عدّ التخزين</td><td style="padding:10px 12px">شهادة إيكاس منتهية (تفويت التجديد السنوي) ← حجز السلع الخاضعة</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">الملصقات</td><td style="padding:10px 12px">لا عربية أو منشأ ناقص أو تحذيرات ناقصة ← حجز في الميناء</td><td style="padding:10px 12px">ملصقات إنجليزية فقط أو شعار إيكاس القديم قبل 2025 ← حجز أو إعادة ملصق</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">الأسوأ</td><td style="padding:10px 12px">إعادة التصدير إلى المنشأ أو الإتلاف على نفقة المستورد</td><td style="padding:10px 12px">رفض دخول السلع الخاضعة حتى تُصدَّق وتُعلَّم بشكل صحيح</td></tr>
</tbody></table>
<p>في السوقين يسري المبدأ نفسه: الشهادات قرار <b>ما قبل الإنتاج</b>. إنها تعتمد على الرمز الجمركي واللائحة الفنية وتصميم الملصق — الثلاثة جميعاً تُثبَّت قبل تغليف البضاعة، والثلاثة جميعاً تغييرها بعد ذلك مكلف.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>ترتيب طلب واحد عبر السوقين</h2></div>
<p>للمشتري الذي يشحن خط المنتجات نفسه إلى الرياض ودبي، التسلسل الذي يبقي الحدين مفتوحين:</p>
<ol class="bullets">
<li><b>صنّف أولاً.</b> أكّد الرمز الجمركي مرة واحدة، ثم افحص القائمتين: هل هو فئة خاضعة لسابر في السعودية، وهل هو على قائمة إيكاس في الإمارات؟ الإجابات تختلف كثيراً للمنتج نفسه.</li>
<li><b>صدّق المنتج قبل إنتاجه.</b> شهادة المنتج السعودية (سنة) وشهادة إيكاس الإماراتية (سنة) كلتاهما قائمتان على الطراز وقابلتان لإعادة الاستخدام — اختبر مرة واحدة، اشحن مرات كثيرة.</li>
<li><b>ضع في الميزانية الفرق لكل دفعة.</b> كل شحنة سعودية تحمل شهادة الشحنة بـ 350 ريالاً داخل نافذة الـ 90 يوماً؛ وشحنات الإمارات للسلع غير الخاضعة لا تحمل أي شهادة لكل دفعة. عبر عشر شحنات، هذا فرق تكلفة بنيوي يُسعَّر مسبقاً لا يُكتشف لاحقاً.</li>
<li><b>أودع شهادة الشحنة السعودية حول الإبحار لا بعده.</b> مع بيانات فصح المستحقة قبل الوصول بـ 48 ساعة وصلاحية 90 يوماً، الإيداع وقت الإبحار هو الافتراضي الآمن.</li>
<li><b>ثبّت الملصقات ثنائية اللغة في السوقين.</b> عربية أو عربية + إنجليزية في السعودية؛ عربية + إنجليزية في الإمارات — مراجعة تصميم واحدة تغطي السوقين إذا أُجريت قبل الطباعة.</li>
</ol>
<p>تكلفة الامتثال جزء من التكلفة الشاملة. سعّرها مع كل شيء آخر في <a href="/gulf-landed-cost-calculator.html">حاسبة التكلفة الشاملة للخليج</a>، وانظر موقع التصديق بين FOB وبابك في <a href="/blog/landed-cost-china-to-gulf-explained.html">دليل التكلفة الشاملة</a>. إذا كانت فئتك تشترط تصديقاً إلزامياً ولا يوجد مسار امتثال قابل للتطبيق، فهذا خط نطاق — شريك التوريد الصادق سيخبرك قبل العربون لا بعد إبحار البضاعة.</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20Check%20my%20product%20against%20SABER%20and%20ECAS%20before%20I%20order." target="_blank" rel="noopener">💬 افحص منتجي مقابل النظامين</a>
</div>
</div></section>
''',
}
