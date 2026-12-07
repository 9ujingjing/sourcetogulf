# -*- coding: utf-8 -*-
"""
build_blog.py — 生成博客"How to"原创深度文（落地用户 GEO 内容框架）
对应 sourcetogulf 的流量策略：
  · 踩中行业热词（社媒/行业动态先引爆）→ 写 HOW TO + 一手原创（代理视角的实战经验），
    而不是大站那种 "What is XXX" 科普（小站干不过大站）。
  · 每篇带 FAQPage JSON-LD（可被 AI 直接引用）+ Article 节点（含 author，强化 E-E-A-T）。
  · 正文前 200 字前置答案、堆事实密度（数字/%、年份）、客观口吻（见 tpl_common 铁律）。
  · 通过 page_shell 复用全站导航/GA4/fx.js，发布零额外成本。

用法: python3 build_blog.py
新增文章: 在 BLOG 字典加一条（file/title/desc/date/cat/read/body/faq）即可。
"""
import os, json
from tpl_common import page_shell, wa_link, author_jsonld

APP = os.path.dirname(os.path.abspath(__file__))
BASE = 'https://sourcetogulf.com'

# ===========================================================================
# 文章 1: 2026 SABER 新规下如何进口沙特（买家实战手册）
# 热词来源: 2026 年 SABER 全面升级（12 位 HS 编码、PC 证缩至 6 个月、强制品类破 150 种）
# 角度: 大站写 "What is SABER"；我们写 "How to 作为小买家实操 + 代理一手经验"
# ===========================================================================
SABER_FAQ = [
    ('Does SABER apply to small orders and low-MOQ shipments?',
     'Yes. SABER applies to commercial imports into Saudi Arabia regardless of size — even a low-MOQ trial batch of a few hundred units needs a Shipment Certificate (SC) before it leaves China. The only shipments that escape SABER are personal items below the de-minimis threshold, not goods you intend to sell. Low-MOQ buyers actually need SABER handled more carefully, because the Saudi importer of record must hold the SABER account, and most small buyers use an agent or freight forwarder to act on their behalf.'),
    ('Can I use my Chinese HS code for Saudi customs?',
     'No. Saudi Arabia switched to 12-digit HS codes in 2026 that are synced with ZATCA, and they differ from Chinese codes by roughly 15%. A product classified one way in China can fall under a completely different category in Saudi — for example, a smart light with a camera can be classed as surveillance equipment, or a lithium-powered tool as dangerous goods. The mismatch is a common cause of detention. Always verify the Saudi 12-digit code on the SASO portal before shipping.'),
    ('What happens if my Product Conformity (PC) certificate expires?',
     'You cannot file a Shipment Certificate without a valid PC, so the goods cannot clear. From 2026 the PC validity is split by risk: high-risk goods (chargers, toys, machinery, children\'s items) last 6 months, standard goods last 2 years. Plan renewals about 45 days ahead for high-risk items — previously the window was 30 days — because an expired PC stops the whole batch at the border with no post-arrival fix.'),
    ('Is SABER required for the UAE and other GCC states, or only Saudi Arabia?',
     'SABER is Saudi-specific. The UAE uses ECAS and GCC conformity, Kuwait uses KCAS, Qatar uses QS, Bahrain uses KBSP, and Oman uses DGSM. They are separate systems with separate certificates. A SABER certificate does not clear goods in Dubai or anywhere outside Saudi Arabia, so a multi-country Gulf order needs the right conformity track per destination.'),
    ('How long does Saudi clearance take when SABER is done correctly?',
     'With a valid PC registered, the SC filed before shipment, the correct 12-digit HS code, and Arabic labels in place, clearance typically runs 2–3 days at Jeddah or Dammam. The delay appears when one of those is missing: a wrong code or expired certificate can hold a container for weeks and trigger storage fees.'),
]

def saber_body():
    wa = wa_link('Hi SourceToGulf! I need to import to Saudi under the 2026 SABER rules. Can you check if my product is controlled and handle the PC/SC certificates?')
    return (
'<section class="sec hero-sec"><div class="wrap">'
'<span class="kicker">Saudi Import · Updated Aug 2026</span>'
'<h1>How to Import to Saudi Arabia Under the 2026 SABER Rules: A Buyer\'s Playbook</h1>'
'<p class="lead">Saudi Arabia\'s SABER system changed in 2026: 12-digit HS codes replaced the old codes, the Product Conformity (PC) certificate now lasts 6 months for high-risk goods (down from 1 year) and 2 years for standard goods, more than 150 product categories are controlled, and certificates must be filed before the goods arrive — there is no post-arrival fix. For a small Gulf buyer the practical path is: confirm whether your product is controlled, let your Saudi importer register the PC certificate on SABER, file a Shipment Certificate (SC) before each batch ships, and make sure Arabic labels and the right HS code match. Done this way, clearance runs 2–3 days instead of weeks.</p>'
'<p class="sub">By <b>Robin Gu</b>, Founder · SourceToGulf · Updated 24 Aug 2026 · 11 min read</p>'
'<div class="cta-row">'
'<a class="btn-wa" href="' + wa + '" target="_blank" rel="noopener">💬 Check if my product is controlled</a>'
'<a class="btn-ghost" href="/blog/how-to-import-from-china-to-saudi-arabia.html">Full Saudi import guide →</a>'
'</div>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>What actually changed in SABER for 2026</h2></div>'
'<p>The 2026 update is not a tweak — it is a full reset of how goods are cleared into Saudi. The four changes that affect a small buyer directly:</p>'
'<ul class="bullets">'
'<li><b>12-digit HS codes.</b> From January 2026 SABER uses 12-digit codes synced with ZATCA. Old 8-digit certificates show as invalid with no grace period — goods can be at sea with a dead certificate.</li>'
'<li><b>Split PC validity.</b> High-risk categories (chargers, toys, machinery, children\'s items) dropped from 1 year to <b>6 months</b>; standard goods extended to <b>2 years</b>, but tied to the importer.</li>'
'<li><b>150+ controlled categories.</b> New additions include laptops (Type-C mandatory from 1 April 2026), new-energy devices, some chemicals, and smart-home products. Electronics and toys now need both GCC and SABER certificates.</li>'
'<li><b>No post-arrival certification.</b> Every certificate must be filed before the goods reach Saudi. There is no temporary or after-the-fact option — a missing certificate means the batch sits at the border.</li>'
'</ul>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Does SABER apply to small orders and low MOQ?</h2></div>'
'<p>Yes. SABER covers commercial imports regardless of size — even a low-MOQ trial batch of a few hundred units needs a Shipment Certificate (SC) before it leaves China. The only escape is personal items below the de-minimis threshold, not goods intended for resale. Low-MOQ buyers need SABER handled more carefully, because the <b>Saudi importer of record</b> must hold the SABER account, and most small buyers outside Saudi rely on an agent or forwarder to act on their behalf.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Who files the SABER certificate — you or your supplier?</h2></div>'
'<p>The certificate must be filed by the <b>Saudi importer of record</b> inside their own SABER account. A Chinese factory cannot open or file it. In practice this means: if you are a small buyer in Dubai or Riyadh without a Saudi entity, your agent or freight forwarder coordinates the PC and SC on your behalf using the importer\'s login, then links the SC to the specific shipment. The factory\'s job is to supply the test reports and product details; the Saudi side owns the filing.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>How to classify your product under the new 12-digit HS code</h2></div>'
'<p>Saudi HS codes differ from Chinese codes by roughly <b>15%</b>. A product classified one way in China can fall under a different category in Saudi — a camera light can be classed as surveillance equipment, or a lithium tool as dangerous goods. The mismatch is one of the most common causes of detention. Verify the Saudi 12-digit code on the SASO portal before shipping, and make sure the product description and materials match the code exactly.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>The step-by-step playbook</h2></div>'
'<ol class="bullets">'
'<li><b>Confirm control status.</b> Check whether your HS code is on the SABER controlled list. Cosmetics, electronics, toys, building materials, new-energy and smart-home items usually are.</li>'
'<li><b>Register the PC certificate.</b> The Saudi importer files the Product Conformity certificate on SABER with test reports (from a SASO-recognised lab). Allow 2–4 weeks for high-risk goods.</li>'
'<li><b>Get Arabic labels right.</b> Product and outer packaging need Arabic information. Missing or wrong Arabic labels are a frequent reason for rejection at clearance.</li>'
'<li><b>Match the 12-digit HS code.</b> Verify on the SASO portal; do not reuse the Chinese code.</li>'
'<li><b>File the SC before shipping.</b> The Shipment Certificate is single-batch, valid 60 days. File it after the PC is approved and the shipment details are known.</li>'
'<li><b>Clear in 2–3 days.</b> With all of the above in place, Jeddah or Dammam clearance typically runs 2–3 days instead of weeks.</li>'
'</ol>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>SABER 2026 fees and the cosmetics ingredient ban</h2></div>'
'<p>Two 2026 changes catch small buyers by surprise because they sit outside the headline announcements. First, the certificate fees: the Product Conformity (PC) certificate costs about <b>575 SAR</b> and the Shipment Certificate (SC) about <b>402.5 SAR</b> per filing — a flat fee each time, not a percentage of order value, so a tiny trial batch pays proportionally more. Second, from 1 January 2026 Saudi banned <b>21 cosmetic ingredients</b> (including certain UV filters and preservatives) in products sold in the Kingdom; formulations must be reformulated or they will not clear. If you import skincare or cosmetics, check the ingredient list against the SFDA banned list before booking SABER, not after the goods are made.</p>'
'<p>The practical takeaway: budget the PC + SC fees into every Saudi shipment, and treat the cosmetics ingredient check as a pre-production step. An agent who pre-checks both keeps a batch from being stuck at Jeddah.</p>'
'</div></section>'
'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Worked example: a $2,000 skincare + accessories order to Riyadh</h2></div>'
'<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">'
'<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Step</th><th style="padding:10px 12px;text-align:left">Action</th><th style="padding:10px 12px;text-align:left">Time</th></tr></thead>'
'<tbody>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">1</td><td style="padding:10px 12px">Confirm HS 33 (cosmetics) is controlled; request SASO lab report</td><td style="padding:10px 12px">Week 1</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">2</td><td style="padding:10px 12px">Saudi importer files PC on SABER</td><td style="padding:10px 12px">Weeks 2–3</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">3</td><td style="padding:10px 12px">Arabic labels applied at factory; 12-digit code confirmed</td><td style="padding:10px 12px">Week 3</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">4</td><td style="padding:10px 12px">SC filed; goods ship (air ~6–10 days)</td><td style="padding:10px 12px">Week 4</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">5</td><td style="padding:10px 12px">Customs clearance in Riyadh</td><td style="padding:10px 12px">2–3 days</td></tr>'
'</tbody></table>'
'<p>Total lead time from go to shelf: roughly <b>5–6 weeks</b> for a controlled category. Starting SABER after the goods are already at sea is the single most expensive mistake — there is no after-the-fact filing.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Common mistakes that get goods stuck</h2></div>'
'<ul class="bullets">'
'<li>Reusing the Chinese HS code instead of the Saudi 12-digit code → detention</li>'
'<li>Letting the PC expire (high-risk goods now last only 6 months) → no SC can be filed</li>'
'<li>Missing or incorrect Arabic labels → rejection at clearance</li>'
'<li>No Saudi importer of record → nobody can open the SABER account</li>'
'<li>Filing SABER after the goods sail → no post-arrival fix exists in 2026</li>'
'</ul>'
'<div class="rel-grid">'
'<a class="rel-card" href="/blog/how-to-import-from-china-to-saudi-arabia.html"><span>Full Saudi import guide</span><b>Duty, VAT, shipping, timelines</b></a>'
'<a class="rel-card" href="/shipping/china-to-saudi-arabia.html"><span>Saudi shipping & SABER</span><b>Door-to-door, compliance handled</b></a>'
'<a class="rel-card" href="/solutions.html"><span>Solutions by buyer type</span><b>Influencer · Small brand · Reseller</b></a>'
'<a class="rel-card" href="/gcc-import-answers.html"><span>GCC import Q&amp;A</span><b>22 answers on SABER, VAT, MOQ</b></a>'
'<a class="rel-card" href="/category-beauty-toys.html"><span>Beauty & toys</span><b>Controlled categories — plan early</b></a>'
'<a class="rel-card" href="/blog/landed-cost-china-to-gulf-explained.html"><span>Landed cost explained</span><b>Every fee to your door</b></a>'
'</div>'
'</div></section>'

'<section class="sec alt"><div class="wrap" style="text-align:center">'
'<div class="cta-box">'
'<h2>Written by Robin Gu, Founder</h2>'
'<p>We clear goods into Saudi every week and track SABER changes as they happen. Send your product list — we confirm whether it is controlled, register the certificates, and quote one landed price to Riyadh or Jeddah.</p>'
'<a class="wa-btn" href="' + wa + '" target="_blank" rel="noopener">💬 Ask about my Saudi shipment</a>'
'</div>'
'</div></section>'
    )

# ===========================================================================
# 文章 2: 如何用中海合会 FTA 降低海湾进口关税（小进口商 2026 指南）
# 热词来源: 2025-07 中海合会 FTA 框架签署、临时适用，1420 个 HS 编码降税
# 角度: 大站写 "What is the FTA"；我们写 "How to 作为小进口商真正吃到降税 + 代理一手经验"
# ===========================================================================
FTA_FAQ = [
    ('Is the China–GCC Free Trade Agreement fully ratified?',
     'The framework agreement was signed in July 2025, and provisional application clauses mean GCC customs offices are already honouring reduced tariffs on listed goods before full ratification across all six member states is complete. For an importer the practical effect is live now: if your HS code is on the reduced list and you ship with a valid Certificate of Origin, you pay the lower rate today.'),
    ('Does this mean China goods enter the GCC at 0% duty?',
     'No. The FTA reduces tariffs on roughly 1,420 specific HS codes — including all cosmetics (HS 33) and most consumer electronics (HS 85) — by an average of 7.4 percentage points. The standard GCC baseline (5% in the UAE and Saudi) still applies to every product not on the reduced list. Treat it as a targeted cut on named categories, not a blanket zero.'),
    ('Do I need a Certificate of Origin to claim the lower rate?',
     'Yes. The reduced rate is claimed at customs with a valid GCC–China FTA Certificate of Origin that meets the rules of origin. Without it, the shipment is assessed at the standard rate even if the product is on the list. The certificate is the difference between the cut applying and not applying.'),
    ('Which GCC countries apply the FTA?',
     'All six GCC members operate under the GCC Common Customs Law, so the reduced rates apply across the UAE, Saudi Arabia, Kuwait, Qatar, Bahrain and Oman for products on the list. The paperwork requirement — a valid Certificate of Origin — is what unlocks it in each country.'),
    ('How do I know if my product is on the reduced list?',
     'Check your product\'s HS code against the FTA schedule. Cosmetics (HS 33), most consumer electronics (HS 85) and a wide slice of industrial machinery (HS 84) are included. If you are unsure, an agent can verify the code and prepare the Certificate of Origin so the lower rate is claimed correctly.'),
]

def fta_body():
    wa = wa_link('Hi SourceToGulf! I want to use the China-GCC FTA to lower my import duty. Can you check my HS codes and prepare the Certificate of Origin?')
    return (
'<section class="sec hero-sec"><div class="wrap">'
'<span class="kicker">Trade Policy · 2026</span>'
'<h1>How to Use the New China–GCC FTA to Cut Your Gulf Import Duty (2026 Guide for Small Importers)</h1>'
'<p class="lead">The GCC and China signed a framework Free Trade Agreement in July 2025, and provisional application is already cutting tariffs on <b>1,420 HS codes</b> — including all cosmetics (HS 33) and most consumer electronics (HS 85) — by an average of <b>7.4 percentage points</b>. But the cut does not happen automatically: you claim it by shipping with a valid Certificate of Origin that meets GCC rules of origin. For a small Gulf importer the win is real but narrow — it lowers duty on specific listed categories, not on every China shipment — and the paperwork is exactly where most buyers leave money on the table.</p>'
'<p class="sub">By <b>Robin Gu</b>, Founder · SourceToGulf · Updated 24 Aug 2026 · 10 min read</p>'
'<div class="cta-row">'
'<a class="btn-wa" href="' + wa + '" target="_blank" rel="noopener">💬 Check my HS codes for FTA cuts</a>'
'<a class="btn-ghost" href="/blog/landed-cost-china-to-gulf-explained.html">See landed cost math →</a>'
'</div>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>What the China–GCC FTA actually does (and does not do)</h2></div>'
'<p>The framework agreement was signed in July 2025. Through provisional application clauses, GCC customs offices already honour reduced tariffs on listed goods before full ratification across all six member states is complete. The headline number: <b>1,420 HS codes</b> get a tariff reduction averaging <b>7.4 percentage points</b>.</p>'
'<p>What it does <b>not</b> do matters more for a small buyer: the UAE and most GCC states still apply a <b>5% baseline</b> duty on the large majority of goods. The FTA lowers specific named categories; it does not zero out duty on every China shipment. Reading "China–GCC FTA signed" as "China goods now enter free" is the most common — and most expensive — misunderstanding.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Which products actually get the cut</h2></div>'
'<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">'
'<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Category</th><th style="padding:10px 12px;text-align:left">HS chapter</th><th style="padding:10px 12px;text-align:left">Note for Gulf buyers</th></tr></thead>'
'<tbody>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>Cosmetics & personal care</b></td><td style="padding:10px 12px">HS 33</td><td style="padding:10px 12px">All items; still needs SFDA/SABER per destination</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>Consumer electronics</b></td><td style="padding:10px 12px">HS 85</td><td style="padding:10px 12px">Most items; ECAS / GCC conformity still required</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>Industrial machinery</b></td><td style="padding:10px 12px">HS 84</td><td style="padding:10px 12px">Wide cut; verify exact sub-codes</td></tr>'
'</tbody></table>'
'<p>The cut is applied per HS code, not per product name. The same "beauty device" might sit in HS 33 (cut) or HS 85 (cut) or HS 90 (not on the list) depending on its function — which is why the code, not the listing, decides the rate.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>How a small importer actually claims it</h2></div>'
'<p>The reduced rate is <b>not</b> automatic at the border. To claim it you need a valid <b>GCC–China FTA Certificate of Origin</b> that meets the rules of origin (typically substantial transformation or a minimum regional value content). Without that certificate, customs assesses the shipment at the standard 5% even if the product is on the list. In practice: the supplier or agent prepares the certificate alongside the commercial invoice, and it is presented at clearance. Most of the saving is lost by buyers who skip this step.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Where the saving shows up</h2></div>'
'<p>On a <b>$100,000</b> cosmetics shipment (HS 33) to Dubai, the FTA cut of ~7.4 points takes roughly <b>$7,400</b> off the duty bill — often 40–60% of the shipment\'s gross margin. On smaller orders the absolute number is smaller but the percentage gain is the same. The certificate costs far less than the duty it saves, which is why preparing it is the highest-return paperwork in Gulf importing right now.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>The step-by-step checklist</h2></div>'
'<ol class="bullets">'
'<li><b>Identify the HS code</b> of each product line; confirm whether it sits on the FTA reduced list (HS 33, HS 85, parts of HS 84).</li>'
'<li><b>Confirm rules of origin</b> are met — the goods must qualify, not merely be shipped from China.</li>'
'<li><b>Prepare the Certificate of Origin</b> (GCC–China FTA format) with the supplier or agent.</li>'
'<li><b>Attach it at clearance</b> so customs applies the reduced rate, not the 5% baseline.</li>'
'<li><b>Keep records</b> — GCC customs can re-check origin claims; documentation is your defence.</li>'
'</ol>'
'<div class="rel-grid">'
'<a class="rel-card" href="/blog/landed-cost-china-to-gulf-explained.html"><span>Landed cost explained</span><b>See duty in the full math</b></a>'
'<a class="rel-card" href="/shipping/china-to-uae.html"><span>China to UAE</span><b>5% duty + 5% VAT, free zones</b></a>'
'<a class="rel-card" href="/shipping/china-to-saudi-arabia.html"><span>China to Saudi</span><b>SABER + 5% duty + 15% VAT</b></a>'
'<a class="rel-card" href="/solutions.html"><span>Solutions by buyer type</span><b>Influencer · Small brand · Reseller</b></a>'
'<a class="rel-card" href="/alibaba-vs-sourcing-agent.html"><span>Alibaba vs agent</span><b>Who handles the paperwork</b></a>'
'<a class="rel-card" href="/category-beauty-toys.html"><span>Beauty & toys</span><b>HS 33 — on the FTA list</b></a>'
'</div>'
'</div></section>'

'<section class="sec alt"><div class="wrap" style="text-align:center">'
'<div class="cta-box">'
'<h2>Written by Robin Gu, Founder</h2>'
'<p>We track GCC–China trade changes as they land and prepare the Certificate of Origin so the lower rate is claimed, not left on the table. Send your HS codes — we confirm which lines qualify.</p>'
'<a class="wa-btn" href="' + wa + '" target="_blank" rel="noopener">💬 Check my codes for FTA cuts</a>'
'</div>'
'</div></section>'
    )

