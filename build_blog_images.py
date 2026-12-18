# -*- coding: utf-8 -*-
"""
build_blog_images.py — 把站内自有实拍图库配到内容页（幂等后处理器）

背景（2026-12-02）：博客 24 篇正文 0 图、计算器 0 正文图，而 images/ 里有 200+ 张
自有实拍没用起来。红线：只用自有实拍，不抓网图、不用 AI 伪实拍。

职责：
  1. 对 MAP 里登记的博客页：在 hero 段后注入图条（全内联样式，不动全局 CSS，
     不依赖 sync；data-en/data-ar 双语说明随语言切换）
  2. 对所有 MAP 页 + 计算器：把 og:image / twitter:image 从默认图换成贴题实拍
  3. 新博客页（每日自动化产出）不在 MAP 时按 slug 关键词回退到主题桶，保证自动配图
自检：图片文件必须存在、说明无 U+FFFD/红线词；失败 exit 1。
用法: python3 build_blog_images.py（在 deploy.sh BUILDERS 中排在页面生成器之后）
"""
import os, re, sys, html

APP = os.path.dirname(os.path.abspath(__file__))
BASE = 'https://sourcetogulf.com'
ERRORS = []

# ---- 图库登记：key → (路径, EN 说明, AR 说明) ----
IMG = {
    'cartons':     ('images/cartons-shipping-marks.jpg', 'Shipping cartons marked and staged before loading', 'كراتون شحن معلّمة ومجهزة قبل التحميل'),
    'container':   ('images/container-inventory.jpg', 'Container loading and inventory check', 'تحميل الحاوية وجرد البضاعة'),
    'consol':      ('images/packing-consolidation.jpg', 'Consolidation packing before shipment', 'تغليف التجميع قبل الشحن'),
    'packing':     ('images/packing.jpg', 'Order packing line', 'خط تغليف الطلبات'),
    'labels':      ('images/packing-labels.jpg', 'Label application on packed goods', 'لصق الملصقات على البضاعة المغلّفة'),
    'blackboxes':  ('images/black-boxes-shipment.jpg', 'Packed shipment boxes ready for dispatch', 'صناديق شحن مغلفة جاهزة للإرسال'),
    'parcels':     ('images/parcels-daily-volume.jpg', 'Daily parcel volume before dispatch', 'حجم الطرود اليومي قبل الإرسال'),
    'warehouse':   ('images/logistics-warehouse.jpg', 'Warehouse staging area', 'منطقة تجهيز في المستودع'),
    'barcode':     ('images/barcode-scanning.jpg', 'Barcode scan verification at packing', 'تحقق بمسح الباركود عند التغليف'),
    'certs':       ('images/factory-certificates.jpg', 'Certificates on the factory wall', 'الشهادات على جدار المصنع'),
    'clientbox':   ('images/client-container.jpg', 'Client order loaded in container', 'طلب عميل محمّل في الحاوية'),
    'cutting':     ('images/apparel/apparel-cutting.jpg', 'Fabric cutting table, apparel workshop', 'طاولة قص الأقمشة في ورشة الملابس'),
    'sampletable': ('images/apparel/apparel-sampletable.jpg', 'Sample making table', 'طاولة تجهيز العينات'),
    'overlock':    ('images/apparel/apparel-overlock.jpg', 'Overlock stitching station', 'محطة خياطة الأوفرلوك'),
    'pressing':    ('images/apparel/apparel-pressing.jpg', 'Final pressing before packing', 'الكوي النهائي قبل التغليف'),
    'floor':       ('images/apparel/capacity-floor-1.jpg', 'Production floor capacity', 'طاقة خط الإنتاج'),
    'rack':        ('images/apparel/apparel-rack-showroom.jpg', 'Showroom rack of finished styles', 'رف عرض للموديلات الجاهزة'),
    'samplerack':  ('images/apparel/apparel-samples-rack.jpg', 'Sample rack for buyer selection', 'رف العينات لاختيار المشتري'),
    'swatches':    ('images/apparel/apparel-fabriccards.jpg', 'Fabric swatch cards', 'بطاقات عينات الأقمشة'),
    'floral':      ('images/apparel/apparel-garment-floral.jpg', 'Floral print garment detail', 'تفصيل قطعة بطبعة الزهور'),
    'fabricwall':  ('images/apparel/fabric-wall-1.jpg', 'Fabric wall selection', 'جدار اختيار الأقمشة'),
    'rings':       ('images/gold-rings-bowl.jpg', 'Gold-tone rings, bulk tray', 'خواتم بلون الذهب، صينية جملة'),
    'earrings':    ('images/earrings-display.jpg', 'Earrings on display stand', 'أقراط على حامل عرض'),
    'jeweltable':  ('images/jewelry-showroom-table.jpg', 'Jewelry showroom table', 'طاولة صالة عرض المجوهرات'),
    'lantern':     ('images/products/ramadan-lantern.jpg', 'Ramadan lanterns, bulk stock', 'فوانيس رمضان، مخزون جملة'),
    'ramlights':   ('images/products/ramadan-lights.jpg', 'Ramadan string lights', 'إضاءة رمضان الزينة'),
    'ramset':      ('images/products/ramadan-set-01.jpg', 'Ramadan gift set', 'طقم هدايا رمضان'),
    'livestream':  ('images/jaco-livestream.jpg', 'Live-selling session', 'جلسة بيع مباشر'),
    'labelprint':  ('images/label-printer.jpg', 'Label printing for private-label orders', 'طباعة الملصقات لطلبات العلامة الخاصة'),
    'printpress':  ('images/packaging/package-printing-press.jpg', 'Packaging printing press', 'مطبعة تغليف'),
    'ledmask':     ('images/products/led-mask.jpg', 'LED beauty mask, ready stock', 'قناع تجميل LED، مخزون جاهز'),
    'market':      ('images/market-variety.jpg', 'Wholesale market aisle', 'ممر سوق الجملة'),

    # ---- 麻将定制实拍（2026-12-02 从 ~/Desktop/mahjong 脱敏导入，见 prepare_mahjong_images.py）----
    # 只用于「定制/礼品/打样」类文章；不配到物流/服装/合规文章，避免图文不符。
    # 图注口径与 mahjong_data.py 一致：材料样片=参考样片，塑封=样品状态，不暗示现货或成品。
    'mj_swatches': ('images/mahjong/sample-material-swatches.jpg',
                    'Material reference chips for custom sampling',
                    'عيّنات مواد مرجعية لمرحلة أخذ العيّنات'),
    'mj_edges':    ('images/mahjong/sample-layered-edge-green.jpg',
                    'Layered edge construction on custom tile blanks',
                    'بنية حافة طبقية على فراغات أحجار مخصّصة'),
    'mj_faces':    ('images/mahjong/sample-faces-winter.jpg',
                    'Custom printed tile faces awaiting approval',
                    'أوجه أحجار مطبوعة مخصّصة بانتظار الاعتماد'),
    'mj_backs':    ('images/mahjong/sample-backs-blush-wrapped.jpg',
                    'Wrapped colour sample of custom tile backs',
                    'عيّنة لون مغلّفة لظهور أحجار مخصّصة'),
}

