# -*- coding: utf-8 -*-
"""
每日博客 · 2026-12-17 · china-gcc-fta-coo-certificate-of-origin-how-to-claim
主题：中国-海湾 FTA 产地证（COO）实操——1420 个税号怎么查、怎么拿到 7.4 个点（合规/实操类）
事实锚点（站点口径以 llms.txt / 已发布 china-gcc-fta-lower-import-duty.html 为准）：
  · GCC-China 框架 FTA 2025-07 签署，临时适用已生效；1,420 个 HS 税号平均降税 7.4 个百分点
    （站点口径 + ESTREL 2026-03-28 独立印证）
  · 覆盖 HS 33 全部化妆品、HS 85 多数消费电子、HS 84 广泛机械；逐 HS 码而非按品名
  · 优惠税率不自动给：须随附符合原产地规则（实质改变或区域价值成分）的有效 FTA 产地证
  · 无产地证 → 按 GCC 共同对外关税 5% on CIF 征收（多源：GCC 海关联盟 / khaleejcargo / oboorlsp）
  · 签证机构=中国海关 + 中国贸促会（海关总署令第270号，2024-09-01 实施），2 个工作日审核，
    装运前或装运时申请，可自助打印，证书保存 3 年；RVC 公式 (FOB−非原产材料)/FOB（海关总署 2026 办法同源）
  · 非原产材料仅经贴标/换包装/分装不取得原产资格（GCC 海关联盟口径）
  · 不写供应商/工厂/客户名；不编造运费/证书费；7.4 为平均值非统一税率；不碰 FOB×1.3 公式
"""

