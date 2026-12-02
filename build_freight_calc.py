# -*- coding: utf-8 -*-
"""
build_freight_calc.py — GCC 到岸价计算器（英文 + 阿语 SSR）
==========================================================
产出：
  gulf-landed-cost-calculator.html            英文
  ar/gulf-landed-cost-calculator.html         阿语（dir=rtl，hreflang 双向）

功能（借鉴 Geekbuying「算本地价」思路，sourcing 语义）：
  - 输入：申报价值 USD / 实重 kg / 尺寸 cm（可选）/ 目的国
  - 输出：STG 空运小包运费（门到门）+ 目的国海关处理费 + 关税 + VAT + 到岸总价（USD/AED）
  - 计算结果写进 URL 参数 → 「复制链接」即可把同样计算分享给任何人（Robin/客户）
  - 一键把结果摘要发到 WhatsApp

数据真相源：货代 2026-11-01 生效中东小包价卡（RMB 计价）+ 各国税务公式。
对外呈现 = 货代价 × 1.3（STG 报价口径，系数只存在于代码常量，页面不展示货代名/原始价）。
红线：不写货代名、标注估算免责、费率表 SSR 与 JS 单一常量源、可见 FAQ 与 schema 同源。
"""
import os
from html import escape as esc
from tpl_common import APP, BASE, page_shell

OUT_EN = os.path.join(APP, 'gulf-landed-cost-calculator.html')
OUT_AR = os.path.join(APP, 'ar', 'gulf-landed-cost-calculator.html')

EN_URL = BASE + '/gulf-landed-cost-calculator.html'
AR_URL = BASE + '/ar/gulf-landed-cost-calculator.html'

# ---------------------------------------------------------------------------
# 费率常量（单一真相源：SSR 表格与浏览器端 JS 共用，由这里注入）
# RMB 计价：rate = 0-20kg 运价/KG，fuel = 燃油附加费/KG，hnd = 操作费/票，
# rate2 = 20-30kg 段计价/KG。对外运费 = (rate+fuel)*W + hnd 后 × MARKUP。
# ---------------------------------------------------------------------------
MARKUP = 1.3          # STG 对外报价系数（不写进页面文案）
FX_CNY_PER_USD = 7.1  # 人民币兑美元指示性汇率（页面标注）
AED_PER_USD = 3.6725  # 美元兑迪拉姆联系汇率
RATES = {
    'ae': {'en': 'United Arab Emirates', 'ar': 'الإمارات العربية المتحدة',
           'rate': 43, 'fuel': 4, 'hnd': 26, 'rate2': 47},
    'sa': {'en': 'Saudi Arabia', 'ar': 'السعودية',
           'rate': 63, 'fuel': 5, 'hnd': 43, 'rate2': 68},
    'kw': {'en': 'Kuwait', 'ar': 'الكويت',
           'rate': 60, 'fuel': 7, 'hnd': 43, 'rate2': 65},
    'qa': {'en': 'Qatar', 'ar': 'قطر',
           'rate': 66, 'fuel': 2, 'hnd': 43, 'rate2': 70},
    'bh': {'en': 'Bahrain', 'ar': 'البحرين',
           'rate': 72, 'fuel': 6, 'hnd': 43, 'rate2': 77},
}
# 各国税费规则（USD，按票）：与货代税务公式表一致的清关口径
# fees=海关资料处理费, duty=关税率(阈值内为0), vat=VAT率, duty_min=关税起征申报值
TAX = {
    'ae': {'fee': 37.0, 'fee_free': 273.0, 'duty': 0.05, 'duty_min': 273.0, 'vat': 0.05, 'vat_free': 273.0},
    'sa': {'fee_pct': 0.0015, 'fee_min': 4.0, 'fee_max': 133.33, 'duty': 0.05, 'duty_min': 266.66, 'vat': 0.15},
    'kw': {'fee': 5.0, 'duty': 0.05, 'duty_min': 0.0, 'vat': 0.0},
    'qa': {'fee': 5.5, 'duty': 0.05, 'duty_min': 245.0, 'vat': 0.0},
    'bh': {'fee': 3.0, 'fee_above': 260.0, 'duty': 0.05, 'duty_min': 260.0, 'vat': 0.10},
}
OMAN_NOTE = True  # 阿曼渠道当前暂停，页面仅作说明不进计算器


def usd(x):
    return '%.2f' % round(x + 1e-9, 2)


def calc_py(v, w, dest):
    """Python 侧同逻辑（用于 SSR 示例行与自检）。返回 dict（USD）。"""
    r = RATES[dest]
    t = TAX[dest]
    if w <= 20:
        freight_cny = (r['rate'] + r['fuel']) * w + r['hnd']
    else:
        freight_cny = (r['rate2'] + r['fuel']) * w + r['hnd']
    freight = freight_cny * MARKUP / FX_CNY_PER_USD
    fee = t.get('fee', 0.0)
    if 'fee_pct' in t:
        fee = max(t['fee_min'], min(t['fee_max'], v * t['fee_pct']))
    if 'fee_free' in t and v <= t['fee_free']:
        fee = 0.0
    if 'fee_above' in t and v <= t['fee_above']:
        fee = 0.0
    duty = v * t['duty'] if v > t.get('duty_min', 1e9) else 0.0
    vat = 0.0
    if t['vat'] > 0:
        if 'vat_free' in t and v <= t['vat_free']:
            vat = 0.0
        else:
            vat = t['vat'] * (v + fee + duty)
    total = v + freight + fee + duty + vat
    return {'freight': freight, 'fee': fee, 'duty': duty, 'vat': vat, 'total': total}