# ---- 每页配图（slug/文件名 → 图 key 列表，2-3 张）----
MAP = {
    'air-vs-sea-freight-china-gcc-small-buyer': ['cartons', 'container', 'consol'],
    'saber-2026-saudi-buyers-playbook': ['labels', 'barcode', 'certs'],
    'china-gcc-fta-lower-import-duty': ['container', 'cartons'],
    'china-gcc-fta-coo-certificate-of-origin-how-to-claim': ['certs', 'cartons', 'labels'],
    'arabic-labels-saudi-vs-uae': ['labelprint', 'labels', 'barcode'],
    'source-products-tiktok-shop-saudi-no-container': ['samplerack', 'parcels', 'livestream'],
    'skincare-private-label-china-to-saudi-uae': ['labelprint', 'printpress', 'ledmask'],
    'gulf-trends-2026-china-sourcing': ['rings', 'earrings', 'jeweltable'],
    'sample-to-container-delivery-journey': ['packing', 'container', 'clientbox'],
    'small-batch-clothing-custom-china-gulf-2026': ['cutting', 'sampletable', 'overlock'],
    'what-fast-fashion-grade-factory-means-small-gulf-orders': ['floor', 'pressing', 'rack'],
    'why-china-dropshipping-gcc-doesnt-work': ['parcels', 'warehouse', 'blackboxes'],
    'ramadan-2027-china-sourcing-calendar': ['lantern', 'ramlights', 'ramset'],
    'sourcing-agent-cost-gulf-2026': ['labels', 'barcode', 'consol'],
    'sample-fee-before-you-pay-7-checks': ['sampletable', 'samplerack', 'swatches'],
    'how-to-start-sleepwear-brand-gulf-china-2026': ['swatches', 'floral', 'fabricwall'],
    'landed-cost-china-to-gulf-explained': ['cartons', 'warehouse', 'consol'],
    'how-to-find-a-reliable-sourcing-agent-in-china': ['market', 'packing', 'container'],
    'sourcing-for-livestream-sellers-gulf': ['livestream', 'samplerack', 'parcels'],
}

