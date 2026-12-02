# -*- coding: utf-8 -*-
"""
build_cleaning_robots.py — 新产品线：清洁与巡逻无人装备（B2B 项目型）
数据来源：厂家产品目录与部署案例（供应商名/案例客户名一律不上站，红线）。
真相源只写「a Shanghai-based unmanned-equipment manufacturer group」。
产出：gulf-cleaning-robots.html（单文件英阿双语，data-en/data-ar + MINI_JS 切换）。

用法: python3 build_cleaning_robots.py
"""
import os
from html import escape
from tpl_common import page_shell, WA

APP = os.path.dirname(os.path.abspath(__file__))
BASE = 'https://sourcetogulf.com'
FILE = 'gulf-cleaning-robots.html'


def bi(en, ar):
    """双语属性串：<h1%s>EN</h1> —— data-en 必须与可见 EN 文本逐字一致。"""
    return ' data-en="%s" data-ar="%s"' % (escape(en, quote=True), escape(ar, quote=True))


WA_MSG = 'Hi%20SourceToGulf!%20We%20run%20facility%20management%2Fcleaning%20in%20the%20Gulf%20and%20want%20a%20quote%20for%20cleaning%20robots%20or%20drone%20cleaning.'

# ---- 实拍图库 ---------------------------------------------------------------
# 源图由 prepare_robot_images.py 脱敏后输出到 images/robots/。
# 只上「地面清扫设备」——与页面主推的清洁服务直接对应；展厅无人机阵列、
# 消防车、装配线、带车牌的车队、机场配送机器人一律不用（机型不符或含
# 第三方品牌 / 人脸 / 车牌 / 产线信息）。
GALLERY = [
    ('/images/robots/autonomous-ride-on-sweeper.jpg',
     'Autonomous ride-on floor sweeper with four orange side brushes in a showroom',
     'Ride-on sweeper — large indoor floors',
     'A cabbed unit with four side brushes for malls, airport terminals, exhibition halls and other large hard-floor areas. Night-shift cleaning with an operator on board.',
     'مكنسة بقيادة — الأرضيات الداخلية الواسعة',
     'وحدة بمقصورة وأربع فرش جانبية للمولات وصالات المطارات وقاعات المعارض وسائر الأرضيات الصلبة الواسعة، مع تنظيف في الوردية الليلية بمشغّل على متنها.'),
    ('/images/robots/autonomous-outdoor-sweeper.jpg',
     'Driverless outdoor sweeping robot with blue wave livery and an open service bay',
     'Driverless sweeper — outdoor routes',
     'An autonomous sweeper for compound roads, industrial parks and car parks. The open service bay shows the accessible drive and electronics layout that our pre-shipment inspection checks.',
     'مكنسة بدون سائق — المسارات الخارجية',
     'مكنسة ذاتية لطرق المركّبات والملاعب الصناعية ومواقف السيارات. تُظهر فتحة الصيانة المفتوحة سهولة الوصول إلى مجموعة القيادة والإلكترونيات، وهو ما يتحقق منه فحصنا قبل الشحن.'),
]

GALLERY_NOTE_EN = ('These are real photographs of the equipment class, not renders or stock images. '
                   'Brand marks, factory signage and any identifying text are removed under our '
                   'supplier-confidentiality policy. The exact model, configuration and rated operating '
                   'envelope are confirmed in your written quotation — never from a photograph.')
GALLERY_NOTE_AR = ('هذه صور حقيقية لفئة المعدات، لا رسوم توضيحية أو صور مخزنة. تُزال العلامات التجارية '
                   'ولافتات المصنع وأي نصوص تعرّفية بموجب سياسة السرية مع موردينا. ويُحدَّد الطراز '
                   'والتكوين ونطاق التشغيل المقدَّر بدقة في عرض السعر المكتوب — وليس من صورة.')

# ⚠️ 必须作为第二个 <style> 块：sync_header_footer.py 只替换每页第一个 <style>，
#    合并进主样式会在下次全站 sync 时被覆盖。
GALLERY_CSS = """<style>
.rg-wrap{margin:34px 0 38px}
.rg-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
.rg-item{margin:0;background:#fff;border:1px solid #E7E1D4;border-radius:18px;overflow:hidden;box-shadow:0 6px 24px rgba(23,32,29,.05)}
.rg-item img{display:block;width:100%;height:auto;aspect-ratio:1/1;object-fit:cover}
.rg-item figcaption{padding:14px 16px 16px;border-top:1px solid #E7E1D4;font-size:13.5px;line-height:1.6;color:#3d4a45}
.rg-item figcaption b{display:block;font-size:14.5px;color:#17201d;margin-bottom:5px}
.rg-item figcaption span{display:block}
.rg-note{font-size:12.5px;line-height:1.65;color:#6b7570;margin:12px 0 0}
@media(max-width:700px){.rg-grid{grid-template-columns:1fr}}
</style>"""

