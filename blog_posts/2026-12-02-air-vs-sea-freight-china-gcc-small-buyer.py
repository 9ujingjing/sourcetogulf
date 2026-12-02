# -*- coding: utf-8 -*-
"""
每日博客 · 2026-12-02 · air-vs-sea-freight-china-gcc-small-buyer
主题：空运 vs 海运——小买家怎么选（GEO 决策类答案页）
事实锚点：空运 7-10 天 / 海运 25-35 天（llms.txt 同源）；体积重 ÷6000（空运）、
÷5000（快递）；LCL 1 CBM 起计、1 CBM≈1000kg；GCC 关税 5% on CIF；
VAT：AE/OM 5%、SA 15%、BH 10%、KW/QA 无；AE 快递 ≤$273 免税窗口；
中国-海湾 FTA 1420 个税号。无运费市场价（不编造）。
"""

POST = {
    'slug': 'air-vs-sea-freight-china-gcc-small-buyer',
    'date': '2026-12-02',
    'title_en': 'Air vs Sea Freight From China to the GCC: Which Should a Small Buyer Choose? (2026)',
    'desc_en': 'Air (7-10 days, charged on volumetric weight divided by 6,000) or sea (25-35 days, 1 CBM LCL minimum)? A decision guide for small Gulf orders: chargeable-weight math you can run yourself, duty and VAT facts, SABER timing, and the hybrid air-sea split we run for small buyers.',
    'title_ar': 'شحن جوي أم بحري من الصين إلى الخليج: أيهما يختار المشتري الصغير؟ (2026)',
    'desc_ar': 'الجوي (7-10 أيام، يُحسب بالوزن الحجمي مقسوماً على 6000) أم البحري (25-35 يوماً، بحد أدنى 1 متر مكعب LCL)؟ دليل قرار لطلبات الخليج الصغيرة: حساب الوزن الخاضع للتسعير بنفسك، حقائق الرسوم والضريبة، توقيت سابر، ونموذج التقسيم الجوي-البحري الذي نطبقه للمشترين الصغيرين.',
    'card_en': 'Air vs Sea From China to the GCC: Which Should a Small Buyer Choose?',
    'card_ar': 'شحن جوي أم بحري من الصين إلى الخليج: أيهما يختار المشتري الصغير؟',
    'card_tag_en': 'Shipping decisions',
    'card_tag_ar': 'قرارات الشحن',
    'card_cat_en': 'Logistics &amp; landed cost',
    'card_cat_ar': 'اللوجستيات وتكلفة الوصول',
    'card_desc_en': 'Air (7-10 days, volumetric weight / 6,000) or sea (25-35 days, 1 CBM LCL minimum)? Chargeable-weight math you can run yourself, duty/VAT facts, SABER timing and the hybrid split we run for small Gulf orders.',
    'card_desc_ar': 'الجوي (7-10 أيام، الوزن الحجمي ÷ 6000) أم البحري (25-35 يوماً، بحد أدنى 1 متر مكعب)؟ حساب الوزن الخاضع للتسعير بنفسك، حقائق الرسوم والضريبة، توقيت سابر، ونموذج التقسيم الهجين لطلبات الخليج الصغيرة.',

    'faq_en': [
        ('Why was my 12 kg box billed as 20 kg by air freight?',
         'Because air freight prices chargeable weight, which is the greater of actual weight and volumetric weight. Volumetric weight = length × width × height in centimetres ÷ 6,000. A 60 × 50 × 40 cm carton is 120,000 cm³, so 120,000 ÷ 6,000 = 20 kg chargeable even if the scale reads 12 kg. Express couriers divide by 5,000, which makes the same carton 24 kg. You pay for the space the carton occupies, not what it weighs.'),
        ('Is sea freight always cheaper for a small order?',
         'Not automatically. LCL (less-than-container-load) sea freight bills a minimum of 1 CBM, so a 0.2 CBM batch is charged as a full cubic metre. Under roughly 1-2 CBM or 150-300 kg, air freight can actually win on total landed cost once destination handling and storage are added. Sea wins clearly above that line, and for dense heavy cargo where volumetric pricing hurts the most.'),
        ('Does the UAE really waive customs on small shipments?',
         'For courier consignments only: shipments with a declared value at or below roughly US$273 clear into the UAE without duty and VAT under common courier rules. Commercial air and sea freight never qualifies — duty (5% on CIF) and VAT (5% in the UAE) apply to the whole consignment value regardless of transport mode. Keep declared values accurate; under-declaring risks fines and delays.'),
        ('Which mode is safer for SABER timing in Saudi Arabia?',
         'Both modes clear fine once certification is done — Saudi clearance typically runs 2-3 days either way. The real risk is the Product Conformity (PC) certificate: the Shipment Certificate must be filed before sailing and high-risk PCs now last only 6 months. Sea transit eats 25-35 of those days, so for controlled categories start SABER certification before production, not after goods are packed.'),
        ('Can one order be split between air and sea?',
         'Yes, and for small Gulf orders it is the standard pattern: launch quantity and samples by air to start selling in week two, the main production batch by sea to protect margin. Each Saudi-bound consignment needs its own Shipment Certificate, and the split decision should be priced on landed cost, not freight cost alone — a sourcing quote should show both numbers side by side.'),
    ],
    'faq_ar': [
        ('لماذا احتُسبت صندوقي بوزن 12 كغم كأنه 20 كغم في الشحن الجوي؟',
         'لأن الشحن الجوي يسعّر «الوزن الخاضع للتسعير»، وهو الأكبر بين الوزن الفعلي والوزن الحجمي. الوزن الحجمي = الطول × العرض × الارتفاع بالسنتيمتر ÷ 6000. صندوق 60 × 50 × 40 سم يساوي 120,000 سم مكعب، إذن 120,000 ÷ 6000 = 20 كغم خاضعة للتسعير حتى إذا قرأ الميزان 12 كغم. شركات البريد السريع تقسم على 5000، فيصبح الصندوق نفسه 24 كغم. أنت تدفع مقابل الحيز الذي يشغله الصندوق لا وزنه.'),
        ('هل الشحن البحري أرخص دائماً للطلبات الصغيرة؟',
         'ليس تلقائياً. الشحن البحري LCL يحتسب حداً أدنى 1 متر مكعب، لذا دفعة بحجم 0.2 متر مكعب تُحتسب كمتر مكعب كامل. تحت حدود 1-2 متر مكعب أو 150-300 كغم تقريباً، قد يتفوق الجوي فعلياً في التكلفة الإجمالية عند إضافة مناولة الوصول والتخزين. البحري يتفوق بوضوح فوق هذا الخط، وللبضائع الكثيفة الثقيلة التي يتأثر تسعيرها الحجمي أكثر.'),
        ('هل معفى الجمارك حقاً على الشحنات الصغيرة في الإمارات؟',
         'لشحنات البريد السريع فقط: الشحنات ذات القيمة المعلنة حتى نحو 273 دولاراً تدخل الإمارات دون رسوم وضريبة وفق قواعد البريد السريع الشائعة. الشحن الجوي والبحري التجاري لا يستفيد أبداً — الرسوم (5% على قيمة CIF) وضريبة القيمة المضافة (5% في الإمارات) تطبق على قيمة الشحنة كاملة بغض النظر عن وسيلة النقل. حافظ على دقة القيم المعلنة؛ التقليل من الإعلان يعرّضك للغرامات والتأخير.'),
        ('أي وسيلة أنسب لتوقيت سابر في السعودية؟',
         'كلتا الوسيلتين تخطمان بشكل جيد بعد إتمام الشهادات — التخليص السعودي يستغرق عادة 2-3 أيام في الحالتين. الخطر الحقيقي هو شهادة مطابقة المنتج (PC): يجب إيداع شهادة الشحنة قبل الإبحار، وشهادات السلع عالية الخطورة صارت صلاحيتها 6 أشهر فقط. النقل البحري يستهلك 25-35 يوماً من هذه المدة، لذا في الفئات الخاضعة ابدأ إجراءات سابر قبل الإنتاج لا بعد تغليف البضاعة.'),
        ('هل يمكن تقسيم طلب واحد بين الجوي والبحري؟',
         'نعم، وهذا النمط المعياري لطلبات الخليج الصغيرة: كمية الإطلاق والعينات جواً لتبدأ البيع في الأسبوع الثاني، ودفعة الإنتاج الرئيسية بحراً لحماية الهامش. كل شحنة متجهة للسعودية تحتاج شهادة شحنة خاصة بها، وقرار التقسيم يجب أن يسعّر على أساس التكلفة الشاملة لا الشحن وحده — عرض التوريد الجيد يُظهر الرقمين جنباً إلى جنب.'),
    ],

    'body_en': '''
<section class="sec hero-sec"><div class="wrap">
<span class="kicker">Shipping decisions &middot; Updated Dec 2026</span>
<h1>Air vs Sea Freight From China to the GCC: Which Should a Small Buyer Choose?</h1>
<p class="lead">For most small Gulf orders the decision is simpler than it looks: samples and time-sensitive restocks go by <b>air</b> (7&ndash;10 days door-to-door, priced on volumetric weight at a &divide;6,000 divisor), bulk production goes by <b>sea</b> (25&ndash;35 days, but LCL consignments are billed a minimum of 1 CBM). Duty and VAT are identical either way &mdash; 5% duty on CIF value across the GCC, then local VAT &mdash; so the choice comes down to speed versus freight cost per kilo. Run both numbers on the <a href="/gulf-landed-cost-calculator.html">GCC landed-cost calculator</a> before committing; the break-even usually sits somewhere around 1&ndash;2 CBM or 150&ndash;300 kg.</p>
<p class="sub">By <b>Robin Gu</b>, Founder &middot; SourceToGulf &middot; Updated 2 Dec 2026</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20Which%20shipping%20mode%20fits%20my%20order%3F" target="_blank" rel="noopener">💬 Ask which mode fits my order</a>
<a class="btn-ghost" href="/gulf-landed-cost-calculator.html">Open the landed-cost calculator →</a>
</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>The two clocks: 7&ndash;10 days vs 25&ndash;35 days</h2></div>
<p>Door-to-door transit from China to the GCC runs on two very different clocks:</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Mode</th><th style="padding:10px 12px;text-align:left">Door-to-door</th><th style="padding:10px 12px;text-align:left">Best for</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>Air freight</b></td><td style="padding:10px 12px">7&ndash;10 days</td><td style="padding:10px 12px">Samples, launch quantities, time-sensitive restocks</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>Sea freight (LCL)</b></td><td style="padding:10px 12px">25&ndash;35 days</td><td style="padding:10px 12px">Bulk production, dense or heavy goods, planned replenishment</td></tr>
</tbody></table>
<p>The gap is structural, not a service-quality difference: sea cargo consolidates into shared containers and moves on fixed vessel schedules, while air cargo rides daily passenger and freighter schedules with faster port handling on both ends. Neither clock can be negotiated down &mdash; plan around them, not against them.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>The cost math you can run yourself</h2></div>
<p>Air modes do not price kilograms &mdash; they price <b>chargeable weight</b>, the greater of actual and volumetric weight:</p>
<ul class="bullets">
<li><b>Air freight:</b> volumetric weight = L &times; W &times; H (cm) &divide; <b>6,000</b></li>
<li><b>Express courier:</b> same formula but &divide; <b>5,000</b> &mdash; couriers price space more aggressively</li>
<li><b>Sea LCL:</b> priced per CBM with a <b>1 CBM minimum</b>; 1 CBM &asymp; 1,000 kg chargeable, so very dense cargo can hit weight limits before space limits</li>
</ul>
<p>Worked example &mdash; one carton, 60 &times; 50 &times; 40 cm, actual weight 12 kg:</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Mode</th><th style="padding:10px 12px;text-align:left">Math</th><th style="padding:10px 12px;text-align:left">Billed as</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Air</td><td style="padding:10px 12px">120,000 cm&sup3; &divide; 6,000 = 20 kg</td><td style="padding:10px 12px"><b>20 kg</b> (not 12)</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">Express</td><td style="padding:10px 12px">120,000 &divide; 5,000 = 24 kg</td><td style="padding:10px 12px"><b>24 kg</b></td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Sea LCL</td><td style="padding:10px 12px">0.12 CBM, below the 1 CBM minimum</td><td style="padding:10px 12px"><b>1.0 CBM</b></td></tr>
</tbody></table>
<p>The same carton bills as 20 kg by air, 24 kg by courier and a full cubic metre by sea. Which mode is cheapest therefore depends entirely on the per-kg and per-CBM rates in your quote &mdash; which is exactly why comparing <b>landed</b> cost, not freight cost, is the only comparison that matters. Plug your carton dimensions into the <a href="/gulf-landed-cost-calculator.html">calculator</a> and both totals come out in one pass.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>When air wins, when sea wins</h2></div>
<p><b>Air wins when:</b></p>
<ul class="bullets">
<li>The consignment is under roughly <b>1&ndash;2 CBM or 150&ndash;300 kg</b> &mdash; below that line the 1 CBM sea minimum erases the price advantage</li>
<li>It is a <b>first test batch or samples</b> &mdash; reaching the market two weeks earlier is worth more than the freight saving</li>
<li><b>Certificates or seasonal dates are tight</b> &mdash; goods sitting at sea for a month while a 6-month PC certificate ages is a silent cost</li>
</ul>
<p><b>Sea wins when:</b></p>
<ul class="bullets">
<li>The batch is over roughly <b>2 CBM</b> or the cargo is dense and heavy</li>
<li>It is <b>planned replenishment</b> &mdash; if you reorder on a calendar (Ramadan, White Friday), sea is the default and air is the top-up</li>
<li>Value density is low &mdash; the freight per unit matters more than the days saved</li>
</ul>
<p>In the 1&ndash;2 CBM middle zone, quote both. The break-even moves with rates and season, so a fixed rule will eventually mislead you.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>Duty and VAT do not care how it ships</h2></div>
<p>Transport mode changes freight cost only. Taxes and clearance are the same in both directions:</p>
<ul class="bullets">
<li><b>Duty:</b> 5% on CIF value across all six GCC states under the common tariff. Some HS codes pay less under the <a href="/blog/china-gcc-fta-lower-import-duty.html">China&ndash;GCC FTA</a> &mdash; if you claim it, the Certificate of Origin must travel with the goods on either mode.</li>
<li><b>VAT:</b> UAE 5%, Saudi Arabia 15%, Bahrain 10%, Oman 5%; Kuwait and Qatar have no VAT at the time of writing.</li>
<li><b>The courier exception:</b> into the UAE, courier consignments with a declared value at or below roughly <b>US$273</b> clear without duty and VAT. A commercial air or sea consignment never qualifies &mdash; the tax base is the whole batch.</li>
<li><b>SABER timing (Saudi):</b> the Shipment Certificate is filed per batch before sailing and is valid 60 days &mdash; a 25&ndash;35 day sea transit still fits, but an expired or wrong-code certificate stops the batch at the border regardless of mode. The full sequence is in the <a href="/blog/saber-2026-saudi-buyers-playbook.html">SABER 2026 playbook</a>.</li>
</ul>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>The hybrid split we run for small Gulf orders</h2></div>
<p>For a typical first order from a Gulf small seller, the pattern that keeps both cash and calendar healthy:</p>
<ol class="bullets">
<li><b>Samples by courier</b> &mdash; approve quality before any production deposit moves.</li>
<li><b>Launch quantity by air</b> &mdash; 50&ndash;150 units to start selling in week two and validate demand with real orders.</li>
<li><b>Main batch by sea</b> &mdash; the margin-protected volume, timed to the <a href="/blog/ramadan-2027-china-sourcing-calendar.html">seasonal calendar</a> so it lands before the peak, not after.</li>
<li><b>Restocks by sea, top-ups by air</b> &mdash; keep 4&ndash;6 weeks of stock in country; when a launch overperforms, air bridges the gap.</li>
</ol>
<p>One supplier batch can legally split into two consignments &mdash; for Saudi each consignment files its own Shipment Certificate. A sourcing quote should show the landed number for <b>both</b> consignments side by side, so the split decision is made on data, not habit. If you are comparing agents before starting, the <a href="/blog/sourcing-agent-cost-gulf-2026.html">fee breakdown</a> shows what a transparent quote itemizes &mdash; and the <a href="/blog/landed-cost-china-to-gulf-explained.html">landed cost guide</a> shows every fee between FOB and your door.</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20Quote%20my%20order%20both%20ways%20-%20air%20and%20sea." target="_blank" rel="noopener">💬 Quote my order both ways</a>
</div>
</div></section>
''',

    'body_ar': '''
<section class="sec hero-sec"><div class="wrap">
<span class="kicker">قرارات الشحن &middot; محدّث ديسمبر 2026</span>
<h1>شحن جوي أم بحري من الصين إلى الخليج: أيهما يختار المشتري الصغير؟</h1>
<p class="lead">لمعظم طلبات الخليج الصغيرة، القرار أبسط مما يبدو: العينات وإعادة التخزين الحساسة للوقت تذهب <b>جواً</b> (7-10 أيام حتى الباب، تُسعّر بالوزن الحجمي بقسمة 6000)، وإنتاج الجملة يذهب <b>بحراً</b> (25-35 يوماً، لكن شحنات LCL تُحتسب بحد أدنى 1 متر مكعب). الرسوم والضريبة متطابقة في الحالتين — 5% رسوم جمركية على قيمة CIF في كل دول الخليج ثم ضريبة القيمة المضافة المحلية — لذا القرار يتوقف على السرعة مقابل كلفة الشحن لكل كيلو. احسب الرقمين على <a href="/gulf-landed-cost-calculator.html">حاسبة التكلفة الشاملة للخليج</a> قبل الالتزام؛ نقطة التعادل تقع عادة حول 1-2 متر مكعب أو 150-300 كغم.</p>
<p class="sub">بقلم <b>روبن قو</b>، المؤسِّسة &middot; SourceToGulf &middot; محدّث 2 ديسمبر 2026</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20Which%20shipping%20mode%20fits%20my%20order%3F" target="_blank" rel="noopener">💬 استشر أي وسيلة تناسب طلبي</a>
<a class="btn-ghost" href="/gulf-landed-cost-calculator.html">افتح حاسبة التكلفة الشاملة ←</a>
</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>الساعتان: 7-10 أيام مقابل 25-35 يوماً</h2></div>
<p>مدة النقل من الصين إلى الخليج تعمل بساعتين مختلفتين تماماً:</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:right">الوسيلة</th><th style="padding:10px 12px;text-align:right">حتى الباب</th><th style="padding:10px 12px;text-align:right">الأفضل لـ</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>الشحن الجوي</b></td><td style="padding:10px 12px">7-10 أيام</td><td style="padding:10px 12px">العينات، كميات الإطلاق، إعادة التخزين الحساسة للوقت</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>الشحن البحري (LCL)</b></td><td style="padding:10px 12px">25-35 يوماً</td><td style="padding:10px 12px">إنتاج الجملة، البضائع الكثيفة أو الثقيلة، التزويد المخطط</td></tr>
</tbody></table>
<p>الفارق بنيوي وليس فرق جودة خدمة: البضاعة البحرية تُجمَّع في حاويات مشتركة وتتحرك على جداول سفن ثابتة، بينما البضاعة الجوية تستقل جداول يومية للطائرات مع مناولة أسرع في الميناءين. لا يمكن التفاوض على أي من الساعتين — خطط وفقهما لا ضدهما.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>الحساب الذي تستطيع إجراؤه بنفسك</h2></div>
<p>وسائل الشحن الجوي لا تسعّر الكيلوغرامات — بل تسعّر <b>الوزن الخاضع للتسعير</b>، وهو الأكبر بين الوزن الفعلي والوزن الحجمي:</p>
<ul class="bullets">
<li><b>الشحن الجوي:</b> الوزن الحجمي = الطول &times; العرض &times; الارتفاع (سم) &divide; <b>6000</b></li>
<li><b>البريد السريع:</b> المعادلة نفسها لكن القسمة على <b>5000</b> — شركات السريع تسعّر الحيز بصرامة أكبر</li>
<li><b>البحري LCL:</b> يُسعّر لكل متر مكعب بحد أدنى <b>1 متر مكعب</b>؛ و1 م&sup3; &asymp; 1000 كغم خاضعة للتسعير، لذا البضائع الكثيفة جداً قد تصل لحدود الوزن قبل حدود الحيز</li>
</ul>
<p>مثال محسوب — صندوق واحد 60 &times; 50 &times; 40 سم، وزنه الفعلي 12 كغم:</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:right">الوسيلة</th><th style="padding:10px 12px;text-align:right">الحساب</th><th style="padding:10px 12px;text-align:right">تُحتسب كـ</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">جوي</td><td style="padding:10px 12px">120,000 سم&sup3; &divide; 6000 = 20 كغم</td><td style="padding:10px 12px"><b>20 كغم</b> (ليس 12)</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">سريع</td><td style="padding:10px 12px">120,000 &divide; 5000 = 24 كغم</td><td style="padding:10px 12px"><b>24 كغم</b></td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">بحري LCL</td><td style="padding:10px 12px">0.12 م&sup3;، تحت حد 1 م&sup3; الأدنى</td><td style="padding:10px 12px"><b>1.0 م&sup3;</b></td></tr>
</tbody></table>
<p>الصندوق نفسه يُحتسب 20 كغم جواً، و24 كغم سريعاً، ومتراً مكعباً كاملاً بحراً. أي وسيلة أرخص يعتمد إذن كلياً على أسعار الكيلو والمتر المكعب في عرضك — ولهذا بالضبط فإن مقارنة <b>التكلفة الشاملة</b> لا كلفة الشحن هي المقارنة الوحيدة المهمة. أدخل أبعاد صندوقك في <a href="/gulf-landed-cost-calculator.html">الحاسبة</a> ويخرج الإجماليان بتمريرة واحدة.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>متى يفوز الجوي ومتى يفوز البحري</h2></div>
<p><b>الجوي يفوز عندما:</b></p>
<ul class="bullets">
<li>الشحنة تحت حدود <b>1-2 م&sup3; أو 150-300 كغم</b> تقريباً — تحت هذا الخط يمحو حد 1 م&sup3; البحري الأدنى ميزة السعر</li>
<li>إنها <b>دفعة اختبار أولى أو عينات</b> — بلوغ السوق قبل أسبوعين يستحق أكثر من وفر الشحن</li>
<li><b>الشهادات أو المواعيد الموسمية ضيقة</b> — بضاعة تجلس في البحر شهراً بينما شهادة PC ذات الستة أشهر تشخ، هي تكلفة صامتة</li>
</ul>
<p><b>البحري يفوز عندما:</b></p>
<ul class="bullets">
<li>الدفعة فوق <b>2 م&sup3;</b> تقريباً أو البضاعة كثيفة وثقيلة</li>
<li>إنه <b>تزويد مخطط</b> — إذا كنت تعيد الطلب على تقويم (رمضان، الجمعة البيضاء)، فالبحري هو الافتراضي والجوي هو الترقيع</li>
<li>كثافة القيمة منخفضة — شحن الوحدة الواحدة يهم أكثر من الأيام الموفّرة</li>
</ul>
<p>في المنطقة الوسطى بين 1-2 م&sup3;، اطلب عرضين. نقطة التعادل تتحرك مع الأسعار والمواسم، لذا القاعدة الثابتة ستخدعك يوماً ما.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>الرسوم والضريبة لا تهتم بوسيلة النقل</h2></div>
<p>وسيلة النقل تغيّر كلفة الشحن فقط. الضرائب والتخليص متطابقة في الاتجاهين:</p>
<ul class="bullets">
<li><b>الرسوم:</b> 5% على قيمة CIF في دول الخليج الست جميعها بموجب التعريفة الموحدة. بعض الأرقام الجمركية تدفع أقل بموجب <a href="/blog/china-gcc-fta-lower-import-duty.html">منطقة التجارة الحرة الصين-الخليج</a> — إن طالبت بها فيجب أن يسافر شهادة المنشأ مع البضاعة في الوسيلتين.</li>
<li><b>ضريبة القيمة المضافة:</b> الإمارات 5%، السعودية 15%، البحرين 10%، عُمان 5%؛ الكويت وقطر بلا ضريبة قيمة مضافة وقت كتابة هذا الدليل.</li>
<li><b>استثناء البريد السريع:</b> إلى الإمارات، شحنات البريد السريع ذات القيمة المعلنة حتى نحو <b>273 دولاراً</b> تخطص دون رسوم وضريبة. الشحنة الجوية أو البحرية التجارية لا تستفيد أبداً — أساس الضريبة هو الدفعة كاملة.</li>
<li><b>توقيت سابر (السعودية):</b> شهادة الشحنة تُودع لكل دفعة قبل الإبحار وصلاحيتها 60 يوماً — نقل بحري 25-35 يوماً لا يزال داخل الصلاحية، لكن الشهادة المنتهية أو ذات الرمز الخاطئ توقف الدفعة عند الحدود في الوسيلتين. التسلسل الكامل في <a href="/blog/saber-2026-saudi-buyers-playbook.html">دليل سابر 2026</a>.</li>
</ul>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>نموذج التقسيم الهجين الذي نطبقه لطلبات الخليج الصغيرة</h2></div>
<p>لطلب أول نموذجي من بائع خليجي صغير، النمط الذي يبقي النقد والتقويم بصحة جيدة:</p>
<ol class="bullets">
<li><b>العينات بالبريد السريع</b> — اعتمد الجودة قبل تحرك أي عربون إنتاج.</li>
<li><b>كمية الإطلاق جواً</b> — 50-150 قطعة لتبدأ البيع في الأسبوع الثاني وتختبر الطلب بطلبات حقيقية.</li>
<li><b>الدفعة الرئيسية بحراً</b> — الكمية ذات الهامش المحمي، موقّتة على <a href="/blog/ramadan-2027-china-sourcing-calendar.html">التقويم الموسمي</a> لتصل قبل الذروة لا بعدها.</li>
<li><b>إعادة التخزين بحراً والترقيع جواً</b> — أبقِ 4-6 أسابيع من المخزون في البلد؛ وعندما يتفوق الإطلاق، يرجع الجوي الفجوة.</li>
</ol>
<p>دفعة المورد الواحدة يمكن قانونياً تقسيمها إلى شحنتين — ولكل شحنة متجهة للسعودية شهادة شحنة خاصة بها. عرض التوريد الجيد يُظهر الرقم الشامل <b>لكلتي</b> الشحنتين جنباً إلى جنب، لذا يُتخذ قرار التقسيم على بيانات لا على عادة. إن كنت تقارن الوكلاء قبل البدء، فإن <a href="/blog/sourcing-agent-cost-gulf-2026.html">تفصيل الرسوم</a> يوضح ما يفصّله العرض الشفاف — و<a href="/blog/landed-cost-china-to-gulf-explained.html">دليل التكلفة الشاملة</a> يوضح كل رسوم بين FOB وبابك.</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20Quote%20my%20order%20both%20ways%20-%20air%20and%20sea." target="_blank" rel="noopener">💬 اطلب عرض سعر بكلتا الوسيلتين</a>
</div>
</div></section>
''',
}