# ---- 新页回退（每日自动化产物按 slug 关键词自动配图）----
FALLBACK = [
    (['saber', 'saudi', 'certificat', 'compliance', 'ecas', 'label'], ['labels', 'barcode', 'certs']),
    (['sea', 'freight', 'shipping', 'landed', 'customs', 'duty', 'vat', 'container'], ['cartons', 'container', 'consol']),
    (['clothing', 'sleepwear', 'apparel', 'fashion', 'abaya', 'modest', 'garment'], ['cutting', 'sampletable', 'rack']),
    (['jewelry', 'jewellery', 'ring', 'earring', 'accessor'], ['rings', 'earrings', 'jeweltable']),
    (['ramadan', 'eid', 'white-friday', 'seasonal', 'calendar'], ['lantern', 'ramlights', 'ramset']),
    (['skincare', 'beauty', 'cosmetic', 'packaging', 'private-label'], ['labelprint', 'printpress', 'packing']),
    (['tiktok', 'livestream', 'influencer', 'social'], ['livestream', 'samplerack', 'parcels']),
    (['robot', 'cleaning', 'drone', 'equipment', 'b2b'], ['warehouse', 'barcode', 'cartons']),
    # 麻将/定制礼品/打样类文章 → 麻将定制实拍（关键词刻意收窄，避免误配到物流/服装文章）
    (['mahjong', 'mah-jongg', 'tile-set', 'custom-gift', 'corporate-gifting',
      'sampling', 'prototype', 'rule-card', 'board-game'],
     ['mj_swatches', 'mj_edges', 'mj_faces']),
]
DEFAULT_SET = ['cartons', 'packing', 'consol']

# 只换 og:image、不注入正文的页面。
# 2026-12-02：麻将 hub + 5 子页（英阿共 12 页）也纳入，社交分享图从默认品牌图换成实拍；
# 这些页由 build_mahjong.py 生成，此处只幂等替换 og/twitter meta，不碰第一个 <style>，无 sync 风险。
OG_ONLY = {
    'gulf-landed-cost-calculator.html': ['cartons', 'warehouse'],
    'mahjong.html':                     ['mj_faces', 'mj_backs'],
    'mahjong/custom-mahjong-sets.html': ['mj_swatches', 'mj_edges'],
    'mahjong/en-arabic-rule-cards.html': ['mj_faces', 'mj_backs'],
    'mahjong/corporate-gifting.html':  ['mj_backs', 'mj_faces'],
    'mahjong/buying-guide.html':       ['mj_edges', 'mj_swatches'],
    'mahjong/compliance-gcc.html':     ['mj_faces', 'mj_edges'],
    'ar/mahjong.html':                     ['mj_faces', 'mj_backs'],
    'ar/mahjong/custom-mahjong-sets.html': ['mj_swatches', 'mj_edges'],
    'ar/mahjong/en-arabic-rule-cards.html': ['mj_faces', 'mj_backs'],
    'ar/mahjong/corporate-gifting.html':  ['mj_backs', 'mj_faces'],
    'ar/mahjong/buying-guide.html':       ['mj_edges', 'mj_swatches'],
    'ar/mahjong/compliance-gcc.html':     ['mj_faces', 'mj_edges'],
}

M_S = '<!-- PHOTOS:START -->'
M_E = '<!-- PHOTOS:END -->'
REDLINE = ['海神', '海鲸', 'HiGuard', '虎鲸', '海扫', '海巡', '中海物业', '武警', '费舍尔', '蚌埠', '合联']


