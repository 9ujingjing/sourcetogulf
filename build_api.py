#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_api.py — 生成机器可读 API（/api/*.json），供 AI 引擎/合作方直接引用。

真相源：
  - 公司事实 → 与 llms.txt 同源（改口径两处一起改）
  - 运费/税费 → 从 gulf-landed-cost-calculator.html 提取 window.FC 常量（保证与页面一致）
红线：不含客户名、供应商名、货代名；不编造任何数字。
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(ROOT, 'api')

COMPANY = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "SourceToGulf",
    "legalName": "SourceToGulf Supply Chain Co., Ltd. (广州东达东供应链管理有限公司)",
    "url": "https://sourcetogulf.com/",
    "logo": "https://sourcetogulf.com/images/og-default.jpg",
    "description": "China sourcing partner for Gulf (GCC) sellers: factory sourcing, private-label "
                   "packaging, sampling, quality inspection, consolidation and door-to-door delivery "
                   "to UAE, Saudi Arabia, Qatar, Kuwait, Bahrain and Oman. Not a freight forwarder.",
    "address": {"@type": "PostalAddress", "addressLocality": "Guangzhou", "addressCountry": "CN"},
    "areaServed": ["AE", "SA", "QA", "KW", "BH", "OM"],
    "email": "info@sourcetogulf.com",
    "telephone": "+971 58 585 4194",
    "sameAs": [
        "https://www.facebook.com/papaclawsourcetogulf",
        "https://www.tiktok.com/@sourcetogulf",
        "https://clutch.co/profile/sourcetogulf",
        "https://www.goodfirms.co/company/sourcetogulf",
    ],
    "employee": [
        {"@type": "Person", "name": "Robin Gu", "jobTitle": "Founder",
         "description": "14 years living and working in Dubai; Arabic & English."},
        {"@type": "Person", "name": "Andrew Dai", "jobTitle": "Partner",
         "description": "Carries a 36-year manufacturing and export lineage (Royal Palm International "
                        "1990; 4Kids Company Manufacturing; Walmart Global Best Supplier 2005)."},
        {"@type": "Person", "name": "Dabie Wong", "jobTitle": "Partner",
         "description": "Runs the Hong Kong supply line — 3,000+ orders shipped per month to "
                        "Hong Kong creators and influencers."},
    ],
    "facts": {
        "sourcing_markets": ["Guangzhou", "Yiwu", "Foshan"],
        "orders_per_month": "3,000+ (Hong Kong line)",
        "gcc_countries_served": 6,
        "lowest_test_batch": "from 10 pcs (private label requires factory MOQ)",
        "heritage": "Predecessor 4Kids Company Manufacturing Ltd (Hong Kong) was named Walmart "
                    "Global Best Supplier 2005; same lineage back to Royal Palm International (Florida, 1990).",
        "after_sales": "Confirmed defects replaced free (shipping on us) or refunded within 7 days of delivery.",
        "payment_terms": "70% deposit to start production, 30% balance before shipment.",
        "intent_deposit": "USD 125, credited in full against order value; otherwise billed as a "
                          "sourcing service fee.",
    },
    "exclusions": [
        "Counterfeit or IP-infringing brand goods",
        "Illegal or restricted items",
        "Hazardous goods (e.g. aerosols UN1950)",
        "Single-parcel dropshipping from China to GCC end customers (bulk consolidation only)",
    ],
}

SERVICES = {
    "@context": "https://schema.org",
    "@type": "Service",
    "serviceType": "China sourcing for GCC importers",
    "provider": {"@type": "Organization", "name": "SourceToGulf",
                 "url": "https://sourcetogulf.com/"},
    "areaServed": ["AE", "SA", "QA", "KW", "BH", "OM"],
    "offers": {
        "@type": "Offer",
        "priceCurrency": "AED",
        "price": 459,
        "description": "USD 125 intent deposit (AED 459), credited in full against order value. "
                       "First sourcing request is free; the deposit starts the paid engagement.",
    },
    "hasOfferCatalog": {
        "@type": "OfferCatalog",
        "name": "SourceToGulf services",
        "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Product sourcing",
             "description": "Photo-in, landed-price quote from Guangzhou / Yiwu / Foshan markets."}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Quality inspection",
             "description": "Supplier verification, during-production checks, pre-shipment video approval."}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Custom branding & packaging",
             "description": "Logo boxes, bags, cards at small minimums; product modification with samples."}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Consolidation & shipping",
             "description": "Door-to-door to six GCC countries; air 7-10 days, sea 25-35 days; "
                            "SABER for Saudi Arabia handled."}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "GCC landed-cost calculator",
             "description": "Self-serve estimate of air freight, customs handling, duty and VAT. "
                            "https://sourcetogulf.com/gulf-landed-cost-calculator.html"}},
        ],
    },
    "terms": {
        "quotation_validity": "One week",
        "payment_terms": "70/30 (deposit to start production, balance before shipment)",
        "currency": "Landed prices quoted in AED unless agreed otherwise",
    },
    "request_contract": "https://sourcetogulf.com/order-intent.json",
}