# ---------------------------------------------------------------------------
# 双语文案
# ---------------------------------------------------------------------------
L = {
    'en': {
        'title': 'GCC Landed Cost Calculator — China to UAE, Saudi Arabia & the Gulf | SourceToGulf',
        'desc': 'Estimate the full landed cost of shipping a parcel from China to the Gulf: air freight, customs handling fees, duty and VAT for the UAE, Saudi Arabia, Kuwait, Qatar and Bahrain — then share the result with one link.',
        'h1': 'GCC landed cost calculator',
        'kicker': 'Cost transparency \u00b7 updated December 2026',
        'sub': 'Enter what your goods are worth and what they weigh \u2014 the calculator rebuilds '
               'the full door-to-door landed price the way our quotations do: air small-packet '
               'freight, destination customs handling, duty and VAT. Copy the link or send it to '
               'us on WhatsApp to turn the estimate into a real quotation.',
        'lbl_value': 'Declared goods value (USD)',
        'lbl_weight': 'Actual weight (kg)',
        'lbl_dims': 'Carton size, cm \u2014 optional (length \u00d7 width \u00d7 height)',
        'lbl_dest': 'Destination country',
        'btn_calc': 'Calculate landed cost',
        'btn_copy': 'Copy shareable link',
        'btn_wa': 'Send to us on WhatsApp',
        'result_title': 'Your estimate',
        'r_charge': 'Chargeable weight',
        'r_freight': 'Air freight, door-to-door (incl. fuel surcharge)',
        'r_fee': 'Destination customs handling',
        'r_duty': 'Customs duty',
        'r_vat': 'VAT',
        'r_goods': 'Goods value',
        'r_total': 'Total landed cost',
        'r_aed': 'Approximately',
        'vol_note': 'Volumetric weight applies: length \u00d7 width \u00d7 height \u00f7 6000. '
                    'Chargeable weight = the greater of actual and volumetric, billed per 0.1 kg '
                    'up to 20 kg and per kg from 20\u201330 kg. One carton per parcel, 30 kg max.',
        'est_note': 'Estimate only. Rates reflect our current air small-packet pricing '
                    '(updated Dec 2026, fuel surcharge included) and each country\u2019s current '
                    'clearing practice; remote-area delivery fees, cash-on-delivery fees and '
                    'storage are not included. Your written quotation is final after goods are '
                    'confirmed.',
        'table_rates_h': 'Indicative air rates per country',
        'th_dest': 'Destination', 'th_kg': 'Per kg, USD (0\u201320 kg)',
        'th_hnd': 'Per parcel, USD', 'th_time': 'Door-to-door',
        'note_hnd': 'The per-parcel figure covers handling and documentation. 20\u201330 kg '
                    'ships at a slightly higher per-kg rate \u2014 the calculator applies it '
                    'automatically.',
        'table_tax_h': 'Duty & VAT practice by country (parcel clearance)',
        'tax_rows': [
            ('United Arab Emirates', 'Declared value up to USD 273 clears free. Above that: USD 37 handling + 5% duty + 5% VAT.'),
            ('Saudi Arabia', 'Handling fee 0.15% of value (min USD 4, max USD 133). Above USD 266: adds 5% duty; VAT 15% on value + fees + duty.'),
            ('Kuwait', 'USD 5 handling + 5% duty on any value. No VAT.'),
            ('Qatar', 'USD 5.5 handling; duty 5% only above USD 245. No VAT.'),
            ('Bahrain', 'VAT 10% on all parcels; above USD 260 adds USD 3 handling + 5% duty.'),
        ],
        'restrict_h': 'What this channel accepts',
        'restrict': ['One carton per parcel, up to 30 kg, longest side 120 cm',
                     'Built-in batteries only, 100 W or less \u2014 no pure (power-bank) batteries',
                     'Liquids and powders restricted \u2014 ask before quoting perfume-type goods',
                     'Cosmetics without alcohol from an agreed list only',
                     'No return to China \u2014 undeliverable parcels are shelved, forwarded or destroyed locally'],
        'oman_note': 'Our Oman line is temporarily paused; ask us for a sea or courier route.',
        'faq_h': 'Common questions',
        'faq': [
            ('How accurate is this calculator?',
             'It uses the same rate card we quote from \u2014 current air small-packet pricing '
             'with the fuel surcharge included, plus each country\u2019s parcel-clearing practice '
             'for duty and VAT. It is an estimate: the written quotation we issue after your '
             'goods are confirmed is the binding number.'),
            ('What is not included in the result?',
             'Remote-area delivery surcharges (for example some Ras Al Khaimah, Ajman and '
             'Fujairah addresses), cash-on-delivery service fees, and any storage fees. Customs '
             'handling, duty and VAT per country are included.'),
            ('Why does carton size matter for a light parcel?',
             'Air small-packet lines bill by volumetric weight \u2014 length \u00d7 width \u00d7 '
             'height \u00f7 6000 \u2014 when it exceeds the actual weight. A 2 kg parcel of '
             'pillows can bill as if it weighed much more, which is the surprise that catches '
             'first-time importers.'),
            ('Can I share this calculation with my team or with SourceToGulf?',
             'Yes \u2014 every calculation writes its inputs into the page address. Use '
             '\u201cCopy shareable link\u201d and anyone opening that link sees the same '
             'estimate; you can also send it straight to us on WhatsApp.'),
        ],
        'cta_h': 'Turn the estimate into a quotation',
        'cta_p': 'Send us the product \u2014 a photo, a link or a specification \u2014 and we '
                 'return a written landed quotation with supplier verification, quality checks '
                 'and packing included. First sourcing request is free.',
    },
    'ar': {
        'title': 'حاسبة التكلفة النهائية لدول الخليج — من الصين إلى الإمارات والسعودية والخليج | SourceToGulf',
        'desc': 'قدّر التكلفة النهائية الكاملة لشحن شحنة من الصين إلى الخليج: الشحن الجوي ورسوم التخليص والرسوم الجمركية وضريبة القيمة المضافة للإمارات والسعودية والكويت وقطر والبحرين — ثم شارك النتيجة برابط واحد.',
        'h1': 'حاسبة التكلفة النهائية لدول الخليج',
        'kicker': 'شفافية التكلفة · محدَّث ديسمبر 2026',
        'sub': 'أدخل قيمة بضاعتك ووزنها — تعيد الحاسبة بناء السعر النهائي شامل كل شيء كما في '
               'عروض أسعارنا: شحن جوي بالطرود الصغيرة، ورسوم تخليص بلد الوصول، والرسوم '
               'الجمركية وضريبة القيمة المضافة. انسخ الرابط أو أرسله إلينا على واتساب لتحويل '
               'التقدير إلى عرض سعر حقيقي.',
        'lbl_value': 'قيمة البضاعة المعلنة (دولار)',
        'lbl_weight': 'الوزن الفعلي (كغ)',
        'lbl_dims': 'أبعاد الكرتون بالسم — اختياري (طول × عرض × ارتفاع)',
        'lbl_dest': 'بلد الوصول',
        'btn_calc': 'احسب التكلفة النهائية',
        'btn_copy': 'انسخ رابط المشاركة',
        'btn_wa': 'أرسلها إلينا على واتساب',
        'result_title': 'تقديرك',
        'r_charge': 'الوزن الخاضع للتسعير',
        'r_freight': 'الشحن الجوي حتى الباب (شامل رسوم الوقود)',
        'r_fee': 'رسوم التخليص في بلد الوصول',
        'r_duty': 'الرسوم الجمركية',
        'r_vat': 'ضريبة القيمة المضافة',
        'r_goods': 'قيمة البضاعة',
        'r_total': 'إجمالي التكلفة عند الوصول',
        'r_aed': 'ما يعادل تقريباً',
        'vol_note': 'ينطبق الوزن الحجمي: الطول × العرض × الارتفاع ÷ 6000. الوزن الخاضع هو '
                    'الأكبر بين الفعلي والحجمي، ويُسعّر لكل 0.1 كغ حتى 20 كغ ولكل كغ من '
                    '20\u201330 كغ. كرتون واحد لكل شحنة، بحد أقصى 30 كغ.',
        'est_note': 'تقدير فقط. تعكس الأسعار فئة الشحن الجوي الحالية للطرود الصغيرة '
                    '(محدَّثة ديسمبر 2026، شاملة رسوم الوقود) وممارسة التخليص الحالية لكل '
                    'دولة؛ لا تشمل رسوم المناطق النائية ولا رسوم الدفع عند الاستلام ولا '
                    'التخزين. عرض السعر المكتوب بعد تأكيد البضاعة هو المرجع النهائي.',
        'table_rates_h': 'أسعار جوية إرشادية حسب الدولة',
        'th_dest': 'الوجهة', 'th_kg': 'لكل كغ، دولار (0\u201320 كغ)',
        'th_hnd': 'لكل شحنة، دولار', 'th_time': 'حتى الباب',
        'note_hnd': 'يغطي رقم الشحنة رسوم المناولة والتوثيق. تُشحن الشحنات من 20\u201330 كغ '
                    'بسعر أعلى قليلاً لكل كغ — تطبّقها الحاسبة تلقائياً.',
        'table_tax_h': 'ممارسة الرسوم وضريبة القيمة المضافة حسب الدولة (تخليص الطرود)',
        'tax_rows': [
            ('الإمارات العربية المتحدة', 'قيمة معلنة حتى 273 دولار تُخلَّص مجاناً. فوق ذلك: 37 دولار رسوم + 5% جمرك + 5% ضريبة قيمة مضافة.'),
            ('السعودية', 'رسوم تخليص 0.15% من القيمة (حد أدنى 4 دولارات، أقصى 133). فوق 266 دولار: تُضاف رسوم 5%؛ وضريبة 15% على القيمة + الرسوم + الجمرك.'),
            ('الكويت', '5 دولارات رسوم + 5% جمرك على أي قيمة. لا ضريبة قيمة مضافة.'),
            ('قطر', '5.5 دولار رسوم؛ الجمرك 5% فقط فوق 245 دولار. لا ضريبة قيمة مضافة.'),
            ('البحرين', 'ضريبة قيمة مضافة 10% على كل الطرود؛ فوق 260 دولار تضاف 3 دولارات رسوم + 5% جمرك.'),
        ],
        'restrict_h': 'ما تستقبله هذه الخدمة',
        'restrict': ['كرتون واحد لكل شحنة، حتى 30 كغ، وأطول ضلع 120 سم',
                     'بطاريات مدمجة فقط بقدرة 100 واط أو أقل — لا بطاريات خارجية (باور بانك)',
                     'السوائل والمساحيق مقيّدة — استفسر قبل تسعير بضائع شبيهة بالعطور',
                     'مستحضرات تجميل خالية من الكحول من قائمة متفق عليها فقط',
                     'لا إرجاع إلى الصين — الطرود غير القابلة للتوصيل تُرف أو تُحوَّل أو تُدمَّر محلياً'],
        'oman_note': 'خط عُمان متوقف مؤقتاً؛ اسألنا عن مسار بحري أو شحن سريع.',
        'faq_h': 'الأسئلة الشائعة',
        'faq': [
            ('ما دقة هذه الحاسبة؟',
             'تستخدم نفس بطاقة الأسعار التي نُسعّر منها — أسعار الشحن الجوي الحالية للطرود '
             'الصغيرة شاملة رسوم الوقود، إضافة إلى ممارسة التخليص لكل دولة للرسوم والضريبة. '
             'هي تقدير: عرض السعر المكتوب الذي نُصدره بعد تأكيد بضاعتك هو الرقم الملزم.'),
            ('ما الذي لا يشمله الناتج؟',
             'رسوم المناطق النائية (مثل بعض عناوين رأس الخيمة وعجمان والفجيرة)، ورسوم الدفع '
             'عند الاستلام، وأي رسوم تخزين. رسوم التخليص والجمرك وضريبة القيمة المضافة لكل '
             'دولة مشمولة.'),
            ('لماذا تهم أبعاد الكرتون لشحنة خفيفة؟',
             'تُحتسب خطوط الشحن الجوي بالوزن الحجمي — الطول × العرض × الارتفاع ÷ 6000 — عندما '
             'يتجاوز الوزن الفعلي. شحنة وسائد وزنها 2 كغ قد تُحتسب كأنها أثقل بكثير، وهذا أكثر '
             'ما يُفاجئ المستوردين لأول مرة.'),
            ('هل يمكنني مشاركة هذه الحسابة مع فريقي أو مع SourceToGulf؟',
             'نعم — كل حسابية تكتب مدخلاتها في عنوان الصفحة. استخدم «انسخ رابط المشاركة» '
             'ويرى من يفتح الرابط التقدير نفسه؛ ويمكنك أيضاً إرساله إلينا مباشرة على واتساب.'),
        ],
        'cta_h': 'حوّل التقدير إلى عرض سعر',
        'cta_p': 'أرسل لنا المنتج — صورة أو رابط أو مواصفة — ونعيد إليك عرض سعر نهائياً مكتوباً '
                 'يشمل التحقق من المورد وفحص الجودة والتغليف. أول طلب توريد مجاني.',
    },
}