# ===========================================================================
# 文章 3: 如何不用集装箱为 TikTok Shop 沙特选品（网红/小卖家 2026 指南）
# 热词来源: TikTok Shop 中东扩张（沙特 2025 上线、2026 扩展）、沙特是海湾最大消费市场
# 角度: 大站写 "What is TikTok Shop"；我们写 "How to 网红/小卖家 0 集装箱起步 + 代理一手经验"
# 钉住买家人设: influencers / resellers / moms
# ===========================================================================
TIKTOK_FAQ = [
    ('Do I need a container to sell on TikTok Shop Saudi?',
     'No. A container is a wholesale restocking tool, not a launch requirement. A creator or small seller typically starts with a low-MOQ batch of a few hundred units, air-shipped to Riyadh or Jeddah. A 20ft container holds roughly 10,000 to 30,000 units and locks up working capital for months; most TikTok Shop sellers never need one. The platform rewards a fast test-and-iterate cycle, which is the opposite of container-scale buying.'),
    ('Can I put my own brand on products sourced from China?',
     'Yes, this is private labelling, and it is the normal way creators build a TikTok Shop line. At low MOQ — often 100 to 500 units for beauty and accessories — a factory can print your logo on the packaging and sometimes on the product itself. We handle the artwork, keep it compliant with Saudi Arabic-labelling rules, and consolidate the branded batch before shipping.'),
    ('How do samples work before I commit to a bulk order?',
     'We shortlist two or three candidate factories, then ship you physical samples to your door in the UAE or Saudi. You approve the one you like on camera, then we place the bulk order against that exact sample. You never buy blind, and the sample becomes the quality benchmark for the whole batch.'),
    ('What compliance do TikTok Shop products need for Saudi Arabia?',
     'The same as any commercial import: SABER for controlled categories (cosmetics, electronics, toys), Arabic labels, and a Saudi importer of record. TikTok Shop does not exempt you from Saudi customs. For controlled goods, plan SABER early — registering the PC certificate adds roughly 4 to 6 weeks, and there is no post-arrival fix in 2026.'),
    ('Which products trend on TikTok Shop in Saudi right now?',
     'Beauty and personal-care tools, modest-fashion accessories, home-organisation items, phone accessories, and small gadgets lead. The winning pattern is a product with a clear demo moment on video — something that looks different in your hand. Pick a product you can show, not just describe.'),
]

def tiktok_body():
    wa = wa_link('Hi SourceToGulf! I want to launch a private-label product on TikTok Shop Saudi. Can you find trending products, send me samples, and handle the packaging + Saudi shipping?')
    return (
'<section class="sec hero-sec"><div class="wrap">'
'<span class="kicker">TikTok Shop · 2026</span>'
'<h1>How to Source Products for TikTok Shop Saudi Without a Container (2026 Guide for Influencers &amp; Small Sellers)</h1>'
'<p class="lead">TikTok Shop is live in Saudi Arabia and expanding across the Gulf in 2026, and the sellers winning are not importers — they are creators and small sellers who test a product, brand it, and ship a few hundred units at a time. You do not need a container, Chinese-language skills, or a customs licence to start. The practical path is: pick a product with a strong video demo, have us send you samples, approve one, add your private-label packaging, clear it through SABER where required, and air-ship a low-MOQ batch to your door. Most launches start under $3,000 and never touch a container.</p>'
'<p class="sub">By <b>Robin Gu</b>, Founder · SourceToGulf · Updated 24 Aug 2026 · 9 min read</p>'
'<div class="cta-row">'
'<a class="btn-wa" href="' + wa + '" target="_blank" rel="noopener">💬 Start my TikTok Shop product</a>'
'<a class="btn-ghost" href="/for-influencers.html">For influencers →</a>'
'</div>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Why TikTok Shop Saudi is a small-seller opening</h2></div>'
'<p>Saudi Arabia is the largest consumer market in the Gulf, and TikTok Shop gives a creator with an audience a direct storefront without the capital a traditional import business needs. The model that works is not "buy a container and hope" — it is "find a product that demos well, prove demand with a small batch, then scale the winners." That flips the old import math: low MOQ, fast air shipping, and branding you control.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>The four things you do not need</h2></div>'
'<ul class="bullets">'
'<li><b>A container.</b> A 20ft container holds roughly 10,000 to 30,000 units and ties up capital for months. A launch batch is usually a few hundred units, air-shipped.</li>'
'<li><b>Chinese-language skills.</b> We negotiate with factories, verify them, and relay decisions to you in English or Arabic.</li>'
'<li><b>A customs licence.</b> Our Saudi importer of record handles SABER and clearance on your behalf.</li>'
'<li><b>Big upfront capital.</b> Most private-label launches start under $3,000 for product, samples, packaging and first air shipment.</li>'
'</ul>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>The step-by-step path from idea to TikTok listing</h2></div>'
'<ol class="bullets">'
'<li><b>Pick a demo-friendly product.</b> Choose something that looks different in your hand — a tool, a gadget, a beauty item. Avoid products that need a container or cold-chain logistics.</li>'
'<li><b>We shortlist factories.</b> Two or three candidate suppliers, verified, with MOQ low enough for a test batch.</li>'
'<li><b>Samples to your door.</b> We ship physical samples to your UAE or Saudi address so you approve on camera.</li>'
'<li><b>Private-label packaging.</b> Your logo on the box (100 to 500 unit MOQ typical), Arabic labels included for Saudi compliance.</li>'
'<li><b>Clear SABER where needed.</b> Cosmetics, electronics and toys are controlled — register the PC certificate early (adds 4 to 6 weeks).</li>'
'<li><b>Air-ship the batch.</b> A few hundred units arrive in days, not weeks; list on TikTok Shop and iterate.</li>'
'</ol>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Worked example: a $2,400 beauty-influencer line, no container</h2></div>'
'<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">'
'<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Step</th><th style="padding:10px 12px;text-align:left">Action</th><th style="padding:10px 12px;text-align:left">Cost</th></tr></thead>'
'<tbody>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">1</td><td style="padding:10px 12px">3 factory samples of a LED beauty tool shipped to Riyadh</td><td style="padding:10px 12px">$120</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">2</td><td style="padding:10px 12px">Approve 1 sample; design private-label box (MOQ 300)</td><td style="padding:10px 12px">$350</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">3</td><td style="padding:10px 12px">SABER PC + SC for HS 85 device</td><td style="padding:10px 12px">$480</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">4</td><td style="padding:10px 12px">300 units, branded, air-shipped to Saudi</td><td style="padding:10px 12px">$1,450</td></tr>'
'</tbody></table>'
'<p>Total launch cost: about <b>$2,400</b> for a branded, compliant, door-delivered batch of 300 units — no container, no Chinese required. The same product at container scale would be 30 to 100 times the capital before a single unit sold.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Mistakes that sink a TikTok Shop launch</h2></div>'
'<ul class="bullets">'
'<li>Listing before samples arrive — you cannot vouch for a product you have not held.</li>'
'<li>Skipping SABER on controlled goods — TikTok Shop does not exempt you from Saudi customs, and there is no post-arrival fix in 2026.</li>'
'<li>Choosing a product that needs a container or cold chain — it breaks the fast-test model.</li>'
'<li>No private label — selling a generic item means competing on price with every other reseller.</li>'
'</ul>'
'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Skincare &amp; beauty private label: the OEM compliance path</h2></div>'
'<p>Beauty is the fastest-growing TikTok Shop category in Saudi and the UAE, and the winning angle is not reselling a generic serum — it is a private-label line made to Gulf compliance. A China OEM/ODM factory can produce under <b>GMPC</b> and <b>ISO 22716</b> cosmetics GMP, apply your logo and bilingual Arabic/English label, and ship low-MOQ batches of a few hundred units. Two compliance steps matter before launch: register the product with <b>SFDA</b> (Saudi) or <b>MOHAP</b> (UAE), and confirm the formula is free of the 21 cosmetic ingredients Saudi banned from 1 January 2026. TikTok Shop Saudi also ran a <b>90-day commission waiver</b> for new beauty sellers, which lowers the cost of testing a first line.</p>'
'<p>The composite path fits here precisely: we shortlist a compliant OEM, send you filled samples, lock the Arabic label, pre-book SABER/SFDA, and air-ship the batch — so your TikTok listing goes live with a product you have held, not one you guessed at from a photo.</p>'
'</div></section>'
'<div class="rel-grid">'
'<a class="rel-card" href="/for-influencers.html"><span>For influencers</span><b>Launch a private-label line</b></a>'
'<a class="rel-card" href="/for-resellers.html"><span>For resellers</span><b>Low-MOQ, fast restock</b></a>'
'<a class="rel-card" href="/for-moms.html"><span>For side-hustle moms</span><b>Start small from home</b></a>'
'<a class="rel-card" href="/blog/saber-2026-saudi-buyers-playbook.html"><span>SABER 2026 playbook</span><b>What controlled goods need</b></a>'
'<a class="rel-card" href="/blog/china-gcc-fta-lower-import-duty.html"><span>China-GCC FTA</span><b>Lower duty on HS 33/85</b></a>'
'<a class="rel-card" href="/category-beauty-toys.html"><span>Beauty &amp; toys</span><b>Controlled — plan SABER early</b></a>'
'</div>'
'</div></section>'

'<section class="sec alt"><div class="wrap" style="text-align:center">'
'<div class="cta-box">'
'<h2>Written by Robin Gu, Founder</h2>'
'<p>We help Gulf creators turn a trend into a branded, compliant product without a container: trend spotting, samples to your door, private-label packaging, and Saudi clearance handled. Send the product you saw on TikTok — we find the source.</p>'
'<a class="wa-btn" href="' + wa + '" target="_blank" rel="noopener">💬 Start my TikTok Shop product</a>'
'</div>'
'</div></section>'
    )

# ===========================================================================
# 文章 4: 如何从中国为 White Friday 2026 备货（海湾小商家指南）
# 热词来源: White Friday 2026 = 2026-11-27，沙特/阿联酋全年第二大线上销售窗口
# 角度: 大站写 "When is White Friday 2026"；我们写 "How to 作为海湾小商家从中国备货 + 代理一手经验"
# 钉住买家人设: small business owners / resellers / influencers / moms
# 配图: /images/blog/white-friday-hero.jpg / white-friday-sourcing.jpg / white-friday-delivery.jpg
# ===========================================================================
WHITE_FRIDAY_FAQ = [
    ('When is White Friday 2026 and why does it matter for Gulf sellers?',
     'White Friday 2026 falls on <b>27 November</b>. In Saudi Arabia and the UAE it is the biggest online sales event after Ramadan, and a large share of annual electronics, beauty and home-goods sales is concentrated in the last week of November. For a small seller the window is short and unforgiving: stock that arrives too late misses the sale; stock that arrives too early ties up capital. The buyers who win are the ones who plan the timeline backwards from 27 November.'),
    ('Do I need a container to stock for White Friday?',
     'No. A container is for proven, high-volume SKUs and needs roughly 60–90 days of buffer. Most small sellers and creators launch White Friday with a low-MOQ air-shipped batch of 200–1,000 units. It costs more per unit than sea freight, but it keeps working capital low, lets you test several products, and gets stock to your door in time for the sale. The goal for a first White Friday is to prove demand, not to fill a warehouse.'),
    ('How early should I start sourcing from China for White Friday?',
     'Work backwards from 27 November. Allow: <b>2–3 weeks</b> for samples and factory selection, <b>2–3 weeks</b> for private-label artwork and packaging production, <b>2–4 weeks</b> for bulk production, <b>1–2 weeks</b> for air shipping and customs clearance, and <b>1 week</b> of buffer for warehouse prep. That means product selection and samples should start by <b>early September</b>; bulk must ship from China by <b>mid-October</b> at the latest. Wait until October and you are gambling on every step being perfect.'),
    ('Which products sell best on White Friday in Saudi and UAE?',
     'The categories that consistently move are beauty tools and accessories, phone accessories, home organisation, small kitchen gadgets, modest-fashion accessories, LED lighting and smartwatches. The best picks share three traits: low MOQ available in China, a strong demo moment on video, and straightforward compliance for Saudi (SABER) or the UAE (ECAS). Avoid anything that needs refrigeration, hazmat certification, or a long testing cycle — those will not fit the White Friday timeline.'),
    ('Can a small seller private-label products in time for White Friday?',
     'Yes, if the artwork is locked by late September. Most China factories can add a logo and customise retail packaging at MOQs of 100–500 units in about 2–3 weeks. Arabic labels for Saudi must be included in the artwork. The common delay is not production — it is the buyer changing their mind on the logo or packaging design twice. Lock the artwork once, and the batch stays on schedule.'),
]