FAQ = [
    ('What cleaning and patrol equipment can I source for the Gulf through SourceToGulf?',
     'Four proven lines from a Shanghai-based unmanned-equipment manufacturer group with twelve years in the field: walk-behind floor scrubbers (90 L tanks, 550 mm brush, about 1,980 sqm per hour); outdoor sweeper-security vehicles (up to 12,000 sqm per charge, 180 L waste and 80 L water tanks, AI camera for fire, smoke and plate detection); indoor and outdoor patrol robots on a shared cloud platform (one operator can manage up to 50 units); and facade and solar-panel cleaning drones (30 kg payload, 8 MPa high-pressure wash, 30 L tank). The group reports overseas sales and service centers including Dubai.'),
    ('How much does an autonomous cleaning robot cost?',
     'A real 2026 deployment at a Shanghai residential compound shows the model: purchase about US$55,000, or rent about US$1,370 per month (paid quarterly), against two human guards at about US$1,470 per month. Gulf labour costs differ, so we build a local ROI model with you before you commit. Your quote is one landed price that already includes 5% GCC duty and destination VAT.'),
    ('Can the equipment handle Gulf heat, dust and outdoor conditions?',
     'Yes within rated limits: the outdoor vehicles and robots are IP55 protected and rated for -20 to 60 degrees Celsius ambient temperature, which covers Gulf summer nights and shoulder seasons; facade-cleaning drones are rated to roughly 6 m/s wind. We state each unit\'s rated envelope in the quotation and flag any gap honestly rather than overselling.'),
    ('What approvals are needed to import and operate this equipment in the GCC?',
     'In the UAE, drones need TDRA type approval and GCAA operator registration, and ground robots follow the ECAS conformity route; Saudi Arabia requires SABER certification for machinery. We prepare the documentation set with the factory as part of the order. Drone operators must hold a licence - the manufacturer runs a certified training academy (a 20-day zero-to-license program), and we coordinate Gulf operator training with delivery.'),
    ('Can we start with a pilot instead of buying a full fleet?',
     'Yes, and that is the recommended path. Send site photos and a simple layout: we return a fleet-mix proposal with a one landed price, arrange a rental or small-purchase pilot with operator training, then plan spare parts and consumables before any scale-up. A pilot lets facilities teams verify cleaning quality, battery logistics and cloud-platform integration on their own site first.'),
]

FAQ_AR = [
    ('ما هي معدات التنظيف والدوريات التي يمكن توريدها للخليج عبر SourceToGulf؟',
     'أربعة خطوط مثبتة من مجموعة مصنّعة للمعدات المأهولة في شنغهاي بخبرة اثني عشر عاماً: مغاسل أرضيات (خزانات 90 لتراً وفرشاة 550 مم ونحو 1,980 متراً مربعاً في الساعة)؛ مركبات كنس وأمن خارجية (حتى 12,000 متر مربع للشحنة، خزانا نفايات 180 لتراً وماء 80 لتراً، كاميرا ذكاء اصطناعي لكشف الحريق والدخان واللوحات)؛ روبوتات دوريات داخلية وخارجية على منصة سحابية موحدة (مشغّل واحد يدير حتى 50 وحدة)؛ وطائرات درون لتنظيف الواجهات والألواح الشمسية (حمولة 30 كغم وضغط غسل 8 ميغاباسكال وخزان 30 لتراً). للمجموعة مراكز بيع وخدمة في الخارج بينها دبي.'),
    ('كم يكلف روبوت التنظيف الذكي؟',
     'نموذج تشغيل حقيقي في مركّب سكني بشنغهاي 2026: شراء بنحو 55,000 دولار أو إيجار بنحو 1,370 دولاراً شهرياً (ربع سنوي)، مقابل حارسين بشهرية نحو 1,470 دولاراً. تكاليف العمالة في الخليج تختلف، لذا نبني معك نموذج عائد محلي قبل الالتزام. عرضنا سعر شامل واحد يتضمن رسم جمركي 5% وضريبة القيمة المضافة.'),
    ('هل تتحمل المعدات حرارة الخليج والغبار والعمل الخارجي؟',
     'نعم ضمن الحدود المقدّرة: المركبات والروبوتات الخارجية بحماية IP55 ومصنّفة من ناقص 20 إلى 60 درجة مئوية، والدرون المخصّصة للواجهات تعمل حتى رياح بنحو 6 م/ث. نذكر نطاق التشغيل المقدّر لكل وحدة في عرض السعر وننوّه بأمانة على أي فجوة.'),
    ('ما هي الموافقات المطلوب لاستيراد وتشغيل هذه المعدات في الخليج؟',
     'في الإمارات تحتاج الدرون موافقة نوعية من TDRA وتسجيل مشغّل من GCAA، وروبوتات الأرض تتبع مسار ECAS؛ والسعودية تشترط شهادة SABER للمعدات. نجهّز ملف المستندات مع المصنع ضمن الطلب. ويجب أن يحمل مشغّلو الدرون رخصة - المصنع يشغّل أكاديمية تدريب معتمدة (برنامج 20 يوماً من الصفر إلى الرخصة)، وننسّق تدريب المشغّلين في الخليج مع التسليم.'),
    ('هل يمكن أن نبدأ بمشروع تجريبي بدلاً من شراء أسطول كامل؟',
     'نعم، وهذا هو المسار الموصى به. أرسل صور الموقع ومخططاً بسيطاً: نعيد لك مقترح تشكيلة أسطول بسعر شامل واحد، ونرتّب تجربة بالإيجار أو شراء صغير مع تدريب المشغلين، ثم نخطط لقطع الغيار والمستهلكات قبل أي توسّع.'),
]