WA_NUMBER = '971585854194'

# ---------------------------------------------------------------------------
# 页面专属 CSS（第二个 <style> 块，sync 不覆盖）
# ---------------------------------------------------------------------------
PAGE_CSS = """<style>
.calc-wrap{max-width:1060px;margin:0 auto;padding:0 20px}
.calc-hero{text-align:center;padding:46px 0 30px}
.calc-hero .belt-kicker{display:inline-block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8A6D2A;background:#F3EDDD;border-radius:20px;padding:5px 14px}
.calc-hero h1{font-size:clamp(28px,4.6vw,42px);color:#17201D;margin:14px 0 10px;line-height:1.15}
.calc-hero p{max-width:740px;margin:0 auto;font-size:15.5px;line-height:1.7;color:#3D4744}
.calc-grid{display:grid;grid-template-columns:1.05fr .95fr;gap:22px;align-items:start;margin:26px 0}
.calc-card{background:#fff;border:1px solid #E7E1D4;border-radius:14px;padding:22px}
.calc-card h2{font-size:17px;color:#17201D;margin:0 0 14px}
.fld{margin-bottom:13px}
.fld label{display:block;font-size:12.5px;font-weight:700;color:#3D4744;margin-bottom:5px;letter-spacing:.02em}
.fld input,.fld select{width:100%;box-sizing:border-box;border:1px solid #D8D2C2;border-radius:9px;padding:10px 12px;font-size:15px;color:#17201D;background:#FBFAF5}
.fld input:focus,.fld select:focus{outline:2px solid #0B2B4D;outline-offset:1px}
.dims{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px}
.btnrow{display:flex;flex-direction:column;gap:9px;margin-top:16px}
.btn-main{display:block;text-align:center;background:#0B2B4D;color:#fff;font-weight:700;font-size:15px;border:none;border-radius:10px;padding:13px 16px;cursor:pointer}
.btn-sub{display:block;text-align:center;background:#F3EDDD;color:#5A4A1E;font-weight:700;font-size:14px;border:1px solid #E3D9BC;border-radius:10px;padding:11px 16px;cursor:pointer;text-decoration:none}
.btn-wa{display:block;text-align:center;background:#1FA855;color:#fff;font-weight:700;font-size:14px;border:none;border-radius:10px;padding:11px 16px;cursor:pointer;text-decoration:none}
.btn-sub:hover{filter:brightness(.97)}
.res-box{background:#FBFAF5;border:1px solid #E7E1D4;border-radius:12px;padding:16px}
.res-row{display:flex;justify-content:space-between;gap:12px;padding:7px 0;border-bottom:1px dashed #E7E1D4;font-size:14.5px;color:#17201D}
.res-row span{color:#5F6661}
.res-row b{white-space:nowrap}
.res-total{display:flex;justify-content:space-between;align-items:baseline;padding-top:12px;margin-top:4px}
.res-total b{font-size:26px;color:#0B2B4D}
.res-aed{font-size:13px;color:#8A6D2A;font-weight:600}
.res-note{font-size:12.5px;color:#5F6661;line-height:1.6;margin-top:10px}
.vol-note{font-size:12.5px;color:#5F6661;line-height:1.6;margin-top:10px;border-top:1px dashed #E7E1D4;padding-top:10px}
.warn{display:none;background:#FBEFDC;border:1px solid #E3C88F;color:#7A5A12;border-radius:9px;padding:9px 12px;font-size:13.5px;margin-top:10px}
.rate-tbl{width:100%;border-collapse:collapse;margin:14px 0 6px;font-size:14px}
.rate-tbl th{background:#0B2B4D;color:#fff;text-align:left;padding:9px 12px;font-size:12.5px;letter-spacing:.03em}
.rate-tbl td{border-bottom:1px solid #E7E1D4;padding:9px 12px;color:#17201D}
.rate-tbl tr:nth-child(even) td{background:#FBFAF5}
.tbl-note{font-size:12.5px;color:#5F6661;line-height:1.6;margin-top:8px}
.sec-pad{padding:30px 0}
.sec-pad h2{font-size:clamp(20px,3vw,26px);color:#17201D;margin:0 0 6px}
.tax-list{margin:14px 0 0;padding:0;list-style:none}
.tax-list li{background:#fff;border:1px solid #E7E1D4;border-radius:10px;padding:12px 16px;margin-bottom:9px;font-size:14.5px;line-height:1.65;color:#17201D}
.tax-list b{color:#0B2B4D}
.check-list{margin:14px 0 0;padding:0;list-style:none}
.check-list li{padding:7px 0 7px 26px;position:relative;font-size:14.5px;line-height:1.6;color:#17201D}
.check-list li:before{content:'\\2713';position:absolute;left:4px;color:#1FA855;font-weight:800}
.oman{background:#FBEFDC;border:1px solid #E3C88F;border-radius:10px;padding:11px 15px;font-size:13.5px;color:#7A5A12;margin-top:12px}
.faq-item{background:#fff;border:1px solid #E7E1D4;border-radius:10px;padding:13px 16px;margin-bottom:9px}
.faq-item h3{font-size:15px;color:#17201D;margin:0 0 5px}
.faq-item p{font-size:14px;line-height:1.65;color:#3D4744;margin:0}
.cta-band{background:#0B2B4D;border-radius:16px;padding:34px 28px;text-align:center;color:#fff;margin:26px 0 40px}
.cta-band h2{color:#fff;font-size:clamp(20px,3vw,26px);margin:0 0 8px}
.cta-band p{max-width:640px;margin:0 auto 16px;font-size:15px;line-height:1.7;color:#D7E0EA}
.cta-band a{display:inline-block;background:#fff;color:#0B2B4D;font-weight:700;border-radius:10px;padding:12px 26px;text-decoration:none}
.toast{position:fixed;left:50%;bottom:26px;transform:translateX(-50%) translateY(80px);background:#17201D;color:#fff;font-size:14px;border-radius:24px;padding:10px 22px;opacity:0;transition:all .3s;z-index:99}
.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
@media(max-width:860px){.calc-grid{grid-template-columns:1fr}}
</style>"""