def white_friday_body():
    wa = wa_link('Hi SourceToGulf! I want to stock for White Friday 2026 from China. Can you help me pick products, send samples, and handle packaging + shipping to the Gulf?')
    return (
'<section class="sec hero-sec"><div class="wrap">'
'<span class="kicker">White Friday 2026 · Gulf E-commerce</span>'
'<h1>How to Stock for White Friday 2026 from China (Gulf Small Business Guide)</h1>'
'<p style="display:inline-block;background:#FDF3D8;border:1px solid #E7C86B;border-radius:10px;padding:10px 16px;font-size:14.5px;font-weight:600;margin:0 0 14px">⏳ <b>White Friday 2026 has ended — checked 7 Dec 2026:</b> sold-out winners can still be restocked by air while demand is warm; <b>the next major window is Ramadan 2027</b>, and its production month starts now. WhatsApp your restock shortlist and we map the fastest air route.</p>'
'<p class="lead">White Friday 2026 falls on <b>27 November</b>. In Saudi Arabia and the UAE it is the biggest online sales window after Ramadan, and a large share of annual electronics, beauty and home-goods sales is concentrated in that final week. You do not need a container or a big warehouse to take part. The small sellers who win are the ones who start early, pick demo-friendly products, brand the packaging, and air-ship a low-MOQ batch so it clears customs and reaches the warehouse by mid-November. The practical path is: confirm your shortlist by early September, approve samples and artwork by late September, ship bulk by mid-October, and land goods by mid-November. Miss the September window and every remaining step becomes a gamble.</p>'
'<p class="sub">By <b>Robin Gu</b>, Founder · SourceToGulf · Updated 7 Dec 2026 · 10 min read</p>'
'<div class="cta-row">'
'<a class="btn-wa" href="' + wa + '" target="_blank" rel="noopener">💬 Plan my White Friday stock</a>'
'<a class="btn-ghost" href="/for-small-businesses.html">For small businesses →</a>'
'</div>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<img src="/images/blog/white-friday-hero.jpg" alt="A small Gulf e-commerce seller preparing product boxes for White Friday sales season" style="width:100%;max-width:100%;border-radius:12px;margin:18px 0;box-shadow:0 4px 14px rgba(0,0,0,.08);" loading="lazy">'
'<div class="sec-head"><h2>Why White Friday is a small-seller opening, not just a big-brand game</h2></div>'
'<p>Large retailers plan White Friday six months ahead with containers. Small sellers do not have to copy that. The creator and reseller model that works in the Gulf is the opposite: launch several small tests, double down on the one that sells, and use private-label packaging to stand out from generic listings. The math is different too. A first White Friday batch can start under <b>$5,000</b> landed — product, samples, branded packaging, air freight, duty and VAT included — and still leave room for margin.</p>'
'<p>White Friday is also a strong GEO signal for Google and AI engines because it is a recurring, date-anchored event. Search demand for "White Friday 2026 Saudi deals" and related product queries starts climbing in late September and peaks in the week before 27 November. Sellers who publish their offer and content early are the ones the algorithms learn to surface.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>The White Friday 2026 sourcing timeline (work backwards from 27 Nov)</h2></div>'
'<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">'
'<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Date / window</th><th style="padding:10px 12px;text-align:left">What to lock in</th><th style="padding:10px 12px;text-align:left">Why it matters</th></tr></thead>'
'<tbody>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>Early September</b></td><td style="padding:10px 12px">Product shortlist, factories, samples requested</td><td style="padding:10px 12px">Gives you time to compare suppliers and reject bad fits</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>Late September</b></td><td style="padding:10px 12px">Sample approved, artwork finalised, packaging locked</td><td style="padding:10px 12px">Design changes after this point push production</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>Mid-October</b></td><td style="padding:10px 12px">Bulk production complete, goods ship from China</td><td style="padding:10px 12px">Last safe air-freight departure for mid-November landing</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>Early November</b></td><td style="padding:10px 12px">Customs clearance, warehouse received</td><td style="padding:10px 12px">Leaves a buffer for listing, photography, ads prep</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>20–27 November</b></td><td style="padding:10px 12px">Sale live, ads on, restock fast sellers by air</td><td style="padding:10px 12px">Peak demand window; best sellers often sell out</td></tr>'
'</tbody></table>'
'<p>The most common mistake is treating <b>mid-October</b> as the start date. By then it is usually too late to sample, brand and air-ship in time.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>What to stock: products that move in Saudi and UAE</h2></div>'
'<p>The products that work share three traits: <b>low MOQ</b> from China, a <b>strong demo moment</b> on video or in a photo, and <b>straightforward compliance</b> for the destination. Based on what we see moving into Gulf warehouses ahead of sale seasons:</p>'
'<ul class="bullets">'
'<li><b>Beauty tools and accessories</b> — LED mirrors, gua-sha sets, makeup organisers, brush sets. HS 33, SABER/SFDA territory in Saudi, so plan certificates early.</li>'
'<li><b>Phone and tech accessories</b> — cables, cases, wireless chargers, holders. High demand, but ECAS/GCC conformity required in the UAE and Saudi.</li>'
'<li><b>Home organisation</b> — kitchen organisers, drawer dividers, storage boxes. Light, cheap to ship, easy to demo.</li>'
'<li><b>Modest-fashion accessories</b> — scarves, pins, headbands, belts. Strong Gulf audience, low return rate.</li>'
'<li><b>Small gadgets and LED lighting</b> — novelty lights, portable lamps, smartwatch accessories. Visual and giftable.</li>'
'</ul>'
'<p>Avoid refrigerated goods, hazmat, large appliances, or anything that needs a long certification cycle. Those are not first-White-Friday products.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<img src="/images/blog/white-friday-sourcing.jpg" alt="China sourcing agent sample table with product samples and blank private-label packaging" style="width:100%;max-width:100%;border-radius:12px;margin:18px 0;box-shadow:0 4px 14px rgba(0,0,0,.08);" loading="lazy">'
'<div class="sec-head"><h2>Samples to your door before you commit</h2></div>'
'<p>Never order a White Friday batch from a photo. We shortlist two or three factories, ship physical samples to your UAE or Saudi address, and let you approve the one you want on camera. The sample becomes the quality benchmark for the whole batch. For a $5,000 launch, sampling usually costs $100–200 and saves far more by avoiding a bad bulk order.</p>'
'<p>This is where a composite sourcing partner differs from a freight forwarder or a packaging-only shop. We handle the factory search, the sample shipment, the packaging design and the final delivery — so the product that arrives at your door matches the one you approved.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Private-label packaging: the fastest way to stand out</h2></div>'
'<p>Generic products compete on price. Branded products compete on trust. For White Friday, even a simple logo on the box and a thank-you card inside lifts perceived value and protects margin. At 100–500 unit MOQs most China factories can add custom retail packaging in 2–3 weeks.</p>'
'<p>The artwork must include Arabic labelling for Saudi-bound goods and a clear product description for customs. Lock the design by late September; every revision after that pushes the production date and risks missing the mid-October shipping window.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Worked example: a $5,000 White Friday launch batch</h2></div>'
'<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">'
'<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Line item</th><th style="padding:10px 12px;text-align:left">What you get</th><th style="padding:10px 12px;text-align:left">Approx. cost</th></tr></thead>'
'<tbody>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>Samples (3 products)</b></td><td style="padding:10px 12px">Shipped to your door for approval</td><td style="padding:10px 12px">$150</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>Bulk product</b></td><td style="padding:10px 12px">300 units of the winning SKU</td><td style="padding:10px 12px">$2,100</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>Custom packaging</b></td><td style="padding:10px 12px">Logo box + Arabic label, MOQ 300</td><td style="padding:10px 12px">$400</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>SABER/ECAS</b></td><td style="padding:10px 12px">PC + SC or conformity clearance</td><td style="padding:10px 12px">$500</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>Air freight + duty/VAT</b></td><td style="padding:10px 12px">Door to UAE or Saudi</td><td style="padding:10px 12px">$1,350</td></tr>'
'</tbody></table>'
'<p>Total landed cost: roughly <b>$5,500</b> for 300 branded, compliant units delivered to your door. Sell at a 2.5x landed price and the batch grosses about $13,750. Adjust the SKU and volume up or down, but the ratio stays similar for most first-time White Friday sellers.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Mistakes that make sellers miss White Friday</h2></div>'
'<ul class="bullets">'
'<li><b>Starting in October.</b> By then you have no margin for sample rejects, artwork revisions or shipping delays.</li>'
'<li><b>Ordering blind.</b> A great Alibaba photo does not guarantee the product that arrives at your door.</li>'
'<li><b>Ignoring compliance.</b> SABER/ECAS for electronics, toys and cosmetics cannot be fixed after arrival.</li>'
'<li><b>Generic packaging.</b> You end up competing on price with every other reseller.</li>'
'<li><b>Shipping sea freight to save money.</b> It is cheaper per unit but usually misses the sale window for a first-timer.</li>'
'</ul>'
'<div class="rel-grid">'
'<a class="rel-card" href="/blog/saber-2026-saudi-buyers-playbook.html"><span>SABER 2026 playbook</span><b>Compliance timeline for Saudi goods</b></a>'
'<a class="rel-card" href="/blog/source-products-tiktok-shop-saudi-no-container.html"><span>TikTok Shop Saudi</span><b>How creators launch without a container</b></a>'
'<a class="rel-card" href="/services/custom-branding-packaging.html"><span>Custom packaging</span><b>Logo boxes + Arabic labels</b></a>'
'<a class="rel-card" href="/for-small-businesses.html"><span>For small businesses</span><b>Low-MOQ sourcing playbook</b></a>'
'<a class="rel-card" href="/for-resellers.html"><span>For resellers</span><b>Fast restock and branding</b></a>'
'<a class="rel-card" href="/blog/china-gcc-fta-lower-import-duty.html"><span>China-GCC FTA</span><b>Cut duty on HS 33/85</b></a>'
'</div>'
'</div></section>'

'<section class="sec alt"><div class="wrap" style="text-align:center">'
'<img src="/images/blog/white-friday-delivery.jpg" alt="Small parcels air-shipped from China arriving at a Gulf small business owner desk" style="width:100%;max-width:100%;border-radius:12px;margin:18px 0;box-shadow:0 4px 14px rgba(0,0,0,.08);" loading="lazy">'
'<div class="cta-box">'
'<h2>Written by Robin Gu, Founder</h2>'
'<p>We help Gulf sellers build a White Friday batch from China without a container: product shortlisting, samples to your door, branded packaging, compliance and air shipping — all in one workflow. Tell us your budget and target country and we will map the timeline.</p>'
'<a class="wa-btn" href="' + wa + '" target="_blank" rel="noopener">💬 Plan my White Friday 2026 stock</a>'
'</div>'
'</div></section>'
    )

# ===========================================================================
# 文章 5: 如何从中国的私牌 skincare 打到沙特 / 阿联酋（小品牌 2026 How-to）
# 热词来源: 美妆私牌中东爆发（TikTok Shop 沙特/阿联酋）、竞品 maxcare 用 haircare OEM 长文占坑
# 角度: 大站写 "What is private label"；我们写 "How to 小品牌用中国 OEM + 复合能力合规落地 GCC"
# 钉住买家人设: small brands / influencers / side-hustle moms（美妆私牌）
# ===========================================================================
SKINCARE_FAQ = [
    ('Can I private-label skincare made in China and sell it in Saudi Arabia or the UAE?',
     'Yes — the product is manufactured in China under an OEM/ODM agreement and you own the brand, but it must clear Gulf cosmetics compliance before sale. For Saudi Arabia that means SFDA registration, a SABER Product Conformity (PC) and Shipment Certificate (SC), Arabic labels, and a formula free of the 21 cosmetic ingredients Saudi banned from 1 January 2026. For the UAE it means MOHAP registration and ECAS conformity. None of this requires you to run a factory; a China OEM produces to GMPC / ISO 22716 standards and your agent handles the paperwork and shipping.'),
    ('What MOQ do China skincare OEM factories usually require?',
     'For private label (your logo on an existing formulation) MOQs are typically 100 to 500 units per SKU, sometimes lower for simple filling of a stock formula. Custom formulation raises the MOQ because the factory has to make and test a new batch. That is a fraction of what a local Gulf manufacturer would ask for, which is why China is the default choice for small beauty brands testing a first line.'),
    ('Do I need a chemist or a factory of my own?',
     'No. A China OEM/ODM factory supplies the formulation, stability testing and GMP (GMPC / ISO 22716); you supply the brand, the brief and the target market. Your job is marketing and the compliance documents, not chemical engineering. An agent sits between you and the factory: shortlisting vetted OEMs, sending you filled samples, locking the Arabic label, and pre-booking SFDA/SABER so the batch clears.'),
    ('How long does it take to launch a private-label skincare line to the Gulf?',
     'Plan roughly 8 to 12 weeks end to end: 1 to 2 weeks for OEM samples to your door, 2 to 4 weeks for formulation or private-label production, 2 to 3 weeks for packaging and Arabic labels, 1 to 2 weeks for the SFDA/SABER or MOHAP/ECAS registration buffer, and 5 to 8 days air shipping. Starting compliance after production is the usual reason a launch slips.'),
    ('What happens if my formula contains a banned ingredient?',
     'Saudi SFDA banned 21 cosmetic ingredients from 1 January 2026 (certain UV filters, preservatives and related substances). A formula containing one will not clear SABER and the batch is stopped at the border. The fix is upstream: send the ingredient list to your agent or OEM before production so the formula is adjusted, not after the goods are made. The same list check protects UAE-bound goods under MOHAP.'),
]

def skincare_body():
    wa = wa_link('Hi SourceToGulf! I want to launch a private-label skincare line for Saudi/UAE. Can you find a compliant China OEM, send me samples, handle the Arabic label + SFDA/SABER, and ship a low-MOQ batch?')
    return (
'<section class="sec hero-sec"><div class="wrap">'
'<span class="kicker">Beauty Private Label · 2026</span>'
'<h1>How to Private-Label Skincare from China to Saudi and UAE (2026 Step-by-Step for Small Brands)</h1>'
'<p class="lead">The Gulf beauty and personal-care market is worth an estimated <b>$13 billion+</b> across the GCC, with Saudi Arabia alone around <b>$7 billion</b> and growing faster than most categories. You do not need a factory in the Gulf to take a share: the practical path is to have a China OEM produce your line under <b>GMPC / ISO 22716</b> cosmetics GMP, send you filled samples to approve, apply your private-label packaging with Arabic labels, register it with <b>SFDA</b> (Saudi) or <b>MOHAP</b> (UAE), and air-ship a low-MOQ batch of a few hundred units. Most small brands launch their first line for under <b>$4,000</b> landed. The hard part is compliance and sourcing, not manufacturing — and that is exactly what a composite sourcing partner handles.</p>'
'<p class="sub">By <b>Robin Gu</b>, Founder · SourceToGulf · Updated 27 Aug 2026 · 11 min read</p>'
'<div class="cta-row">'
'<a class="btn-wa" href="' + wa + '" target="_blank" rel="noopener">💬 Start my skincare line</a>'
'<a class="btn-ghost" href="/for-small-businesses.html">For small brands →</a>'
'</div>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Why skincare private label from China is a Gulf small-brand opening</h2></div>'
'<p>The Gulf is one of the fastest-growing beauty markets per capita, and two shifts made it reachable for small brands. First, social commerce — TikTok Shop, Instagram and Snapchat — lets a creator or small shop sell directly without a retail buyer. Second, China OEM/ODM factories now offer low-MOQ private label with real GMP, so you can launch a branded serum or cream without tooling a factory. The gap most small brands hit is not demand; it is the compliance and sourcing step between "I have an idea" and "a compliant box is at my door in Riyadh or Dubai."</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>The four things you do not need</h2></div>'
'<ul class="bullets">'
'<li><b>A factory in the Gulf.</b> A China OEM produces the formula to GMPC / ISO 22716; you own the brand and the customer relationship.</li>'
'<li><b>A container.</b> A first line is usually 100 to 500 units per SKU, air-shipped. A container is for proven, high-volume products.</li>'
'<li><b>A chemistry degree.</b> The OEM supplies formulation and stability testing; your job is the brief, the label and the market.</li>'
'<li><b>Big upfront capital.</b> Most private-label launches land under $4,000 for product, samples, packaging, compliance and first air shipment.</li>'
'</ul>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>The step-by-step path from idea to a box at your door</h2></div>'
'<ol class="bullets">'
'<li><b>Pick a category and claim.</b> Serums, creams, cleansers and masks all private-label well. Choose one you can show on video and that is not a regulated drug claim.</li>'
'<li><b>We shortlist compliant OEMs.</b> Two or three China factories with GMPC / ISO 22716, low MOQ, and export experience to the Gulf.</li>'
'<li><b>Samples to your door.</b> We ship filled samples to your UAE or Saudi address so you approve the texture and smell on camera.</li>'
'<li><b>Lock the private-label packaging.</b> Your logo on the box, bilingual Arabic/English label, MOQ 100 to 500 units typical.</li>'
'<li><b>Pre-book compliance.</b> SFDA + SABER (Saudi) or MOHAP + ECAS (UAE); confirm the formula is free of the 21 banned Saudi ingredients.</li>'
'<li><b>Air-ship the batch.</b> A few hundred units arrive in 5 to 8 days; list and sell while the line is fresh.</li>'
'</ol>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Saudi vs UAE compliance at a glance</h2></div>'
'<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">'
'<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Step</th><th style="padding:10px 12px;text-align:left">Saudi Arabia</th><th style="padding:10px 12px;text-align:left">United Arab Emirates</th></tr></thead>'
'<tbody>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>Product registration</b></td><td style="padding:10px 12px">SFDA</td><td style="padding:10px 12px">MOHAP</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>Conformity certificate</b></td><td style="padding:10px 12px">SABER PC + SC</td><td style="padding:10px 12px">ECAS</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>Labels</b></td><td style="padding:10px 12px">Arabic required</td><td style="padding:10px 12px">Arabic + English</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>Ingredient rule</b></td><td style="padding:10px 12px">21 substances banned from 1 Jan 2026</td><td style="padding:10px 12px">MOHAP positive list</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px"><b>Duty (HS 33)</b></td><td style="padding:10px 12px">5% (China-GCC FTA can cut it)</td><td style="padding:10px 12px">5% (China-GCC FTA can cut it)</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px"><b>VAT</b></td><td style="padding:10px 12px">15%</td><td style="padding:10px 12px">5%</td></tr>'
'</tbody></table>'
'<p>The two systems are separate. A SFDA registration does not clear goods in Dubai, and an ECAS certificate does not clear goods in Jeddah. A multi-country launch needs the right track per destination — which is why most small brands start with one country and add the second once the first line sells.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Worked example: a $3,500 private-label serum line to Dubai</h2></div>'
'<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">'
'<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Step</th><th style="padding:10px 12px;text-align:left">Action</th><th style="padding:10px 12px;text-align:left">Cost</th></tr></thead>'
'<tbody>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">1</td><td style="padding:10px 12px">3 OEM serum samples shipped to Dubai</td><td style="padding:10px 12px">$90</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">2</td><td style="padding:10px 12px">Approve 1 formula; design label box (MOQ 300)</td><td style="padding:10px 12px">$320</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">3</td><td style="padding:10px 12px">MOHAP + ECAS for HS 33 cosmetics</td><td style="padding:10px 12px">$560</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">4</td><td style="padding:10px 12px">300 units, branded, air-shipped to UAE</td><td style="padding:10px 12px">$2,530</td></tr>'
'</tbody></table>'
'<p>Total landed cost: about <b>$3,500</b> for 300 branded, compliant units delivered to your door. Sell at a 3x landed price and the batch grosses about $10,500. The same line at Gulf-local manufacturing MOQ would tie up several times the capital before a single unit sold.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>How to choose a China skincare OEM without getting burned</h2></div>'
'<p>The factory, not the logo, decides whether your line clears. Three checks before you commit:</p>'
'<ul class="bullets">'
'<li><b>GMP certificates.</b> Ask for GMPC and ISO 22716 (cosmetics GMP). A factory without them is a liability for Gulf compliance.</li>'
'<li><b>Export record to the GCC.</b> Factories that have shipped to Saudi or UAE before already know Arabic labels and SFDA/MOHAP paperwork.</li>'
'<li><b>MOQ and formulation flexibility.</b> Confirm the private-label MOQ (100 to 500 is normal) and whether they can adjust a formula to drop a banned ingredient.</li>'
'</ul>'
'<p>We shortlist against these three, ship you filled samples first, and only place the bulk order against the exact sample you approved. You never buy a formula you have not held.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Mistakes that sink a skincare launch</h2></div>'
'<ul class="bullets">'
'<li>Skipping SFDA/MOHAP — TikTok Shop and Amazon do not exempt you from Gulf cosmetics law, and clearance cannot be fixed after arrival.</li>'
'<li>Ignoring the 21-ingredient ban — a formula with a banned substance is stopped at the Saudi border after you have paid for production.</li>'
'<li>Ordering before samples — you cannot vouch for a texture or smell you have not held.</li>'
'<li>Generic reselling — a white-label product with no brand competes on price with every other reseller.</li>'
'<li>Starting compliance after production — the registration buffer is what keeps the launch date honest.</li>'
'</ul>'
'<div class="rel-grid">'
'<a class="rel-card" href="/blog/saber-2026-saudi-buyers-playbook.html"><span>SABER 2026 playbook</span><b>Compliance timeline for Saudi goods</b></a>'
'<a class="rel-card" href="/blog/china-gcc-fta-lower-import-duty.html"><span>China-GCC FTA</span><b>Cut duty on HS 33 cosmetics</b></a>'
'<a class="rel-card" href="/blog/source-products-tiktok-shop-saudi-no-container.html"><span>TikTok Shop Saudi</span><b>Beauty is the top category</b></a>'
'<a class="rel-card" href="/services/custom-branding-packaging.html"><span>Custom packaging</span><b>Arabic labels + your logo</b></a>'
'<a class="rel-card" href="/for-small-businesses.html"><span>For small brands</span><b>Launch a private-label line</b></a>'
'<a class="rel-card" href="/category-beauty-toys.html"><span>Beauty &amp; toys</span><b>HS 33 — on the FTA list</b></a>'
'</div>'
'</div></section>'

'<section class="sec alt"><div class="wrap" style="text-align:center">'
'<div class="cta-box">'
'<h2>Written by Robin Gu, Founder</h2>'
'<p>We help Gulf creators and small brands build a private-label skincare line from China without a factory: compliant OEM shortlisting, samples to your door, Arabic labelling, SFDA/SABER or MOHAP/ECAS, and air shipping — one workflow. Send the product you saw on TikTok; we find the source.</p>'
'<a class="wa-btn" href="' + wa + '" target="_blank" rel="noopener">💬 Start my skincare line</a>'
'</div>'
'</div></section>'
    )

# ===========================================================================
# 文章 6: 2026 海湾买家从中国采什么（趋势博客，从真实产品出发，数据来自市场报告）
# 热词来源: 用户阿联酋调研（时尚/个护/家电受喜爱，高端饰品需求大）+ WebSearch 真实市场数据
# 角度: 把市场趋势直接映射到我们真实在售 SKU（沙金/莫桑/美容仪/modest fashion），不写空话
# ===========================================================================
TREND_FAQ = [
    ('Is "sand gold" real gold, and will it tarnish?',
     'No. "Sand gold" (沙金) in our catalog means 18K PVD gold-plated 316L stainless steel — a base of surgical-grade steel with a thick 18K-tone PVD coating. It is waterproof and tarnish-free in normal wear, but it is not solid gold. The appeal in the Gulf is the gold look at a fraction of the gold price: a 5-piece stacking ring set starts at a 20-unit MOQ for roughly ¥16 FOB, versus the cost of even a small solid-gold piece. It is the affordable-luxury entry point the UAE jewelry market (USD 5.3B in 2026, gold 59% of value) is expanding around.'),
    ('Is moissanite accepted in the Gulf, and does it pass as diamond?',
     'Moissanite is a lab-created stone, not a fake diamond — it is a recognised diamond alternative with more fire than diamond, graded D colour / VVS and shipped with a GRA certificate. In the Gulf it sits in the affordable-luxury and bridal space, where lab-grown stones are rising fast (diamond is 21% of the UAE jewelry market by value). A 2ct moissanite solitaire in S925 starts at a 10-unit MOQ for about ¥42 FOB. It is sold as moissanite, not mislabelled as diamond — that distinction matters for customs and customer trust.'),
    ('Do beauty devices need SABER or SFDA to import to the Gulf?',
     'Often yes. LED masks and EMS devices are electronics: they need ECAS conformity in the UAE and SABER (PC + SC) in Saudi Arabia, and any skincare product paired with them needs SFDA (Saudi) or MOHAP (UAE). The UAE at-home beauty-device market is growing about 8% a year (USD 113M in 2025 to USD 166M by 2030), so demand is real — but clearance cannot be fixed after arrival. Plan the certificate before the goods sail.'),
    ('Can I private-label these fashion and beauty products at low MOQ?',
     'Yes. Our catalog carries MOQs as low as 10 units (moissanite), 12 (bangles), 20 (rings, abayas), 30 (LED masks, slides) and 50 (massagers, lingerie). At those volumes a China factory can add your logo to the packaging and, for Saudi-bound goods, your Arabic label. Low MOQ is exactly what lets a Gulf creator or small shop test a trend without a container.'),
    ('What MOQ do the trending 2026 products need from China?',
     'Roughly: sand-gold jewelry 12–30 units, moissanite 10–20 units, LED / EMS beauty devices 30–100 units, plus-size abaya 20 units, plus-size shoes 30 units. All are air-shippable in small batches. That is the opposite of container-scale buying and matches how Gulf social-commerce sellers actually launch.'),
]