def gallery():
    """英阿双语实拍图库（alt 保持英文，caption 随语言切换）。"""
    out = ['<div class="rg-wrap">']
    H = 'Real units, not renders'
    out.append('<h2%s>%s</h2>' % (bi(H, 'وحدات حقيقية، لا رسوم توضيحية'), H))
    out.append('<div class="rg-grid">')
    for src, alt, t_en, d_en, t_ar, d_ar in GALLERY:
        out.append('<figure class="rg-item">'
                   '<img src="%s" alt="%s" width="900" height="900" loading="lazy" decoding="async">'
                   '<figcaption><b%s>%s</b><span%s>%s</span></figcaption>'
                   '</figure>' % (src, alt, bi(t_en, t_ar), t_en, bi(d_en, d_ar), d_en))
    out.append('</div>')
    out.append('<p class="rg-note"%s>%s</p>' % (
        bi(GALLERY_NOTE_EN, GALLERY_NOTE_AR), GALLERY_NOTE_EN))
    out.append('</div>')
    return '\n'.join(out)


def image_jsonld():
    """WebPage + ImageObject：让图片被搜索与 AI 引擎当成页面事实收录。"""
    import json
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "WebPage",
        "url": BASE + '/' + FILE,
        "name": "Autonomous Cleaning & Patrol Equipment for Gulf Facility Teams",
        "image": [
            {"@type": "ImageObject", "url": BASE + g[0], "width": 900, "height": 900,
             "caption": g[2], "contentUrl": BASE + g[0]}
            for g in GALLERY
        ],
    }, ensure_ascii=False)