LANG_SCRIPT_EN = """<script>
window.addEventListener('load',function(){
  try{localStorage.setItem('stg-lang','en');}catch(err){}
  window.lang='en';
  if(typeof applyLang==='function'){applyLang();}
  document.documentElement.lang='en';document.documentElement.dir='ltr';
  document.querySelectorAll('.lang-btn').forEach(function(b){b.textContent='العربية';});
  window.toggleLang=function(){window.location.href='__AR__';};
});
</script>"""

LANG_SCRIPT_AR = """<script>
window.addEventListener('load',function(){
  try{localStorage.setItem('stg-lang','ar');}catch(err){}
  window.lang='ar';
  if(typeof applyLang==='function'){applyLang();}
  document.documentElement.lang='ar';document.documentElement.dir='rtl';
  document.querySelectorAll('.lang-btn').forEach(function(b){b.textContent='English';});
  window.toggleLang=function(){window.location.href='__EN__';};
});
</script>"""


def js_constants(lang):
    """把费率/税费/文案注入浏览器端 JS（与 SSR 表格同一常量源）。"""
    t = L[lang]
    rates_js = {k: {'rate': v['rate'], 'fuel': v['fuel'], 'hnd': v['hnd'], 'rate2': v['rate2']}
                for k, v in RATES.items()}
    tax_js = {k: {kk: vv for kk, vv in v.items() if not isinstance(vv, str)}
              for k, v in TAX.items()}
    names_js = {k: v[lang] for k, v in RATES.items()}
    strings = {
        'charge': t['r_charge'], 'freight': t['r_freight'], 'fee': t['r_fee'],
        'duty': t['r_duty'], 'vat': t['r_vat'], 'goods': t['r_goods'],
        'total': t['r_total'], 'aed': t['r_aed'], 'kg': 'kg',
        'warn': t['vol_note'],
    }
    return ('window.FC={RATES:%s,TAX:%s,NAMES:%s,MARKUP:%s,FX:%s,AED:%s,WA:"%s",STR:%s};'
            % (js_dumps(rates_js), js_dumps(tax_js), js_dumps(names_js),
               MARKUP, FX_CNY_PER_USD, AED_PER_USD, WA_NUMBER, js_dumps(strings)))