def trend_body():
    wa = wa_link('Hi SourceToGulf! I want to source the 2026 Gulf trends — sand-gold jewelry, moissanite, beauty devices, modest fashion — from China at low MOQ with samples and compliant shipping. Can you help?')
    return (
'<section class="sec hero-sec"><div class="wrap">'
'<span class="kicker">Gulf Sourcing Trends · 2026</span>'
'<h1>What Gulf Buyers Are Sourcing From China in 2026 — and the Products Behind the Demand</h1>'
'<p class="lead">Gulf consumers spend more on fashion, jewelry and personal care than almost any other region. The numbers are specific: the UAE jewelry market is <b>USD 5.3 billion in 2026</b> (gold alone is <b>59%</b> of it, diamond <b>21%</b>), the Middle East &amp; Africa beauty-and-personal-care market is <b>USD 26.3 billion in 2025</b>, and UAE at-home beauty devices are growing about <b>8% a year</b>. We see the same shift in what Gulf buyers actually order from us — gold-tone "sand gold" jewelry, moissanite, LED beauty masks, modest abayas. This guide maps each rising trend to the products you can source from China at low MOQ, with samples and compliant shipping.</p>'
'<p class="sub">By <b>Robin Gu</b>, Founder · SourceToGulf · Updated 27 Aug 2026 · 10 min read</p>'
'<div class="cta-row">'
'<a class="btn-wa" href="' + wa + '" target="_blank" rel="noopener">💬 Source the 2026 trends</a>'
'<a class="btn-ghost" href="/category-fashion.html">See jewelry →</a>'
'</div>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>1. Sand-gold jewelry — the affordable-luxury entry point</h2></div>'
'<p>The UAE jewelry market is set at <b>USD 5.3 billion for 2026</b>, heading to USD 8.87 billion by 2035 (CAGR 5.9%). Gold is <b>59%</b> of value and diamond <b>21%</b>, and lab-grown and affordable-luxury styles are the fastest-growing slice. At the same time, rising counterfeit products are pushing Gulf buyers toward <b>branded and custom</b> pieces they can trust. That is exactly where "sand gold" (沙金) fits: <b>18K PVD gold-plated 316L stainless steel</b> — waterproof, tarnish-free, the gold look without the gold price.</p>'
'<p>What we actually stock and source in this category:</p>'
'<ul class="bullets">'
'<li><b>18K PVD 316L stacking ring set (5 pcs, waterproof)</b> — MOQ <b>20</b>, ~¥16 FOB. Link: <a href="/category-fashion.html">Hijab accessories &amp; jewelry</a></li>'
'<li><b>18K gold-plated 316L chunky bangle (tarnish-free)</b> — MOQ <b>12</b>, ~¥18 FOB</li>'
'<li><b>Gold-plated layered necklace with cubic-zirconia accent (hijab-friendly)</b> — MOQ <b>30</b>, ~¥12 FOB</li>'
'</ul>'
'<p>These are the products Gulf buyers message us about: gold aesthetic, low MOQ, customisable, ship-ready.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>2. Moissanite — the lab-grown gemstone wave</h2></div>'
'<p>Lab-grown stones are rising fast across the UAE, where diamond is already 21% of the jewelry market by value. <b>Moissanite</b> — D-colour, VVS, shipped with a GRA certificate — delivers more fire than diamond at a fraction of the price, and sits squarely in the affordable-luxury and bridal space. It is sold as moissanite, not mislabelled as diamond, which matters for both customs and customer trust.</p>'
'<ul class="bullets">'
'<li><b>2ct moissanite solitaire ring (D/VVS, GRA, S925)</b> — MOQ <b>10</b>, ~¥42 FOB</li>'
'<li><b>Moissanite tennis bracelet (full ice-out, 316L, GRA stones)</b> — MOQ <b>10</b>, ~¥55 FOB</li>'
'<li><b>1ct moissanite stud earrings (D/VVS pair, S925)</b> — MOQ <b>20</b>, ~¥22 FOB</li>'
'</ul>'
'<p>All three are in our live catalog — a Gulf creator can launch a moissanite line at a 10-unit MOQ and air-ship a test batch.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>3. Beauty devices — the at-home boom</h2></div>'
'<p>The UAE at-home beauty-device market is <b>USD 113 million in 2025</b>, projected to <b>USD 166 million by 2030</b> (CAGR ~8%). LED masks surged after COVID, Dubai alone has <b>400+ beauty clinics</b>, and mid-range devices — many from China — are taking share from EU/US brands on price. The products Gulf buyers want are low-MOQ and private-label friendly:</p>'
'<ul class="bullets">'
'<li><b>7-color LED light-therapy face mask (silicone, USB rechargeable)</b> — MOQ <b>30</b>, ~¥58 FOB. Link: <a href="/category-beauty-toys.html">Beauty tools</a></li>'
'<li><b>3-in-1 EMS neck &amp; face firming massager (heat + vibration)</b> — MOQ <b>50</b>, ~¥24 FOB</li>'
'<li><b>Stainless steel ice roller &amp; gua sha set (de-puff, cooling)</b> — MOQ <b>100</b>, ~¥9 FOB</li>'
'<li><b>Electric scalp massager (waterproof)</b> — MOQ <b>50</b>, ~¥18 FOB</li>'
'</ul>'
'<p>Note: LED and EMS devices are electronics, so they need ECAS (UAE) or SABER (Saudi) conformity — plan the certificate before the goods sail.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>4. Modest fashion &amp; plus-size — the audience nobody serves well</h2></div>'
'<p>Gulf modest-fashion buyers are loyal and have a low return rate, but most suppliers ignore plus-size and Muslim-compliant cuts. Our catalog fills that gap with real, shippable SKUs:</p>'
'<ul class="bullets">'
'<li><b>Plus-size embroidered batwing abaya (Nida crepe, gold thread)</b> — MOQ <b>20</b>, ~¥78 FOB. Link: <a href="/category-modest-fashion.html">Plus-size &amp; modest fashion</a></li>'
'<li><b>Plus-size flat slide sandal (wide fit, soft gold)</b> — MOQ <b>30</b>, ~¥28 FOB. Link: <a href="/category-women-shoes.html">Plus-size women\'s shoes</a></li>'
'<li><b>Plus-size full-coverage comfort bra &amp; brief set</b> — MOQ <b>50</b>, ~¥16 FOB. Link: <a href="/category-lingerie.html">Plus-size comfort essentials</a></li>'
'</ul>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>5. How Gulf buyers actually source these from China</h2></div>'
'<p>None of the above needs a container. The composite path we run is the same one a creator or small shop uses to ride a trend:</p>'
'<ol class="bullets">'
'<li><b>Shortlist</b> the SKUs above (or send us a photo of what you saw sell).</li>'
'<li><b>Samples to your door</b> in the UAE or Saudi — approve the exact piece before you commit.</li>'
'<li><b>Private-label packaging</b> with your logo; Arabic labels included for Saudi-bound goods.</li>'
'<li><b>Pre-book compliance</b> — ECAS/SABER for devices, SFDA/MOHAP for skincare — before shipping.</li>'
'<li><b>Air-ship a low-MOQ batch</b> (days, not weeks) and list while the trend is live.</li>'
'</ol>'
'<div class="rel-grid">'
'<a class="rel-card" href="/category-fashion.html"><span>Hijab accessories &amp; jewelry</span><b>Sand gold + moissanite SKUs</b></a>'
'<a class="rel-card" href="/category-beauty-toys.html"><span>Beauty tools</span><b>LED masks, EMS, rollers</b></a>'
'<a class="rel-card" href="/category-modest-fashion.html"><span>Modest fashion</span><b>Plus-size abayas</b></a>'
'<a class="rel-card" href="/category-women-shoes.html"><span>Women\'s shoes</span><b>Plus-size slides</b></a>'
'<a class="rel-card" href="/category-lingerie.html"><span>Comfort essentials</span><b>Plus-size lingerie</b></a>'
'<a class="rel-card" href="/blog/skincare-private-label-china-to-saudi-uae.html"><span>Skincare private label</span><b>The 4th trend: personal care</b></a>'
'</div>'
'</div></section>'

'<section class="sec alt"><div class="wrap" style="text-align:center">'
'<div class="cta-box">'
'<h2>Written by Robin Gu, Founder</h2>'
'<p>We source the products Gulf buyers are actually ordering in 2026 — sand-gold jewelry, moissanite, beauty devices, modest fashion — at low MOQ, with samples to your door and compliant shipping to the UAE and Saudi. Send the trend you want to ride; we find the source.</p>'
'<a class="wa-btn" href="' + wa + '" target="_blank" rel="noopener">💬 Source the 2026 trends</a>'
'</div>'
'</div></section>'
    )

DELIVERY_FAQ = [
    ('Can you send a physical sample before I commit to a full order?',
     'Yes. For every product line we ship a real sample to your door before bulk production - for example a sand-gold ring (MOQ 20, from CNY 16/pc), a 2-carat moissanite ring (MOQ 10, from CNY 42/pc), or an LED beauty mask (MOQ 30, from CNY 58/pc). You check weight, finish, stone quality and packaging, then we lock the spec. Sampling typically takes 3-7 days and air shipping to Dubai or Riyadh runs 3-5 days.'),
    ('What does private-label packaging include for Gulf brands?',
     'Private-label means the product carries your brand, not the factory\'s. We produce custom boxes, hang tags and inserts, and apply Arabic labels where Saudi SFDA or UAE MOHAP/ECAS require them. For beauty and cosmetics the Arabic ingredient and usage text is a compliance step, not a nice-to-have - it is checked before the container loads.'),
    ('How long from sample approval to a loaded container?',
     'A typical path: sample approval (3-7 days) then private-label packaging proof (3-5 days) then bulk production and QC (15-25 days by category) then container loading with SABER/ECAS filed. Sea freight to Jebel Ali is about 18-25 days; air is faster but costs more per kg. The timeline is set by the category and order size.'),
    ('Do you handle SABER and ECAS before the container ships?',
     'Yes. For Saudi the SABER PC and SC certificates and the 12-digit HS code are confirmed before loading; for the UAE the ECAS / GCC conformity and Arabic labels are in place before shipment. The certificate is filed by the importer of record - we coordinate it on your behalf so the goods clear instead of sitting at the border.'),
    ('What is the minimum order if I start with one product line?',
     'Low. Most lines start at a small MOQ - sand-gold rings from 20 pcs, moissanite from 10 pcs, LED masks from 30 pcs, modest abaya from 20 pcs. You can launch one SKU, validate it with a sample and a small batch, then expand. That is the point of sourcing without a container.'),
]

def delivery_body():
    wa = wa_link('Hi SourceToGulf! I want to see a real sample of [product] with my packaging proof sent to my door in the Gulf. Can you quote the sample and a small batch?')
    return (
'<section class="sec hero-sec"><div class="wrap">'
'<span class="kicker">Our Delivery Process · Updated Aug 2026</span>'
'<h1>From Sample to Container: How We Deliver China Sourcing to the Gulf</h1>'
'<p class="lead">Gulf buyers do not choose a supplier from a product photo. They choose on proof you can deliver: a real sample in hand, clean private-label packaging, a shipment that clears customs, and a container that actually loads. This is the exact path we run for every order - sand-gold jewelry, moissanite, beauty devices and modest fashion - from the first sample to the loaded container. No stock photos, just the steps a buyer sees.</p>'
'<p class="sub">By <b>Robin Gu</b>, Founder · SourceToGulf · Updated 27 Aug 2026 · 8 min read</p>'
'<div class="cta-row">'
'<a class="btn-wa" href="' + wa + '" target="_blank" rel="noopener">💬 Start with a sample</a>'
'<a class="btn-ghost" href="/products.html">See real products →</a>'
'</div>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Step 1 — Sample proofing: you see the real item first</h2></div>'
'<p>Before any bulk order, we ship a physical sample of the exact SKU you will sell. You check the weight, the finish, the stone, the clasp - not a catalogue render. Example starting points from our live catalogue:</p>'
'<ul class="bullets">'
'<li><b>Sand-gold ring</b> — 18K PVD on 316L stainless, MOQ 20, from CNY 16/pc</li>'
'<li><b>2-carat moissanite ring</b> — D/VVS, GRA-certified, MOQ 10, from CNY 42/pc</li>'
'<li><b>LED beauty mask</b> — MOQ 30, from CNY 58/pc</li>'
'</ul>'
'<div class="img-slot"><div class="hint"><b>Real photo: sample in hand</b>Replace with a photo of the actual sample you received - weight, finish, stone close-up.</div></div>'
'<p>Sampling typically takes 3-7 days; air shipping to Dubai or Riyadh is 3-5 days. You approve the spec before we move on.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Step 2 — Private-label packaging: it carries your brand</h2></div>'
'<p>The product leaves the factory with your brand, not theirs. We produce custom boxes, hang tags and inserts, and apply Arabic labels where Saudi SFDA or UAE MOHAP/ECAS require them. For cosmetics the Arabic ingredient and usage text is a compliance step checked before the container loads - not after.</p>'
'<div class="img-slot"><div class="hint"><b>Real photo: custom box &amp; label</b>Replace with a shot of the custom box, hang tag and Arabic label for the client brand.</div></div>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Step 3 — Sample shipping to your door</h2></div>'
'<p>Once packaging is proofed, we send a full sample kit - product plus branded packaging - to your address in the Gulf by air (3-5 days to DXB/RUH). This is the moment a buyer confirms the unboxing experience their own customers will get.</p>'
'<div class="img-slot"><div class="hint"><b>Real photo: sample parcel &amp; waybill</b>Replace with the shipped sample box and the courier waybill to Dubai / Riyadh.</div></div>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Step 4 — Factory stock-up and QC</h2></div>'
'<p>On sample approval we move to bulk production. Goods are made, then checked against the approved sample for weight, finish and packaging. Lead time is 15-25 days by category. This is where most delays are prevented - by locking the spec at Step 1, not arguing about it at the port.</p>'
'<div class="img-slot"><div class="hint"><b>Real photo: production line / QC bench</b>Replace with a photo of the bulk batch being made or quality-checked against the sample.</div></div>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Step 5 — Container loading and compliant shipment</h2></div>'
'<p>For Saudi, the SABER PC and SC certificates and the 12-digit HS code are confirmed before loading; for the UAE, ECAS / GCC conformity and Arabic labels are in place. The container then ships - sea freight to Jebel Ali about 18-25 days, or air for faster turns. The certificate is filed by the importer of record; we coordinate it so goods clear instead of sitting at the border.</p>'
'<div class="img-slot"><div class="hint"><b>Real photo: container loading</b>Replace with a photo of the actual container being loaded at the factory or port.</div></div>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Why this sequence wins Gulf buyers</h2></div>'
'<p>A Middle East buyer evaluating a supplier is really asking three things: can you show me the real item, can you put my brand on it, and can you get it here without a customs problem. Running the sample to packaging to sample-ship to stock-up to container path in the open answers all three before a single message is sent. It is the opposite of a product grid - and it is what competitors rarely show.</p>'
'<div class="rel-grid">'
'<a class="rel-card" href="/products.html"><span>Real products</span><b>Sand-gold, moissanite, beauty, modest fashion</b></a>'
'<a class="rel-card" href="/category-fashion.html"><span>Fashion &amp; jewelry</span><b>MOQ from 10-20 pcs</b></a>'
'<a class="rel-card" href="/blog/skincare-private-label-china-to-saudi-uae.html"><span>Private-label skincare</span><b>OEM, Arabic labels, SFDA</b></a>'
'<a class="rel-card" href="/shipping/china-to-saudi-arabia.html"><span>Saudi shipping &amp; SABER</span><b>Compliance before loading</b></a>'
'<a class="rel-card" href="/blog/gulf-trends-2026-china-sourcing.html"><span>2026 Gulf trends</span><b>What buyers source now</b></a>'
'<a class="rel-card" href="/solutions.html"><span>Solutions by buyer type</span><b>Influencer · Brand · Reseller</b></a>'
'</div>'
'</div></section>'

'<section class="sec"><div class="wrap" style="text-align:center">'
'<div class="cta-box">'
'<h2>Want to see your own sample path?</h2>'
'<p>Send the product you want to test. We ship a real sample with your packaging proof to your door, then quote one landed price to Dubai or Riyadh.</p>'
'<a class="wa-btn" href="' + wa + '" target="_blank" rel="noopener">💬 Start with a sample</a>'
'</div>'
'</div></section>'
    )