def equipment_table():
    rows = [
        ('Walk-behind floor scrubber',
         'مغسلة أرضيات مدفوعة',
         '90 L tanks · 550 mm brush · 1,980 sqm/h · under 68 dB · 3 h runtime · auto-charge &amp; drain workstation',
         '90 لتراً خزانات · فرشاة 550 مم · 1,980 م²/س · أقل من 68 ديسيبل · 3 ساعات تشغيل · محطة شحن وتفريغ آلية',
         'Malls, mosques, airports, hospitals — indoor hard floors',
         'المولات والمساجد والمطارات والمستشفيات — الأرضيات الصلبة الداخلية'),
        ('Outdoor sweeper + security vehicle',
         'مركبة كنظ وأمن خارجية',
         'Up to 12,000 sqm per charge · 180 L waste + 80 L water · 6-8 h continuous · AI camera: fire, smoke, plate detection · IP55',
         'حتى 12,000 م² للشحنة · 180 لتراً نفايات + 80 لتراً ماء · 6-8 ساعات متواصلة · كاميرا ذكاء اصطناعي لكشف الحريق والدخان واللوحات · IP55',
         'Compound roads, industrial parks, parking areas',
         'طرق المركّبات والملاعب الصناعية ومواقف السيارات'),
        ('Indoor / outdoor patrol robot',
         'روبوت دوريات داخلي / خارجي',
         '24/7 autonomous patrol · thermal camera · behaviour &amp; plate recognition · cloud platform: 1 operator manages up to 50 units',
         'دوريات ذاتية 24/7 · كاميرا حرارية · التعرف على السلوك واللوحات · منصة سحابية: مشغّل واحد يدير حتى 50 وحدة',
         'Residential compounds, warehouses, event perimeters',
         'المركّبات السكنية والمستودعات ومحيط الفعاليات'),
        ('Facade &amp; solar-panel cleaning drone',
         'درون تنظيف الواجهات والألواح الشمسية',
         '30 kg payload · 8 MPa high-pressure wash · 30 L tank · rated to ~6 m/s wind · manufacturer data: about 10x the area of rope-access crews per task',
         'حمولة 30 كغم · ضغط غسل 8 ميغاباسكال · خزان 30 لتراً · تعمل حتى رياح ~6 م/ث · بيانات المصنع: نحو 10 أضعاف مساحة فرق الحبال في المهمة',
         'Tower facades, PV plants, solar car parks',
         'واجهات الأبراج ومحطات الطاقة الشمسية ومواقف السيارات الشمسية'),
        ('Heavy-lift logistics drone (optional)',
         'درون نقل ثقيل (اختياري)',
         '100 kg payload · 55 min endurance · RTK precision positioning · modular mounts',
         'حمولة 100 كغم · 55 دقيقة تحليق · تحديد دقة RTK · حوامل قابلة للتغيير',
         'Remote sites, ports, farms (permits required)',
         'المواقع النائية والموانئ والمزارع (تتطلب تصاريح)'),
    ]
    out = ['<table>',
           '<thead><tr><th%s><th%s><th%s></tr></thead>' % (bi('Equipment', 'المعدة'), bi('Key specifications', 'المواصفات الرئيسية'), bi('Typical Gulf use', 'الاستخدام الخليجي النموذجي')),
           '<tbody>']
    for en_name, ar_name, en_spec, ar_spec, en_use, ar_use in rows:
        out.append('<tr><td><b%s>%s</b></td><td%s>%s</td><td%s>%s</td></tr>' % (
            bi(en_name, ar_name), en_name, bi(en_spec, ar_spec), en_spec, bi(en_use, ar_use), en_use))
    out.append('</tbody></table>')
    SPEC_NOTE_EN = 'Specifications are manufacturer catalogue data (2026 edition). Supplier name, case-study client names and government project references are never published by SourceToGulf — we verify everything in a factory audit and share demo videos privately.'
    out.append('<p%s>%s</p>' % (
        bi(SPEC_NOTE_EN,
           'المواصقات من كتالوج المصنع (نسخة 2026). لا تنشر SourceToGulf أبداً أسماء الموردين أو أسماء عملاء دراسات الحالة أو مراجع المشاريع الحكومية — نتحقق من كل شيء في تدقيق مصنع ونشارك فيديوهات العرض بشكل خاص.'),
        SPEC_NOTE_EN))
    return '\n'.join(out)


