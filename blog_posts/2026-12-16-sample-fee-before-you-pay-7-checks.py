# -*- coding: utf-8 -*-
"""
每日博客 · 2026-12-16 · sample-fee-before-you-pay-7-checks
主题：付样品费前该确认的 7 件事（实操类，带 $125 抵扣口径，GEO 答案页）
事实锚点（均可溯源）：
  - $125 USD / AED 459 intent deposit，全额抵扣订单；样品费+设计费抵首单；
    报价有效 1 周；70% 开工定金 + 30% 出货前尾款；低 MOQ 测试单 from 10 pcs（llms.txt 官方口径）
  - Alibaba.com 2026-11-02 批发采购指南：建议买家事先询问样品费能否在首个生产订单中冲抵并写下来（经 Koala Global 2026-11 转述）
  - 抵扣三要素：抵哪张单 / 抵哪笔费用（制作费 vs 快递费）/ 用哪个币种 —— Koala Global 2026-11、exportplain B2B 样品费政策
  - Golden/approved sample 封样规范：书面确认、双方签字、日期、实测尺寸表、公差、版本号、多角度照片，保留至停产 —— SizeMarker / CindySourcing 2026
  - 至少两个样看离散、首批量产对照封样验货 —— StartMade 打样策略 2026
  - UAE courier de minimis AED 1,000（约 US$273，仅个人/非商业）；2025-01-01 起 GCC 12 位 HS —— FreightAmigo 2025
  - 空运样品门到门 7-10 天（站点口径）
无运费市场价、无供应商/客户名、无 FOB×1.3。
"""

