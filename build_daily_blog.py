# -*- coding: utf-8 -*-
"""
build_daily_blog.py — 每日自动博客管线（供自动化调用，幂等）

设计（2026-12-02）：
  · 文章源 = blog_posts/*.py，每文件一个 POST 字典（EN+AR 全量，SSR 双语）
  · 产物：blog/<slug>.html（EN）+ ar/blog/<slug>.html（AR，走 build_arabic 的 page()）
  · 自动维护（marker 块重写，幂等）：
      - sitemap.xml   <!-- DAILY-BLOG:START/END -->
      - blog/index.html 卡片区（插在 <div class="wrap narrow"> 后，双语 data-en/data-ar）
      - llms.txt       ## Daily blog 区块
      - blog/daily-index.json（供 build_rss.py 自动并入 feed）
  · 自检（任何一项失败 exit 1，不产出半成品）：
      红线词 / U+FFFD / slug 格式 / FAQ 3-6 条 / WA 链接存在
  · 🔴 不碰 build_blog.py / build_arabic.py 的手工内容
用法: python3 build_daily_blog.py
"""
import os, re, json, glob, importlib.util, html, sys
from tpl_common import page_shell, author_jsonld
from build_arabic import page as ar_page, article_ld_ar

APP = os.path.dirname(os.path.abspath(__file__))
BASE = 'https://sourcetogulf.com'
POSTS_DIR = os.path.join(APP, 'blog_posts')

M_S = '<!-- DAILY-BLOG:START -->'
M_E = '<!-- DAILY-BLOG:END -->'
REDLINE = ['海神', '海鲸', 'HiGuard', 'higuard', '虎鲸', '海扫', '海巡',
           '中海物业', '武警', '费舍尔', '蚌埠', '合联', 'vnlin']
# 自称式 superlative 才算红线；"Best for" 这类功能性表头不误伤
UA_RED = re.compile(
    r'\bleading\b|#1\b|the\s+best\b|best\s+(quality|supplier|price|choice|agent|source|sourcing)',
    re.IGNORECASE)
AR_DIGITS = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
ERRORS = []


def err(msg):
    ERRORS.append(msg)


def load_posts():
    posts = []
    for path in sorted(glob.glob(os.path.join(POSTS_DIR, '*.py'))):
        if os.path.basename(path).startswith('_'):
            continue
        name = 'dailypost_' + os.path.basename(path)[:-3].replace('-', '_')
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        posts.append(mod.POST)
    posts.sort(key=lambda p: p['date'], reverse=True)
    return posts


def strip_tags(s):
    return re.sub(r'<[^>]+>', ' ', s)


def read_minutes(body_en):
    words = len(re.findall(r"[A-Za-z0-9']+", strip_tags(body_en)))
    return max(3, round(words / 180))


def ar_minutes(body_en):
    return str(read_minutes(body_en)).translate(AR_DIGITS)


def faq_block_en(faq):
    out = ['<section class="sec alt"><div class="wrap">',
           '<div class="sec-head center"><span class="kicker">FAQ</span><h2>Common Questions</h2>',
           '<p class="sub">Straight answers buyers ask before choosing a shipping mode.</p></div>',
           '<div class="qa-list">']
    for q, a in faq:
        out.append('<div class="qa"><h3>%s</h3><p>%s</p></div>' % (q, a))
    out.append('</div></div></section>')
    return '\n'.join(out)


def en_jsonld(p, canonical, minutes):
    a = author_jsonld()
    a.pop('knowsAbout', None)
    article = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": p['title_en'],
        "description": p['desc_en'],
        "author": a,
        "publisher": {"@type": "Organization", "name": "SourceToGulf", "url": BASE},
        "datePublished": p['date'],
        "dateModified": p['date'],
        "inLanguage": "en",
        "timeRequired": "PT%dM" % minutes,
        "mainEntityOfPage": {"@type": "WebPage", "@id": canonical},
    }
    faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in p['faq_en']
        ],
    }
    return json.dumps([article, faq], ensure_ascii=False, indent=2)