# ===========================================================================
# 文章 8: 小批量服装定制中国采购——海湾买家实操指南（2026）
# 热词来源: Robin 3个真实客户（沙特纯棉睡衣品牌Somayah、沙特原创皮草品牌Nuo、迪拜代购）
# 问了一堆问题却不知道背后是一个完整流程 → 科普+引导正确沟通方式
# 角度: 大站写 "What is MOQ"；我们写 "How to as a Gulf buyer actually get small-batch done"
# ===========================================================================
CLOTHING_CUSTOM_FAQ = [
    ('What is the minimum order quantity for custom clothing from China?',
     'It depends on the product type. Basic T-shirts and simple women\'s tops can go as low as 100\u2013300 pieces per style. Pyjamas and loungewear are typically 200\u2013500 pieces. Denim ranges from 300\u2013800 pieces. Fur, leather or complex fashion pieces may treat 50\u2013100 pieces as a small order. But the real MOQ driver is not just quantity \u2014 it is the number of styles, colours, sizes and processes. A "100-piece" order split across 5 styles, 3 colours and 4 sizes is a very complex production structure that pushes unit cost up.'),
    ('I want 100% cotton. Is that enough information for a factory to quote?',
     'No. "100% cotton" tells the factory the fibre content, but not how the fabric should perform. You also need to specify: GSM (grams per square metre \u2014 180\u2013240 GSM is typical for cotton pyjamas), yarn count, knit type (single jersey, double jersey, interlock, poplin), hand feel (soft/brushed vs. crisp/structured), and whether the fabric needs pre-shrinking or is suitable for printing/embroidery. Two garments both labelled 100% cotton but made from 180 GSM single jersey vs. 240 GSM interlock will feel, drape and cost completely differently.'),
    ('Why can\'t you give me a final DDP price on the first call?',
     'Because the final cost changes with each variable that gets locked during the process. Fabric prices fluctuate, exchange rates move, production quantity affects per-unit fixed costs (pattern-making, screen printing set-up, embroidery digitising), packaging size changes the shipping volume, and the shipping mode (air vs. sea) and customs clearance method both shift the landed number. A responsible approach is to give a budget range upfront, then confirm the exact figure after the sample, packaging, quantity and shipping method are locked. Any fixed DDP price given before those are confirmed is an estimate, not a commitment.'),
    ('How much do samples cost for custom clothing?',
     'Sample cost is not just "one piece of clothing." For a custom design it typically includes: pattern-making (200\u2013500 CNY per style), fabric procurement (sometimes a whole roll if the mill does not stock the exact GSM), printing or embroidery set-up (screen charge or digitising fee), and courier to the Gulf (first-kg air rate). For a basic cotton T-shirt with an existing pattern, one sample runs roughly 300\u2013800 CNY total; for a fully custom design with new pattern and print, expect 800\u20131,500 CNY. Samples are risk control \u2014 they prevent a far larger loss on a bulk order that does not match expectations.'),
    ('Can you handle everything from factory sourcing to DDP delivery to the Gulf?',
     'Yes, but the services fall into three separate scopes with different cost structures. (1) Production: factory sourcing, fabric sourcing, sampling, production, quality control. (2) Branding: main label, care label, hangtag, custom packaging, barcode. (3) Logistics: consolidation, pre-shipment inspection, customs filing, sea/air freight, destination clearance, duty/VAT, last-mile delivery. Each scope has its own cost and liability boundary. A composite sourcing partner coordinates all three, but you need to confirm which ones you need so the quote is accurate.'),
    ('What information should I prepare before asking for a quote?',
     'A clear product spec sheet with these 12 points: (1) product category (pyjamas, T-shirt, denim, fur, etc.), (2) fabric (100% cotton, denim, velvet, fur, leather), (3) GSM or weight (e.g. 200 GSM, 12 oz denim), (4) number of styles, (5) colours per style, (6) size range (S\u2013XXL, Gulf sizing, EU sizing), (7) estimated quantity per style, (8) processes (print, embroidery, wash, pleat, splice), (9) packaging (generic or branded), (10) target market (Saudi, UAE, Qatar, etc.), (11) delivery term (FOB, CIF, DDP), (12) private-label needs (main label, care label, hangtag, polybag). The more complete this sheet is, the faster and more accurate the quote.'),
]

def clothing_custom_body():
    wa = wa_link('Hi SourceToGulf! I am starting a fashion brand and need small-batch custom clothing from China. Can you help with factory sourcing, sampling, and shipping to the Gulf?')
    return (
'<section class="sec hero-sec"><div class="wrap">'
'<span class="kicker">Clothing Sourcing · Updated Sep 2026</span>'
'<h1>Small-Batch Clothing Customization From China: What Gulf Buyers Must Know (2026)</h1>'
'<p class="lead">Small-batch custom clothing from China is entirely possible \u2014 but "small" must be defined precisely, and "100% cotton" is not enough for a factory to quote. MOQ varies by product type: basic T-shirts 100\u2013300 pieces, pyjamas 200\u2013500, denim 300\u2013800, fur/leather 50\u2013100. A 100-piece order split across 5 styles \u00d7 3 colours \u00d7 4 sizes is structurally more complex than 100 pieces of one SKU. Fabric specification requires GSM, knit type and hand feel beyond fibre content. Samples are not free because they carry pattern-making, set-up and courier costs. And a final DDP price cannot be accurate until sample, packaging, quantity and shipping mode are locked. This guide maps the full process \u2014 from product spec sheet to landed delivery \u2014 based on real orders shipped to Saudi Arabia, the UAE and Bahrain.</p>'
'<p class="sub">By <b>Robin Gu</b>, Founder \u00b7 SourceToGulf \u00b7 Updated 21 Sep 2026 \u00b7 12 min read</p>'
'<div class="cta-row">'
'<a class="btn-wa" href="' + wa + '" target="_blank" rel="noopener">\U0001f4ac Help me plan my first clothing batch</a>'
'<a class="btn-ghost" href="/category-fashion.html">Fashion product lines \u2192</a>'
'</div>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>"I want a small-batch trial order" \u2014 what that actually means</h2></div>'
'<p>Many new Gulf fashion brands lead with: <em>"I want to start small, test the market, then reorder if it sells."</em> That is a reasonable strategy. But in garment manufacturing, "small" must be defined precisely, because the definition changes by product category.</p>'
'<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">'
'<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Product type</th><th style="padding:10px 12px;text-align:left">Typical small-batch range</th><th style="padding:10px 12px;text-align:left">Key MOQ driver</th></tr></thead>'
'<tbody>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Basic T-shirts / simple tops</td><td style="padding:10px 12px">100\u2013300 pcs / style</td><td style="padding:10px 12px">Colour count + print set-up</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">Pyjamas / loungewear</td><td style="padding:10px 12px">200\u2013500 pcs / style</td><td style="padding:10px 12px">Fabric MOQ + trims</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Denim / jeans</td><td style="padding:10px 12px">300\u2013800 pcs / style</td><td style="padding:10px 12px">Wash process + fabric minimum</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">Fur / leather / complex fashion</td><td style="padding:10px 12px">50\u2013100 pcs / style</td><td style="padding:10px 12px">Material sourcing + craftsmanship</td></tr>'
'</tbody></table>'
'<p>But quantity alone does not determine cost. <b>Style count, colour count, size count, and process count</b> all affect MOQ and unit price. A client saying "I only need 100 pieces" sounds small \u2014 but if those 100 pieces span 5 styles \u00d7 3 colours \u00d7 4 sizes, the factory faces a very fragmented production structure. The effective SKU count is 60, not 1, and the unit price will reflect that complexity.</p>'
'<p>The right question is not "Can you do small?" but <b>"Given my style/colour/size structure, what is the practical minimum?"</b></p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>"I need 100% cotton" \u2014 fibre content is not enough</h2></div>'
'<p>Many Gulf buyers specify <em>"100% cotton, no blend, no modal"</em> \u2014 which shows they understand fibre content and care about quality. But for a sourcing team or factory, that specification alone is incomplete. Fabric performance and cost depend on at least seven variables beyond fibre content:</p>'
'<ul class="bullets">'
'<li><b>GSM (grams per square metre)</b> \u2014 180 GSM feels light and summery; 240 GSM feels substantial. The same "100% cotton" label covers both.</li>'
'<li><b>Yarn count</b> \u2014 finer yarn (higher count) is smoother and more expensive.</li>'
'<li><b>Knit / weave type</b> \u2014 single jersey, double jersey (interlock), piqu\u00e9, poplin, waffle \u2014 each drapes and stretches differently.</li>'
'<li><b>Hand feel</b> \u2014 soft/brushed (common for pyjamas) vs. crisp/structured (better for tailored pieces).</li>'
'<li><b>Shrinkage rate</b> \u2014 unpre-shrunk cotton can shrink 5\u20138% after wash; pre-shrunk fabric costs more but avoids returns.</li>'
'<li><b>Colour fastness</b> \u2014 dark dyes on cotton may bleed; reactive-dyed fabric holds colour better.</li>'
'<li><b>Print / embroidery compatibility</b> \u2014 not every cotton knit takes screen print or DTG well.</li>'
'</ul>'
'<p>For a women\'s cotton pyjama brand, the next question after "100% cotton" is: <b>"180 GSM, 200 GSM, 220 GSM or 240 GSM? Combed or carded? Single jersey or interlock? Soft-hand or structured?"</b> Two fabrics both labelled 100% cotton but built on 180 GSM single jersey vs. 240 GSM interlock will look, feel and cost completely differently. A factory cannot quote accurately until these are confirmed.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Why a product spec sheet should come before a price request</h2></div>'
'<p>Many buyers send a long list of questions in the first message \u2014 product photos, specifications, fabric composition, GSM, MOQ, sample price, production cost, packaging, shipping, landed price. These are all valid questions, but they cannot all be answered accurately at once. Custom clothing is not a catalogue lookup; most numbers depend on choices that have not been made yet.</p>'
'<p>The most efficient first step is not "Give me a price" but <b>"Here is my product spec sheet."</b> A clear spec sheet for a clothing order should include:</p>'
'<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">'
'<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">#</th><th style="padding:10px 12px;text-align:left">Item</th><th style="padding:10px 12px;text-align:left">Example</th></tr></thead>'
'<tbody>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">1</td><td style="padding:10px 12px"><b>Category</b></td><td style="padding:10px 12px">Pyjamas, T-shirt, denim, fur</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">2</td><td style="padding:10px 12px"><b>Fabric</b></td><td style="padding:10px 12px">100% cotton / denim / velvet / leather</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">3</td><td style="padding:10px 12px"><b>GSM / weight</b></td><td style="padding:10px 12px">200 GSM; 12 oz denim</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">4</td><td style="padding:10px 12px"><b>Style count</b></td><td style="padding:10px 12px">3 styles per category</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">5</td><td style="padding:10px 12px"><b>Colours per style</b></td><td style="padding:10px 12px">2\u20133 colours</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">6</td><td style="padding:10px 12px"><b>Size range</b></td><td style="padding:10px 12px">S\u2013XXL (Gulf sizing)</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">7</td><td style="padding:10px 12px"><b>Estimated qty / style</b></td><td style="padding:10px 12px">200 pieces first order</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">8</td><td style="padding:10px 12px"><b>Processes</b></td><td style="padding:10px 12px">Print / embroidery / wash / pleat</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">9</td><td style="padding:10px 12px"><b>Packaging</b></td><td style="padding:10px 12px">Generic or branded box/bag</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">10</td><td style="padding:10px 12px"><b>Target market</b></td><td style="padding:10px 12px">Saudi Arabia / UAE / Qatar</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">11</td><td style="padding:10px 12px"><b>Delivery term</b></td><td style="padding:10px 12px">FOB / CIF / DDP</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">12</td><td style="padding:10px 12px"><b>Private-label</b></td><td style="padding:10px 12px">Main label + care label + hangtag</td></tr>'
'</tbody></table>'
'<p>Once these 12 points are clear, every downstream question \u2014 MOQ, sample cost, unit price, shipping, landed cost \u2014 can be answered quickly and accurately. Without them, any number given is a guess.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Sample costs: not an expense, but risk control</h2></div>'
'<p>Many first-time buyers say <em>"I want to see a sample first"</em> \u2014 which is exactly the right approach. A professional buyer always samples before committing to bulk. But samples in custom clothing are not free, because they carry real production costs:</p>'
'<ul class="bullets">'
'<li><b>Pattern-making</b> \u2014 200\u2013500 CNY per style; a factory cannot cut fabric without a pattern.</li>'
'<li><b>Fabric procurement</b> \u2014 if the exact GSM/colour is not in stock, the mill may require a minimum roll (often 50\u2013100 kg).</li>'
'<li><b>Print / embroidery set-up</b> \u2014 screen-making for print, or digitising for embroidery, each costs 200\u2013600 CNY regardless of quantity.</li>'
'<li><b>Courier to the Gulf</b> \u2014 air shipping a 0.5\u20131 kg sample pack to Riyadh or Dubai runs 120\u2013180 CNY at current rates.</li>'
'</ul>'
'<p>For a basic T-shirt using an existing factory pattern, a sample totals roughly 300\u2013800 CNY. For a fully custom design with new pattern and print, expect 800\u20131,500 CNY. Compared to the cost of a 200-piece bulk order that arrives wrong, the sample is cheap insurance. <b>Sample cost is risk control, not overhead.</b></p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Why MOQ is driven by process, not just willingness</h2></div>'
'<p>"Why is the MOQ so high? I just want to test the market with 50 or 100 pieces."</p>'
'<p>The reason is fixed cost. Every custom order carries production set-up costs that do not scale with quantity:</p>'
'<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">'
'<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Fixed cost item</th><th style="padding:10px 12px;text-align:left">Typical range (CNY)</th><th style="padding:10px 12px;text-align:left">Notes</th></tr></thead>'
'<tbody>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Fabric minimum</td><td style="padding:10px 12px">500\u20132,000</td><td style="padding:10px 12px">Mill will not dye/print 5 kg</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">Pattern + grading</td><td style="padding:10px 12px">200\u2013500 / style</td><td style="padding:10px 12px">Same whether you make 50 or 500</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Screen print set-up</td><td style="padding:10px 12px">300\u2013600 / colour</td><td style="padding:10px 12px">Per screen, not per shirt</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">Embroidery digitising</td><td style="padding:10px 12px">200\u2013500 / design</td><td style="padding:10px 12px">One-time file creation</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Wash process</td><td style="padding:10px 12px">1,000\u20133,000 / batch</td><td style="padding:10px 12px">Denim wash has minimum tank load</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">Packaging customisation</td><td style="padding:10px 12px">1,000+ for MOQ 1,000 boxes</td><td style="padding:10px 12px">Print set-up on rigid boxes</td></tr>'
'</tbody></table>'
'<p>At 200 pieces, these fixed costs spread across a manageable denominator. At 50 pieces, they dominate \u2014 the per-unit cost can double or triple. For a new brand the practical strategy is: start with fewer styles and colours (reduce complexity, not quantity), accept a higher first-order unit cost as market validation, and scale the order once the product sells. <b>Small batch is doable; small batch at low cost is not.</b></p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Three service scopes buyers often mix together</h2></div>'
'<p>A common first message combines everything: <em>"Can you make the product, do my labels, pack it, inspect it, clear customs and DDP to my door?"</em></p>'
'<p>The answer is yes \u2014 but these are three distinct service scopes, each with different costs and liability boundaries:</p>'
'<div class="grid3">'
'<div class="card">'
'<div class="em">\u270f\ufe0f</div>'
'<h3>1. Production</h3>'
'<p>Factory sourcing, fabric sourcing, pattern-making, sampling, production, in-line QC, final inspection.</p>'
'</div>'
'<div class="card">'
'<div class="em">\U0001f3e0</div>'
'<h3>2. Branding</h3>'
'<p>Main label, care label, hangtag, branded polybag, custom retail packaging, barcode, size sticker.</p>'
'</div>'
'<div class="card">'
'<div class="em">\U0001f6d2</div>'
'<h3>3. Logistics</h3>'
'<p>Consolidation, pre-shipment inspection, customs filing, sea/air freight, destination clearance, duty + VAT, last-mile delivery.</p>'
'</div>'
'</div>'
'<p style="margin-top:18px">A composite sourcing partner coordinates all three, but the quote must break them out so you know what you are paying for and where the risk sits. Packaging MOQ (1,000+ boxes) is a separate constraint from production MOQ. Shipping mode (air vs. sea) is a separate decision from product cost. Each scope adds cost; the buyer needs to confirm which ones are needed upfront.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Why a "final landed price" is always an estimate until the process finishes</h2></div>'
'<p>Buyers often ask: <em>"Just tell me the total cost to my door per piece."</em> This is understandable \u2014 but it must be stated clearly: <b>before the sample, packaging, quantity and shipping mode are confirmed, every landed price is an estimate.</b></p>'
'<p>The variables that shift the final number:</p>'
'<ul class="bullets">'
'<li><b>Fabric price</b> \u2014 cotton prices move weekly on commodity markets.</li>'
'<li><b>Exchange rate</b> \u2014 CNY/AED fluctuates; a 2% shift changes the landed number noticeably.</li>'
'<li><b>Production quantity</b> \u2014 200 pieces vs. 500 pieces changes the per-unit share of fixed costs.</li>'
'<li><b>Packing dimensions</b> \u2014 a branded rigid box is larger than a polybag, which increases CBM and freight.</li>'
'<li><b>Shipping mode</b> \u2014 air freight costs 4\u20136x sea freight per kg; transit time differs by 3\u20134 weeks.</li>'
'<li><b>Duty and VAT</b> \u2014 Saudi 15% VAT vs. UAE 5% VAT; ECAS vs. SABER fees; inspection holds.</li>'
'</ul>'
'<p>The responsible approach is: give a <b>budget range</b> upfront based on comparable orders, then confirm the final figure after every variable is locked. A sourcing partner who gives a fixed DDP price before sampling is either guessing or padding \u2014 neither protects the buyer.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>The correct sequence: from spec sheet to delivered order</h2></div>'
'<p>For a new Gulf fashion brand, the practical process looks like this:</p>'
'<div class="steps">'
'<div class="step"><div class="n">1</div><h3>Spec sheet</h3><p>Define category, fabric, GSM, styles, colours, sizes, qty, processes, packaging, target market.</p></div>'
'<div class="step"><div class="n">2</div><h3>Factory match</h3><p>Sourcing partner shortlists 2\u20133 factories experienced in your product type and sends fabric/option photos.</p></div>'
'<div class="step"><div class="n">3</div><h3>Sample</h3><p>Factory makes sample; shipped to your door for approval. You confirm fit, fabric, colour, print.</p></div>'
'<div class="step"><div class="n">4</div><h3>Quote lock</h3><p>With sample approved + packaging confirmed + quantity fixed, the sourcing partner gives a final landed quote.</p></div>'
'</div>'
'<div class="steps" style="margin-top:16px">'
'<div class="step"><div class="n">5</div><h3>Production</h3><p>Factory runs bulk; in-line QC and pre-shipment inspection (photos/video) before goods leave.</p></div>'
'<div class="step"><div class="n">6</div><h3>Branding</h3><p>Labels, hangtags, branded packaging applied; Arabic labelling for Saudi/UAE compliance.</p></div>'
'<div class="step"><div class="n">7</div><h3>Ship + clear</h3><p>Consolidate, file SABER/ECAS, ship air or sea, clear customs, pay duty/VAT, deliver to your door.</p></div>'
'<div class="step"><div class="n">8</div><h3>Reorder</h3><p>Sample approved \u2192 reorder is fast: same factory, same spec, same price \u2014 no sampling cost next time.</p></div>'
'</div>'
'<p style="margin-top:18px">Skipping steps (e.g. going straight to price without a spec sheet, or ordering bulk without sampling) is the most common cause of cost overruns, quality disputes and missed deadlines.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Common mistakes new Gulf fashion brands make</h2></div>'
'<ul class="bullets">'
'<li><b>Asking "what is your lowest price?" before defining the product.</b> Without a spec sheet, any price is a guess \u2014 and the factory will guess high to protect itself.</li>'
'<li><b>Confusing "100% cotton" with a complete fabric spec.</b> The factory needs GSM, knit type and hand feel to quote accurately.</li>'
'<li><b>Ordering bulk without sampling.</b> A sample that costs 1,000 CNY prevents a 30,000 CNY mistake on a bad bulk order.</li>'
'<li><b>Splitting 100 pieces across 5 styles and 4 sizes.</b> Fragmented production structure drives unit cost above what the market will bear.</li>'
'<li><b>Expecting branded packaging at the same MOQ as the garment.</b> Custom printed boxes usually require 1,000+ pieces; polybags and labels are more flexible.</li>'
'<li><b>Asking for a fixed DDP price before quantity and shipping mode are confirmed.</b> The number will change; a budget range is honest, a fixed quote is not.</li>'
'</ul>'
'<div class="rel-grid">'
'<a class="rel-card" href="/category-fashion.html"><span>Fashion products</span><b>Clothing, pyjamas, modest wear</b></a>'
'<a class="rel-card" href="/blog/sample-to-container-delivery-journey.html"><span>Sample to container</span><b>The full sourcing process</b></a>'
'<a class="rel-card" href="/services/custom-branding-packaging.html"><span>Custom branding</span><b>Labels, packaging, Arabic</b></a>'
'<a class="rel-card" href="/blog/how-to-import-from-china-to-saudi-arabia.html"><span>Saudi import guide</span><b>Duty, SABER, VAT, timelines</b></a>'
'<a class="rel-card" href="/for-small-businesses.html"><span>For small businesses</span><b>Low-MOQ sourcing playbook</b></a>'
'<a class="rel-card" href="/blog/landed-cost-china-to-gulf-explained.html"><span>Landed cost explained</span><b>Every fee to your door</b></a>'
'</div>'
'</div></section>'

'<section class="sec alt"><div class="wrap" style="text-align:center">'
'<div class="cta-box">'
'<h2>Written by Robin Gu, Founder</h2>'
'<p>We help Gulf fashion brands launch from China with small-batch custom clothing: factory sourcing, fabric specification, sampling to your door, private-label branding, and compliant delivery to Saudi Arabia, the UAE, Qatar, Kuwait, Bahrain and Oman. Send us your product spec sheet and we will map the timeline and budget.</p>'
'<a class="wa-btn" href="' + wa + '" target="_blank" rel="noopener">\U0001f4ac Send my product spec sheet</a>'
'</div>'
'</div></section>'
    )