POST = {
    'slug': 'sample-fee-before-you-pay-7-checks',
    'date': '2026-12-16',
    'title_en': 'Before You Pay a Sample Fee: 7 Things to Confirm With a China Supplier (2026)',
    'desc_en': 'Paying for a sample is normal. Paying before you have seven answers in writing is how a small Gulf order stalls. A 2026 checklist: what the fee credits, making cost vs courier, golden-sample sealing, credit trigger and deadline, and how the $125 deposit is applied.',
    'title_ar': 'قبل أن تدفع رسوم العيّنة: 7 أمور يجب تأكيدها مع مورد صيني (2026)',
    'desc_ar': 'دفع ثمن العيّنة أمر طبيعي، أما الدفع قبل الحصول على سبعة أجوبة مكتوبة فهو ما يُعرقل طلبات الخليج الصغيرة. قائمة تحقّق لعام 2026: ما الذي تُخصم منه الرسوم، تكلفة التصنيع مقابل البريد السريع، ختم العيّنة المعتمدة، موعد وشرط الخصم، وكيف يُحتسب إيداع الـ 125 دولاراً.',
    'card_en': 'Before You Pay a Sample Fee: 7 Checks (2026)',
    'card_ar': 'قبل دفع رسوم العيّنة: 7 تحقّقات (2026)',
    'card_tag_en': 'Sampling',
    'card_tag_ar': 'أخذ العيّنات',
    'card_cat_en': 'Trust &amp; first orders',
    'card_cat_ar': 'الثقة والطلبات الأولى',
    'card_desc_en': 'Seven answers to get in writing before any sample fee moves: which order the credit lands on, making cost vs courier, golden-sample sealing, and how the $125 deposit is applied.',
    'card_desc_ar': 'سبعة أجوبة ينبغي الحصول عليها كتابةً قبل تحويل أي رسوم عيّنة: على أي طلب يُطبَّق الخصم، تكلفة التصنيع مقابل البريد السريع، ختم العيّنة المعتمدة، وكيف يُحتسب إيداع الـ 125 دولاراً.',

    'faq_en': [
        ('Is the $125 deposit a product price, or a service fee?',
         'Neither — it is a fixed intent deposit of US$125 (AED 459) that opens the sourcing request and is credited in full against your order value. If you place no order, it is billed as the sourcing service fee for the work performed. A person reviews every request before work starts. The public checkout is published, not improvised; never pay any other account a "deposit" quoted in a chat.'),
        ('Are sample and design fees really credited to the first bulk order?',
         'At SourceToGulf yes — sample and design fees are credited to the first bulk order, and the $125 intent deposit is credited in full to the order. The condition is that the credit is written into the quote, not implied in a conversation. State the exact amounts, which order they land on, and the currency. Quotes are valid for one week, so confirm the credit while the quote is live.'),
        ('Should I pay for one sample or two?',
         'Two, if the decision depends on consistency. A single sample proves one piece can be made well; two or more from the same batch reveal variance in stitching, colour and finish. For a first Gulf order, approve quality on physical samples before any production deposit moves, then seal one approved piece as the golden sample and keep a second as the comparison reference.'),
        ('What is a golden sample and why does it need a signature?',
         'It is the one approved physical piece that becomes the written reference for the whole order. A signed and dated approval sheet should record the SKU and version, measured dimensions with tolerance, material and finish, a photo of each measurement point, and the names of both signatories. Without that record, a sealed sample proves little two months later. Keep the sealed piece until the SKU is discontinued.'),
        ('Do samples enter the UAE duty-free?',
         'Only in a narrow case. Courier consignments with a declared value at or below about AED 1,000 (roughly US$273) can clear into the UAE without duty under personal, non-commercial de minimis rules. A commercial sample shipment does not qualify — duty (5% on CIF) and VAT apply to the declared value. Label the contents accurately; marking a commercial parcel as "gift" or "sample" does not change its tax treatment.'),
    ],
    'faq_ar': [
        ('هل إيداع الـ 125 دولاراً سعر منتج أم رسوم خدمة؟',
         'لا هذا ولا ذاك — إنه إيداع نيّة ثابت قيمته 125 دولاراً أمريكياً (459 درهماً إماراتياً) يفتح طلب التوريد ويُخصم كاملاً من قيمة الطلب. إن لم تُصدر طلباً، يُحتسب رسوم خدمة التوريد مقابل العمل المنجز. يراجع شخص حقيقي كل طلب قبل بدء العمل. صفحة الدفع العامة معلنة وليست ارتجالية؛ لا تدفع لأي حساب آخر يُسمّى «إيداعاً» في محادثة.'),
        ('هل تُخصم رسوم العيّنة والتصميم فعلاً من أول طلب جملة؟',
         'نعم في SourceToGulf — تُخصم رسوم العيّنة والتصميم من أول طلب جملة، ويُخصم إيداع الـ 125 دولاراً كاملاً من قيمة الطلب. الشرط أن يُكتب الخصم في عرض السعر لا أن يُفهم ضمناً في الحديث. اذكر المبالغ الدقيقة، وعلى أي طلب تُطبَّق، والعملة. صلاحية العرض أسبوع واحد، لذا أكّد الخصم ما دام العرض سارياً.'),
        ('هل أدفع ثمن عيّنة واحدة أم اثنتين؟',
         'اثنتين إن كان القرار يعتمد على الاتساق. العيّنة الواحدة تثبت أنه يمكن صنع قطعة جيدة؛ عيّنتان أو أكثر من الدفعة نفسها تكشفان التباين في الخياطة واللون والتشطيب. في طلب خليجي أول، اعتمد الجودة على عيّنات مادية قبل تحويل أي عربون إنتاج، ثم ختم قطعة معتمدة كعيّنة ذهبية واحتفظ بثانية كمرجع للمقارنة.'),
        ('ما العيّنة الذهبية ولماذا تحتاج توقيعاً؟',
         'هي القطعة المادية المعتمدة الواحدة التي تصبح المرجع المكتوب لكل الطلب. يجب أن تسجّل ورقة الاعتماد الموقّعة والمؤرخة رقم الصنف والإصدار، والأبعاد المقاسة مع التسامح، والمادة والتشطيب، وصورة لكل نقطة قياس، واسمي الموقّعين. بدون هذا السجل لا تثبت العيّنة المختومة شيئاً يذكر بعد شهرين. احتفظ بالقطعة المختومة حتى إيقاف إنتاج الصنف.'),
        ('هل تدخل العيّنات الإمارات دون رسوم جمركية؟',
         'في حالة ضيقة فقط. شحنات البريد السريع ذات القيمة المعلنة حتى نحو 1,000 درهم إماراتي (نحو 273 دولاراً) يمكن أن تخطّ الإمارات دون رسوم بموجب قواعد الإعفاء الشخصي غير التجاري لذات القيمة الصغيرة. شحنة العيّنة التجارية لا تستفيد — الرسوم (5% على قيمة CIF) وضريبة القيمة المضافة تُطبَّق على القيمة المعلنة. اذكر المحتويات بدقة؛ وسم الطرد التجاري بـ«هدية» أو «عيّنة» لا يغيّر معاملته الضريبية.'),
    ],

    'body_en': '''
<section class="sec hero-sec"><div class="wrap">
<span class="kicker">Sampling &middot; Updated Dec 2026</span>
<h1>Before You Pay a Sample Fee: 7 Things to Confirm With a China Supplier</h1>
<p class="lead">Paying for a sample is normal. Paying <b>before</b> you have seven answers in writing is how a small Gulf order stalls. Get these on the table first: (1) does the fee credit to your first bulk order, and which one; (2) which line items are credited — making cost or courier; (3) is this a stock, custom, pre-production or sealed golden sample; (4) what spec must it match — dimensions with tolerance, material, colour, version; (5) how many pieces, and will you get two to see variance; (6) what triggers the credit, by when, and in which currency; (7) who owns the tooling and the design. At SourceToGulf the <b>$125 intent deposit is credited in full</b> against your order and sample and design fees are credited to the first bulk order — but only when the terms are written down, not implied.</p>
<p class="sub">By <b>Robin Gu</b>, Founder &middot; SourceToGulf &middot; Updated 16 Dec 2026</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20I%27m%20about%20to%20pay%20a%20sample%20fee.%20Which%207%20things%20should%20I%20confirm%3F" target="_blank" rel="noopener">💬 Check my sample terms before I pay</a>
<a class="btn-ghost" href="/services/sourcing-request.html">How the $125 deposit works →</a>
</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>The 7 checks, in the order to ask them</h2></div>
<p>An Alibaba.com wholesale buying guide published on 2 Nov 2026 advises buyers to ask up front whether sample costs can be credited against the first production order — and to put the answer in writing. That is the whole game. Work through these seven in order:</p>
<ol class="bullets">
<li><b>Which order does the credit land on?</b> "Credited to your first order" is ambiguous if you plan several styles. Name the exact order or SKU set, and whether it is one order or cumulative.</li>
<li><b>Which costs are credited?</b> Separate the making cost from the courier charge, the printing plate and any material surcharge. Many suppliers credit only the making cost. Say in writing which lines are credited and which stay payable.</li>
<li><b>What kind of sample is it?</b> A stock sample, a custom sample, a pre-production sample and a sealed golden sample prove different things. Know which one you are paying for and what it is meant to prove.</li>
<li><b>What spec must it match?</b> Dimensions with tolerance (e.g. 100 &plusmn;1 mm), material grade, colour standard, logo position and print method. One line of numbers beats a page of photos.</li>
<li><b>How many pieces, and do you get two?</b> Two or more from the same batch show variance. A single piece cannot tell you whether the workshop is consistent.</li>
<li><b>What triggers the credit, by when, in which currency?</b> Fix the trigger (written approval, a minimum quantity), the deadline, and the currency and amount — especially if the sample was quoted in one currency and the bulk order in another.</li>
<li><b>Who owns the tooling and the design?</b> For custom or moulded samples, state who pays for the tool, where it is stored, and what happens if production moves. Settle it before the first invoice, not after.</li>
</ol>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>What is credited and what is not</h2></div>
<p>A buyer once paid US$110 for two canvas bags — US$40 making, US$30 plate, US$40 courier — and assumed all US$110 would come off the first order. Only the US$40 making cost was creditable. The gap between "we credit samples" and "we credit what you paid" is where disputes start. Itemise every line before you pay:</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Line item</th><th style="padding:10px 12px;text-align:left">Usually credited?</th><th style="padding:10px 12px;text-align:left">Confirm in writing</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Sample making cost</td><td style="padding:10px 12px">Commonly yes</td><td style="padding:10px 12px">Amount, SKU, which order</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">Design / plate fee</td><td style="padding:10px 12px">Negotiable</td><td style="padding:10px 12px">Amount, ownership of the artwork</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Courier / sample freight</td><td style="padding:10px 12px">Often not</td><td style="padding:10px 12px">Who pays, DDP or collect</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">$125 intent deposit</td><td style="padding:10px 12px"><b>Yes, in full</b></td><td style="padding:10px 12px">Credited to the order value</td></tr>
</tbody></table>
<p>Our published <a href="/blog/sourcing-agent-cost-gulf-2026.html">sourcing fee breakdown</a> itemises each of these; the <a href="/refund-policy.html">deposit and refund policy</a> states how the intent deposit and credits are applied.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>Seal a golden sample before production</h2></div>
<p>The most expensive mistake in sampling is approving a nice-looking piece, then discovering the bulk order does not match it. The fix used in 2026 sourcing practice is a <b>golden sample</b>: one approved physical piece that becomes the written reference for the order. Approval guidance from SizeMarker and CindySourcing converges on the same record:</p>
<ul class="bullets">
<li>A <b>signed and dated</b> approval sheet with both parties' names — buyer's technical contact and the supplier's quality lead.</li>
<li>The <b>SKU and version number</b>, so a silent drawing change cannot invalidate the approval.</li>
<li><b>Measured dimensions with tolerance</b>, plus material and finish references and a photo at each measurement point.</li>
<li><b>Agreed allowable deviations</b> — colour, stitching, finish — written before production, not argued after it.</li>
<li><b>Two or more samples</b> from the same batch to judge variance, as StartMade's 2026 sampling strategy advises.</li>
</ul>
<p>Keep the sealed piece and the signed record longer than the order cycle — through the warranty period, and the physical sample until the SKU is discontinued. Then inspect the first bulk batch against that golden sample, not against memory. The sequence from approved sample to loaded container is mapped in the <a href="/blog/sample-to-container-delivery-journey.html">sample-to-container guide</a>.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>How the numbers work here</h2></div>
<p>Four published figures remove most of the guesswork for a Gulf first order:</p>
<ul class="bullets">
<li><b>US$125 (AED 459) intent deposit</b> — credited in full to the order; if no order is placed, billed as the sourcing service fee for work performed.</li>
<li><b>Sample and design fees</b> — credited to the first bulk order; the credit must appear on the quote.</li>
<li><b>70 / 30 payment</b> — 70% deposit starts production, 30% balance is due before shipment. Quotes are valid for <b>one week</b>.</li>
<li><b>From 10 pcs</b> — low-MOQ first test batches, so a sample does not have to turn into a container to be worth doing.</li>
</ul>
<p>Samples move by air courier in roughly <b>7&ndash;10 days</b> door to door. On customs: courier consignments into the UAE with a declared value at or below about <b>AED 1,000 (roughly US$273)</b> may clear free of duty under personal, non-commercial de minimis rules; a commercial sample consignment does not qualify, and GCC customs moved to <b>12-digit HS codes</b> on 1 Jan 2025. Use the <a href="/gulf-landed-cost-calculator.html">landed-cost calculator</a> when the sample turns into a real batch. Start a request at the <a href="/services/sourcing-request.html">sourcing request page</a> — a photo, a link or a sentence is enough to begin.</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20Please%20confirm%20how%20my%20sample%20fee%20is%20credited." target="_blank" rel="noopener">💬 Confirm my sample-fee credit in writing</a>
</div>
</div></section>
''',

    'body_ar': '''
<section class="sec hero-sec"><div class="wrap">
<span class="kicker">أخذ العيّنات &middot; محدّث ديسمبر 2026</span>
<h1>قبل أن تدفع رسوم العيّنة: 7 أمور يجب تأكيدها مع مورد صيني</h1>
<p class="lead">دفع ثمن العيّنة أمر طبيعي. أما الدفع <b>قبل</b> الحصول على سبعة أجوبة مكتوبة فهو ما يُعرقل طلبات الخليج الصغيرة. ضع هذه الأمور على الطاولة أولاً: (1) هل تُخصم الرسوم من أول طلب جملة، وأي طلب بالتحديد؛ (2) أي بنود تُخصم — تكلفة التصنيع أم البريد السريع؛ (3) هل العيّنة مخزونية أم مخصّصة أم قبل الإنتاج أم عيّنة ذهبية مختومة؛ (4) أي مواصفات يجب أن تطابقها — أبعاد مع تسامح، مادة، لون، إصدار؛ (5) كم قطعة، وهل تحصل على اثنتين لرؤية التباين؛ (6) ما الذي يُفعّل الخصم، ومتى، وبأي عملة؛ (7) من يملك القالب والتصميم. في SourceToGulf يُخصم <b>إيداع الـ 125 دولاراً كاملاً</b> من قيمة طلبك، وتُخصم رسوم العيّنة والتصميم من أول طلب جملة — لكن فقط عندما تُكتب الشروط، لا عندما تُفهم ضمناً.</p>
<p class="sub">بقلم <b>روبن قو</b>، المؤسِّسة &middot; SourceToGulf &middot; محدّث 16 ديسمبر 2026</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20I%27m%20about%20to%20pay%20a%20sample%20fee.%20Which%207%20things%20should%20I%20confirm%3F" target="_blank" rel="noopener">💬 راجعوا شروط عيّنتي قبل الدفع</a>
<a class="btn-ghost" href="/services/sourcing-request.html">كيف يعمل إيداع الـ 125 دولاراً ←</a>
</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>التحقّقات السبعة بترتيب طرحها</h2></div>
<p>ينصح دليل الشراء بالجملة الصادر عن Alibaba.com في 2 نوفمبر 2026 المشترين بالسؤال مسبقاً عمّا إذا كانت تكلفة العيّنة قابلة للخصم من أول طلب إنتاج — وبتدوير الجواب كتابةً. هذا هو جوهر المسألة. اعمل عبر هذه التحقّقات السبعة بالترتيب:</p>
<ol class="bullets">
<li><b>على أي طلب يُطبَّق الخصم؟</b> عبارة «يُخصم من أول طلب» غامضة إن كنت تخطط لعدة موديلات. سمِّ الطلب أو مجموعة أصناف الصنف بدقة، ووضّح إن كان طلباً واحداً أم متراكماً.</li>
<li><b>أي تكاليف تُخصم؟</b> فصل تكلفة التصنيع عن أجرة البريد السريع ورسوم لوحة الطباعة وأي زيادة على المواد. كثير من الموردين يخصم تكلفة التصنيع فقط. اكتب أنت أي بنود تُخصم وأيها تظل مستحقة.</li>
<li><b>ما نوع العيّنة؟</b> العيّنة المخزونية والمخصّصة وما قبل الإنتاج والعيّنة الذهبية المختومة تثبت أشياء مختلفة. اعرف ما الذي تدفع ثمنه، وما الذي يُفترض أن تثبته.</li>
<li><b>أي مواصفات يجب أن تطابقها؟</b> أبعاد مع تسامح (مثلاً 100 &plusmn;1 مم)، درجة المادة، معيار اللون، موضع الشعار وطريقة الطباعة. سطر واحد من الأرقام أفضل من صفحة صور.</li>
<li><b>كم قطعة، وهل تحصل على اثنتين؟</b> اثنتان أو أكثر من الدفعة نفسها تكشفان التباين. القطعة الواحدة لا يمكنها أن تُخبرك ما إذا كان الورشة متسقة.</li>
<li><b>ما الذي يُفعّل الخصم، ومتى، وبأي عملة؟</b> حدّد المُفعّل (اعتماد كتابي، كمية دنيا)، والموعد النهائي، والعملة والمبلغ — خصوصاً إن سُعّرت العيّنة بعملة وطلب الجملة بعملة أخرى.</li>
<li><b>من يملك القالب والتصميم؟</b> في العيّنات المخصّصة أو المصبوبة، اذكر من يدفع ثمن القالب، وأين يُحفظ، وماذا يحدث إن انتقل الإنتاج. احسم هذا قبل أول فاتورة لا بعدها.</li>
</ol>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>ما يُخصم وما لا يُخصم</h2></div>
<p>دفع مشترٍ يوماً 110 دولارات مقابل حقيبتين من القماش — 40 تصنيعاً، و30 لوحة طباعة، و40 بريداً سريعاً — وافترض أن المبلغ كله سيُخصم من أول طلب. لكن تكلفة التصنيع وحدها البالغة 40 دولاراً كانت قابلة للخصم. الفجوة بين «نخصم العيّنات» و«نخصم ما دفعته» هي حيث تبدأ الخلافات. افصل كل بند قبل الدفع:</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:right">البند</th><th style="padding:10px 12px;text-align:right">يُخصم عادةً؟</th><th style="padding:10px 12px;text-align:right">أكّده كتابةً</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">تكلفة تصنيع العيّنة</td><td style="padding:10px 12px">غالباً نعم</td><td style="padding:10px 12px">المبلغ، الصنف، أي طلب</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">رسوم التصميم / اللوحة</td><td style="padding:10px 12px">قابلة للتفاوض</td><td style="padding:10px 12px">المبلغ، ملكية التصميم</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">البريد السريع / شحن العيّنة</td><td style="padding:10px 12px">غالباً لا</td><td style="padding:10px 12px">من يدفع، مدفوع مسبقاً أم عند الاستلام</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">إيداع الـ 125 دولاراً</td><td style="padding:10px 12px"><b>نعم، كاملاً</b></td><td style="padding:10px 12px">يُخصم من قيمة الطلب</td></tr>
</tbody></table>
<p>يفصّل <a href="/blog/sourcing-agent-cost-gulf-2026.html">تفصيل رسوم التوريد</a> كل بند من هذه، وتوضّح <a href="/refund-policy.html">سياسة الإيداع والاسترداد</a> كيف يُطبَّق إيداع النيّة والخصومات.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>اختم عيّنة ذهبية قبل الإنتاج</h2></div>
<p>أغلى خطأ في أخذ العيّنات هو اعتماد قطعة تبدو جيدة، ثم اكتشاف أن طلب الجملة لا يطابقها. الحل المتعارف عليه في ممارسات التوريد لعام 2026 هو <b>العيّنة الذهبية</b>: قطعة مادية معتمدة واحدة تصبح المرجع المكتوب للطلب. تتقارب إرشادات الاعتماد من SizeMarker وCindySourcing على السجل نفسه:</p>
<ul class="bullets">
<li>ورقة اعتماد <b>موقّعة ومؤرخة</b> باسمي الطرفين — الجهة التقنية للمشتري ومسؤول الجودة لدى المورد.</li>
<li><b>رقم الصنف والإصدار</b>، حتى لا يُبطل تغيير صامت في الرسم الاعتماد.</li>
<li><b>أبعاد مقاسة مع تسامح</b>، ومراجع للمادة والتشطيب، وصورة عند كل نقطة قياس.</li>
<li><b>انحرافات مسموح بها متفق عليها</b> — في اللون والخياطة والتشطيب — تُكتب قبل الإنتاج لا يُتجادل فيها بعده.</li>
<li><b>عيّنتان أو أكثر</b> من الدفعة نفسها للحكم على التباين، كما تنصح استراتيجية أخذ العيّنات لدى StartMade لعام 2026.</li>
</ul>
<p>احتفظ بالقطعة المختومة والسجل الموقّع أطول من دورة الطلب — طوال فترة الضمان، والعيّنة المادية حتى إيقاف إنتاج الصنف. ثم افحص أول دفعة جملة مقابل تلك العيّنة الذهبية لا مقابل الذاكرة. التسلسل من العيّنة المعتمدة إلى الحاوية المحمّلة مفصّل في <a href="/blog/sample-to-container-delivery-journey.html">دليل العيّنة إلى الحاوية</a>.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>كيف تعمل الأرقام هنا</h2></div>
<p>أربعة أرقام معلنة تُزيل معظم التخمين في طلب خليجي أول:</p>
<ul class="bullets">
<li><b>إيداع نيّة 125 دولاراً (459 درهماً)</b> — يُخصم كاملاً من الطلب؛ وإن لم تُصدر طلباً، يُحتسب رسوم خدمة التوريد مقابل العمل المنجز.</li>
<li><b>رسوم العيّنة والتصميم</b> — تُخصم من أول طلب جملة؛ ويجب أن يظهر الخصم في عرض السعر.</li>
<li><b>دفع 70 / 30</b> — 70% عربون لبدء الإنتاج، و30% متبقية قبل الشحن. صلاحية العرض <b>أسبوع واحد</b>.</li>
<li><b>من 10 قطع</b> — دفعات اختبار أولى بحد أدنى منخفض، فلا يلزم أن تتحول العيّنة إلى حاوية كي تكون مجدية.</li>
</ul>
<p>تتحرك العيّنات بالبريد الجوي في نحو <b>7-10 أيام</b> من الباب إلى الباب. أما الجمارك: شحنات البريد السريع إلى الإمارات ذات القيمة المعلنة حتى نحو <b>1,000 درهم (نحو 273 دولاراً)</b> قد تخطو دون رسوم بموجب قواعد الإعفاء الشخصي غير التجاري لذات القيمة الصغيرة؛ أما شحنة العيّنة التجارية فلا تستفيد، وانتقلت الجمارك الخليجية إلى <b>رموز HS من 12 رقماً</b> في 1 يناير 2025. استخدم <a href="/gulf-landed-cost-calculator.html">حاسبة التكلفة الشاملة</a> عندما تتحول العيّنة إلى دفعة حقيقية. ابدأ طلباً عبر <a href="/services/sourcing-request.html">صفحة طلب التوريد</a> — صورة أو رابط أو جملة تكفي للبدء.</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20Please%20confirm%20how%20my%20sample%20fee%20is%20credited." target="_blank" rel="noopener">💬 أكّدوا خصم رسوم عيّنتي كتابةً</a>
</div>
</div></section>
''',
}