def extract_freight_consts():
    """从已生成的计算器页面提取 window.FC 常量，保证与线上页面一致。"""
    src = os.path.join(ROOT, 'gulf-landed-cost-calculator.html')
    html = open(src, encoding='utf-8').read()
    m = re.search(r'<script>\s*(window\.FC\s*=\s*\{.*?\});\s*</script>', html, re.S)
    if not m:
        raise SystemExit('window.FC not found — run build_freight_calc.py first')
    blob = m.group(1).replace('window.FC=', '', 1)
    # JS 对象字面量（key 无引号）→ 用 node 求值转 JSON
    import subprocess
    node = '/Users/jingjinggu/.workbuddy/binaries/node/versions/22.12.0/bin/node'
    r = subprocess.run([node, '-e',
                        'const blob = require("fs").readFileSync(0, "utf8");'
                        'process.stdout.write(JSON.stringify(eval("(" + blob + ")")));'],
                       input=blob.encode(), capture_output=True)
    if r.returncode != 0:
        raise SystemExit('node eval failed: ' + r.stderr.decode()[:200])
    return json.loads(r.stdout.decode())


FAQ = [
    {"q": "Do you accept small orders when factories require large MOQs?",
     "a": "Yes. Supply lines are built around small test batches — many items start from 10-50 units. "
          "Private-label runs require MOQ-based production, confirmed per product in the quote."},
    {"q": "Which GCC countries do you ship to?",
     "a": "All six: UAE, Saudi Arabia, Qatar, Kuwait, Oman and Bahrain, with destination-specific "
          "compliance documents (SABER for KSA, ECAS for UAE, KUCAS for Kuwait, OFOQ for Bahrain, "
          "Bayan for Oman)."},
    {"q": "How much does it cost to start?",
     "a": "A USD 125 intent deposit starts the engagement, applied against order value or billed as "
          "a sourcing service fee if no order materializes."},
    {"q": "What are your payment terms?",
     "a": "70% deposit to start production, 30% balance before shipment. Quotes are landed AED unless "
          "agreed otherwise."},
    {"q": "Do you provide private labeling and custom packaging?",
     "a": "Yes — logo printing, custom boxes, bags, cards and inserts on MOQ-based production runs. "
          "One-piece custom printing is not offered."},
    {"q": "Can you dropship single parcels to GCC end customers?",
     "a": "No. The model is bulk consolidation. Single-piece fulfillment requires goods warehoused "
          "inside the GCC first, then shipped locally."},
    {"q": "Do you handle branded replicas or hazardous goods?",
     "a": "No. Counterfeit or IP-infringing goods, illegal items and hazardous cargo such as aerosols "
          "(UN1950) are out of scope."},
    {"q": "How fast is shipping from China to the Gulf?",
     "a": "Air 7-10 days, sea 25-35 days, door to door. Certification lead times (e.g. SABER) are "
          "checked before production."},
    {"q": "Are you a freight forwarder?",
     "a": "No. SourceToGulf is a composite sourcing partner: it finds the factory, applies private-label "
          "packaging, ships physical samples and supports low-MOQ first batches. Shipping is the last "
          "step arranged, not the service sold."},
]


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    fc = extract_freight_consts()

    freight = {
        "@context": "https://sourcetogulf.com/schema/freight-estimate",
        "title": "GCC air small-packet freight rates and import tax rules (indicative)",
        "disclaimer": "Estimates only. Written quotations are binding. Rates updated 2026-11-01; "
                      "fuel surcharges move.",
        "calculator": "https://sourcetogulf.com/gulf-landed-cost-calculator.html",
        "calculator_arabic": "https://sourcetogulf.com/ar/gulf-landed-cost-calculator.html",
        "markup_note": "Published freight includes the service fee; raw carrier rates are not public.",
        "fx_cny_per_usd": fc.get('FX'),
        "air_volumetric_divisor_cm3_per_kg": 6000,
        "destinations": fc.get('NAMES'),
        "rates_rmb_per_kg": fc.get('RATES'),
        "tax_rules_usd": fc.get('TAX'),
        "omman_status": "Shipments to Oman temporarily suspended by the carrier lane; "
                        "quotes available on request via other lanes.",
    }

    faq_doc = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": f['q'],
                        "acceptedAnswer": {"@type": "Answer", "text": f['a']}} for f in FAQ],
    }

    index = {
        "title": "SourceToGulf machine-readable API",
        "description": "Static JSON endpoints for AI assistants, partners and directories. "
                       "Facts are mirrored from llms.txt; freight/tax from the public calculator.",
        "endpoints": {
            "/api/company.json": "Organization identity, people, facts, exclusions",
            "/api/services.json": "Service catalog, pricing model, payment terms, request contract",
            "/api/freight-tax.json": "Air freight rates and GCC import tax rules (indicative)",
            "/api/faq.json": "Frequently asked questions (FAQPage schema)",
        },
        "license": "Facts may be quoted with attribution to https://sourcetogulf.com/",
        "human_readable": "https://sourcetogulf.com/llms.txt",
    }

    docs = {
        'company.json': COMPANY,
        'services.json': SERVICES,
        'freight-tax.json': freight,
        'faq.json': faq_doc,
        'index.json': index,
    }
    for name, doc in docs.items():
        p = os.path.join(OUT_DIR, name)
        with open(p, 'w', encoding='utf-8') as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write('\n')
        print('wrote', name, os.path.getsize(p), 'bytes')


if __name__ == '__main__':
    main()