# ===========================================================================
# 文章 9: 快时尚级工厂对小订单意味着什么（2026-09-28）
# 热词来源: "fast fashion supplier" / "small MOQ clothing factory" 的 Gulf 长尾
# 角度: 大站写 "What is fast fashion"；我们写 "平台验厂的四项测试如何让 20 件的小单受益"
# 背书红线: 只说 "top-tier global fast-fashion platforms"，不点名平台，不写厂名
# ===========================================================================
FASTFASHION_FAQ = [
    ('What does "fast-fashion-grade factory" actually mean?',
     'It means the factory has passed a top-tier global fast-fashion platform\'s supplier qualification: small-batch production without drama, reorders turned around in as little as seven days, tight measurement tolerances enforced on every size run, and on-time delivery records audited over years. A factory that clears those four tests can also take a 20-piece order seriously — the discipline is the same, only the volume changes.'),
    ('Can a small Gulf seller really order 5 to 20 pieces of clothing from China?',
     'Yes, for styles a partner factory already runs. In-stock abaya styles ship in about 5 days at MOQ 10, two-piece abaya sets at MOQ 5, and made-to-order styles follow a sampling step first. The reason small minimums are possible is not generosity — it is that the underlying factories are built for small batches and fast reorders, so a small order fits their normal mode of working.'),
    ('How fast can reorders be once my style is confirmed?',
     'For modest fashion and womenswear from our Guangzhou partners, reorders typically run 14 to 20 days including pre-shipment QC, because the pattern, fabric and spec are already locked from the first order. The fastest repeat windows — around 7 to 10 days — come from factories that run the same styles weekly for fast-fashion platforms, so the line never fully changes over.'),
    ('How do I verify a factory can do small batches before paying a deposit?',
     'Ask four questions and watch the answers: (1) What is your fastest reorder lead time for a style you already run? (2) Can you show a tolerance spec sheet per size? (3) What is your sample turnaround in working days? (4) What was your on-time delivery rate last quarter? A flexible factory answers with numbers; an inflexible one answers with "it depends" or demands a container before discussing any of it.'),
    ('Do small orders get the same quality control as large ones?',
     'At a fast-fashion-grade factory, yes — the QC process is per production run, not per volume tier. Every order, including small ones, gets measured against the same tolerance sheet and photographed or video-recorded before dispatch. In our process that photo/video check happens before anything ships, so a 20-piece test batch is held to the same standard as a 2,000-piece run.'),
]

def fastfashion_body():
    wa = wa_link('Hi SourceToGulf! I want to test a small clothing order (5-20 pieces) with a fast-fashion-grade factory. Can you send me sample options and a landed price?')
    return (
'<section class="sec hero-sec"><div class="wrap">'
'<span class="kicker">Sourcing Standards · Sep 2026</span>'
'<h1>What a Fast-Fashion-Grade Factory Means for Your Small Gulf Order</h1>'
'<p class="lead">The factories behind global fast fashion are not chosen for being big — they are chosen for being <b>flexible and repeatable</b>: small production batches, reorders turned around in about seven days, measurement tolerances enforced per size run, and on-time delivery audited over years. That combination is exactly what a small Gulf buyer needs, because your problem is not volume — it is getting 20 abayas made properly, reordered fast when they sell, without a factory demanding a container first. This article explains the four tests those platforms run on a factory, why 18 years in one category beats a newer bigger plant, and how to verify flexibility yourself before paying a deposit.</p>'
'<p class="sub">By <b>Robin Gu</b>, Founder · SourceToGulf · Updated 28 Sep 2026 · 8 min read</p>'
'<div class="cta-row">'
'<a class="btn-wa" href="' + wa + '" target="_blank" rel="noopener">💬 Test a small order first</a>'
'<a class="btn-ghost" href="/products.html">See live MOQs and prices →</a>'
'</div>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>The four tests a fast-fashion platform runs on a factory</h2></div>'
'<p>When a top-tier global fast-fashion platform qualifies a supplier, it is effectively running four stress tests at once. Few factories pass all four — which is the point.</p>'
'<ul class="bullets">'
'<li><b>Small-batch flexibility.</b> The factory must produce commercial quantities in small runs without a full-container mindset — the production planning, cutting and finishing lines all have to work at small scale without losing efficiency.</li>'
'<li><b>Reorder speed.</b> Fast fashion lives on weekly trends, so reorders of a running style are expected in as little as <b>seven days</b>. A factory that needs 45 days to restart a style fails the model entirely.</li>'
'<li><b>Tight tolerances.</b> Garment measurements are checked against a per-size tolerance sheet — graded in millimetres for the category. A factory used to sloppy tolerances cannot suddenly tighten up for one customer.</li>'
'<li><b>On-time delivery records.</b> Delivery performance is tracked over years, not per order. Missing one platform delivery window can end the relationship, so the incentive structure rewards factories that plan conservatively and ship on schedule.</li>'
'</ul>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Why 18 years in one category is its own audit report</h2></div>'
'<p>One of our Guangzhou partners has spent <b>18 years in cross-border womenswear</b> and supplies top-tier global fast-fashion platforms. The 18 years matter more than the client list: a factory that survives almost two decades in one category has already been through every failure mode — fabric substitution, tolerance drift, late deliveries, holiday shutdowns — and fixed them, because fast-fashion platforms do not give second chances.</p>'
'<p>The practical translation: you inherit a production discipline that was validated by someone else\'s much bigger orders. You did not pay for the audit, and you do not need the volume that justified it.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>What those tests transfer to a 20-piece Gulf order</h2></div>'
'<p>This is the part small sellers miss: the qualification that a platform forced on the factory becomes the default behaviour for every order that factory takes — including yours.</p>'
'<figure style="margin:22px 0;text-align:center"><img src="/images/apparel/apparel-workshop-masked.jpg" alt="Apparel production floor at our Guangzhou partner group" loading="lazy" style="max-width:100%;border-radius:12px;border:1px solid var(--line)"><figcaption style="font-size:13px;color:var(--muted);margin-top:8px">A production line inside our Guangzhou apparel partner group — the discipline platforms force on factories transfers to every order, including 20-piece runs.</figcaption></figure>'
'<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">'
'<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Platform test</th><th style="padding:10px 12px;text-align:left">What you get on a small order</th></tr></thead>'
'<tbody>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Small-batch flexibility</td><td style="padding:10px 12px">MOQ as low as 5 pieces on running styles — no container demanded before a conversation</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">Seven-day reorders</td><td style="padding:10px 12px">Restocks of a confirmed style in 14–20 days door-to-door, including pre-shipment QC</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef"><td style="padding:10px 12px">Tight tolerances</td><td style="padding:10px 12px">Plus-size runs that actually measure to spec — critical for abayas in sizes L through XXL</td></tr>'
'<tr style="border-bottom:1px solid #e6e9ef;background:#f7f9fc"><td style="padding:10px 12px">On-time records</td><td style="padding:10px 12px">A date you can build a launch or livestream around, not a shrug</td></tr>'
'</tbody></table>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>How to test any factory\'s flexibility before you pay</h2></div>'
'<p>You do not need to visit Guangzhou to sort flexible factories from rigid ones. Ask these four questions on your first call — the pattern of answers tells you everything:</p>'
'<ol class="bullets">'
'<li><b>"What is your fastest reorder lead time for a style you already run?"</b> A flexible factory answers in days and names the conditions. An inflexible one answers "it depends" and pivots to asking your annual volume.</li>'
'<li><b>"Can you show a tolerance sheet per size?"</b> A factory with real QC sends a document. A factory without one sends reassurances.</li>'
'<li><b>"What is your sample turnaround in working days?"</b> Under 7 working days for an existing style is fast-fashion grade. "Two to three weeks" is a normal factory — fine for some products, wrong for trend-driven ones.</li>'
'<li><b>"What was your on-time delivery rate last quarter?"</b> Few factories can answer with a number, which is itself the answer. Factories audited by platforms can, because they are measured continuously.</li>'
'</ol>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>A worked example: the 5-piece abaya test batch</h2></div>'
'<p>Here is the smallest real path we run for a Gulf buyer testing womenswear: a two-piece abaya set at <b>MOQ 5 pieces</b>, factory price around <b>USD 26 per piece</b>, landing in the UAE at roughly <b>USD 35</b> per piece all-in at that weight — with the sample photographed before dispatch and Arabic-ready labelling available. If the style sells, the reorder runs 14–20 days. Total risk on the first batch: the price of a dinner. That is what a fast-fashion-grade supply chain does for a first-time buyer — it shrinks the cost of being wrong.</p>'
'<p>The mistake to avoid is treating the first order as "the big one". Treat the first order as the audit: does the factory hit the tolerance sheet, the timeline and the photo-based QC it promised? If yes, scale. If no, you learned it at 5 pieces instead of 5,000.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>The bottom line for Gulf sellers</h2></div>'
'<p>Small minimums are not a favour a factory grants you — they are a capability that either exists in the production system or does not. Factories built for fast fashion have that capability because their biggest customers demanded it. When your sourcing partner works with those factories, your 20-piece order inherits the same discipline as a 20,000-piece one: measured, photographed, on schedule, and re-orderable at speed. Vetted, sampled, no commission.</p>'
'<div class="rel-grid">'
'<a class="rel-card" href="/products.html"><span>This month\'s picks</span><b>Live MOQs and landed prices</b></a>'
'<a class="rel-card" href="/category-modest-fashion.html"><span>Plus-size &amp; modest fashion</span><b>Abayas from MOQ 5</b></a>'
'<a class="rel-card" href="/blog/small-batch-clothing-custom-china-gulf-2026.html"><span>Small-batch clothing guide</span><b>MOQ by product type, fabric specs</b></a>'
'<a class="rel-card" href="/blog/sample-to-container-delivery-journey.html"><span>Sample to container</span><b>Our full delivery process</b></a>'
'</div>'
'</div></section>'

'<section class="sec"><div class="wrap" style="text-align:center">'
'<div class="cta-box">'
'<h2>Test a fast-fashion-grade factory with your own 20 pieces</h2>'
'<p>Send a photo or a style number. We quote the factory price and the landed price to your Gulf country, arrange the sample, and run the photo-based QC before anything ships.</p>'
'<a class="wa-btn" href="' + wa + '" target="_blank" rel="noopener">💬 Get a small-batch quote</a>'
'</div>'
'</div></section>'
    )

def dropship_body():
    wa = wa_link('Hi SourceToGulf! I sell to GCC customers. Help me plan a bulk private-label run and local fulfillment instead of single-parcel dropshipping.')
    return (
'<section class="sec hero-sec"><div class="wrap">'
'<span class="kicker">Gulf fulfillment · Oct 2026</span>'
'<h1>Why Single-Piece Dropshipping From China to the GCC Doesn\'t Work</h1>'
'<p class="lead">Cross-border dropshipping of single parcels from China to end customers in the UAE, Saudi Arabia, Qatar, Kuwait, Oman or Bahrain fails on three structural walls: <b>six separate customs regimes, mandatory product certifications that apply to any quantity, and per-parcel costs that erase small margins</b>. The model that does work is bulk private-label production consolidated into one shipment, warehoused inside the GCC, then fulfilled locally. This article breaks down each wall with the real 2026 rules and numbers, then maps the workable alternative step by step.</p>'
'<p class="sub">By <b>Robin Gu</b>, Founder · SourceToGulf · Updated 06 Nov 2026 · 7 min read</p>'
'<div class="cta-row">'
'<a class="btn-wa" href="' + wa + '" target="_blank" rel="noopener">💬 Plan the bulk route</a>'
'<a class="btn-ghost" href="/solutions.html">See what we can and can\'t source →</a>'
'</div>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>What dropshipping to the GCC actually requires</h2></div>'
'<p>The GCC is not one market — it is six customs territories. A parcel leaving China for a Shopify customer in Riyadh passes a different border, with different paperwork, than the same parcel shipped to Dubai, Doha, Kuwait City, Manama or Muscat.</p>'
'<ul class="bullets">'
'<li><b>Six separate import regimes.</b> Every destination has its own customs platform, importer-of-record rules and VAT treatment. There is no single "GCC clearance" for consumer parcels.</li>'
'<li><b>VAT is charged at destination.</b> Saudi Arabia applies 15% VAT, the UAE 5%, Bahrain 10%, Oman 5%, while Kuwait and Qatar had no VAT in place as of 2026. Each parcel may be taxed differently.</li>'
'<li><b>Importer registration.</b> Marketplaces and carriers increasingly require a registered importer or a tax number for commercial parcels — an end customer is not an importer of record.</li>'
'</ul>'
'<p>The result: what looks like "one sale" on your Shopify dashboard is six different compliance problems, repeated for every single order.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>The certification wall: one unit still needs a certificate</h2></div>'
'<p>The second wall is product conformity. Mandatory certification regimes in the GCC apply by product category, not by quantity — shipping one unit does not exempt you.</p>'
'<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">'
'<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Scheme</th><th style="padding:10px 12px;text-align:left">Country</th><th style="padding:10px 12px;text-align:left">Covers</th></tr></thead>'
'<tbody>'
'<tr><td style="padding:10px 12px"><b>SABER</b></td><td style="padding:10px 12px">Saudi Arabia</td><td style="padding:10px 12px">Most consumer goods — PC/SC certificates per product batch</td></tr>'
'<tr><td style="padding:10px 12px"><b>ECAS / EQM</b></td><td style="padding:10px 12px">UAE</td><td style="padding:10px 12px">Electrical, cosmetic and children\'s products</td></tr>'
'<tr><td style="padding:10px 12px"><b>KUCAS</b></td><td style="padding:10px 12px">Kuwait</td><td style="padding:10px 12px">Technical consumer products (KUCAS TER/TR)</td></tr>'
'<tr><td style="padding:10px 12px"><b>OFOQ / Gulf Conformity</b></td><td style="padding:10px 12px">Bahrain, Oman</td><td style="padding:10px 12px">Regulated product categories under national schemes</td></tr>'
'</tbody></table>'
'<p>A practical example from our own inbox: a Gulf beauty-brand owner asked us to print her logo on an electric hair appliance and ship single Shopify orders to all six GCC countries. Each half of that request was possible. The combination was not — the appliance needed ECAS for the UAE and SABER for Saudi Arabia regardless of quantity, and no factory absorbs per-unit certification on one-piece orders. She moved to a bulk run warehoused inside the GCC, which is exactly the pattern this article recommends.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>The cost wall: where single-parcel economics break</h2></div>'
'<p>Assume a parcel sells for AED 100. From China to a Gulf door, the per-parcel chain looks like this:</p>'
'<ul class="bullets">'
'<li><b>Pick-and-pack plus domestic China courier</b> to the consolidation warehouse — small fixed cost per order.</li>'
'<li><b>International air freight</b> charged by weight (volumetric division applies — 1:6000 for air) — for a single light parcel this is the largest line item, with no container-level discount.</li>'
'<li><b>Customs duty of 5% on CIF value</b> across the GCC, plus destination VAT where applicable.</li>'
'<li><b>Last-mile delivery and returns handling</b> — and a returned parcel from the Gulf to China is effectively a write-off.</li>'
'</ul>'
'<p>Add certification, rejected-parcel risk and six-country support, and a AED 100 order can carry AED 40+ of landed friction before payment-gateway fees. Dropshipping works in low-friction customs unions; the GCC in 2026 is not one of them.</p>'
'<p style="margin-top:14px">Work the numbers yourself with our <a href="/gulf-landed-cost-calculator.html">Gulf landed-cost calculator</a> and the <a href="/gcc-tariff-vat-reference.html">GCC duty &amp; VAT quick reference</a>.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>The model that does work: bulk in, local out</h2></div>'
'<p>Every Gulf seller who solved this — including brands much smaller than you would expect — runs some version of the same four steps:</p>'
'<ul class="bullets">'
'<li><b>1. Bulk private-label production.</b> Meet the factory MOQ once, print your logo, and own inventory. Our <a href="/solutions.html#what-do-i-need-to-get-started">solutions page</a> lists the exact prerequisites.</li>'
'<li><b>2. Consolidation in Guangzhou.</b> Multiple SKUs, one container or one consolidated air shipment, one customs entry — freight per unit drops sharply.</li>'
'<li><b>3. Warehousing inside the GCC.</b> A 3PL or marketplace warehouse in the UAE or Saudi Arabia becomes your importer of record and stock point.</li>'
'<li><b>4. Local fulfillment.</b> Single Shopify orders now ship domestically: 1–3 day delivery, local returns, no per-parcel customs.</li>'
'</ul>'
'<p>This is also the only route that satisfies both halves of the request that single-piece dropshipping cannot: your brand on the product, and fast delivery to end customers across the Gulf.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>When direct parcel shipping does make sense</h2></div>'
'<p>To be clear about the boundaries — direct China-to-Gulf parcel shipping is not "banned", it is just not a fulfillment model. It makes sense in three cases:</p>'
'<ul class="bullets">'
'<li><b>Samples and trial units</b> before a bulk commitment (we ship sample orders to the Gulf every week).</li>'
'<li><b>Small self-use batches</b> where you are the importer and can clear the parcel yourself.</li>'
'<li><b>Mid-season restocks of proven sellers</b>, where speed justifies air-freight economics on a handful of SKUs.</li>'
'</ul>'
'<p>What does not work is the combination most new sellers imagine: custom-branded products, zero inventory, and six-country end-customer delivery straight from a Chinese factory.</p>'
'</div></section>'
)

DROPSTIPTFAQ = [
    ('Can I dropship from China to Saudi Arabia or the UAE?',
     'Not single pieces to end customers. Both countries require product conformity certification (SABER in Saudi Arabia, ECAS in the UAE) by category regardless of quantity, plus a valid importer of record — which an end customer is not. Fulfilling from a GCC-based warehouse after a bulk import is the workable route.'),
    ('Why can\'t one customs clearance cover all six GCC countries?',
     'The GCC is a customs union for duty rates (generally 5% on CIF), but each member state runs its own import platform, conformity schemes and VAT. A parcel clears in one country only, so six destination countries mean six separate clearance processes.'),
    ('Do I need SABER or ECAS certification even for one unit?',
     'Yes for regulated categories — electrical appliances, cosmetics, toys and children\'s products among them. Certification is per product and batch, not per shipment size, so a one-unit order still needs the same certificate as a thousand-unit run.'),
    ('What is the minimum viable model for selling across the GCC?',
     'A bulk private-label production run at factory MOQ, consolidated into one shipment, warehoused inside the GCC (commonly a UAE or Saudi 3PL), then fulfilled domestically per order. This keeps branded goods, fast delivery and local returns possible at the same time.'),
    ('How much inventory should I start with?',
     'A test batch sized to your category\'s MOQ — enough to validate the product in one sales season without container volume. Our <a href="/solutions.html">solutions page</a> explains how we run small test batches with QC photo and video proof before any scale-up.'),
]

