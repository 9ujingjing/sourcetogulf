# -*- coding: utf-8 -*-
"""
每日博客 · 2026-12-18 · arabic-labels-saudi-vs-uae
主题：阿拉伯语标签怎么做才不卡海关——沙特阿语标签 vs 阿联酋双语标签（合规类）
事实锚点（可溯源，站点口径以 llms.txt 为准）：
  · 美国商务部 ITA《Saudi Arabia - Labeling/Marking Requirements》最后发布 2026-05-11：
    - 有 SASO 标准→按 SASO；无 SASO 有区域/国际标准(IEC/ISO/GSO/EN/ASTM)→按该标准；
      其余情况标签语言可用阿拉伯语或英语
    - 所有警示与安全说明必须是阿拉伯语或阿英双语；说明书必须阿语或阿英双语
    - 原产地标记(COO)强制、不可去除（印刷/雕刻/压印/缝制），可用阿拉伯语或英语；
      不合规可被退运或销毁，或 2 周内在海关区整改并缴罚金
    - 预包装食品 GSO 9:2022（SFDA.FD GSO 9:2022）：阿语或含阿语译文
    - 化妆品由 SFDA 管理，SFDA 可要求阿语标签
  · Triplicate《出口沙特和阿联酋：SABER、合格证书与标签》对照官方来源核实至 2026-10：
    - 沙特标签按各 SASO 技术法规：阿拉伯语或阿拉伯语+英语
    - 自 2026-10-01 起，SABER 上列明的 10 项技术法规要求产品标注供应商（进口商或本地制造商）
      名称及其商业登记号(CR)——印刷前须向进口商索取
    - 阿联酋化妆品 GSO 1943：产品名称、功能/使用说明、警示语、储存说明须阿英双语
    - 迪拜市政厅指南接受 "clear English and/or Arabic"，列项更多；阿英全双语标签可同时满足两者
    - 宣称遵循 GSO 2528:2024；带清真标志须有认可机构清真证书
    - 两国货物、发票、装箱单、原产地证须显示一致原产地；GCC 外货物 5% CIF 关税 + 5% VAT
    - 来源含 S-GE 2026-03 沙特出口清单（不可去除的原产地标记）、
      DM 技术指南 DM-HSD-GU116-CPCP2 v2.1（2025-09-15）
  · 行业实操提示（gcc-freight 汇编）：机翻或空白阿语字段是 SABER 拒证隐患；纯英文标签不合格
  · 站点口径以 llms.txt 为准：5% duty on CIF；VAT 阿联酋 5%/沙特 15%；
    空运 7-10 天、海运 25-35 天；不写供应商/工厂/客户名；不编造运费价格；不碰 FOB×1.3 公式
"""
POST = {
    'slug': 'arabic-labels-saudi-vs-uae',
    'date': '2026-12-18',
    'title_en': 'Arabic Labels at GCC Customs: Saudi Arabic-Only vs UAE Bilingual Rules (2026)',
    'desc_en': 'Does a label need Arabic for Saudi Arabia and both Arabic and English for the UAE? The answer differs by market and by product rule. A 2026 buyer guide: what SASO technical regulations actually require, the 1 October 2026 supplier-name update, GSO 1943 and the Dubai guideline, a field-by-field checklist, and how to approve artwork before you print 5,000 units.',
    'title_ar': 'الملصقات العربية عند جمارك الخليج: قواعد السعودية بالعربية مقابل الملصقات ثنائية اللغة في الإمارات (2026)',
    'desc_ar': 'هل يحتاج الملصق إلى العربية في السعودية، وإلى العربية والإنجليزية معاً في الإمارات؟ الإجابة تختلف باختلاف السوق وقاعدة المنتج. دليل مشترٍ لعام 2026: ما تطلبه لوائح ساسو الفنية فعلياً، وتحديث 1 أكتوبر 2026 الخاص باسم المورّد، والمواصفة GSO 1943 ودليل دبي، وقائمة تحقق حقلية، وكيف تعتمد التصميم قبل طباعة 5000 وحدة.',
    'card_en': 'Arabic Labels at GCC Customs: Saudi Arabic vs UAE Bilingual',
    'card_ar': 'الملصقات العربية عند جمارك الخليج: السعودية بالعربية والإمارات ثنائية اللغة',
    'card_tag_en': 'Compliance &amp; labels',
    'card_tag_ar': 'الامتثال والملصقات',
    'card_cat_en': 'Compliance &amp; paperwork',
    'card_cat_ar': 'الامتثال والمستندات',
    'card_desc_en': 'Saudi: Arabic drives warnings, safety and food labels; from 1 Oct 2026 ten SABER rules add a supplier name and CR number. UAE: GSO 1943 wants Arabic AND English on four fields, Dubai accepts either — so bilingual is the safe print.',
    'card_desc_ar': 'السعودية: العربية إلزامية للتحذيرات والسلامة والأغذية؛ ومن 1 أكتوبر 2026 تضيف عشر لوائح سابر اسم المورّد ورقم السجل التجاري. الإمارات: GSO 1943 تطلب العربية والإنجليزية في أربعة حقول، ودبي تقبل أياً منهما — فالثنائية هي الطباعة الآمنة.',

    'faq_en': [
        ('Does every product sold in Saudi Arabia need an Arabic label?',
         'Not exactly — the language is set by the product\'s own rule. If a SASO technical regulation covers the product, follow its labelling clause; if not, but an IEC, ISO, GSO, EN or ASTM standard applies, follow that standard\'s clause. Only where no specific standard applies may you use Arabic or English. Two things are consistent across categories: warnings and safety instructions must be in Arabic or Arabic and English, and instruction manuals must be Arabic or Arabic and English. Prepackaged food labels must be in Arabic or carry an Arabic translation under GSO 9:2022, and SFDA may require Arabic on cosmetics. So "Arabic is optional in Saudi" is wrong in practice.'),
        ('Does the UAE require both Arabic and English on every label?',
         'It depends on the category and where the goods are sold. For cosmetics, GSO 1943 requires at least the product name, function or directions, warnings and storage instructions in both Arabic and English. Dubai Municipality\'s consumer-guidelines instead say the listed items must be stated in clear English and/or Arabic, and its list is longer — brand and product name, manufacturer or UAE agent, country of origin, INCI ingredients, pack size, production and expiry dates, storage, directions, warnings, barcode and batch number. A label that shows every field in both languages satisfies both readings. Other emirates have their own authorities, so confirm the sales destination with your importer.'),
        ('What changed on 1 October 2026 for Saudi labels?',
         'For ten technical regulations listed on SABER, the product itself must now show the supplier name — the importer or local manufacturer — and its commercial registration number. Before that date the same products could clear with the traditional fields alone. Because the number belongs to the Saudi importer, it cannot be invented or copied from another buyer: ask the importer for the name and CR number in writing before the artwork goes to print. If your SKU is in the affected list, a label printed without that block is a reprint, not a small edit.'),
        ('Can we machine-translate our English artwork into Arabic?',
         'Treat that as a rejection risk, not a shortcut. Industry guidance on SABER rejections specifically flags machine-translated or blank Arabic fields, and notes that a label must state the product name, country of origin, manufacturer and any applicable warnings in Arabic. The safe workflow is a native Arabic reader reviewing the printed proof, not just the digital file, with the Arabic and English versions saying the same thing. Check the dates, weights and warnings in both languages character by character — a number that differs between the two panels is exactly what invites a question at clearance.'),
        ('Does an Arabic or bilingual label replace SABER, ECAS or VAT?',
         'No. The label is one item in the clearance file, not a substitute for product approval. Saudi controlled goods still need the SABER product certificate and a shipment certificate per batch; UAE cosmetics still need the federal conformity route and, for Dubai, Montaji registration. Duty and tax are separate too: 5% on CIF value across the GCC, then 5% VAT in the UAE and 15% in Saudi Arabia at the time of writing. If you are claiming a reduced FTA duty rate, the Certificate of Origin is another document again. Budget each as its own line rather than assuming a perfect label covers the rest.'),
    ],
    'faq_ar': [
        ('هل كل منتج يُباع في السعودية يحتاج ملصقاً عربياً؟',
         'ليس تماماً — اللغة يحددها نظام المنتج نفسه. إذا كانت لائحة فنية لساسو تغطي المنتج، فاتبع بند الملصقات فيها؛ وإن لم تكن، لكن مواصفة IEC أو ISO أو الخليج أو EN أو ASTM تنطبق، فاتبع بند تلك المواصفة. وفقط حين لا تنطبق مواصفة محددة يجوز استخدام العربية أو الإنجليزية. هناك أمران ثابتان عبر الفئات: يجب أن تكون التحذيرات وتعليمات السلامة بالعربية أو بالعربية والإنجليزية، ويجب أن تكون كتيبات التعليمات عربية أو عربية وإنجليزية. ملصقات الأغذية المعبأة مسبقاً يجب أن تكون عربية أو تحوي ترجمة عربية وفق المواصفة GSO 9:2022، وقد تطلب هيئة الغذاء والدواء العربية على مستحضرات التجميل. إذن القول إن «العربية اختيارية في السعودية» خطأ عملياً.'),
        ('هل تطلب الإمارات العربية والإنجليزية معاً في كل ملصق؟',
         'يعتمد ذلك على الفئة وعلى مكان بيع البضاعة. في مستحضرات التجميل، تطلب المواصفة GSO 1943 على الأقل اسم المنتج والوظيفة أو طريقة الاستخدام والتحذيرات والتخزين بالعربية والإنجليزية معاً. أما دليل دائرة الصحة والسلامة في بلدية دبي فيقول إن البنود المدرجة يجب أن تُذكر بإنجليزية واضحة و/أو عربية، وقائمته أطول — اسم العلامة والمنتج، والمُصنِّع أو الوكيل الإماراتي، وبلد المنشأ، ومكونات INCI، وحجم العبوة، وتاريخ الإنتاج والانتهاء، والتخزين، وطريقة الاستخدام، والتحذيرات، والباركود، ورقم الدفعة. والملصق الذي يعرض كل حقل باللغتين يلبي القراءتين معاً. والإمارات الأخرى جهاتها المختصة الخاصة، لذا أكّد وجهة البيع مع المُستورد.'),
        ('ما الذي تغيّر في 1 أكتوبر 2026 بالنسبة لملصقات السعودية؟',
         'بالنسبة لعشر لوائح فنية مدرجة في سابر، يجب أن يُظهر المنتج نفسه اسم المورّد — المُستورد أو المُصنِّع المحلي — ورقم سجله التجاري. قبل هذا التاريخ كانت المنتجات نفسها تخطي بالحقول التقليدية وحدها. وبما أن الرقم يخص المُستورد السعودي، فلا يمكن اختراعه أو نقله من مشترٍ آخر: اطلب الاسم ورقم السجل التجاري كتابةً من المُستورد قبل إرسال التصميم للطباعة. وإذا كان رمز منتجك ضمن القائمة المتأثرة، فإن ملصقاً طُبع دون هذه الخانة يعني إعادة طباعة لا تعديلاً بسيطاً.'),
        ('هل يمكننا ترجمة تصميمنا الإنجليزي آلياً إلى العربية؟',
         'اعتبر ذلك خطر رفض لا اختصاراً. تشير إرشادات القطاع المتعلقة برفض شهادات سابر تحديداً إلى الحقول العربية المترجمة آلياً أو الفارغة، وتلاحظ أن الملصق يجب أن يذكر اسم المنتج وبلد المنشأ والمُصنِّع والتحذيرات الواجبة بالعربية. المسار الآمن أن يراجع قارئ عربي أصلي النسخة المطبوعة لا الملف الرقمي فقط، مع ضمان أن العربية والإنجليزية تقولان الشيء نفسه. تحقق من التواريخ والأوزان والتحذيرات في اللوحتين حرفاً بحرف — فالرقم المختلف بينهما هو بالضبط ما يدعو إلى المساءلة عند التخليص.'),
        ('هل الملصق العربي أو ثنائي اللغة يُغني عن سابر أو إيكاس أو ضريبة القيمة المضافة؟',
         'لا. الملصق بند واحد في ملف التخليص، وليس بديلاً عن موافقة المنتج. السلع الخاضعة للوائح في السعودية تحتاج شهادة المنتج على سابر وشهادة شحنة لكل دفعة؛ ومستحضرات التجميل في الإمارات تحتاج المسار الاتحادي للمطابقة، وفي دبي تسجيل مونتاجي أيضاً. الرسوم والضرائب منفصلة كذلك: 5% على قيمة CIF في دول الخليج جميعها، ثم 5% ضريبة قيمة مضافة في الإمارات و15% في السعودية وقت كتابة هذا الدليل. وإن كنت تطالب بخفض رسوم بموجب الاتفاقية، فشهادة المنشأ مستند آخر أيضاً. خصّص لكل بند ميزانية مستقلة بدلاً من افتراض أن الملصق المتقن يغطي البقية.'),
    ],

    'body_en': '''
<section class="sec hero-sec"><div class="wrap">
<span class="kicker">Compliance &amp; labels &middot; Updated Dec 2026</span>
<h1>Arabic Labels at GCC Customs: Saudi Arabic-Only vs UAE Bilingual Rules (2026)</h1>
<p class="lead">The short answer: the two markets do not use the same rule. In <b>Saudi Arabia</b> the language follows the product's own SASO technical regulation — generally Arabic, or Arabic and English; warnings and safety instructions must be in Arabic or Arabic and English, instruction manuals likewise, and prepackaged food labels must be Arabic or carry an Arabic translation. From <b>1 October 2026</b>, ten SABER-listed technical regulations also require the supplier name and commercial registration number on the product itself. In the <b>UAE</b>, cosmetics under GSO 1943 must show name, function, warnings and storage in <b>both Arabic and English</b>, while Dubai's consumer guideline accepts clear English and/or Arabic on a longer list. Because that guidance differs by category and emirate, one bilingual Arabic+English artwork — reviewed by a native reader and carrying the Saudi supplier block where required — is the print that clears both. Duty is 5% on CIF value in both markets, with 5% VAT in the UAE and 15% in Saudi Arabia.</p>
<p class="sub">By <b>Robin Gu</b>, Founder &middot; SourceToGulf &middot; Updated 18 Dec 2026</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20Check%20my%20label%20artwork%20for%20Saudi%20and%20UAE%20customs." target="_blank" rel="noopener">💬 Check my label artwork</a>
<a class="btn-ghost" href="/blog/saber-2026-saudi-buyers-playbook.html">Read the SABER playbook →</a>
</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>The 20-second answer, side by side</h2></div>
<p>Before the detail, the comparison a buyer actually needs when one artwork has to serve two destinations:</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Question</th><th style="padding:10px 12px;text-align:left">Saudi Arabia</th><th style="padding:10px 12px;text-align:left">United Arab Emirates</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>Default language</b></td><td style="padding:10px 12px">Per SASO technical regulation: Arabic, or Arabic and English. No specific standard → Arabic or English.</td><td style="padding:10px 12px">Federal GSO 1943 for cosmetics: Arabic <b>and</b> English. Dubai guideline: clear English and/or Arabic on a longer list.</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>Warnings &amp; safety</b></td><td style="padding:10px 12px">Arabic or Arabic + English — mandatory across categories.</td><td style="padding:10px 12px">Cosmetics: both languages under GSO 1943; claims follow GSO 2528:2024.</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>Instruction manual</b></td><td style="padding:10px 12px">Arabic or Arabic + English.</td><td style="padding:10px 12px">Confirm with the emirate authority; bilingual is the safe default.</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>Country of origin</b></td><td style="padding:10px 12px">Mandatory, permanent marking, Arabic or English.</td><td style="padding:10px 12px">Mandatory; identical on goods, invoice, packing list and certificate.</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>From 1 Oct 2026</b></td><td style="padding:10px 12px">10 SABER regulations: add supplier name + commercial registration number.</td><td style="padding:10px 12px">No equivalent blanket label change cited; category rules still apply.</td></tr>
</tbody></table>
<p>The practical takeaway for a small buyer is unglamorous: prepare <b>one bilingual artwork</b>, have the Arabic checked by a native reader, and add the Saudi supplier/CR block if your SKU falls under one of the ten regulations. Guessing from a product name instead of the applicable rule is what turns a label into a reprint.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>Saudi Arabia: the technical regulation decides the language</h2></div>
<p>There is no single "Saudi label law" you can memorise. The US International Trade Administration's country guide, last published <b>11 May 2026</b>, sets out the hierarchy customs and conformity bodies work through:</p>
<ol class="bullets">
<li><b>A SASO standard applies</b> → follow that standard's labelling and marking clauses.</li>
<li><b>No SASO standard, but IEC, ISO, GSO, EN or ASTM applies</b> → follow that standard's clauses.</li>
<li><b>No specific standard, or the standard is silent on language</b> → marking may be in Arabic or English.</li>
</ol>
<p>Two requirements cut across that hierarchy, and they are the ones that catch importers out:</p>
<ul class="bullets">
<li><b>Warnings and safety instructions</b> must be in Arabic, or in Arabic and English — an English-only safety panel is not acceptable.</li>
<li><b>Instruction manuals and pamphlets</b> must be Arabic, or Arabic and English.</li>
<li><b>Prepackaged food</b> follows GSO 9:2022 (SFDA.FD GSO 9:2022): the label must be in Arabic or include an Arabic translation, and state product name, packer, country of origin, ingredients in descending order of predominance, end-use instructions where applicable, and shelf life.</li>
<li><b>Cosmetics</b> are administered by SFDA, which may require the label in Arabic; the label carries product name, trade name, manufacturer, validity, function, components, special warnings, production date and batch, net size, country of origin and storage instructions.</li>
<li><b>Country of origin</b> is mandatory on imported goods and must be permanent — printing, engraving, embossing, sewing or a sticker that cannot be removed. Non-compliant shipments may be re-exported or destroyed at the importer's expense, or corrected inside a customs zone within two weeks against a fine.</li>
</ul>
<p>Then there is the change dated <b>1 October 2026</b>: for ten technical regulations listed on SABER, the product must carry the <b>supplier name — the importer or local manufacturer — and its commercial registration number</b>. That number belongs to the Saudi importer, so it has to be requested in writing before artwork is printed. The full certification sequence is covered in the <a href="/blog/saber-2026-saudi-buyers-playbook.html">SABER 2026 playbook</a>, and the cosmetic-label path in the <a href="/blog/skincare-private-label-china-to-saudi-uae.html">skincare private-label guide</a>.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>UAE: two layers, and why bilingual is the safe print</h2></div>
<p>The UAE does not have one label rule either. It has a federal product-conformity layer and a layer administered by each emirate — which is why a buyer is always asked where the goods will actually be sold.</p>
<ul class="bullets">
<li><b>Federal, cosmetics:</b> UAE.S GSO 1943 requires at least the product name, function or directions for use, warnings and storage instructions in <b>both Arabic and English</b>. Claims follow GSO 2528:2024, and a halal mark on the label requires a valid certificate from a recognised body.</li>
<li><b>Dubai Municipality:</b> its consumer-product technical guideline, version 2.1 dated <b>15 September 2025</b>, lists fifteen fields to be stated in clear English and/or Arabic — brand and product name, manufacturer or UAE agent, country of origin, INCI ingredients, pack size, production and expiry dates, storage conditions, directions, warnings, barcode and batch number among them.</li>
<li><b>Emirate level:</b> cosmetics sold in Dubai additionally require Montaji registration; other emirates have their own authorities. A registration in one emirate is not a licence for all of them.</li>
</ul>
<p>Note the wording carefully: Dubai's guide says English <b>and/or</b> Arabic, not "both, always". That is not a licence to print English-only for the whole UAE — GSO 1943 is stricter for the four cosmetic fields, and a buyer cannot know every emirate's practice in advance. A label with every required field in <b>both</b> languages satisfies the stricter reading and the looser one at the same time. That single decision removes most label disputes before they start.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>Field-by-field checklist before you approve the artwork</h2></div>
<p>Use this table as a QA sheet. One person signs each row against the printed proof, not the screen file.</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Field</th><th style="padding:10px 12px;text-align:left">Saudi Arabia</th><th style="padding:10px 12px;text-align:left">UAE</th><th style="padding:10px 12px;text-align:left">Watch for</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Product name</td><td style="padding:10px 12px">Arabic per the technical regulation</td><td style="padding:10px 12px">Both languages (cosmetics)</td><td style="padding:10px 12px">A trade mark cannot replace the product name</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">Country of origin</td><td style="padding:10px 12px">Mandatory, permanent, Arabic or English</td><td style="padding:10px 12px">Mandatory</td><td style="padding:10px 12px">Same on goods, invoice, packing list and COO</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Manufacturer / local party</td><td style="padding:10px 12px">Importer details; supplier name + CR from 1 Oct 2026 on 10 regulations</td><td style="padding:10px 12px">Manufacturer or UAE agent</td><td style="padding:10px 12px">Get the CR number from the importer in writing</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">Ingredients</td><td style="padding:10px 12px">Descending order for prepackaged food</td><td style="padding:10px 12px">INCI names; allergens highlighted</td><td style="padding:10px 12px">Every ingredient declared, restricted ones flagged</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Batch &amp; dates</td><td style="padding:10px 12px">Per category; production and expiry where required</td><td style="padding:10px 12px">Production and expiry, non-removable</td><td style="padding:10px 12px">Dates must match the invoice and packing list</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">Warnings</td><td style="padding:10px 12px">Arabic or Arabic + English</td><td style="padding:10px 12px">Both languages (cosmetics)</td><td style="padding:10px 12px">No prevention, treatment or cure claims</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Barcode &amp; pack size</td><td style="padding:10px 12px">Per the applicable standard</td><td style="padding:10px 12px">Listed by the Dubai guideline</td><td style="padding:10px 12px">Unique per SKU; readable at scanning distance</td></tr>
</tbody></table>
<p>Put your declared value, weight and destination into the <a href="/gulf-landed-cost-calculator.html">GCC landed-cost calculator</a> once the artwork is settled — a rejected label is a reprint plus storage, and those two costs never appear in the supplier's unit price.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>Six ways an Arabic label still fails at the border</h2></div>
<ol class="bullets">
<li><b>Machine-translated or empty Arabic fields.</b> Industry guidance on SABER rejection cases calls these out directly: name, country of origin, manufacturer and warnings must appear in Arabic. A blank Arabic panel is not a neutral omission — it is a rejection trigger.</li>
<li><b>English-only warnings on a Saudi shipment.</b> The ITA guide is explicit that warnings and safety instructions must be Arabic or Arabic and English. This one fails even on products whose main label may use English.</li>
<li><b>Arabic and English that say different things.</b> A date, weight or ingredient that differs between the two panels gives an inspector a reason to hold the batch. Proofread both languages against the same source data.</li>
<li><b>A missing supplier name and CR number after 1 October 2026</b> on a Saudi SKU covered by one of the ten SABER regulations. The artwork has to be changed before printing, not at the port.</li>
<li><b>Country of origin that disagrees across documents.</b> Goods, commercial invoice, packing list and certificate of origin must all show the same origin. A mismatch invites a document check even when the label itself is perfect.</li>
<li><b>Assuming one approval covers another market.</b> SABER and SFDA are Saudi; MoIAT and the emirate authorities are UAE. Neither registration travels to the other country, and within the UAE the emirate still matters — the <a href="/blog/china-gcc-fta-coo-certificate-of-origin-how-to-claim.html">certificate-of-origin guide</a> covers the document side separately.</li>
</ol>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>Approve the artwork once, then print</h2></div>
<p>The workflow that keeps a 5,000-unit print run from becoming a 5,000-unit reprint:</p>
<ol class="bullets">
<li><b>Get the Saudi supplier name and CR number in writing</b> from the importer if your SKU is under one of the ten regulations — before the dieline is drawn.</li>
<li><b>Build the dieline bilingual from the start.</b> Adding Arabic later usually means resizing every other field, and that is where numbers get transposed.</li>
<li><b>Have a native Arabic reader review a printed proof</b>, not only the PDF. Check name, origin, manufacturer, warnings, batch, dates and net content in both languages.</li>
<li><b>Test that the marking is permanent</b> — rub the origin mark and the batch code on the actual packaging material, because a sticker that peels is not a compliant origin mark.</li>
<li><b>Seal the approved artwork</b> with a version number, date and sign-off from both sides, and keep it with the invoice and packing list for the batch.</li>
</ol>
<p>This is the same discipline as sealing a golden sample: one signed reference, no verbal amendments. The seven-point check before paying a sample fee is set out in the <a href="/blog/sample-fee-before-you-pay-7-checks.html">sample-fee guide</a> — the artwork deserves the same treatment because it is just as expensive to get wrong.</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20Please%20review%20my%20Arabic%20and%20English%20label%20artwork." target="_blank" rel="noopener">💬 Review my bilingual artwork</a>
<a class="btn-ghost" href="/blog/saber-2026-saudi-buyers-playbook.html">Open the SABER playbook →</a>
</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>What the label does not replace</h2></div>
<p>A perfect Arabic or bilingual label is necessary, not sufficient. Keep these as separate line items in the clearance file:</p>
<ul class="bullets">
<li><b>Product approvals:</b> SABER product and shipment certificates for controlled Saudi goods; the federal conformity route and, for Dubai, Montaji registration for UAE cosmetics.</li>
<li><b>Duty and tax:</b> 5% on CIF value across the GCC, then 5% VAT in the UAE and 15% in Saudi Arabia at the time of writing. A label change does not alter the duty base.</li>
<li><b>Origin documents:</b> the certificate of origin travels with the goods; if you claim a reduced FTA rate, the origin criterion still has to be met and evidenced.</li>
<li><b>Shipping time:</b> air 7&ndash;10 days, sea 25&ndash;35 days. Reprinting a label after the goods sail costs days as well as money, so artwork approval belongs at the start of the timeline, not the end.</li>
</ul>
<p>One artwork, both languages, one native review, and the Saudi supplier block where it applies — that is the whole decision. If you want a second pair of eyes on a draft before it reaches the printer, send it over and we will check it against the destination rule.</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20I%20have%20a%20label%20draft%20for%20Saudi%20or%20UAE." target="_blank" rel="noopener">💬 Send my label draft for a check</a>
<a class="btn-ghost" href="/gulf-landed-cost-calculator.html">Run the landed-cost calculator →</a>
</div>
</div></section>
''',

    'body_ar': '''
<section class="sec hero-sec"><div class="wrap">
<span class="kicker">الامتثال والملصقات &middot; محدّث ديسمبر 2026</span>
<h1>الملصقات العربية عند جمارك الخليج: قواعد السعودية بالعربية مقابل الملصقات ثنائية اللغة في الإمارات (2026)</h1>
<p class="lead">الإجابة المختصرة: السوقان لا يستخدمان القاعدة نفسها. في <b>السعودية</b> تحدد اللغة اللائحة الفنية الخاصة بالمنتج — عربية بشكل عام، أو عربية وإنجليزية؛ ويجب أن تكون التحذيرات وتعليمات السلامة بالعربية أو بالعربية والإنجليزية، وكذلك كتيبات التعليمات، كما يجب أن تكون ملصقات الأغذية المعبأة مسبقاً عربية أو تحوي ترجمة عربية. ومن <b>1 أكتوبر 2026</b> تطلب عشر لوائح فنية مدرجة في سابر اسم المورّد ورقم السجل التجاري على المنتج نفسه. أما في <b>الإمارات</b>، فمستحضرات التجميل بموجب GSO 1943 تعرض الاسم والوظيفة والتحذيرات والتخزين <b>بالعربية والإنجليزية معاً</b>، بينما يقبل دليل دبي الاستهلاكي الإنجليزية الواضحة و/أو العربية في قائمة أطول. وبما أن الإرشادات تختلف بالفئة وبالإمارة، فإن تصميماً واحداً ثنائي اللغة عربية وإنجليزية — تراجعه قارئة عربية أصلياً ويحوي خانة المورّد السعودي حيث يلزم — هو الطباعة التي تخطي السوقين. الرسوم 5% على قيمة CIF في السوقين، مع 5% ضريبة قيمة مضافة في الإمارات و15% في السعودية.</p>
<p class="sub">بقلم <b>روبن قو</b>، المؤسِّسة &middot; SourceToGulf &middot; محدّث 18 ديسمبر 2026</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20Check%20my%20label%20artwork%20for%20Saudi%20and%20UAE%20customs." target="_blank" rel="noopener">💬 راجع تصميم ملصقي</a>
<a class="btn-ghost" href="/blog/saber-2026-saudi-buyers-playbook.html">اقرأ دليل سابر 2026 ←</a>
</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>الإجابة في 20 ثانية، جنباً إلى جنب</h2></div>
<p>قبل التفاصيل، هذا هو المقارن الذي يحتاجه المشتري عندما يتعين على تصميم واحد خدمة وجهتين:</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:right">السؤال</th><th style="padding:10px 12px;text-align:right">السعودية</th><th style="padding:10px 12px;text-align:right">الإمارات العربية المتحدة</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>اللغة الافتراضية</b></td><td style="padding:10px 12px">بحسب اللائحة الفنية لساسو: عربية، أو عربية وإنجليزية. ولا مواصفة محددة → عربية أو إنجليزية.</td><td style="padding:10px 12px">المواصفة الاتحادية GSO 1943 لمستحضرات التجميل: عربية <b>و</b>إنجليزية. ودليل دبي: إنجليزية واضحة و/أو عربية في قائمة أطول.</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>التحذيرات والسلامة</b></td><td style="padding:10px 12px">عربية أو عربية + إنجليزية — إلزامية عبر الفئات.</td><td style="padding:10px 12px">التجميل: اللغتان بموجب GSO 1943؛ والادعاءات تتبع GSO 2528:2024.</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>كتيب التعليمات</b></td><td style="padding:10px 12px">عربي أو عربي وإنجليزي.</td><td style="padding:10px 12px">راجع جهة الإمارة؛ والثنائية هي الافتراض الآمن.</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>بلد المنشأ</b></td><td style="padding:10px 12px">إلزامي، بعلامة دائمة، عربي أو إنجليزي.</td><td style="padding:10px 12px">إلزامي؛ متطابق على البضاعة والفاتورة وقائمة التعبئة والشهادة.</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>من 1 أكتوبر 2026</b></td><td style="padding:10px 12px">عشر لوائح سابر: أضف اسم المورّد ورقم السجل التجاري.</td><td style="padding:10px 12px">لا تغيير شامل مماثل مُستشهد به؛ قواعد الفئة ما زالت سارية.</td></tr>
</tbody></table>
<p>الخلاصة العملية للمشتري الصغير غير لافتة: جهّز <b>تصميماً ثنائي اللغة واحداً</b>، واجعل قارئاً أصلياً يراجع العربية، وأضف خانة المورّد ورقم السجل التجاري السعوديين إن كان رمز منتجك ضمن اللوائح العشر. التخمين من اسم المنتج بدلاً من القاعدة المطبقة هو ما يحول الملصق إلى إعادة طباعة.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>السعودية: اللائحة الفنية هي التي تحدد اللغة</h2></div>
<p>لا يوجد «قانون ملصق سعودي» واحد يمكن حفظه. يوضح دليل البلد الصادر عن الإدارة الدولية للتجارة في الولايات المتحدة، والمنشور آخر مرة في <b>11 مايو 2026</b>، التسلسل الذي تعمل به الجمارك وجهات المطابقة:</p>
<ol class="bullets">
<li><b>توجد مواصفة لساسو</b> → اتبع بنود الملصقات والعلامات فيها.</li>
<li><b>لا مواصفة لساسو، لكن مواصفة IEC أو ISO أو الخليج أو EN أو ASTM تنطبق</b> → اتبع بنود تلك المواصفة.</li>
<li><b>لا مواصفة محددة، أو المواصفة صامتة بشأن اللغة</b> → يجوز وضع العلامات بالعربية أو الإنجليزية.</li>
</ol>
<p>هناك شرطان يمتدان عبر هذا التسلسل، وهما اللذان يفاجئان المستوردين:</p>
<ul class="bullets">
<li><b>التحذيرات وتعليمات السلامة</b> يجب أن تكون بالعربية، أو بالعربية والإنجليزية — لوحة السلامة الإنجليزية وحدها غير مقبولة.</li>
<li><b>كتيبات التعليمات والنشرات</b> يجب أن تكون عربية، أو عربية وإنجليزية.</li>
<li><b>الأغذية المعبأة مسبقاً</b> تتبع GSO 9:2022 (SFDA.FD GSO 9:2022): الملصق عربي أو يحوي ترجمة عربية، ويذكر اسم المنتج والمعبّئ وبلد المنشأ والمكونات تنازلياً حسب النسبة وتعليمات الاستخدام حيث يلزم مدة الصلاحية.</li>
<li><b>مستحضرات التجميل</b> تديرها هيئة الغذاء والدواء، التي قد تطلب الملصق بالعربية؛ ويحمل الملصق اسم المنتج والاسم التجاري والمُصنِّع ومدة الصلاحية والوظيفة والمكونات والتحذيرات الخاصة وتاريخ الإنتاج ورقم الدفعة والوزن الصافي وبلد المنشأ وتعليمات التخزين.</li>
<li><b>بلد المنشأ</b> إلزامي على البضائع المستوردة ويجب أن يكون دائماً — بالطباعة أو الحفر أو النقش أو الخياطة أو ملصق لا يمكن إزالته. ويمكن إعادة تصدير الشحنات غير الممتثلة أو إتلافها على نفقة المُستورد، أو تصحيحها داخل منطقة جمركية خلال أسبوعين مقابل غرامة.</li>
</ul>
<p>ثم هناك التغيير المؤرخ <b>1 أكتوبر 2026</b>: بالنسبة لعشر لوائح فنية مدرجة في سابر، يجب أن يحمل المنتج <b>اسم المورّد — المُستورد أو المُصنِّع المحلي — ورقم سجله التجاري</b>. والرقم يخص المُستورد السعودي، لذا يجب طلبه كتابةً قبل طباعة التصميم. التسلسل الكامل للشهادات في <a href="/blog/saber-2026-saudi-buyers-playbook.html">دليل سابر 2026</a>، ومسار ملصقات التجميل في <a href="/blog/skincare-private-label-china-to-saudi-uae.html">دليل العلامة الخاصة لمستحضرات العناية</a>.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>الإمارات: طبقتان، ولماذا الثنائية هي الطباعة الآمنة</h2></div>
<p>الإمارات أيضاً لا تملك قاعدة ملصق واحدة. لديها طبقة اتحادية لمطابقة المنتج، وطبقة تديرها كل إمارة — ولهذا يُسأل المشتري دائماً عن مكان بيع البضاعة فعلياً.</p>
<ul class="bullets">
<li><b>الاتحادية، مستحضرات التجميل:</b> تطلب UAE.S GSO 1943 على الأقل اسم المنتج والوظيفة أو طريقة الاستخدام والتحذيرات والتخزين <b>بالعربية والإنجليزية معاً</b>. والادعاءات تتبع GSO 2528:2024، وعلامة الحلال على الملصق تستدعي شهادة صالحة من جهة معترف بها.</li>
<li><b>بلدية دبي:</b> دليلها الفني لمنتجات المستهلك، الإصدار 2.1 المؤرخ <b>15 سبتمبر 2025</b>، يدرج خمسة عشر حقلاً يجب ذكرها بإنجليزية واضحة و/أو عربية — اسم العلامة والمنتج، والمُصنِّع أو الوكيل الإماراتي، وبلد المنشأ، ومكونات INCI، وحجم العبوة، وتاريخ الإنتاج والانتهاء، وظروف التخزين، وطريقة الاستخدام، والتحذيرات، والباركود، ورقم الدفعة من ضمنها.</li>
<li><b>مستوى الإمارة:</b> مستحضرات التجميل المباعة في دبي تحتاج تسجيل مونتاجي إضافي؛ والإمارات الأخرى جهاتها الخاصة. والتسجيل في إمارة لا يمنح ترخيصاً لبقية الإمارات.</li>
</ul>
<p>انتبه للصياغة: دليل دبي يقول الإنجليزية <b>و/أو</b> العربية، وليس «اللغتين دائماً». وهذا ليس إذناً بطباعة إنجليزية فقط في كل الإمارات — فـ GSO 1943 أشد في الحقول التجميلية الأربعة، ولا يستطيع المشتري معرفة ممارسة كل إمارة سلفاً. والملصق الذي يعرض كل حقل مطلوب <b>باللغتين</b> يلبي القراءة الأشد والقراءة الأخف في الوقت نفسه. وهذا القرار وحده يزيل معظم خلافات الملصقات قبل نشوئها.</p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>قائمة تحقق حقلية قبل اعتماد التصميم</h2></div>
<p>استخدم هذا الجدول كقائمة ضمان جودة: يوقّع شخص واحد على كل صف مقابل النسخة المطبوعة، لا ملف الشاشة.</p>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">
<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:right">الحقل</th><th style="padding:10px 12px;text-align:right">السعودية</th><th style="padding:10px 12px;text-align:right">الإمارات</th><th style="padding:10px 12px;text-align:right">ما يجب مراقبته</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">اسم المنتج</td><td style="padding:10px 12px">عربي وفق اللائحة الفنية</td><td style="padding:10px 12px">اللغتان (التجميل)</td><td style="padding:10px 12px">العلامة التجارية لا تحل محل اسم المنتج</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">بلد المنشأ</td><td style="padding:10px 12px">إلزامي، دائم، عربي أو إنجليزي</td><td style="padding:10px 12px">إلزامي</td><td style="padding:10px 12px">متطابق على البضاعة والفاتورة وقائمة التعبئة والشهادة</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">المُصنِّع / الطرف المحلي</td><td style="padding:10px 12px">بيانات المُستورد؛ اسم المورّد + رقم السجل من 1 أكتوبر 2026 على عشر لوائح</td><td style="padding:10px 12px">المُصنِّع أو الوكيل الإماراتي</td><td style="padding:10px 12px">احصل على رقم السجل التجاري كتابةً من المُستورد</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">المكونات</td><td style="padding:10px 12px">تنازلياً للأغذية المعبأة</td><td style="padding:10px 12px">أسماء INCI؛ إبراز مسببات الحساسية</td><td style="padding:10px 12px">كل المكونات مُعلنة والمقيّدة مُعلَّمة</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">الدفعة والتواريخ</td><td style="padding:10px 12px">بحسب الفئة؛ الإنتاج والانتهاء حيث يلزم</td><td style="padding:10px 12px">الإنتاج والانتهاء، غير قابل للإزالة</td><td style="padding:10px 12px">التواريخ تطابق الفاتورة وقائمة التعبئة</td></tr>
<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">التحذيرات</td><td style="padding:10px 12px">عربية أو عربية + إنجليزية</td><td style="padding:10px 12px">اللغتان (التجميل)</td><td style="padding:10px 12px">لا ادعاءات بالوقاية أو العلاج أو الشفاء</td></tr>
<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">الباركود وحجم العبوة</td><td style="padding:10px 12px">بحسب المواصفة المطبقة</td><td style="padding:10px 12px">مدرج في دليل دبي</td><td style="padding:10px 12px">فريد لكل رمز SKU، مقروء على مسح الباركود</td></tr>
</tbody></table>
<p>أدخل قيمتك المعلنة ووزنك ووجهتك في <a href="/gulf-landed-cost-calculator.html">حاسبة التكلفة الشاملة للخليج</a> بمجرد استقرار التصميم — فالملصق المرفوض يعني إعادة طباعة وتخزيناً، ولا يظهر أي من هذين البندين في سعر الوحدة للمورد.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>ست طرق يفشل بها الملصق العربي عند الحدود</h2></div>
<ol class="bullets">
<li><b>حقول عربية مترجمة آلياً أو فارغة.</b> تشير إرشادات القطاع المتعلقة برفض شهادات سابر إلى ذلك مباشرة: يجب أن يظهر اسم المنتج وبلد المنشأ والمُصنِّع والتحذيرات بالعربية. واللوحة العربية الفارغة ليست حذفاً محايداً — إنها مُحفِّز رفض.</li>
<li><b>تحذيرات إنجليزية فقط على شحنة سعودية.</b> دليل الإدارة الدولية للتجارة صريح: التحذيرات وتعليمات السلامة يجب أن تكون عربية أو عربية وإنجليزية. وهذا يفشل حتى في المنتجات التي يجوز أن يكون ملصقها الرئيسي بالإنجليزية.</li>
<li><b>عربي وإنجليزي يقولان شيئين مختلفين.</b> تاريخ أو وزن أو مكون يختلف بين اللوحتين يعطي المفتش سبباً لحجز الدفعة. راجع اللغتين من المصدر نفسه.</li>
<li><b>غياب اسم المورّد ورقم السجل التجاري بعد 1 أكتوبر 2026</b> على رمز سعودي ضمن إحدى لوائح سابر العشر. يجب تغيير التصميم قبل الطباعة لا في الميناء.</li>
<li><b>بلد منشأ مختلف بين المستندات.</b> يجب أن تُظهر البضاعة والفاتورة التجارية وقائمة التعبئة وشهادة المنشأ المنشأ نفسه. أي تعارض يدعو إلى فحص مستندات حتى لو كان الملصق مثالياً.</li>
<li><b>افتراض أن موافقة واحدة تغطي سوقاً آخر.</b> سابر وهيئة الغذاء والدواء سعوديتان؛ ووزارة الصناعة والتقنية المتقدمة وجهات الإمارات إماراتية. لا تنتقل أي موافقة إلى البلد الآخر، وداخل الإمارات تظل الإمارة مهما — ويتناول <a href="/blog/china-gcc-fta-coo-certificate-of-origin-how-to-claim.html">دليل شهادة المنشأ</a> الجانب المتعلق بالمستندات بشكل منفصل.</li>
</ol>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>اعتمد التصميم مرة واحدة، ثم اطبع</h2></div>
<p>سير العمل الذي يمنع تحويل طباعة 5000 وحدة إلى إعادة طباعة 5000 وحدة:</p>
<ol class="bullets">
<li><b>احصل على اسم المورّد السعودي ورقم السجل التجاري كتابةً</b> من المُستورد إن كان رمز منتجك ضمن اللوائح العشر — قبل رسم قالب التصميم.</li>
<li><b>ابنِ القالب ثنائي اللغة من البداية.</b> إضافة العربية لاحقاً تعني إعادة تحجيم كل حقل آخر، وهنا بالضبط تُنقل الأرقام خطأً.</li>
<li><b>اجعل قارئاً عربياً أصلياً يراجع نسخة مطبوعة</b>، لا ملف PDF فقط. تحقق من الاسم والمنشأ والمُصنِّع والتحذيرات والدفعة والتواريخ ووزن المحتوى باللغتين.</li>
<li><b>اختبر أن العلامة دائمة</b> — افرك علامة المنشأ ورمز الدفعة على مادة التغليف نفسها، فالملصق الذي ينزلق ليس علامة منشأ ممتثلة.</li>
<li><b>اختم التصميم المعتمد</b> برقم إصدار وتاريخ وتوقيع من الطرفين، واحتفظ به مع الفاتورة وقائمة التعبئة لتلك الدفعة.</li>
</ol>
<p>هذا الانضباط نفسه الذي نتبعه في ختم العينة الذهبية: مرجع موقّع واحد، بلا تعديلات شفوية. ويتناول الفحص السبعة قبل دفع رسوم العينة <a href="/blog/sample-fee-before-you-pay-7-checks.html">دليل رسوم العينة</a> — ويستحق التصميم المعاملة ذاتها لأن الخطأ فيه مكلف بالمقدار نفسه.</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20Please%20review%20my%20Arabic%20and%20English%20label%20artwork." target="_blank" rel="noopener">💬 راجع تصميمي ثنائي اللغة</a>
<a class="btn-ghost" href="/blog/saber-2026-saudi-buyers-playbook.html">افتح دليل سابر ←</a>
</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>ما الذي لا يُغني عنه الملصق</h2></div>
<p>الملصق العربي أو الثنائي المتقن ضروري لكنه غير كافٍ. أبقِ هذه البنود منفصلة في ملف التخليص:</p>
<ul class="bullets">
<li><b>موافقات المنتج:</b> شهادتا المنتج والشحنة على سابر للسلع السعودية الخاضعة، والمسار الاتحادي للمطابقة وتسجيل مونتاجي في دبي لمستحضرات التجميل بالإمارات.</li>
<li><b>الرسوم والضرائب:</b> 5% على قيمة CIF في دول الخليج جميعها، ثم 5% ضريبة قيمة مضافة في الإمارات و15% في السعودية وقت كتابة هذا الدليل. تغيير الملصق لا يغيّر أساس الرسوم.</li>
<li><b>مستندات المنشأ:</b> تسافر شهادة المنشأ مع البضاعة؛ وإن طالبت رسوماً مخفضة بموجب الاتفاقية، فيجب استيفاء معيار المنشأ وإثباته.</li>
<li><b>زمن الشحن:</b> جوي 7-10 أيام، بحري 25-35 يوماً. إعادة طباعة ملصق بعد إبحار البضاعة تكلف أياماً إضافة إلى المال، لذا اعتماد التصميم يوضع في بداية الجدول لا نهايته.</li>
</ul>
<p>تصميم واحد، لغتان، مراجعة عربية واحدة، وخانة المورّد السعودي حيث تنطبق — هذا هو القرار بأكمله. إن أردت عينين إضافيتين على مسودة قبل وصولها إلى المطبعة، أرسلها وسنراجعها مقابل قاعدة بلد الوجهة.</p>
<div class="cta-row">
<a class="btn-wa" href="https://wa.me/971585854194?text=Hi%20SourceToGulf!%20I%20have%20a%20label%20draft%20for%20Saudi%20or%20UAE." target="_blank" rel="noopener">💬 أرسل مسودة ملصقي للمراجعة</a>
<a class="btn-ghost" href="/gulf-landed-cost-calculator.html">شغّل حاسبة التكلفة الشاملة ←</a>
</div>
</div></section>
''',
}