def validate(p):
    slug = p['slug']
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', slug):
        err('%s: slug 不符合格式' % slug)
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', p['date']):
        err('%s: date 不是 YYYY-MM-DD' % slug)
    if not (3 <= len(p['faq_en']) <= 6 and len(p['faq_en']) == len(p['faq_ar'])):
        err('%s: FAQ 条数不合规（3-6 且中阿等长）' % slug)
    for lang, body, faq in (('en', p['body_en'], p['faq_en']),
                            ('ar', p['body_ar'], p['faq_ar'])):
        text = body + ''.join(q + a for q, a in faq)
        for w in REDLINE:
            if w.lower() in text.lower():
                err('%s/%s: 红线词 %s' % (slug, lang, w))
        if UA_RED.search(strip_tags(text)):
            err('%s/%s: 命中 best/leading/#1' % (slug, lang))
        if '\ufffd' in text:
            err('%s/%s: 含 U+FFFD 乱码' % (slug, lang))
        if 'wa.me/971585854194' not in body:
            err('%s/%s: 缺 WA CTA 链接' % (slug, lang))
    for key in ('title_en', 'desc_en', 'title_ar', 'desc_ar', 'card_en',
                'card_ar', 'card_tag_en', 'card_tag_ar', 'card_desc_en',
                'card_desc_ar'):
        if not p.get(key):
            err('%s: 缺字段 %s' % (slug, key))


def gen_en(p):
    canonical = '%s/blog/%s.html' % (BASE, p['slug'])
    alt_ar = '%s/ar/blog/%s.html' % (BASE, p['slug'])
    minutes = read_minutes(p['body_en'])
    body = p['body_en'] + '\n' + faq_block_en(p['faq_en'])
    return page_shell(
        title=p['title_en'] + ' | SourceToGulf',
        description=p['desc_en'],
        canonical=canonical,
        body_inner=body,
        json_ld=en_jsonld(p, canonical, minutes),
        alt_ar=alt_ar,
    )


def gen_ar(p):
    canonical = '%s/ar/blog/%s.html' % (BASE, p['slug'])
    canonical_en = '%s/blog/%s.html' % (BASE, p['slug'])
    ld = article_ld_ar(p['title_ar'], p['desc_ar'], canonical, p['date'])
    return ar_page(p['title_ar'] + ' | SourceToGulf', p['desc_ar'],
                   canonical, canonical_en, p['body_ar'], p['faq_ar'],
                   extra_ld=ld)


def maintain(path, block, anchor=None, append=False):
    full = os.path.join(APP, path)
    if not os.path.exists(full):
        err('maintain: 文件不存在 %s' % path)
        return
    txt = open(full, encoding='utf-8').read()
    new_block = M_S + '\n' + block + '\n' + M_E
    s, e = txt.find(M_S), txt.find(M_E)
    if 0 <= s < e:
        txt = txt[:s] + new_block + txt[e + len(M_E):]
    elif anchor and anchor in txt:
        i = txt.index(anchor) + len(anchor)
        txt = txt[:i] + '\n' + new_block + txt[i:]
    elif append:
        txt = txt.rstrip('\n') + '\n\n' + new_block + '\n'
    else:
        err('maintain: %s 无 marker 且无锚点' % path)
        return
    with open(full, 'w', encoding='utf-8') as f:
        f.write(txt)