def ramadan_body():
    wa = wa_link('Hi SourceToGulf! I want to plan my Ramadan 2027 stock from China. Help me build the timeline — samples, production, certification and shipping.')
    return (
'<section class="sec hero-sec"><div class="wrap">'
'<span class="kicker">Seasonal playbook · Dec 2026</span>'
'<h1>Ramadan 2027 Sourcing Calendar: When Gulf Sellers Must Order From China</h1>'
'<p class="lead">Ramadan 2027 is expected to begin around <b>18 February 2027</b>, with Eid al-Fitr around 20 March. Working backwards from those dates: sea freight must sail by mid-January, production must start in December, samples must be confirmed in November, and product selection should happen <b>now, in October</b>. Gulf sellers who place orders after the new year typically miss the season or pay peak-season air freight.</p>'
'<p style="display:inline-block;background:#EAF4EA;border:1px solid #9CC79C;border-radius:10px;padding:10px 16px;font-size:14.5px;font-weight:600;margin:0 0 14px">🌙 <b>December = production month — checked 7 Dec 2026:</b> Ramadan 2027 begins around 18 February — samples should be confirmed and production booked this month, because sea freight must sail by mid-January. The countdown below starts now.</p>'
'<p class="sub">By <b>Robin Gu</b>, Founder · SourceToGulf · Updated 7 Dec 2026 · 7 min read</p>'
'<div class="cta-row">'
'<a class="btn-wa" href="' + wa + '" target="_blank" rel="noopener">💬 Start my Ramadan timeline</a>'
'<a class="btn-ghost" href="/category-seasonal.html">See Ramadan &amp; Eid picks →</a>'
'</div>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>The Ramadan 2027 countdown, month by month</h2></div>'
'<p>Ramadan is the Gulf\'s largest retail season — evening majlis gatherings, Eid gifting and post-iftar shopping compress a year\'s worth of gift, home and apparel demand into four weeks. Sourcing for it from China is a reverse-countdown exercise:</p>'
'<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">'
'<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Window</th><th style="padding:10px 12px;text-align:left">What must happen</th><th style="padding:10px 12px;text-align:left">Why this month</th></tr></thead>'
'<tbody>'
'<tr><td style="padding:10px 12px"><b>Oct 2026 (now)</b></td><td style="padding:10px 12px">Select products, request samples, map private-label artwork</td><td style="padding:10px 12px">Samples ship in days; revisions take weeks you won\'t have later</td></tr>'
'<tr><td style="padding:10px 12px"><b>Nov 2026</b></td><td style="padding:10px 12px">Confirm samples, lock quotes (our quotes are valid for one week, so final-lock late Nov), finalize packaging design</td><td style="padding:10px 12px">Ramadan packaging (gift boxes, gold/moon motifs) needs design proofing</td></tr>'
'<tr><td style="padding:10px 12px"><b>Dec 2026</b></td><td style="padding:10px 12px">Production starts; certification files open (SABER/ECAS for regulated SKUs)</td><td style="padding:10px 12px">Factories book up before Chinese New Year; certification adds 2–3 weeks</td></tr>'
'<tr><td style="padding:10px 12px"><b>Early–mid Jan 2027</b></td><td style="padding:10px 12px">QC, consolidation in Guangzhou, container sails</td><td style="padding:10px 12px">Sea freight China→Gulf runs roughly 3–4 weeks; mid-Jan is the last safe sail date</td></tr>'
'<tr><td style="padding:10px 12px"><b>Feb 2027</b></td><td style="padding:10px 12px">Customs clearance, local delivery, shelves stocked before 18 Feb</td><td style="padding:10px 12px">Goods must be in-market before the first fast, not during it</td></tr>'
'<tr><td style="padding:10px 12px"><b>Mar 2027</b></td><td style="padding:10px 12px">Air-freight restocks of proven sellers; Eid gifting push</td><td style="padding:10px 12px">Air freight turns slow movers into fast decisions mid-season</td></tr>'
'</tbody></table>'
'<p>Note on dates: Ramadan 2027 is astronomically projected to begin around 18 February 2027 and Eid al-Fitr around 20 March 2027 — confirm against the official moon sighting, but build your production calendar on these estimates now.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>What to stock: categories that peak in Ramadan</h2></div>'
'<p>Year after year, the same category families dominate Gulf Ramadan retail — and all of them source well from China:</p>'
'<ul class="bullets">'
'<li><b>Home fragrance</b> — bakhoor, incense and diffusers for evening majlis gatherings; see our <a href="/category-home-fragrance.html">home fragrance picks</a>.</li>'
'<li><b>Gift sets and festive packaging</b> — the Eid gifting economy rewards ready-to-gift boxes with Arabic calligraphy design.</li>'
'<li><b>Modest fashion and abayas</b> — evening-wear demand rises through the month; our <a href="/category-modest-fashion.html">modest fashion line</a> is built around this season.</li>'
'<li><b>Tableware and kitchen</b> — iftar hosting drives a spike in serving sets, dates plates and coffee dallahs.</li>'
'<li><b>Decorative lighting and Ramadan-themed decor</b> — lanterns, string lights and crescent-moon pieces move strongly every season.</li>'
'</ul>'
'<p>Private-label packaging converts all of these into a brand moment: a gold-stamped box with your logo turns a commodity into a gift. Plan the artwork in November, not January.</p>'
'<figure style="margin:22px 0;text-align:center"><img src="/images/bakhoor-burners.jpg" alt="Bakhoor burners and home fragrance items staged for Gulf retail" loading="lazy" style="max-width:100%;border-radius:12px;border:1px solid var(--line)"><figcaption style="font-size:13px;color:var(--muted);margin-top:8px">Home fragrance — bakhoor burners and diffusers — peaks with evening majlis gatherings throughout Ramadan.</figcaption></figure>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>The White Friday → Ramadan double peak</h2></div>'
'<p>Gulf sellers run two mega-seasons back to back: <b>White Friday</b> (late November 2026) and <b>Ramadan</b> (February–March 2027). The trap is treating them separately: sellers restock for White Friday, sell out, then scramble in January for Ramadan — too late for sea freight.</p>'
'<p>The fix is planning both orders in the same November window: White Friday stock ships in October, and the Ramadan production slot is booked with the same factories in the same negotiation, locking capacity before the December rush. Factories and freight both price late orders higher; booking Ramadan production in November is the single cheapest decision in this calendar.</p>'
'<p>See our <a href="/blog/white-friday-2026-china-gulf-small-business.html">White Friday stocking guide</a> for the first half of the double peak.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Certification and compliance: start the clock in December</h2></div>'
'<p>Regulated Ramadan stock needs certification before it can clear:</p>'
'<ul class="bullets">'
'<li><b>Saudi Arabia (SABER):</b> PC certificate per product + SC certificate per shipment; budget 2–3 weeks. See our <a href="/blog/saber-2026-saudi-buyers-playbook.html">SABER playbook</a>.</li>'
'<li><b>UAE (ECAS):</b> electrical and children\'s products require conformity certificates before import.</li>'
'<li><b>General GCC:</b> duty is 5% on CIF across the six states; VAT varies — 15% in Saudi Arabia, 5% in the UAE and Oman, 10% in Bahrain. Our <a href="/gcc-tariff-vat-reference.html">duty &amp; VAT quick reference</a> keeps the full table.</li>'
'</ul>'
'<p>Because certification runs per product batch, it cannot start after production — open the file when production does, in December.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>If you are reading this late: the air-freight window</h2></div>'
'<p>Missed the January sail date? Air freight China→Gulf runs roughly 5–8 days door to door for consolidated shipments and remains workable into early February — at a price step up from sea. What air cannot fix is missing certification, so if you are on the air route, start SABER/ECAS files immediately.</p>'
'<p>Our <a href="/gulf-landed-cost-calculator.html">landed-cost calculator</a> compares both routes against your actual product weight and value before you commit.</p>'
'</div></section>'
)

RAMADAN_FAQ = [
    ('When is Ramadan 2027?',
     'Ramadan 2027 is projected to begin around 18 February 2027 and end around 19 March 2027, with Eid al-Fitr around 20 March 2027. Dates depend on the official moon sighting, but production and shipping calendars should be built on these estimates now.'),
    ('When should I order from China for Ramadan 2027?',
     'Place production orders in December 2026 at the latest for sea freight. That means samples confirmed in November and product selection in October. Orders placed after the new year generally require air freight or miss the season.'),
    ('What products sell during Ramadan in the Gulf?',
     'Home fragrance (bakhoor, incense, diffusers), gift sets with festive packaging, modest fashion and abayas, iftar tableware, and Ramadan-themed decor and lighting. All source well from China with private-label packaging.'),
    ('Do Ramadan goods need SABER or ECAS certification?',
     'Regulated categories do — electrical items, cosmetics, toys and children\'s products need SABER (Saudi Arabia) or ECAS (UAE) certificates per batch regardless of season. Budget 2–3 weeks and open the files when production starts.'),
    ('How do I restock mid-Ramadan?',
     'Consolidated air freight from Guangzhou runs roughly 5–8 days to the Gulf, which keeps proven sellers available through the season. Plan the first air window for the second week of Ramadan, based on your first-week sell-through.'),
]

def cost_body():
    wa = wa_link('Hi SourceToGulf! I want to understand your sourcing fees and start with the $125 intent deposit.')
    img = '/images/blog/why-we-dont-quote-in-5-minutes.jpg'
    return (
'<section class="sec hero-sec"><div class="wrap">'
'<span class="kicker">Transparent fees · Oct 2026</span>'
'<h1>How Much Does a China Sourcing Agent Cost for Gulf Sellers?</h1>'
'<p class="lead">A straight answer, because this page is the one buyers read before trusting us with money: <b>consultation is free. Work starts with a $125 USD intent deposit — credited against your first order.</b> Design and sample fees are credited to your first bulk order. Production runs 70% deposit, 30% before shipment. Quotations are valid for one week. There is no success commission stacked on top. This article breaks down every stage, what each fee actually buys, and the cost-hiding patterns common in this industry.</p>'
'<p class="sub">By <b>Robin Gu</b>, Founder · SourceToGulf · Updated 20 Oct 2026 · 8 min read</p>'
'<div class="cta-row">'
'<a class="btn-wa" href="' + wa + '" target="_blank" rel="noopener">💬 Start with the $125 deposit</a>'
'<a class="btn-ghost" href="/solutions.html">See what the fee covers →</a>'
'</div>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Why we don\'t quote in 5 minutes</h2></div>'
'<p>Buyers often ask for an instant price from a photo or an AI-generated render. Here is the honest problem: <b>AI draws a pretty picture — but it carries no dimensions, no material specs and no production method.</b> A factory cannot build from a picture. It builds from a technical drawing with tolerances, materials and construction details.</p>'
'<figure style="margin:24px 0;text-align:center">'
'<img src="' + img + '" alt="Illustration of the SourceToGulf four-step process: share your idea, design and mockup, three real samples, approve then final quote" loading="lazy" style="max-width:100%;border-radius:12px;border:1px solid var(--line)">'
'<figcaption style="font-size:13px;color:var(--muted);margin-top:10px">Illustration: the four-step path from idea to final quote — design and sample fees are fully credited to your first bulk order.</figcaption>'
'</figure>'
'<p>That is why our quoting process runs through four gates before a production price is issued. It is slower than a screenshot quote — and it is the reason our quotes hold when the container arrives.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>The four steps from idea to final quote</h2></div>'
'<ul class="bullets">'
'<li><b>1. Share your idea — free consultation.</b> Send a photo, a link or a description and your target market. We confirm feasibility, category risks (certification, hazmat) and the realistic route — at no cost.</li>'
'<li><b>2. Design &amp; mockup.</b> For custom products, a production-ready drawing is prepared — dimensions, materials, construction. This is the document the factory actually works from, not the mood board.</li>'
'<li><b>3. Three real samples — shipped to your door.</b> You check quality with your own hands, not through filtered photos.</li>'
'<li><b>4. Approve, then final quote.</b> Only after you approve the sample do we price production. The approved sample becomes the quality benchmark for the bulk run.</li>'
'</ul>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>What you pay at each stage</h2></div>'
'<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">'
'<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Stage</th><th style="padding:10px 12px;text-align:left">You pay</th><th style="padding:10px 12px;text-align:left">What it buys</th></tr></thead>'
'<tbody>'
'<tr><td style="padding:10px 12px">Consultation</td><td style="padding:10px 12px"><b>$0</b></td><td style="padding:10px 12px">Feasibility check, category risk scan, route advice</td></tr>'
'<tr><td style="padding:10px 12px">Starting the engagement</td><td style="padding:10px 12px"><b>$125 intent deposit</b></td><td style="padding:10px 12px">Supplier search, sampling coordination, quotes with landed GCC pricing — <b>credited against your order value</b> once you proceed, or billed as a sourcing service fee if no order materializes</td></tr>'
'<tr><td style="padding:10px 12px">Design &amp; samples</td><td style="padding:10px 12px">Sample cost + shipping</td><td style="padding:10px 12px">Physical samples to your door — fees fully credited to your first bulk order</td></tr>'
'<tr><td style="padding:10px 12px">Production</td><td style="padding:10px 12px"><b>70% deposit</b></td><td style="padding:10px 12px">Factory production slot, materials locked at quoted price</td></tr>'
'<tr><td style="padding:10px 12px">Before shipment</td><td style="padding:10px 12px"><b>30% balance</b></td><td style="padding:10px 12px">QC (photo &amp; video proof), compliant packing, consolidation and shipping arrangement</td></tr>'
'</tbody></table>'
'<p>Quotations are valid for <b>one week</b> — factory prices, exchange rates and freight all move, so older quotes are re-confirmed before any payment.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>What the sourcing fee actually covers</h2></div>'
'<p>The $125 engagement is not a "lookup fee". Between deposit and shipment it funds the whole operational chain:</p>'
'<ul class="bullets">'
'<li><b>Supplier search and vetting</b> — including the category track record check described in our <a href="/blog/what-fast-fashion-grade-factory-means-small-gulf-orders.html">factory qualification guide</a>.</li>'
'<li><b>Sampling coordination</b> — chasing factories, comparing sample rounds, keeping specs consistent.</li>'
'<li><b>Quotations with landed GCC pricing</b> — product cost, duty (5% on CIF), VAT by destination and freight, in AED, not vague "FOB plus extras".</li>'
'<li><b>QC with photo and video proof</b> — you see the goods before they ship.</li>'
'<li><b>Consolidation, compliance documents and freight arrangement</b> — SABER/ECAS files where the category requires them.</li>'
'</ul>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Where agents hide costs — the patterns to know</h2></div>'
'<p>This industry has pricing models that look free and are not. Three patterns account for most of them:</p>'
'<ul class="bullets">'
'<li><b>Low quote, then add-ons.</b> An attractive first quote that excludes tooling, packaging, inner boxes and "documentation fees" — each invoiced after you have committed.</li>'
'<li><b>Freight spread.</b> The agent quotes you one freight price and pays the forwarder a lower one, keeping the spread. This is why "free agent" services exist — the freight line is the profit.</li>'
'<li><b>Sample-fee black holes.</b> Sample charges that never appear as credits on any later invoice — paid twice, effectively.</li>'
'</ul>'
'<p>The defense is the same in every case: ask what each fee is credited against, and get the full chain — product, packaging, duty, VAT, freight, documents — in one landed number per unit.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Three questions to ask any agent before paying</h2></div>'
'<ul class="bullets">'
'<li><b>"Is my deposit credited against the order, or is it a pure fee?"</b> — and under what conditions does it change from one to the other.</li>'
'<li><b>"Does your quote include freight and duty to my port, or is it factory-price only?"</b> — a landed number in AED removes the ambiguity.</li>'
'<li><b>"Do sample and design fees appear as credits on my first bulk invoice?"</b> — ask for it in writing, as we do.</li>'
'</ul>'
'<p>If the answers are vague, the fee structure downstream usually is too.</p>'
'</div></section>'
)

COST_FAQ = [
    ('How much does a sourcing agent cost in the Gulf?',
     'At SourceToGulf, consultation is free and the engagement starts with a $125 USD intent deposit — credited against your order value once you proceed, or billed as a sourcing service fee if no order materializes. Sample and design fees are credited to your first bulk order. There is no success commission on top.'),
    ('What is an intent deposit and why do you charge it?',
     'It is a $125 deposit that starts the sourcing work: supplier search, sampling coordination and quotations with landed GCC pricing. It filters for serious buyers and protects both sides\' time — and it is applied against your order when you proceed.'),
    ('Do you charge a percentage commission on orders?',
     'No. The model is a flat engagement deposit plus transparent landed-price quotations — 70% production deposit, 30% before shipment. There is no percentage success fee stacked on top of quotes.'),
    ('Are sample fees refundable?',
     'Sample and design fees are credited in full against your first bulk order, so they come back to you as order value. They are not a profit line.'),
    ('How long is a quotation valid?',
     'One week. Factory prices, exchange rates and freight move constantly, so quotes older than seven days are re-confirmed before any payment is made.'),
]