def js_dumps(obj):
    import json
    return json.dumps(obj, ensure_ascii=False)


def body_html(lang):
    t = L[lang]
    p = []
    rtl = 'dir="rtl" ' if lang == 'ar' else ''
    p.append('<div class="calc-wrap">')
    p.append('<div class="calc-hero"><span class="belt-kicker">%s</span>'
             '<h1>%s</h1><p>%s</p></div>' % (esc(t['kicker']), esc(t['h1']), esc(t['sub'])))

    # 表单 + 结果（模板一次性生成，__占位__ 替换，避免 %s 顺序错乱）
    opts = ''.join('<option value="%s">%s</option>' % (k, esc(v[lang])) for k, v in RATES.items())
    tpl = """<div class="calc-grid">
<div class="calc-card"><h2>__H2FORM__</h2>
<div class="fld"><label for="fc-v">__V__</label><input id="fc-v" type="number" min="1" step="1" value="100" inputmode="decimal"></div>
<div class="fld"><label for="fc-w">__W__</label><input id="fc-w" type="number" min="0.1" max="30" step="0.1" value="1" inputmode="decimal"></div>
<div class="fld"><label>__DIMS__</label><div class="dims"><input id="fc-l" type="number" min="0" step="1" placeholder="L" aria-label="length cm"><input id="fc-wd" type="number" min="0" step="1" placeholder="W" aria-label="width cm"><input id="fc-h" type="number" min="0" step="1" placeholder="H" aria-label="height cm"></div></div>
<div class="fld"><label for="fc-d">__DEST__</label><select id="fc-d">__OPTS__</select></div>
<div class="btnrow"><button class="btn-main" id="fc-go" type="button">__GO__</button><button class="btn-sub" id="fc-copy" type="button">__COPY__</button><a class="btn-wa" id="fc-wa" href="#" target="_blank" rel="noopener">__WA__</a></div>
</div>
<div class="calc-card"><h2>__H2RES__</h2><div class="res-box">
<div class="res-row"><span>__CHG__</span><b id="fr-chg">&ndash;</b></div>
<div class="res-row"><span>__GOODS__</span><b id="fr-goods">&ndash;</b></div>
<div class="res-row"><span>__FREIGHT__</span><b id="fr-freight">&ndash;</b></div>
<div class="res-row"><span>__FEE__</span><b id="fr-fee">&ndash;</b></div>
<div class="res-row"><span>__DUTY__</span><b id="fr-duty">&ndash;</b></div>
<div class="res-row"><span>__VAT__</span><b id="fr-vat">&ndash;</b></div>
<div class="res-total"><span>__TOTAL__</span><div><b id="fr-total">&ndash;</b><div class="res-aed" id="fr-aed"></div></div></div>
<div class="warn" id="fr-warn"></div><div class="res-note">__EST__</div></div>
<div class="vol-note">__VOL__</div></div></div>"""
    form_html = (tpl
                 .replace('__H2FORM__', esc(t['btn_calc']))
                 .replace('__V__', esc(t['lbl_value']))
                 .replace('__W__', esc(t['lbl_weight']))
                 .replace('__DIMS__', esc(t['lbl_dims']))
                 .replace('__DEST__', esc(t['lbl_dest']))
                 .replace('__OPTS__', opts)
                 .replace('__GO__', esc(t['btn_calc']))
                 .replace('__COPY__', esc(t['btn_copy']))
                 .replace('__WA__', esc(t['btn_wa']))
                 .replace('__H2RES__', esc(t['result_title']))
                 .replace('__CHG__', esc(t['r_charge']))
                 .replace('__GOODS__', esc(t['r_goods']))
                 .replace('__FREIGHT__', esc(t['r_freight']))
                 .replace('__FEE__', esc(t['r_fee']))
                 .replace('__DUTY__', esc(t['r_duty']))
                 .replace('__VAT__', esc(t['r_vat']))
                 .replace('__TOTAL__', esc(t['r_total']))
                 .replace('__EST__', esc(t['est_note']))
                 .replace('__VOL__', esc(t['vol_note'])))
    p.append(form_html)

    # SSR 费率表（USD，含燃油与对外口径）
    rows = []
    for k, v in RATES.items():
        perkg = (v['rate'] + v['fuel']) * MARKUP / FX_CNY_PER_USD
        perpc = v['hnd'] * MARKUP / FX_CNY_PER_USD
        rows.append('<tr><td>%s</td><td>$%s</td><td>$%s</td><td>4&ndash;9 days</td></tr>'
                    % (esc(v[lang]), usd(perkg), usd(perpc)))
    p.append('<div class="sec-pad"><h2>%s</h2>'
             '<table class="rate-tbl"><thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead>'
             '<tbody>%s</tbody></table>'
             '<p class="tbl-note">%s</p></div>'
             % (esc(t['table_rates_h']), esc(t['th_dest']), esc(t['th_kg']),
                esc(t['th_hnd']), esc(t['th_time']), ''.join(rows), esc(t['note_hnd'])))

    # SSR 税费规则表
    items = ''.join('<li><b>%s.</b> %s</li>' % (esc(a), esc(b)) for a, b in t['tax_rows'])
    p.append('<div class="sec-pad"><h2>%s</h2><ul class="tax-list">%s</ul>%s</div>'
             % (esc(t['table_tax_h']), items,
                ('<div class="oman">%s</div>' % esc(t['oman_note'])) if OMAN_NOTE else ''))

    # 渠道限制
    checks = ''.join('<li>%s</li>' % esc(x) for x in t['restrict'])
    p.append('<div class="sec-pad"><h2>%s</h2><ul class="check-list">%s</ul></div>'
             % (esc(t['restrict_h']), checks))

    # 可见 FAQ（与 JSON-LD 同源）
    faqs = ''.join('<div class="faq-item"><h3>%s</h3><p>%s</p></div>' % (esc(q), esc(a))
                   for q, a in t['faq'])
    p.append('<div class="sec-pad"><h2>%s</h2>%s</div>' % (esc(t['faq_h']), faqs))

    # CTA
    p.append('<div class="cta-band"><h2>%s</h2><p>%s</p>'
             '<a href="%s">%s</a></div></div>'
             % (esc(t['cta_h']), esc(t['cta_p']),
                BASE + '/services/product-sourcing-china.html',
                esc('See how sourcing works' if lang == 'en' else 'كيف يعمل التوريد')))

    # 浏览器端计算脚本（常量与 SSR 同源注入）
    p.append('<script>%s</script>' % js_constants(lang))
    p.append('''<script>
(function(){
  var $=function(id){return document.getElementById(id);};
  var v=$('fc-v'),w=$('fc-w'),l=$('fc-l'),wd=$('fc-wd'),h=$('fc-h'),d=$('fc-d');
  function num(el){var x=parseFloat(el.value);return isFinite(x)&&x>0?x:0;}
  function chargeable(){
    var wt=num(w); if(wt<=0){return 0;}
    var vol=0;
    if(num(l)>0&&num(wd)>0&&num(h)>0){vol=num(l)*num(wd)*num(h)/6000;}
    var c=Math.max(wt,vol);
    c=Math.ceil(c*10)/10;
    return Math.min(c,30);
  }
  function compute(){
    var val=num(v),dest=d.value,wt=num(w);
    var warnEl=$('fr-warn');
    if(val<=0||wt<=0){warnEl.style.display='block';warnEl.textContent=FC.STR.warn;return;}
    var chg=chargeable();
    var r=FC.RATES[dest];
    var rate=chg<=20?r.rate:r.rate2;
    var freightCny=(rate+r.fuel)*chg+r.hnd;
    var freight=freightCny*FC.MARKUP/FC.FX;
    var t=FC.TAX[dest],fee=0,duty=0,vat=0;
    if(t.fee_pct){fee=Math.max(t.fee_min,Math.min(t.fee_max,val*t.fee_pct));}
    else if(t.fee){fee=t.fee;}
    if(t.fee_free&&val<=t.fee_free){fee=0;}
    if(t.fee_above&&val<=t.fee_above){fee=0;}
    if(val>t.duty_min){duty=val*t.duty;}
    if(t.vat>0){vat=(t.vat_free&&val<=t.vat_free)?0:t.vat*(val+fee+duty);}
    var total=val+freight+fee+duty+vat;
    $('fr-chg').textContent=chg.toFixed(1)+' '+FC.STR.kg;
    $('fr-goods').textContent='$'+val.toFixed(2);
    $('fr-freight').textContent='$'+freight.toFixed(2);
    $('fr-fee').textContent='$'+fee.toFixed(2);
    $('fr-duty').textContent='$'+duty.toFixed(2);
    $('fr-vat').textContent='$'+vat.toFixed(2);
    $('fr-total').textContent='$'+total.toFixed(2);
    $('fr-aed').textContent=FC.STR.aed+' AED '+Math.round(total*FC.AED).toLocaleString('en-US');
    var warn='';
    if(num(w)>30){warn=FC.STR.warn;}
    if(warn){warnEl.style.display='block';warnEl.textContent=warn;}else{warnEl.style.display='none';}
    syncUrl(val,wt,dest);
    syncWa(val,chg,freight,fee,duty,vat,total,dest);
  }
  function syncUrl(val,wt,dest){
    var q=new URLSearchParams();
    q.set('v',val);q.set('w',wt);q.set('to',dest);
    if(num(l)>0&&num(wd)>0&&num(h)>0){q.set('d',num(l)+'x'+num(wd)+'x'+num(h));}
    var u=location.pathname+'?'+q.toString();
    try{history.replaceState(null,'',u);}catch(e){}
  }
  function syncWa(val,chg,freight,fee,duty,vat,total,dest){
    var txt='Landed cost estimate ('+FC.NAMES[dest]+'): goods $'+val.toFixed(2)+
      ', chargeable '+chg.toFixed(1)+' kg, freight $'+freight.toFixed(2)+
      ', fees $'+fee.toFixed(2)+', duty $'+duty.toFixed(2)+', VAT $'+vat.toFixed(2)+
      ' - total $'+total.toFixed(2)+'. Please quote this for me. '+location.href;
    $('fc-wa').href='https://wa.me/'+FC.WA+'?text='+encodeURIComponent(txt);
  }
  function toast(msg){
    var el=document.createElement('div');el.className='toast';el.textContent=msg;
    document.body.appendChild(el);
    setTimeout(function(){el.classList.add('show');},10);
    setTimeout(function(){el.classList.remove('show');},2200);
    setTimeout(function(){el.remove();},2600);
  }
  $('fc-copy').addEventListener('click',function(){
    var u=location.origin+location.pathname+location.search;
    function done(){toast('FC_COPIED');}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(u).then(done,function(){prompt('Copy:',u);});}
    else{prompt('Copy:',u);}
  });
  ['fc-go'].forEach(function(id){$(id).addEventListener('click',compute);});
  [v,w,l,wd,h].forEach(function(el){el.addEventListener('input',function(){if(num(v)>0&&num(w)>0){compute();}});});
  d.addEventListener('change',function(){if(num(v)>0&&num(w)>0){compute();}});
  // 从 URL 恢复输入（分享链接）
  try{
    var q=new URLSearchParams(location.search);
    if(q.get('v')){v.value=q.get('v');}
    if(q.get('w')){w.value=q.get('w');}
    if(q.get('to')&&FC.RATES[q.get('to')]){d.value=q.get('to');}
    if(q.get('d')){var dd=q.get('d').split('x');if(dd.length===3){l.value=dd[0];wd.value=dd[1];h.value=dd[2];}}
  }catch(e){}
  compute();
});
</script>''')
    p.append('<script>document.getElementById("fc-copy").dataset.msg="1";'
             'window.FC_COPIED_TEXT="' + ('Link copied' if lang == 'en' else 'تم نسخ الرابط') + '";</script>')
    # toast 文案替换
    return '\n'.join(p)