def main():
    posts = load_posts()
    if not posts:
        err('blog_posts/ 为空')
    for p in posts:
        validate(p)
    if ERRORS:
        print('✗ 自检失败，未产出任何文件：')
        for m in ERRORS:
            print('   -', m)
        sys.exit(1)

    for p in posts:
        en_html = gen_en(p)
        ar_html = gen_ar(p)
        for name, h in (('EN', en_html), ('AR', ar_html)):
            if '\ufffd' in h:
                err('%s %s: 输出含 U+FFFD' % (p['slug'], name))
            for w in REDLINE:
                if w.lower() in h.lower():
                    err('%s %s: 输出含红线词 %s' % (p['slug'], name, w))
        out_en = os.path.join(APP, 'blog', p['slug'] + '.html')
        out_ar = os.path.join(APP, 'ar', 'blog', p['slug'] + '.html')
        os.makedirs(os.path.dirname(out_ar), exist_ok=True)
        with open(out_en, 'w', encoding='utf-8') as f:
            f.write(en_html)
        with open(out_ar, 'w', encoding='utf-8') as f:
            f.write(ar_html)
        ar_chars = len(re.findall(r'[\u0600-\u06FF]',
                                  re.sub(r'<script[\s\S]*?</script>', '', ar_html)))
        print('✓ %s → blog/%s.html (%dB) + ar/blog/%s.html (%dB, %d 阿语字符)'
              % (p['date'], p['slug'], len(en_html), p['slug'], len(ar_html), ar_chars))

    # ---- sitemap.xml ----
    smap = []
    for p in posts:
        u = '%s/blog/%s.html' % (BASE, p['slug'])
        a = '%s/ar/blog/%s.html' % (BASE, p['slug'])
        smap.append('  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>' % (u, p['date']))
        smap.append('  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>' % (a, p['date']))
    maintain('sitemap.xml', '\n'.join(smap),
             anchor='<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">')

    # ---- blog/index.html 卡片区（新→旧）----
    cards = []
    for p in posts:
        m = read_minutes(p['body_en'])
        e = html.escape
        cards.append(
            '<div class="blog-card">\n'
            '  <div class="meta"><span data-en="%s" data-ar="%s">%s</span> · '
            '<span data-en="%s" data-ar="%s">%s</span> · '
            '<span dir="ltr">%s</span> · '
            '<span data-en="%d min read" data-ar="%s دقائق قراءة">%d min read</span></div>\n'
            '  <h2><a href="/blog/%s.html" data-en="%s" data-ar="%s">%s</a></h2>\n'
            '  <p data-en="%s" data-ar="%s">%s</p>\n'
            '</div>' % (
                e(p['card_tag_en'], quote=True), e(p['card_tag_ar'], quote=True), p['card_tag_en'],
                p['card_cat_en'], p['card_cat_ar'], p['card_cat_en'],
                p['date'],
                m, ar_minutes(p['body_en']), m,
                p['slug'],
                e(p['card_en'], quote=True), e(p['card_ar'], quote=True), p['card_en'],
                e(p['card_desc_en'], quote=True), e(p['card_desc_ar'], quote=True), p['card_desc_en'],
            ))
    maintain('blog/index.html', '\n\n'.join(cards),
             anchor='<section><div class="wrap narrow">')

    # ---- llms.txt ----
    lines = []
    for p in posts:
        lines.append('- %s — %s: %s/blog/%s.html (Arabic: %s/ar/blog/%s.html) — %s'
                     % (p['date'], p['title_en'], BASE, p['slug'], BASE,
                        p['slug'], p['desc_en']))
    maintain('llms.txt', '## Daily blog (English + Arabic SSR, auto-published)\n'
             + '\n'.join(lines), append=True)

    # ---- daily-index.json（build_rss.py 并入 feed）----
    idx = [{'path': 'blog/%s.html' % p['slug'], 'date': p['date'],
            'slug': p['slug']} for p in posts]
    with open(os.path.join(APP, 'blog', 'daily-index.json'), 'w',
              encoding='utf-8') as f:
        json.dump(idx, f, ensure_ascii=False, indent=1)

    if ERRORS:
        print('✗ 产出阶段发现错误：')
        for m in ERRORS:
            print('   -', m)
        sys.exit(1)
    print('✓ build_daily_blog 完成：%d 篇，sitemap/索引/llms/rss 索引已同步'
          % len(posts))


if __name__ == '__main__':
    main()