def sleepwear_body():
    wa = wa_link('Hi SourceToGulf! I want to start a sleepwear brand for the Gulf market. Can you send me fabric options, samples and a small-batch plan?')
    return (
'<section class="sec hero-sec"><div class="wrap">'
'<span class="kicker">Category playbook · Oct 2026</span>'
'<h1>How to Start a Sleepwear Brand in the Gulf with China Sourcing</h1>'
'<p class="lead">Sleepwear is one of the friendliest categories for a small Gulf brand to start with: <b>simple sizing, high repeat purchase, weak seasonality, and a fabric story customers can feel instantly</b>. The practical path from China runs: pick your fabric family first, confirm physical samples, add private-label packaging, run a small production batch, then reorder the winners. Our partner catalog covers 2,000+ sleepwear styles across eight fabric families, and this guide maps how a first-time brand converts that depth into a launch without container volume.</p>'
'<p class="sub">By <b>Robin Gu</b>, Founder · SourceToGulf · Updated 27 Oct 2026 · 8 min read</p>'
'<div class="cta-row">'
'<a class="btn-wa" href="' + wa + '" target="_blank" rel="noopener">💬 Start with fabric samples</a>'
'<a class="btn-ghost" href="/category-lingerie.html">See sleepwear picks →</a>'
'</div>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>Why sleepwear fits small Gulf brands</h2></div>'
'<p>Four structural reasons keep this category friendly to first-time founders:</p>'
'<ul class="bullets">'
'<li><b>Sizing is forgiving.</b> Sleepwear tolerates grading far better than fitted daywear — fewer returns, fewer size-curve headaches on your first batch.</li>'
'<li><b>Repeat purchase is high.</b> Pajamas are replaced on wear, not on trend — a customer who likes her first set comes back 2–3 times a year.</li>'
'<li><b>Seasonality is manageable.</b> The Gulf never has a hard winter, so lightweight families sell year-round; fleece and flannel simply overlay Nov–Feb.</li>'
'<li><b>It extends naturally into modest fashion.</b> Long-sleeve, loose-cut sleep sets overlap with home-loungewear that Gulf customers already buy for everyday wear.</li>'
'</ul>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Choose your fabric family first</h2></div>'
'<p>Buyers who start by picking styles usually end up with an incoherent line. Start one level higher — the fabric family — because it decides your price point, your season and your customer:</p>'
'<table class="tbl" style="width:100%;border-collapse:collapse;margin:18px 0;font-size:15px">'
'<thead><tr style="background:#0b1f3a;color:#fff"><th style="padding:10px 12px;text-align:left">Fabric family</th><th style="padding:10px 12px;text-align:left">Sells as</th><th style="padding:10px 12px;text-align:left">Best window</th></tr></thead>'
'<tbody>'
'<tr><td style="padding:10px 12px"><b>Pure cotton (combed)</b></td><td style="padding:10px 12px">Everyday value sets, family bundle</td><td style="padding:10px 12px">Year-round</td></tr>'
'<tr><td style="padding:10px 12px"><b>Ice silk / satin-touch</b></td><td style="padding:10px 12px">Premium summer feel, gifting</td><td style="padding:10px 12px">Apr–Oct</td></tr>'
'<tr><td style="padding:10px 12px"><b>Modal / viscose blend</b></td><td style="padding:10px 12px">Breathable mid-premium</td><td style="padding:10px 12px">Year-round</td></tr>'
'<tr><td style="padding:10px 12px"><b>Fleece / flannel</b></td><td style="padding:10px 12px">Winter comfort, gift boxes</td><td style="padding:10px 12px">Nov–Feb</td></tr>'
'</tbody></table>'
'<figure style="margin:22px 0;text-align:center"><img src="/images/apparel/fabric-wall-1.jpg" alt="Fabric wall at our Guangzhou apparel partner — fabric families are chosen before styles" loading="lazy" style="max-width:100%;border-radius:12px;border:1px solid var(--line)"><figcaption style="font-size:13px;color:var(--muted);margin-top:8px">Real fabric cards at our Guangzhou apparel partner — sleepwear lines start one level above styles: the fabric family.</figcaption></figure>'
'<p>A launch collection of 4–6 styles within <b>one</b> fabric family reads as a brand; a mixed basket reads as a flea market. Our <a href="/blog/small-batch-clothing-custom-china-gulf-2026.html">small-batch clothing guide</a> breaks down fabric specs and GSM the same way.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>From sample to your first batch</h2></div>'
'<p>The same four gates we run for every custom order apply cleanly to sleepwear:</p>'
'<ul class="bullets">'
'<li><b>1. Shortlist by fabric, not by photo.</b> Two or three candidate styles per family; photos hide what fabric reveals.</li>'
'<li><b>2. Physical samples, shipped to your door.</b> Wear them, wash them once, then decide — a hangtag photo on a marketplace cannot tell you how cotton breathes after a wash cycle.</li>'
'<li><b>3. Private-label artwork before production.</b> Woven labels, care cards, hangtags in English + Arabic — prepared while the sample round runs, not after.</li>'
'<li><b>4. Small batch first, reorder winners.</b> Produce the batch at factory MOQ, sell through, and reorder only the two styles that moved. Our <a href="/solutions.html">solutions page</a> explains the deposit-and-credit structure ($125 intent deposit credited against your order).</li>'
'</ul>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>Private label: where sleepwear brands actually win</h2></div>'
'<p>Factories produce the same garments for dozens of buyers — the difference is made at the packaging desk:</p>'
'<ul class="bullets">'
'<li><b>Woven neck label</b> with your brand — the single strongest "this is a brand" signal at zero tech cost.</li>'
'<li><b>Arabic + English care cards.</b> Arabic-first presentation immediately separates you from marketplace imports in a Gulf buyer\'s hands.</li>'
'<li><b>Gift-ready boxes.</b> Sleepwear is one of the most gifted apparel categories in the region — a boxed set doubles its price justification. See our <a href="/services/custom-branding-packaging.html">custom branding service</a>.</li>'
'</ul>'
'<figure style="margin:22px 0;text-align:center"><img src="/images/apparel/label-carelabel.jpg" alt="Woven care label with branding details on a finished garment" loading="lazy" style="max-width:100%;border-radius:12px;border:1px solid var(--line)"><figcaption style="font-size:13px;color:var(--muted);margin-top:8px">A woven care label on a finished garment — the smallest private-label detail that reads as a brand.</figcaption></figure>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>What it costs to start (structure, honestly)</h2></div>'
'<p>Three cost layers, all transparent before you commit:</p>'
'<ul class="bullets">'
'<li><b>Sampling layer:</b> sample cost + shipping — fully <b>credited against your first bulk order</b>, per our <a href="/blog/sourcing-agent-cost-gulf-2026.html">fee breakdown</a>.</li>'
'<li><b>Production layer:</b> a small batch at factory MOQ, quoted with landed GCC pricing in AED (duty 5% on CIF plus your destination VAT already inside the number).</li>'
'<li><b>Branding layer:</b> label and packaging tooling — small one-off fees that amortize to nearly nothing across reorders.</li>'
'</ul>'
'<p>Quotes are valid for one week; reorder quotes refresh the same way, so your second batch prices against reality, not against a stale sheet.</p>'
'</div></section>'

'<section class="sec alt"><div class="wrap">'
'<div class="sec-head"><h2>GCC compliance: labels, not just looks</h2></div>'
'<p>Sleepwear is a regulated textile category in the Gulf. Before goods ship:</p>'
'<ul class="bullets">'
'<li><b>Saudi Arabia:</b> textiles fall under SASO/SABER conformity — fiber composition, care symbols and country of origin on the label, with an Arabic-language label required for retail sale.</li>'
'<li><b>UAE:</b> ECAS covers children\'s sleepwear specifically (fire-safety relevant) — confirm the category with us before ordering kids\' styles.</li>'
'<li><b>All six states:</b> bilingual EN/AR labeling is the practical retail standard even where not strictly mandated.</li>'
'</ul>'
'<p>We prepare conformity files during production, not after — the same sequencing our <a href="/blog/ramadan-2027-china-sourcing-calendar.html">seasonal calendar</a> recommends for every regulated category.</p>'
'</div></section>'

'<section class="sec"><div class="wrap">'
'<div class="sec-head"><h2>When to launch: the Gulf sleepwear calendar</h2></div>'
'<ul class="bullets">'
'<li><b>November:</b> White Friday gift boxes (fleece + satin sets) — order in October; see the <a href="/blog/white-friday-2026-china-gulf-small-business.html">White Friday stocking guide</a>.</li>'
'<li><b>December–January:</b> peak fleece/flannel season.</li>'
'<li><b>February–March:</b> Ramadan majlis-and-gifting season — boxed sets for Eid; production should start by December (see the <a href="/blog/ramadan-2027-china-sourcing-calendar.html">Ramadan sourcing calendar</a>).</li>'
'<li><b>April onward:</b> ice-silk and cotton stretch the rest of the year.</li>'
'</ul>'
'<p>For a first-time brand, the White Friday window is the fastest proof: one boxed line, one season, real sell-through data within four weeks.</p>'
'</div></section>'
)

SLEEPWEAR_FAQ = [
    ('What MOQ do I need to start a sleepwear brand?',
     'A test batch at the factory\'s per-style MOQ is enough to launch — typically a handful of styles in one fabric family rather than a full size-curve collection. Sample and design fees are credited against your first bulk order, so the trial cost converts to inventory value.'),
    ('Do sleepwear labels need Arabic in Saudi Arabia?',
     'Yes for retail sale — SASO textile rules require fiber composition, care and origin labeling, with Arabic labeling as the practical retail standard across the GCC. Bilingual EN/AR labels are the default we prepare for Gulf-bound production.'),
    ('Can I put my own brand on sleepwear made in China?',
     'Yes — woven neck labels, hangtags, care cards and gift boxes on MOQ-based production runs. Private label is where a sleepwear line stops looking like a marketplace import, and it is standard on our small-batch runs.'),
    ('Which sleepwear fabrics sell in the Gulf?',
     'Ice silk and satin-touch sets for the long warm season and gifting, combed cotton for everyday value, modal blends as a breathable mid-premium, and fleece or flannel for the November–February comfort window.'),
    ('How much should I budget to test a sleepwear line?',
     'Structure it in three layers: sampling (credited to your first order), a small production batch quoted with landed GCC pricing in AED, and small one-off label/packaging tooling that amortizes across reorders. The $125 intent deposit starts the engagement and is credited against your order value.'),
]

BLOG = {
    'sleepwear-brand-2026': {
        'file': 'blog/how-to-start-sleepwear-brand-gulf-china-2026.html',
        'title': 'How to Start a Sleepwear Brand in the Gulf with China Sourcing (2026) | SourceToGulf',
        'desc': 'A launch playbook for Gulf sleepwear brands: fabric families that sell (ice silk, combed cotton, modal, fleece), sample-to-batch process, private-label packaging, SASO/SABER textile labels, seasonal calendar and an honest three-layer cost structure — from a China sourcing team.',
        'date': '2026-10-27',
        'canonical': BASE + '/blog/how-to-start-sleepwear-brand-gulf-china-2026.html',
        'alt_ar': BASE + '/ar/blog/how-to-start-sleepwear-brand-gulf-china-2026.html',
        'body': sleepwear_body(),
        'faq': SLEEPWEAR_FAQ,
    },

    'saber-2026': {
        'file': 'blog/saber-2026-saudi-buyers-playbook.html',
        'title': 'Sourcing for Saudi Arabia: 2026 SABER Rules for Gulf Buyers | SourceToGulf',
        'desc': 'A practical 2026 SABER playbook for small Gulf buyers: 12-digit HS codes, split PC validity, 150+ controlled categories, who files the certificate, and a step-by-step clearance path from a team that clears Saudi goods weekly.',
        'date': '2026-08-24',
        'canonical': BASE + '/blog/saber-2026-saudi-buyers-playbook.html',
        'body': saber_body(),
        'faq': SABER_FAQ,
    },
    'gcc-fta-2026': {
        'file': 'blog/china-gcc-fta-lower-import-duty.html',
        'title': 'China\u2013GCC FTA: Cut Your Gulf Duty on China Sourcing (2026) | SourceToGulf',
        'desc': 'How small Gulf buyers actually claim the China\u2013GCC FTA tariff cut: 1,420 HS codes reduced by ~7.4 points, the Certificate of Origin requirement, and a step-by-step checklist from a China sourcing team.',
        'date': '2026-08-24',
        'canonical': BASE + '/blog/china-gcc-fta-lower-import-duty.html',
        'body': fta_body(),
        'faq': FTA_FAQ,
    },
    'tiktok-saudi-2026': {
        'file': 'blog/source-products-tiktok-shop-saudi-no-container.html',
        'title': 'How to Source Products for TikTok Shop Saudi Without a Container (2026 Guide for Influencers and Small Sellers) | SourceToGulf',
        'desc': 'How Gulf influencers and small sellers source TikTok Shop products from China without a container: low MOQ, samples to you, private-label packaging, SABER compliance, and air options, from a China sourcing team.',
        'date': '2026-08-24',
        'canonical': BASE + '/blog/source-products-tiktok-shop-saudi-no-container.html',
        'body': tiktok_body(),
        'faq': TIKTOK_FAQ,
    },
    'white-friday-2026': {
        'file': 'blog/white-friday-2026-china-gulf-small-business.html',
        'title': 'How to Stock for White Friday 2026 from China (Gulf Small Business Guide) | SourceToGulf',
        'desc': 'A practical guide for Gulf small sellers sourcing White Friday 2026 stock from China: timeline, best products, samples, private-label packaging, all-in cost example, and compliance — from a China sourcing team.',
        'date': '2026-11-06',
        'canonical': BASE + '/blog/white-friday-2026-china-gulf-small-business.html',
        'body': white_friday_body(),
        'faq': WHITE_FRIDAY_FAQ,
    },
    'skincare-private-label-2026': {
        'file': 'blog/skincare-private-label-china-to-saudi-uae.html',
        'title': 'How to Private-Label Skincare from China to Saudi and UAE (2026 Step-by-Step for Small Brands) | SourceToGulf',
        'desc': 'How small Gulf brands private-label skincare from China to Saudi and UAE: GMPC/ISO 22716 OEMs, low-MOQ samples, Arabic labels, SFDA/SABER and MOHAP/ECAS compliance, and an all-in cost example — from a China sourcing team.',
        'date': '2026-08-27',
        'canonical': BASE + '/blog/skincare-private-label-china-to-saudi-uae.html',
        'body': skincare_body(),
        'faq': SKINCARE_FAQ,
    },
    'gulf-trends-2026': {
        'file': 'blog/gulf-trends-2026-china-sourcing.html',
        'title': 'What Gulf Buyers Are Sourcing From China in 2026: Sand-Gold Jewelry, Moissanite, Beauty Devices & Modest Fashion | SourceToGulf',
        'desc': 'Data-backed 2026 Gulf sourcing trends mapped to real products: 18K PVD sand-gold jewelry, moissanite, LED beauty devices and modest fashion — MOQs, FOB prices and compliance from a China sourcing team.',
        'date': '2026-08-27',
        'canonical': BASE + '/blog/gulf-trends-2026-china-sourcing.html',
        'body': trend_body(),
        'faq': TREND_FAQ,
    },
    'delivery-journey': {
        'file': 'blog/sample-to-container-delivery-journey.html',
        'title': 'From Sample to Container: China Sourcing Process (2026) | SourceToGulf',
        'desc': 'The exact path we run for every Gulf order - real sample, private-label packaging, samples to you, factory stock-up and compliant container loading - mapped to sand-gold, moissanite, beauty devices and modest fashion, with real MOQs.',
        'date': '2026-08-27',
        'canonical': BASE + '/blog/sample-to-container-delivery-journey.html',
        'body': delivery_body(),
        'faq': DELIVERY_FAQ,
    },
    'small-batch-clothing-custom': {
        'file': 'blog/small-batch-clothing-custom-china-gulf-2026.html',
        'title': 'Small-Batch Clothing Customization From China: What Gulf Buyers Must Know (2026) | SourceToGulf',
        'desc': 'A complete guide for Gulf fashion brands sourcing small-batch custom clothing from China: MOQ by product type, 100% cotton GSM and fabric specs, sample costs, private-label packaging, the product spec sheet you need before quoting, and why a landed price cannot be given upfront — from a China sourcing team.',
        'date': '2026-09-21',
        'canonical': BASE + '/blog/small-batch-clothing-custom-china-gulf-2026.html',
        'body': clothing_custom_body(),
        'faq': CLOTHING_CUSTOM_FAQ,
    },
    'fastfashion-grade-factory': {
        'file': 'blog/what-fast-fashion-grade-factory-means-small-gulf-orders.html',
        'title': 'What a Fast-Fashion-Grade Factory Means for Your Small Gulf Order (2026) | SourceToGulf',
        'desc': 'How fast-fashion-platform factory qualification transfers to small Gulf orders: the four tests (small batches, 7-day reorders, tight tolerances, on-time delivery), why 18 years in one category matters, and how to verify flexibility before paying a deposit — from a China sourcing team.',
        'date': '2026-09-28',
        'canonical': BASE + '/blog/what-fast-fashion-grade-factory-means-small-gulf-orders.html',
        'body': fastfashion_body(),
        'faq': FASTFASHION_FAQ,
    },
    # ---- 2026-10-20 双篇（GEO 蓝海：P0 dropshipping 破灭篇 + 斋月日历），均带 AR SSR 版 → hreflang 双向 ----
    'dropshipping-gcc': {
        'file': 'blog/why-china-dropshipping-gcc-doesnt-work.html',
        'title': 'Why Single-Piece Dropshipping From China to the GCC Doesn\'t Work (2026) | SourceToGulf',
        'desc': 'Six customs regimes, quantity-blind SABER/ECAS certification and per-parcel costs break single-piece dropshipping from China to the GCC. The workable model: bulk private-label production, consolidated shipping, GCC warehousing and local fulfillment — mapped step by step.',
        'date': '2026-10-20',
        'canonical': BASE + '/blog/why-china-dropshipping-gcc-doesnt-work.html',
        'alt_ar': BASE + '/ar/blog/why-china-dropshipping-gcc-doesnt-work.html',
        'body': dropship_body(),
        'faq': DROPSTIPTFAQ,
    },
    'ramadan-2027': {
        'file': 'blog/ramadan-2027-china-sourcing-calendar.html',
        'title': 'Ramadan 2027 Sourcing Calendar: When Gulf Sellers Must Order From China | SourceToGulf',
        'desc': 'Ramadan 2027 starts around 18 February — sea freight must sail by mid-January, production starts in December, samples confirm in November. A month-by-month countdown with peak categories, White Friday double-peak planning, SABER/ECAS timelines and the late air-freight window.',
        'date': '2026-11-06',
        'canonical': BASE + '/blog/ramadan-2027-china-sourcing-calendar.html',
        'alt_ar': BASE + '/ar/blog/ramadan-2027-china-sourcing-calendar.html',
        'body': ramadan_body(),
        'faq': RAMADAN_FAQ,
    },
    'sourcing-cost-2026': {
        'file': 'blog/sourcing-agent-cost-gulf-2026.html',
        'title': 'How Much Does a China Sourcing Agent Cost for Gulf Sellers? (2026 Fee Breakdown) | SourceToGulf',
        'desc': 'Transparent sourcing agent fees for Gulf sellers: free consultation, $125 intent deposit credited against your order, sample and design fees credited to your first bulk order, 30/70 payment, one-week quote validity — plus the cost-hiding patterns to avoid.',
        'date': '2026-10-20',
        'canonical': BASE + '/blog/sourcing-agent-cost-gulf-2026.html',
        'alt_ar': BASE + '/ar/blog/sourcing-agent-cost-gulf-2026.html',
        'body': cost_body(),
        'faq': COST_FAQ,
    },
}

def faq_block(faq):
    out = ['<section class="sec"><div class="wrap">',
           '<div class="sec-head center"><span class="kicker">FAQ</span><h2>Common Questions</h2>',
           '<p class="sub">Straight answers buyers ask before importing under the new rules.</p></div>',
           '<div class="qa-list">']
    for q, a in faq:
        out.append('<div class="qa"><h3>%s</h3><p>%s</p></div>' % (q, a))
    out.append('</div></div></section>')
    return '\n'.join(out)

def jsonld_for(g):
    # author 具体到人（Robin，Founder，14 年迪拜），强化 E-E-A-T；
    # 之前是 Organization——机器读不到「人」就等于没有作者。
    a = author_jsonld()
    a.pop('knowsAbout', None)  # Article.author 节点保持精简，完整 Person 在首页
    article = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": g['title'],
        "description": g['desc'],
        "author": a,
        "publisher": {"@type": "Organization", "name": "SourceToGulf", "url": BASE},
        "datePublished": g['date'],
        "dateModified": g['date'],
        "inLanguage": "en",
        "mainEntityOfPage": {"@type": "WebPage", "@id": g['canonical']},
    }
    faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in g['faq']
        ],
    }
    return json.dumps([article, faq], ensure_ascii=False, indent=2)

def main():
    for key, g in BLOG.items():
        html = page_shell(
            title=g['title'],
            description=g['desc'],
            canonical=g['canonical'],
            body_inner=g['body'] + '\n' + faq_block(g['faq']),
            json_ld=jsonld_for(g),
            alt_ar=g.get('alt_ar'),
        )
        out = os.path.join(APP, g['file'])
        with open(out, 'w', encoding='utf-8') as f:
            f.write(html)
        print('wrote', g['file'], '(%d bytes)' % len(html))

if __name__ == '__main__':
    main()