def strip_html(keys):
    e = html.escape
    figs = []
    for k in keys:
        path, en, ar = IMG[k]
        full = os.path.join(APP, path)
        if not os.path.exists(full):
            ERRORS.append('图不存在: %s' % path)
            continue
        figs.append(
            '<figure style="margin:0">'
            '<img src="/%s" alt="%s" loading="lazy" '
            'style="width:100%%;border-radius:12px;border:1px solid #e6e9ef;aspect-ratio:4/3;object-fit:cover">'
            '<figcaption data-en="%s" data-ar="%s" style="font-size:13px;color:#5a6b75;margin-top:8px">%s</figcaption>'
            '</figure>' % (path, e(en, quote=True), e(en, quote=True), e(ar, quote=True), e(en)))
    block = ('<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));'
             'gap:14px;margin:8px 0 4px">' + ''.join(figs) + '</div>')
    return M_S + '\n' + block + '\n' + M_E


def fallback_keys(slug):
    low = slug.lower()
    for kws, keys in FALLBACK:
        if any(k in low for k in kws):
            return keys
    return DEFAULT_SET


def process(path, keys, do_inject, do_og=True):
    full = os.path.join(APP, path)
    if not os.path.exists(full):
        ERRORS.append('页面不存在: %s' % path)
        return
    h = open(full, encoding='utf-8').read()
    changed = False

    if do_inject and keys:
        block = strip_html(keys)
        s, e2 = h.find(M_S), h.find(M_E)
        if 0 <= s < e2:
            h = h[:s] + block + h[e2 + len(M_E):]
            changed = True
        else:
            m = re.search(r'<section class="[^"]*hero-sec[^"]*">[\s\S]*?</section>', h)
            if m:
                i = m.end()
                h = h[:i] + '\n<section class="sec" style="padding-top:4px"><div class="wrap">' \
                    + block + '</div></section>\n' + h[i:]
                changed = True
            else:
                # 无 hero-sec（如手工静态页）→ 跳过正文注入，仅 og:image
                do_inject = False
                print('  (skip inject, no hero-sec: %s)' % path)

    # og:image / twitter:image → 第一张贴题实拍（幂等重写）
    if keys and do_og:
        og = BASE + '/' + IMG[keys[0]][0]
        h2 = re.sub(r'(<meta property="og:image" content=")[^"]*(")',
                    r'\g<1>' + og + r'\g<2>', h)
        h2 = re.sub(r'(<meta name="twitter:image" content=")[^"]*(")',
                    r'\g<1>' + og + r'\g<2>', h2)
        if h2 != h:
            changed = True
        h = h2

    if changed:
        if '\ufffd' in h:
            ERRORS.append('%s: 注入后出现 U+FFFD' % path)
            return
        low = h.lower()
        for w in REDLINE:
            if w.lower() in low:
                ERRORS.append('%s: 红线词 %s' % (path, w))
                return
        with open(full, 'w', encoding='utf-8') as f:
            f.write(h)
        print('✓ %s%s' % (path, '（图条+%d 张，og:image）' % len(keys) if do_inject and keys else '（og:image）'))


def main():
    # MAP：blog/<slug>.html
    for slug, keys in MAP.items():
        process('blog/%s.html' % slug, keys, do_inject=True)
    # OG_ONLY（页面 → 图 key，只换 og:image / twitter:image）
    for p, keys in OG_ONLY.items():
        process(p, keys, do_inject=False)
    # 回退：blog/ 下不在 MAP 的生成页（每日自动化新增）
    import glob
    for f in sorted(glob.glob(os.path.join(APP, 'blog', '*.html'))):
        slug = os.path.basename(f)[:-5]
        if slug in MAP or slug == 'index':
            continue
        h = open(f, encoding='utf-8').read()
        if M_S in h:
            continue
        keys = fallback_keys(slug)
        process('blog/%s.html' % slug, keys, do_inject=True, do_og=False)

    if ERRORS:
        print('✗ 失败：')
        for m in ERRORS:
            print('   -', m)
        sys.exit(1)
    print('✓ build_blog_images 完成')


if __name__ == '__main__':
    main()