POST = {
    'slug': 'china-gcc-fta-coo-certificate-of-origin-how-to-claim',
    'date': '2026-12-17',
    'title_en': 'China–GCC FTA Certificate of Origin: How to Check Your HS Code and Claim the 7.4-Point Duty Cut (2026)',
    'desc_en': 'The China–GCC FTA cuts duty on 1,420 HS codes by an average 7.4 points — but only if you ship with a valid Certificate of Origin. A practical 2026 guide: how to check your HS code, pass the rules-of-origin test, who issues the COO in China, the documents customs wants, and the mistakes that lose the saving.',
    'title_ar': 'شهادة المنشأ في اتفاقية الصين–الخليج: كيف تتحقق من رمز HS وتحصل على خفض الرسوم بـ7.4 نقطة (2026)',
    'desc_ar': 'تخفض اتفاقية الصين–الخليج الرسوم على 1420 رمزاً جمركياً بمعدل 7.4 نقطة — لكن فقط عند الشحن بشهادة منشأ صالحة. دليل عملي لعام 2026: كيف تتحقق من رمز HS، وتجتاز قاعدة المنشأ، ومن يصدر شهادة المنشأ في الصين، وما المستندات التي تطلبها الجمارك، والأخطاء التي تُفقدك الوفر.',
    'card_en': 'China–GCC FTA COO: Check Your HS Code, Claim the 7.4-Point Cut',
    'card_ar': 'شهادة منشأ الصين–الخليج: تحقق من رمز HS واحصل على خفض 7.4 نقطة',
    'card_tag_en': 'Compliance & paperwork',
    'card_tag_ar': 'الامتثال والمستندات',
    'card_cat_en': 'Duty &amp; landed cost',
    'card_cat_ar': 'الرسوم والتكلفة الشاملة',
    'card_desc_en': '1,420 HS codes, ~7.4pp average cut — but only with a valid COO. How to check your code, meet the origin rule, get the certificate issued in China and attach it at clearance.',
    'card_desc_ar': '1420 رمزاً جمركياً، خفض متوسط نحو 7.4 نقطة — لكن بشهادة منشأ صالحة فقط. كيف تتحقق من رمزك، وتستوفي قاعدة المنشأ، وتحصل على الشهادة في الصين وترفقها عند التخليص.',

    'faq_en': [
        ('Is the China–GCC FTA fully ratified, and can I claim the lower rate now?',
         'The framework agreement was signed in July 2025, and provisional-application clauses mean GCC customs offices are already honouring reduced tariffs on listed goods before full ratification in all six member states is complete. Practically: if your HS code is on the reduced list and you ship with a valid FTA Certificate of Origin, you pay the lower rate at clearance today. Check your destination customs authority for the current implementation notice before you price a long contract.'),
        ('Who issues the Certificate of Origin in China, and how long does it take?',
         'Two authorities issue preferential certificates in China: China Customs and the China Council for the Promotion of International Trade (CCPIT) and its local branches. Under the issuing rules in force since September 2024, the exporter, producer or their agent applies — usually online — and the issuing authority reviews within two working days. Apply before or at shipment. Many customs certificates can be self-printed through the Single Window once approved. Two channels, one purpose: both produce a certificate customs will accept when the origin criteria are met.'),
        ('Can the COO be issued after the goods have already shipped?',
         'The rule is before or at shipment. A certificate issued later for genuine reasons must be marked "ISSUED RETROACTIVELY" and not every customs office accepts late paperwork without question. Retroactive issuance is a repair, not a plan. Build the certificate into the production timeline so it travels with the commercial invoice and the transport documents — the reduced rate is much easier to claim at the border than to recover afterwards.'),
        ('Does a valid COO remove SABER, ECAS or VAT?',
         'No. The certificate changes the duty rate only. Product conformity and registration requirements are separate and national: EAS/SABER in Saudi Arabia, ECAS in the UAE, and sector rules for cosmetics, food or electronics. VAT is also unaffected — 5% in the UAE and Oman, 15% in Saudi Arabia, 10% in Bahrain, none yet in Kuwait or Qatar. Treat the COO as one document in the clearance file, not a substitute for the others.'),
        ('We just relabel or repack goods in China — does that make them Chinese-origin?',
         'No. Relabelling, repacking, splitting or storage do not create origin. To qualify you normally need a change in tariff classification under the product-specific rule, or a regional value content test — broadly, FOB price minus the value of non-originating materials divided by FOB. If the product is merely traded through China with its origin unchanged, the FTA cut does not apply even if the HS code is on the list. Keep the bill of materials; it is the evidence customs may ask for.'),
    ],
    'faq_ar': [
        ('هل تم التصديق على اتفاقية الصين–الخليج بالكامل، وهل يمكنني المطالبة بالرسوم المخفضة الآن؟',
         'وُقّعت الاتفاقية الإطارية في يوليو 2025، وتسمح بنود التطبيق المؤقت للجمارك في دول الخليج بتطبيق الرسوم المخفضة على السلع المدرجة قبل اكتمال التصديق في الدول الست جميعها. عملياً: إذا كان رمز HS لديك مدرجاً في قائمة التخفيض وشحنت بشهادة منشأ صالحة بموجب الاتفاقية، فإنك تدفع الرسوم المخفضة عند التخليص اليوم. راجع إشعار التنفيذ الحالي لدى جمارك بلد الوجهة قبل تسعير عقد طويل.'),
        ('من الذي يصدر شهادة المنشأ في الصين، وكم تستغرق المدة؟',
         'تصدر الجهتان شهادات المنشأ التفضيلية في الصين: الجمارك الصينية ومجلس الصين لتنمية التجارة الدولية (CCPIT) وفروعها المحلية. بموجب قواعد الإصدار السارية منذ سبتمبر 2024، يتقدم المُصدِّر أو المُنتِج أو وكيله — عادة عبر الإنترنت — وتراجع جهة الإصدار الطلب خلال يومي عمل. قدّم الطلب قبل الشحن أو عنده. يمكن طباعة شهادات الجمارك المعتمدة ذاتياً عبر النافذة الواحدة بعد الموافقة. قناتان وهدف واحد: كلتاهما تُصدر شهادة تقبلها الجمارك عند استيفاء معايير المنشأ.'),
        ('هل يمكن إصدار شهادة المنشأ بعد شحن البضاعة؟',
         'القاعدة هي قبل الشحن أو عنده. الشهادة التي تُصدر لاحقاً لسبب مشروع يجب أن تحمل عبارة "ISSUED RETROACTIVELY"، وليس كل مكتب جمري يقبل المستندات المتأخرة دون مساءلة. الإصدار اللاحق ترميم وليس خطة. أدرج إصدار الشهادة في جدول الإنتاج لتسافر مع الفاتورة التجارية ومستندات النقل — المطالبة بالرسوم المخفضة عند الحدود أسهل بكثير من استردادها لاحقاً.'),
        ('هل شهادة المنشأ الصالحة تُغني عن سابر أو إيكاس أو ضريبة القيمة المضافة؟',
         'لا. الشهادة تغيّر نسبة الرسوم الجمركية فقط. متطلبات مطابقة المنتج والتسجيل منفصلة وطنية: سابر/إيكاس في السعودية، وإيكاس في الإمارات، وقواعد خاصة بمستحضرات التجميل والأغذية والإلكترونيات. ضريبة القيمة المضافة أيضاً لا تتأثر — 5% في الإمارات وعُمان، و15% في السعودية، و10% في البحرين، ولا شيء حتى الآن في الكويت وقطر. اعتبر شهادة المنشأ مستنداً واحداً في ملف التخليص، لا بديلاً عن بقية المستندات.'),
        ('هل يكفي أن نعيد لصق الملصقات أو التعبئة في الصين كي تصبح البضاعة صينية المنشأ؟',
         'لا. إعادة اللصق أو التعبئة أو التجزئة أو التخزين لا تُنشئ منشأً. للتأهل تحتاج عادةً إلى تغيير في التصنيف الجمركي وفق القاعدة الخاصة بالمنتج، أو اختبار المحتوى الإقليمي للقيمة — باختصار: سعر FOB مطروحاً منه قيمة المواد غير المنشأ مقسوماً على FOB. إذا كانت البضاعة مجرد تمرير عبر الصين دون تغيير منشئها، فلا ينطبق خفض الاتفاقية حتى لو كان رمز HS مدرجاً في القائمة. احتفظ بقائمة المواد؛ فهي الدليل الذي قد تطلبه الجمارك.'),
    ],

    'body_en': '''
<section class="sec hero-sec"><div class="wrap">
<span class="kicker">Duty &amp; landed cost &middot; Updated Dec 2026</span>
<h1>China–GCC FTA Certificate of Origin: How to Check Your HS Code and Claim the 7.4-Point Duty Cut</h1>
<p class="lead">The short answer: the China–GCC FTA reduces duty on <b>1,420 HS codes by an average of 7.4 percentage points</b>, but the reduction is not automatic. You get it only by clearing the goods with a valid FTA Certificate of Origin that meets the rules of origin. Without that certificate, customs assesses the shipment at the standard <b>5% common external tariff on CIF value</b> even if your product is on the list. So the work is four steps: confirm the HS code, confirm the origin rule, obtain the certificate before shipment, and attach it at clearance. Missing any one of the four is why buyers leave the saving on the table. This guide walks the four steps with the documents a small Gulf importer actually handles; the wider FTA background is in the <a href="/blog/china-gcc-fta-lower-import-duty.html">China–GCC FTA overview</a>.</p>
<p class="sub">By <b>Robin Gu</b>, Founder &middot; SourceToGulf &middot; Updated 17 Dec 2026</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20Check%20if%20my%20HS%20code%20qualifies%20for%20the%20FTA%20duty%20cut." target="_blank" rel="noopener">💬 Check if my HS code qualifies</a>
<a class="btn-ghost" href="/gulf-landed-cost-calculator.html">Run the landed-cost calculator →</a>
</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>The COO is the switch that turns the rate on</h2></div>
<p>Nothing about the reduced rate happens by itself at the border. Customs applies a rate based on what is in the clearance file:</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">What you present</th><th style="padding:10px 12px;text-align:left">Duty applied</th><th style="padding:10px 12px;text-align:left">Result</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Commercial invoice + transport docs, no COO</td><td style="padding:10px 12px">5% on CIF (baseline)</td><td style="padding:10px 12px">Full duty, even on a listed code</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">Same shipment + valid FTA COO</td><td style="padding:10px 12px">Reduced rate for that code</td><td style="padding:10px 12px">Saving realised</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">COO present but origin criterion not met</td><td style="padding:10px 12px">Baseline, plus questions</td><td style="padding:10px 12px">Claim refused; record kept for audit</td></tr>
</tbody></table>
<p>The 7.4-point figure is an <b>average across the 1,420 lines</b>, not a flat discount you apply to any invoice. Some codes cut more, some less, and many goods are not on the list at all. Ask for the exact rate against your own code rather than multiplying your CIF by 7.4%.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>Step 1 — Check the HS code before you quote</h2></div>
<p>The cut is applied <b>per HS code, not per product name</b>. The same "beauty device" may sit in a chapter that is covered, a chapter that is partly covered, or a chapter that is not covered, depending on its function and components. Work from the code, never the marketing description.</p>
<ul class="bullets">
<li><b>Get the six-digit HS code</b> for each line from the supplier's invoice and packing list, and check it against the product's actual function and material.</li>
<li><b>Confirm the full destination tariff line</b> — the six digits are global; GCC states add further digits, so the precise sub-heading is what your broker declares.</li>
<li><b>Match against the covered chapters.</b> The provisional list concentrates on cosmetics and personal care (HS 33, broadly all items), most consumer electronics (HS 85) and a wide cut of industrial machinery (HS 84). Confirm your exact code against the current schedule.</li>
<li><b>Do not assume "made in China" equals "listed".</b> A product outside the list pays the baseline even with perfect paperwork; a listed product without paperwork also pays the baseline.</li>
</ul>
<p>Once you have the code, put it into the <a href="/gulf-landed-cost-calculator.html">GCC landed-cost calculator</a> with your real freight and insurance figures so you can see the duty line for both the baseline and the reduced rate. That single comparison tells you whether chasing the certificate is worth the effort on this order.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>Step 2 — Pass a rules-of-origin test, not just a shipping test</h2></div>
<p>Being shipped from China is not the same as originating in China. The FTA sets criteria that the goods themselves must meet:</p>
<ul class="bullets">
<li><b>Wholly obtained or produced</b> in the qualifying territory — the straightforward case for raw materials and agricultural goods.</li>
<li><b>Change in tariff classification</b> — non-originating inputs are transformed into a product classified under a different heading under the product-specific rule.</li>
<li><b>Regional value content</b> — broadly, <b>(FOB price &minus; value of non-originating materials) &divide; FOB</b>, tested against the threshold that applies to the product. Keep the bill of materials; this is the number customs may verify.</li>
<li><b>Operations that do not confer origin:</b> relabelling, repacking, splitting lots, simple mixing or storage. Goods merely traded through China keep their original origin.</li>
</ul>
<p>The practical point for a small buyer: ask the supplier at quotation stage whether the product meets the FTA origin criterion, and ask for the supporting material description. Discovering at the border that a component was sourced elsewhere turns a planned saving into a held shipment — and a held container costs more than the duty you were trying to save.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>Step 3 — Who issues the COO and how long it takes</h2></div>
<p>In China, preferential certificates are issued by two authorities under rules in force since September 2024:</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Issuer</th><th style="padding:10px 12px;text-align:left">How it is handled</th><th style="padding:10px 12px;text-align:left">Review time</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>China Customs</b></td><td style="padding:10px 12px">Online application through the customs platform; approved certificates can often be self-printed via the Single Window</td><td style="padding:10px 12px">2 working days</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>CCPIT and local branches</b></td><td style="padding:10px 12px">Online application through the CCPIT issuing system; also issues non-preferential certificates and commercial documents</td><td style="padding:10px 12px">2 working days</td></tr>
</tbody></table>
<ul class="bullets">
<li><b>Who applies:</b> the exporter, the producer, or an authorised agent — your supplier or sourcing agent normally handles this on your behalf.</li>
<li><b>When:</b> before or at shipment. A later certificate must be marked "ISSUED RETROACTIVELY" and may be questioned at clearance.</li>
<li><b>How long the record lasts:</b> issuing authorities keep the certificate copy and application materials for three years; you should keep your own file for at least as long, because origin claims can be re-checked.</li>
</ul>
<p>Two channels, one document type. The right one depends on what the destination authority and your buyer ask for in writing — confirm before the goods are packed, not after they sail. A sourcing partner who prepares the certificate alongside the commercial invoice removes the usual bottleneck; make sure your quote states in writing who prepares the origin documents.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>Step 4 — Attach it at clearance and keep the file</h2></div>
<p>The certificate only works if it is in the file the broker actually submits. A complete preferential claim normally includes:</p>
<ol class="bullets">
<li><b>The FTA Certificate of Origin</b> — correct format, unique number, origin criterion stated, signed and stamped by the issuing authority.</li>
<li><b>The commercial invoice</b> — values and descriptions consistent with the certificate; mismatched descriptions are a common reason a claim is questioned.</li>
<li><b>Full transport documents</b> — the route must be consistent; goods that pass through a third country without remaining under customs control can lose their origin status.</li>
<li><b>Proof of the origin criterion</b> — a bill of materials or value calculation, held in the file even if not submitted up front.</li>
<li><b>Product approvals where relevant</b> — the COO never replaces SABER, ECAS or sector registrations. The <a href="/blog/saber-2026-saudi-buyers-playbook.html">SABER playbook</a> covers the Saudi side separately.</li>
</ol>
<p>Duty is assessed on <b>CIF value</b> — cost plus insurance plus freight to the first GCC port — regardless of whether your supplier quotes FOB. Insurance and freight therefore change the duty base as well as the certificate maths; the <a href="/blog/landed-cost-china-to-gulf-explained.html">landed-cost guide</a> sets out every fee between the factory and your door.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>What the saving is worth — and when it is not</h2></div>
<p>Run the arithmetic before you reorganise a supply chain for it. On a <b>US$100,000</b> consignment of a listed product, an average 7.4-point cut is roughly <b>US$7,400</b> off the duty bill — meaningful at volume. On a US$5,000 first test order, the same percentage is about US$370, which may be less than the cost and attention the paperwork demands.</p>
<ul class="bullets">
<li><b>The GCC baseline is already low.</b> Most manufactured imports pay a 5% common external tariff, so full elimination is worth a few points, not a transformation. Treat the FTA as a margin improvement, not a sourcing reason on its own.</li>
<li><b>The saving is real only on listed codes</b> that also meet the origin rule. A beautifully produced certificate for a non-qualifying product saves nothing.</li>
<li><b>The certificate costs far less than the duty it saves</b> on a qualifying shipment — which is why it is usually worth preparing even on a modest order, provided the origin criterion is genuinely met.</li>
<li><b>Other benefits may matter more.</b> Analysts expect the longer-term value of the agreement to sit in conformity-assessment recognition and customs procedure, not in the tariff line alone. None of it accrues to a buyer whose origin file cannot survive an audit.</li>
</ul>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>Five ways buyers lose the saving</h2></div>
<ol class="bullets">
<li><b>Quoting from a product name.</b> The code decides the rate; confirm it before you price.</li>
<li><b>Assuming the certificate is automatic.</b> The origin criterion must be met and evidenced, not just declared.</li>
<li><b>Leaving issuance until after sailing.</b> Retroactive paperwork invites questions and delays at the border.</li>
<li><b>Inconsistent documents.</b> A certificate description that does not match the invoice gives customs a reason to withhold the preferential rate.</li>
<li><b>Thinking the COO replaces conformity or VAT.</b> It replaces neither; budget for SABER/ECAS and local VAT as separate line items.</li>
</ol>
<p>The discipline is unglamorous but repeatable: code first, origin second, certificate third, file complete at clearance. Do that and the lower rate is a normal outcome rather than a surprise. Send your HS codes and we will confirm which lines qualify and prepare the certificate with the rest of the clearance file.</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20I%20have%20my%20HS%20codes.%20Which%20FTA%20lines%20qualify%3F" target="_blank" rel="noopener">💬 Send my HS codes for a check</a>
<a class="btn-ghost" href="/blog/china-gcc-fta-lower-import-duty.html">Read the FTA overview →</a>
</div>
</div></section>
''',

    'body_ar': '''
<section class="sec hero-sec"><div class="wrap">
<span class="kicker">الرسوم والتكلفة الشاملة &middot; محدّث ديسمبر 2026</span>
<h1>شهادة المنشأ في اتفاقية الصين–الخليج: كيف تتحقق من رمز HS وتحصل على خفض الرسوم بـ7.4 نقطة</h1>
<p class="lead">الإجابة المختصرة: اتفاقية الصين–الخليج تخفض الرسوم على <b>1420 رمزاً جمركياً بمعدل 7.4 نقطة مئوية</b>، لكن التخفيض لا يحدث تلقائياً. تحصل عليه فقط عند التخليص بشهادة منشأ صالحة بموجب الاتفاقية تستوفي قواعد المنشأ. بدون هذه الشهادة، تُقيّم الجمارك الشحنة وفق <b>التعريفة الخارجية المشتركة 5% على قيمة CIF</b> حتى لو كان منتجك مدرجاً في القائمة. إذاً العمل أربع خطوات: تأكد من رمز HS، وتأكد من قاعدة المنشأ، واحصل على الشهادة قبل الشحن، وأرفقها عند التخليص. تفويت أي من الخطوات الأربع هو السبب الذي يُفقد المشتري الوفر. يشرح هذا الدليل الخطوات الأربع بالمستندات التي يتعامل معها المستورد الخليجي الصغير فعلياً؛ والخلفية الأوسع للاتفاقية في <a href="/blog/china-gcc-fta-lower-import-duty.html">نظرة عامة على اتفاقية الصين–الخليج</a>.</p>
<p class="sub">بقلم <b>روبن قو</b>، المؤسِّسة &middot; SourceToGulf &middot; محدّث 17 ديسمبر 2026</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20Check%20if%20my%20HS%20code%20qualifies%20for%20the%20FTA%20duty%20cut." target="_blank" rel="noopener">💬 تحقق أهلية رمز HS لديّ</a>
<a class="btn-ghost" href="/gulf-landed-cost-calculator.html">شغّل حاسبة التكلفة الشاملة ←</a>
</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>شهادة المنشأ هي المفتاح الذي يُشغّل الرسوم المخفضة</h2></div>
<p>لا يحدث أي شيء من تلقاء نفسه عند الحدود. الجمارك تطبق الرسوم بناءً على ما يوجد في ملف التخليص:</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:right">ما تقدّمه</th><th style="padding:10px 12px;text-align:right">الرسوم المطبقة</th><th style="padding:10px 12px;text-align:right">النتيجة</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">فاتورة تجارية ومستندات نقل بلا شهادة منشأ</td><td style="padding:10px 12px">5% على CIF (الأساس)</td><td style="padding:10px 12px">رسوم كاملة، حتى لرمز مدرج</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">الشحنة نفسها + شهادة منشأ صالحة بموجب الاتفاقية</td><td style="padding:10px 12px">الرسوم المخفضة للرمز المعني</td><td style="padding:10px 12px">تحقيق الوفر</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">شهادة موجودة لكن معيار المنشأ غير مستوفى</td><td style="padding:10px 12px">الرسوم الأساسية، مع أسئلة إضافية</td><td style="padding:10px 12px">رفض المطالبة؛ سجل محفوظ للتدقيق</td></tr>
</tbody></table>
<p>رقم 7.4 نقطة هو <b>متوسط عبر الرموز الـ1420</b>، وليس خصماً ثابتاً تطبقه على أي فاتورة. بعض الرموز ينخفض أكثر وبعضها أقل، وكثير من السلع غير مدرجة أصلاً. اطلب الرسم الدقيق لرمزك الخاص بدلاً من ضرب قيمة CIF في 7.4%.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>الخطوة 1 — تحقق من رمز HS قبل عرض السعر</h2></div>
<p>التخفيض يُطبق <b>لكل رمز HS لا لكل اسم منتج</b>. قد يقع «جهاز تجميل» نفسه في فصل مشمول، أو فصل مشمول جزئياً، أو فصل غير مشمول، بحسب وظيفته ومكوناته. اعمل من الرمز، لا من الوصف التسويقي.</p>
<ul class="bullets">
<li><b>احصل على رمز HS المكوّن من ست خانات</b> لكل بند من فاتورة المورد وقائمة التعبئة، وتحقق منه مقابل الوظيفة الفعلية للمنتج ومادته.</li>
<li><b>أكد خط التعريفة الكامل في بلد الوجهة</b> — الخانات الست عالمية، ودول الخليج تضيف خانات أخرى، لذا البند الفرعي الدقيق هو ما يُصرّح به الوسيط الجمركي.</li>
<li><b>طابق مع الفصول المشمولة.</b> تتركز القائمة المؤقتة على مستحضرات التجميل والعناية الشخصية (HS 33، بشكل عام كل الأصناف)، ومعظم الإلكترونيات الاستهلاكية (HS 85)، وشريحة واسعة من الآلات الصناعية (HS 84). تحقق من رمزك الدقيق مقابل القائمة الحالية.</li>
<li><b>لا تفترض أن «صُنع في الصين» يعني «مدرج في القائمة».</b> المنتج خارج القائمة يدفع الرسوم الأساسية حتى مع مستندات مثالية، والمنتج المدرج بلا مستندات يدفع الأساسية أيضاً.</li>
</ul>
<p>بعد الحصول على الرمز، أدخله في <a href="/gulf-landed-cost-calculator.html">حاسبة التكلفة الشاملة للخليج</a> مع أرقام الشحن والتأمين الحقيقية لتري بند الرسوم في كل من الرسوم الأساسية والمخفضة. هذه المقارنة وحدها تخبرك ما إذا كانت متابعة الشهادة تستحق الجهد في هذه الطلبة.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>الخطوة 2 — اجتز اختبار قاعدة المنشأ، لا اختبار الشحن</h2></div>
<p>الشحن من الصين ليس نفس الشيء كالمنشأ فيها. الاتفاقية تحدد معايير يجب أن تستوفيها البضاعة نفسها:</p>
<ul class="bullets">
<li><b>مُحصَّلة أو مُنتَجة بالكامل</b> في الإقليم المؤهل — الحالة المباشرة للمواد الخام والسلع الزراعية.</li>
<li><b>تغيير في التصنيف الجمركي</b> — تُحوَّل المدخلات غير المنشأ إلى منتج مُصنَّف تحت بند مختلف بموجب القاعدة الخاصة بالمنتج.</li>
<li><b>المحتوى الإقليمي من القيمة</b> — باختصار <b>(سعر FOB &minus; قيمة المواد غير المنشأ) &divide; FOB</b>، يُقارن بالحد المطبق على المنتج. احتفظ بقائمة المواد؛ هذا هو الرقم الذي قد تتحقق منه الجمارك.</li>
<li><b>عمليات لا تمنح المنشأ:</b> إعادة اللصق، إعادة التعبئة، تجزئة الدفعات، الخلط البسيط أو التخزين. البضاعة الممرَّرة عبر الصين فقط تحتفظ بمنشئها الأصلي.</li>
</ul>
<p>النتيجة العملية للمشتري الصغير: اسأل المورد مرحلة عرض السعر عما إذا كان المنتج يستوفي معيار منشأ الاتفاقية، واطلب مادة الدعم التي تصف المكونات. اكتشاف أن مكوّناً جيّئ به من مكان آخر عند الحدود يحول وفراً مخططاً إلى شحنة محتجزة — والحاوية المحتجزة تكلف أكثر من الرسوم التي كنت تحاول توفيرها.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>الخطوة 3 — من يُصدر شهادة المنشأ وكم تستغرق؟</h2></div>
<p>في الصين، تُصدر شهادات المنشأ التفضيلية من جهتين بموجب قواعد سارية منذ سبتمبر 2024:</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:right">جهة الإصدار</th><th style="padding:10px 12px;text-align:right">كيف تُنجز</th><th style="padding:10px 12px;text-align:right">مدة المراجعة</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>الجمارك الصينية</b></td><td style="padding:10px 12px">طلب عبر الإنترنت على منصة الجمارك؛ يمكن غالباً طباعة الشهادات المعتمدة ذاتياً عبر النافذة الواحدة</td><td style="padding:10px 12px">يومان عمل</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>مجلس CCPIT وفروعه</b></td><td style="padding:10px 12px">طلب عبر الإنترنت في نظام الإصدار التابع للمجلس؛ يُصدر أيضاً شهادات غير تفضيلية ومستندات تجارية</td><td style="padding:10px 12px">يومان عمل</td></tr>
</tbody></table>
<ul class="bullets">
<li><b>من يتقدم:</b> المُصدِّر أو المُنتِج أو وكيل مُفوَّض — ويتولى المورد أو وكيل التوريد ذلك عادةً نيابة عنك.</li>
<li><b>متى:</b> قبل الشحن أو عنده. الشهادة اللاحقة يجب أن تحمل عبارة "ISSUED RETROACTIVELY" وقد تُساءل عند التخليص.</li>
<li><b>مدة حفظ السجل:</b> تحتفظ جهات الإصدار بنسخة الشهادة ومواد الطلب ثلاث سنوات؛ يجب أن تحتفظ أنت بملف مماثل على الأقل، لأن المطالبات بالمنشأ قد تُعاد مراجعتها.</li>
</ul>
<p>قناتان ونوع مستند واحد. والصحيحة منهما تعتمد على ما تطلبه جهة الوجهة ومشتريك كتابةً — أكّد ذلك قبل تعبئة البضاعة لا بعد إبحارها. شريك التوريد الذي يُعدّ الشهادة إلى جانب الفاتورة التجارية يزيل الاختناق المعتاد؛ تأكد أن عرض السعر يوضح كتابةً من يُعدّ مستندات المنشأ.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>الخطوة 4 — أرفقها عند التخليص واحتفظ بالملف</h2></div>
<p>الشهادة لا تعمل إلا إذا كانت في الملف الذي يقدّمه الوسيط فعلياً. المطالبة التفضيلية الكاملة تتضمن عادةً:</p>
<ol class="bullets">
<li><b>شهادة منشأ بموجب الاتفاقية</b> — بالشكل الصحيح، برقم فريد، مع بيان معيار المنشأ، وموقّعة ومختومة من جهة الإصدار.</li>
<li><b>الفاتورة التجارية</b> — قيم وأوصاف متسقة مع الشهادة؛ عدم تطابق الأوصاف سبب شائع لمساءلة المطالبة.</li>
<li><b>مستندات النقل الكاملة</b> — يجب أن يكون المسار متسقاً؛ البضاعة التي تمر بدولة ثالثة دون بقاء تحت الرقابة الجمركية قد تفقد صفة المنشأ.</li>
<li><b>إثبات معيار المنشأ</b> — قائمة مواد أو حساب قيمة، محفوظ في الملف حتى لو لم يُقدَّم مسبقاً.</li>
<li><b>موافقات المنتج حيث يلزم</b> — الشهادة لا تُغني عن سابر أو إيكاس أو التسجيلات القطاعية. ويتناول <a href="/blog/saber-2026-saudi-buyers-playbook.html">دليل سابر</a> الجانب السعودي بشكل منفصل.</li>
</ol>
<p>تُحتسب الرسوم على <b>قيمة CIF</b> — التكلفة التأمين والشحن حتى أول ميناء خليجي — بغض النظر عما إذا كان عرض المورد FOB. إذاً التأمين والشحن يغيّران أساس الرسوم أيضاً، لا حساب الشهادة وحده؛ ويوضح <a href="/blog/landed-cost-china-to-gulf-explained.html">دليل التكلفة الشاملة</a> كل رسوم بين المصنع وبابك.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>كم تساوي الوفر — ومتى لا يساوي شيئاً؟</h2></div>
<p>احسب الأرقام قبل أن تعيد تنظيم سلسلة التوريد من أجله. على شحنة بقيمة <b>100,000 دولار</b> من منتج مدرج، يعني متوسط خفض 7.4 نقطة نحو <b>7,400 دولار</b> من فاتورة الرسوم — رقم مهم عند الحجوم الكبيرة. أما على طلبة اختبار أولى بقيمة 5000 دولار، فالنسبة نفسها تعني نحو 370 دولاراً، وهو مبلغ قد يقل عن تكلفة المستندات والجهد المطلوب.</p>
<ul class="bullets">
<li><b>الأساس الخليجي منخفض أصلاً.</b> معظم السلع المصنعة تدفع تعريفة خارجية مشتركة 5%، لذا الإلغاء الكامل يساوي بضع نقاط لا تحولاً جذرياً. اعتبر الاتفاقية تحسيناً للهامش لا سبباً للتوريد وحده.</li>
<li><b>الوفر حقيقي فقط على الرموز المدرجة</b> التي تستوفي قاعدة المنشأ أيضاً. شهادة متقنة لمنتج غير مؤهل لا توفر شيئاً.</li>
<li><b>تكلفة الشهادة أقل بكثير من الرسوم التي توفرها</b> على شحنة مؤهلة — ولهذا يُستحق إعدادها عادةً حتى على طلبة متواضعة، بشرط استيفاء معيار المنشأ فعلياً.</li>
<li><b>فوائد أخرى قد أهم.</b> يتوقع محللون أن القيمة طويلة الأجل للاتفاقية تكمن في الاعتراف بتقييم المطابقة وإجراءات الجمارك لا في بند الرسوم وحده. ولا شيء من ذلك يحصل عليه مشتري ملف منشئه لا يصمد أمام التدقيق.</li>
</ul>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>خمسة أخطاء تُفقدك الوفر</h2></div>
<ol class="bullets">
<li><b>عرض السعر من اسم المنتج.</b> الرمز هو الذي يحدد الرسوم؛ تحقق منه قبل التسعير.</li>
<li><b>افتراض أن الشهادة تلقائية.</b> معيار المنشأ يجب استيفاؤه وإثباته، لا مجرد إعلانه.</li>
<li><b>تأجيل الإصدار إلى ما بعد الإبحار.</b> المستندات اللاحقة تدعو إلى الأسئلة والتأخير على الحدود.</li>
<li><b>مستندات غير متسقة.</b> وصف في الشهادة لا يطابق الفاتورة يعطي الجمارك سبباً لحجب الرسوم المخفضة.</li>
<li><b>الظن أن شهادة المنشأ تُغني عن المطابقة أو ضريبة القيمة المضافة.</b> لا تُغني عن أي منهما؛ خصّص سابر/إيكاس وضريبة القيمة المضافة المحلية كبنود منفصلة.</li>
</ol>
<p>الانضباط هنا غير لافت لكنه قابل للتكرار: الرمز أولاً، والمنشأ ثانياً، والشهادة ثالثاً، والملف مكتمل عند التخليص. افعل ذلك ويصبح الرسم المخفض نتيجة طبيعية لا مفاجأة. أرسل رموز HS لديك ونؤكد لك أي بنود مؤهلة ونُعدّ الشهادة مع بقية ملف التخليص.</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20I%20have%20my%20HS%20codes.%20Which%20FTA%20lines%20qualify%3F" target="_blank" rel="noopener">💬 أرسل رموز HS للتحقق</a>
<a class="btn-ghost" href="/blog/china-gcc-fta-lower-import-duty.html">اقرأ نظرة عامة على الاتفاقية ←</a>
</div>
</div></section>
''',
}