def body():
    p = []
    # ---- page hero ----
    p.append('<div class="page-hero"><div class="wrap">')
    p.append('<p class="crumb"><a href="/">Home</a> › <a href="/sourcing-belts.html">Product lines</a> › Cleaning &amp; patrol equipment</p>')
    H1_EN = 'Autonomous Cleaning &amp; Patrol Equipment for Gulf Facility Teams'
    p.append('<h1%s>%s</h1>' % (
        bi(H1_EN, 'معدات التنظيف والدوريات الذكية لفرق المرافق في الخليج'), H1_EN))
    META_EN = 'Published December 2026 · Equipment line sourced from a Shanghai-based unmanned-equipment manufacturer group (12 years, L4 autonomous driving)'
    p.append('<p class="meta"%s>%s</p>' % (
        bi(META_EN, 'ديسمبر 2026 · خط معدات من مجموعة مصنّعة للمعدات المأهولة في شنغهاي (12 عاماً، قيادة ذاتية L4)'), META_EN))
    p.append('<div class="answer-box"><b%s>%s</b><ul>' % (bi('Quick answers:', 'إجابات سريعة:'), 'Quick answers:'))
    quick = [
        ('<b>What:</b> floor scrubbers (~1,980 sqm/h), outdoor sweeper-security vehicles (up to 12,000 sqm per charge), patrol robots, and facade / solar-panel cleaning drones (30 kg payload, 8 MPa wash).',
         '<b>ماذا:</b> مغاسل أرضيات (~1,980 م²/س)، مركبات كنس وأمن خارجية (حتى 12,000 م² للشحنة)، روبوتات دوريات، ودرون تنظيف الواجهات والألواح الشمسية (حمولة 30 كغم، غسل 8 ميغاباسكال).'),
        ('<b>Who it is for:</b> facility-management companies, malls, airports, industrial parks, solar operators and cleaning contractors in the GCC.',
         '<b>لمن:</b> شركات إدارة المرافق والمولات والمطارات والملاعب الصناعية ومشغّلي الطاقة الشمسية ومقاولي التنظيف في الخليج.'),
        ('<b>Real economics:</b> a Shanghai compound deployment runs a robot at about US$55,000 purchase or US$1,370/month rent against two guards at US$1,470/month.',
         '<b>اقتصاديات حقيقية:</b> تشغيل روبوت في مركّب بشنغهاي بنحو 55,000 دولار شراءً أو 1,370 دولاراً إيجاراً شهرياً مقابل حارسين بـ 1,470 دولاراً.'),
        ('<b>How we work:</b> one landed price including 5% duty and VAT, factory audit, pre-shipment video inspection, operator training and spare parts.',
         '<b>كيف نعمل:</b> سعر شامل واحد يشمل رسم 5% والضريبة، تدقيق مصنع، فحص بالفيديو قبل الشحن، تدريب المشغلين وقطع الغيار.'),
    ]
    for en, ar in quick:
        p.append('<li%s>%s</li>' % (bi(en, ar), en))
    p.append('</ul></div></div></div>')

    # ---- stats band ----
    p.append('<div class="stats-band"><div class="wrap"><div class="grid">')
    stats = [
        ('30 kg', 'Drone washing payload', 'حمولة الدرون للغسل'),
        ('12,000 sqm', 'Swept per charge (outdoor vehicle)', 'تُكنس للشحنة (مركبة خارجية)'),
        ('1,980 sqm/h', 'Floor scrubbing rate', 'معدل غسل الأرضيات'),
        ('IP55 · 60°C', 'Dust-proof, heat-rated builds', 'بنية مقاومة للغبار وحرارة حتى 60°'),
    ]
    for num, lbl_en, lbl_ar in stats:
        p.append('<div><div class="num">%s</div><div class="lbl"%s>%s</div></div>' % (num, bi(lbl_en, lbl_ar), lbl_en))
    p.append('</div></div></div>')

    p.append('<article class="wrap narrow">')

    # ---- intro ----
    H2_EN = 'A new equipment line, sourced the SourceToGulf way'
    p.append('<h2%s>%s</h2>' % (
        bi(H2_EN, 'خط معدات جديد، بأسلوب SourceToGulf في التوريد'), H2_EN))
    INTRO_EN = 'Our core business is small-batch sourcing for Gulf sellers — fashion, jewellery, packaging. This page is the project-scale exception: autonomous cleaning and patrol equipment for facility teams, quoted with the same discipline. The manufacturer group behind it has twelve years in unmanned equipment, an L4 autonomous-driving platform used in defense and police projects, its own cloud fleet-management platform, and overseas service points that include Dubai. We keep their name off this page by policy — what you get instead is a factory audit, demo videos and a written landed quote before you commit anything.'
    p.append('<p%s>%s</p>' % (
        bi(INTRO_EN,
           'أعمالنا الأساسية هي التوريد بالدفعات الصغيرة لبائعي الخليج — الأزياء والمجوهرات والتغليف. هذه الصفحة هي الاستثناء ذو النطاق الكبير: معدات تنظيف ودوريات ذاتية لفرق المرافق، تُعرض بنفس الانضباط. مجموعة المصنّعين خلفها تجمع اثني عشر عاماً في المعدات المأهولة، ومنصة قيادة ذاتية L4 استُخدمت في مشاريع أمنية وشرطية، ومنصة سحابية خاصة لإدارة الأساطيل، ونقاط خدمة خارجية بينها دبي. نُبقي اسمهم خارج هذه الصفحة كسياسة — بدلاً منه تحصل على تدقيق مصنع وفيديوهات عرض وعرض سعر شامل مكتوب قبل أي التزام.'),
        INTRO_EN))

    # ---- real equipment photos ----
    p.append(gallery())

    # ---- equipment table ----
    H2_EN = 'Equipment you can source — 2026 specifications'
    p.append('<h2%s>%s</h2>' % (
        bi(H2_EN, 'المعدات المتاحة للتوريد — مواصفات 2026'), H2_EN))
    p.append(equipment_table())

    # ---- Gulf scenarios ----
    H2_EN = 'Where this fits in the Gulf'
    p.append('<h2%s>%s</h2>' % (
        bi(H2_EN, 'أين يناسب هذا السوق الخليجي'), H2_EN))
    p.append('<div class="grid3">')
    scenarios = [
        ('☀️', 'Solar farm cleaning',
         'Desert dust is the top output killer for GCC solar plants. Washing drones clean panels and facades in place — the manufacturer\'s deployment data shows roughly 3-5x the speed of manual crews at 25-40% lower cost.',
         'تنظيف محطات الطاقة الشمسية',
         'غبار الصحراء هو أكبر قاتل لإنتاج الطاقة الشمسية في الخليج. درون الغسل تنظّف الألواح في موضعها — بيانات تشغيل المصنع تُظهر سرعة أعلى بنحو 3-5 أضعاف من الفرق اليدوية وتكلفة أقل بـ 25-40%.'),
        ('🏙️', 'High-rise facade cleaning',
         'Replace rope-access crews on towers: no suspended workers, shorter closures and lower insurance exposure. Manufacturer data: over 40% total cost reduction on large facade contracts.',
         'تنظيف واجهات الأبراج',
         'استبدل فرق الحبال على الأبراج: بلا عمال معلقين، إغلاقات أقصر ومخاطر تأمين أقل. بيانات المصنع: خفض يتجاوز 40% في التكلفة الكلية لعقود الواجهات الكبيرة.'),
        ('🕌', 'Malls, mosques &amp; airports',
         'Night-shift floor scrubbing on hard floors plus daytime patrol robotics — one cloud dashboard, one operator supervising up to 50 units.',
         'المولات والمساجد والمطارات',
         'غسل أرضيات ليلي على الأرضيات الصلبة مع روبوتات دوريات نهارية — لوحة سحابية واحدة ومشغّل واحد يشرف على حتى 50 وحدة.'),
        ('🏭', 'Compounds &amp; industrial parks',
         'Sweeper-security vehicles handle roads, gates and perimeters: sweeping, water spray, fire and smoke detection and plate recognition in one pass.',
         'المركّبات والملاعب الصناعية',
         'مركبات الكنز والأمن تتولى الطرق والبوابات والمحيطات: كنس ورش ماء وكشف حريق ودخان وتعرّف على اللوحات في مرور واحد.'),
    ]
    for em, en_h, en_p, ar_h, ar_p in scenarios:
        p.append('<div class="card"><span class="em">%s</span><h3%s>%s</h3><p%s>%s</p></div>' % (
            em, bi(en_h, ar_h), en_h, bi(en_p, ar_p), en_p))
    p.append('</div>')

    # ---- economics ----
    H2_EN = 'The economics, with real numbers'
    p.append('<h2%s>%s</h2>' % (
        bi(H2_EN, 'الاقتصاديات بأرقام حقيقية'), H2_EN))
    p.append('<table><thead><tr><th%s><th%s></tr></thead>' % (
        bi('Model (2026 China deployment)', 'النموذج (تشغيل صيني 2026)'), bi('Cost', 'التكلفة')))
    p.append('<tbody>')
    econ = [
        ('Patrol robot — purchase', 'روبوت دوريات — شراء', '≈ US$55,000 one-off'),
        ('Patrol robot — rent', 'روبوت دوريات — إيجار', '≈ US$1,370 / month (paid quarterly)'),
        ('Two human guards (baseline)', 'حارسان بشريان (المرجع)', '≈ US$1,470 / month'),
    ]
    for en, ar, cost in econ:
        p.append('<tr><td%s>%s</td><td>%s</td></tr>' % (bi(en, ar), en, cost))
    p.append('</tbody></table>')
    ECON_NOTE_EN = 'Those figures come from one documented residential-compound deployment in Shanghai (2026) — we publish them as a reference model, not a promise. Gulf security and cleaning wages are different, so before quoting we build a local ROI model with your actual headcount, area and shift pattern. Facade-cleaning drones show a different curve: manufacturer deployment data reports about 3-5x the speed of manual crews at 25-40% lower cost, and over 40% total cost reduction on large facade contracts.'
    p.append('<p%s>%s</p>' % (
        bi(ECON_NOTE_EN,
           'هذه الأرقام من تشغيل موثّق واحد لمركّب سكني في شنغهاي (2026) — ننشرها كنموذج مرجعي لا كوعد. أجور الأمن والتنظيف في الخليج مختلفة، لذا قبل التسعير نبني معك نموذج عائد محلي بعدد موظفيك ومساحتك وتوزيع وردياتك الفعلي. ودرون الواجهات تُظهر منحنى مختلفاً: بيانات تشغيل المصنع تشير إلى سرعة أعلى بنحو 3-5 أضعاف من الفرق اليدوية بتكلفة أقل بـ 25-40%، وخفض يتجاوز 40% في التكلفة الكلية لعقود الواجهات الكبيرة.'),
        ECON_NOTE_EN))

    # ---- three ways ----
    H2_EN = 'Three ways to engage'
    p.append('<h2%s>%s</h2>' % (
        bi(H2_EN, 'ثلاث طرق للبدء'), H2_EN))
    p.append('<div class="grid3">')
    ways = [
        ('1', 'Buy equipment',
         'Factory-direct price, one landed quote (duty + VAT included), pre-shipment video inspection, 12-month warranty on core parts with a 24h response / 72h repair factory commitment.',
         'شراء المعدات',
         'سعر مباشر من المصنع، عرض شامل واحد (يشمل الرسم والضريبة)، فحص بالفيديو قبل الشحن، ضمان 12 شهراً على الأجزاء الأساسية مع التزام المصنع برد خلال 24 ساعة وإصلاح خلال 72 ساعة.'),
        ('2', 'Lease / rent',
         'A monthly rental model already runs in China. For Gulf pilots we structure rental with the factory — try the fleet on your site before any purchase decision.',
         'الاستئجار',
         'نموذج إيجار شهري يعمل فعلاً في الصين. للتجارب الخليجية ننظّم الإيجار مع المصنع — جرّب الأسطول في موقعك قبل أي قرار شراء.'),
        ('3', 'Pilot program',
         'Send site photos and a layout: we return a fleet-mix proposal with a landed price, arrange licensed operator training (a 20-day zero-to-license academy run by the manufacturer), then a spare-parts and consumables plan.',
         'برنامج تجريبي',
         'أرسل صور الموقع ومخططاً: نعيد مقترح تشكيلة أسطول بسعر شامل، ونرتّب تدريب مشغلين مرخّص (أكاديمية 20 يوماً من الصفر إلى الرخصة يشغّلها المصنع)، ثم خطة قطع غيار ومستهلكات.'),
    ]
    for n, en_h, en_p, ar_h, ar_p in ways:
        p.append('<div class="step"><span class="n">%s</span><h3%s>%s</h3><p%s>%s</p></div>' % (
            n, bi(en_h, ar_h), en_h, bi(en_p, ar_p), en_p))
    p.append('</div>')

    # ---- compliance ----
    H2_EN = 'Approvals, training and after-sales — stated honestly'
    p.append('<h2%s>%s</h2>' % (
        bi(H2_EN, 'الموافقات والتدريب وخدمة ما بعد البيع — بصراحة'), H2_EN))
    p.append('<ul>')
    comp = [
        ('UAE: drones require TDRA type approval and GCAA operator registration; ground robots follow the ECAS conformity route. Saudi Arabia requires SABER certification for machinery. We prepare the documentation set with the factory as part of the order.',
         'الإمارات: تحتاج الدرون موافقة نوعية من TDRA وتسجيل مشغّل من GCAA، وروبوتات الأرض تتبع مسار ECAS. والسعودية تشترط SABER للمعدات. نجهّز ملف المستندات مع المصنع ضمن الطلب.'),
        ('Drone operators must be licensed. The manufacturer runs a certified training academy — a 20-day zero-to-license program with facility-management skill tracks. We coordinate Gulf operator training with delivery.',
         'يجب أن يكون مشغّلو الدرون مرخّصين. المصنع يشغّل أكاديمية تدريب معتمدة — برنامج 20 يوماً من الصفر إلى الرخصة مع مسارات مهارات إدارة المرافق. ننسّق تدريب المشغلين في الخليج مع التسليم.'),
        ('After-sales: 12-month warranty on core parts, factory commitment of 24-hour response and 72-hour repair or replacement, plus a spare-parts line consolidated with your other SourceToGulf orders. The group lists overseas service points including Dubai — we verify the current local-service scope during quotation rather than assuming it.',
         'ما بعد البيع: ضمان 12 شهراً على الأجزاء الأساسية، والتزام المصنع برد خلال 24 ساعة وإصلاح أو استبدال خلال 72 ساعة، مع خط قطع غيار يُجمَّع مع طلباتك الأخرى لدى SourceToGulf. للمجموعة نقاط خدمة خارجية بينها دبي — نتحقق من نطاق الخدمة المحلية الحالي عند التسعير بدل افتراضه.'),
    ]
    for en, ar in comp:
        p.append('<li%s>%s</li>' % (bi(en, ar), en))
    p.append('</ul>')

    # ---- why STG ----
    H2_EN = 'Why source this through SourceToGulf'
    p.append('<h2%s>%s</h2>' % (
        bi(H2_EN, 'لماذا تورّد هذا عبر SourceToGulf'), H2_EN))
    p.append('<ul class="team-facts">')
    why = [
        ('One landed price up front — 5% duty and destination VAT included, no surprise clearance costs',
         'سعر شامل واحد مقدماً — يشمل رسم 5% وضريبة القيمة المضافة، بلا مفاجآت تخليص'),
        ('Factory audit and demo videos before you commit anything',
         'تدقيق مصنع وفيديوهات عرض قبل أي التزام'),
        ('Pre-shipment inspection with video proof of your actual units',
         'فحص قبل الشحن مع إثبات بالفيديو لوحداتك الفعلية'),
        ('Operator training, Arabic-English manuals and licensing coordination',
         'تدريب المشغلين وأدلة عربية-إنجليزية وتنسيق الترخيص'),
        ('Spare parts and consumables consolidated with your other orders',
         'قطع الغيار والمستهلكات تُجمَّع مع طلباتك الأخرى'),
        ('Payment terms: 70% to start production, 30% before shipment',
         'شروط الدفع: 70% لبدء التصنيع و30% قبل الشحن'),
    ]
    for en, ar in why:
        p.append('<li%s>%s</li>' % (bi(en, ar), en))
    p.append('</ul>')

    # ---- CTA ----
    CTA_H = 'Planning a cleaning or patrol automation pilot?'
    CTA_P = 'Send site photos and your area in sqm — we reply with a fleet-mix proposal and one landed price to the GCC.'
    p.append('<div class="cta-box"><h2%s>%s</h2><p%s>%s</p>'
             '<a class="wa-btn" href="https://wa.me/971585854194?text=%s" target="_blank" rel="noopener">💬 WhatsApp: +971 58 585 4194</a></div>' % (
        bi(CTA_H, 'تخطط لتجربة أتمتة تنظيف أو دوريات؟'), CTA_H,
        bi(CTA_P, 'أرسل صور الموقع ومساحتك بالمتر المربع — نرد بمقترح تشكيلة أسطول وسعر شامل واحد إلى الخليج.'), CTA_P,
        WA_MSG))

    # ---- FAQ visible ----
    FAQ_H = 'Frequently asked'
    p.append('<h2%s>%s</h2><div class="faq">' % (bi(FAQ_H, 'أسئلة متكررة'), FAQ_H))
    for (q_en, a_en), (q_ar, a_ar) in zip(FAQ, FAQ_AR):
        p.append('<details><summary%s>%s</summary><div class="a"%s>%s</div></details>' % (
            bi(q_en, q_ar), q_en, bi(a_en, a_ar), a_en))
    p.append('</div>')

    # ---- related ----
    p.append('<div class="rel-grid">')
    p.append('<a class="rel-card" href="/gulf-landed-cost-calculator.html">GCC Landed-Cost Calculator <span>Estimate duty, VAT and freight for your equipment shipment</span></a>')
    p.append('<a class="rel-card" href="/gulf-import-cost-index.html">Gulf Import Cost Index <span>Citable 2026 data across all six GCC states</span></a>')
    p.append('<a class="rel-card" href="/partners.html">Partner with us <span>Manufacturers and facility-service providers — channel partnership</span></a>')
    p.append('<a class="rel-card" href="/sourcing-belts.html">China Sourcing Belts <span>Our core small-batch product lines across 8 industrial clusters</span></a>')
    p.append('</div>')

    p.append('</article>')
    return '\n'.join(p)


def faq_jsonld():
    import json
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in FAQ
        ],
    }, ensure_ascii=False)


def main():
    title = 'Cleaning Robots &amp; Drone Cleaning Equipment for the Gulf — Sourced Direct from China | SourceToGulf'
    desc = ('Autonomous floor scrubbers, outdoor sweeper-security vehicles, patrol robots and facade / '
            'solar-panel cleaning drones for GCC facility teams - sourced from a 12-year Chinese '
            'manufacturer group with one landed price including 5% duty and VAT, operator training and '
            'spare parts.')
    html = page_shell(
        title=title,
        description=desc,
        canonical=BASE + '/' + FILE,
        body_inner=body(),
        json_ld=faq_jsonld(),
        extra_head=(GALLERY_CSS + '\n<script type="application/ld+json">\n'
                    + image_jsonld() + '\n</script>\n'),
    )
    out = os.path.join(APP, FILE)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    print('✓ wrote', FILE, '(%d bytes)' % len(html))


if __name__ == '__main__':
    main()