def faq_jsonld(lang):
    import json
    t = L[lang]
    return json.dumps({
        '@context': 'https://schema.org',
        '@type': 'FAQPage',
        'mainEntity': [{'@type': 'Question', 'name': q,
                        'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                       for q, a in t['faq']],
    }, ensure_ascii=False)


def webapp_jsonld(lang):
    import json
    t = L[lang]
    return json.dumps({
        '@context': 'https://schema.org',
        '@type': 'WebApplication',
        'name': t['h1'],
        'url': EN_URL if lang == 'en' else AR_URL,
        'applicationCategory': 'FinanceApplication',
        'operatingSystem': 'Web',
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'},
        'publisher': {'@type': 'Organization', 'name': 'SourceToGulf', 'url': BASE},
        'inLanguage': 'ar' if lang == 'ar' else 'en',
    }, ensure_ascii=False)


def main():
    os.makedirs(os.path.dirname(OUT_AR), exist_ok=True)
    for lang, out in (('en', OUT_EN), ('ar', OUT_AR)):
        t = L[lang]
        canonical = EN_URL if lang == 'en' else AR_URL
        html = page_shell(
            t['title'], t['desc'], canonical,
            body_html(lang),
            json_ld=faq_jsonld(lang) + '\n' + webapp_jsonld(lang),
            extra_head=PAGE_CSS + (LANG_SCRIPT_EN.replace('__AR__', AR_URL) if lang == 'en'
                                   else LANG_SCRIPT_AR.replace('__EN__', EN_URL)),
            alt_ar=AR_URL if lang == 'en' else None,
        )
        if lang == 'ar':
            html = html.replace('<html lang="en" dir="ltr">', '<html lang="ar" dir="rtl">', 1)
            # AR 页 hreflang：en/x-default 指向英文页
            html = html.replace('<link rel="alternate" hreflang="en" href="%s" />' % AR_URL,
                                '<link rel="alternate" hreflang="en" href="%s" />' % EN_URL, 1)
            html = html.replace('<link rel="alternate" hreflang="x-default" href="%s" />' % AR_URL,
                                '<link rel="alternate" hreflang="x-default" href="%s" />' % EN_URL, 1)
        # 复制成功 toast 文案（JS 里 FC_COPIED 占位 → 文案）
        html = html.replace("'FC_COPIED'", "'" + (t['btn_copy'] + ' ✓' if lang == 'en'
                                                  else 'تم نسخ الرابط ✓') + "'")
        html = html.replace('"FC_COPIED"', '"' + (t['btn_copy'] + ' ✓' if lang == 'en'
                                                  else 'تم نسخ الرابط ✓') + '"')
        with open(out, 'w', encoding='utf-8') as f:
            f.write(html)
        print('OK', out, len(html))


if __name__ == '__main__':
    main()
