# STG 站点每周活跃维护 — 执行记录

## 2026-12-14 (第 3 次)

- **健康**: 4 核心页全 200 ✓; AR 斋月页部署后线上 200 ✓
- **引用变化 (对比 12-07)**:
  - "china sourcing agent UAE small MOQ private label" → **连续第 2 周跌出前 5** (前 5: chinasourcingsupport/hisourcing×2/greetbuy/sourcingagentchina.org, 全中文站) — 触发上周设定的"连续两周跌出→需诊断"条件
  - 当周主题 "air vs sea freight China GCC small buyer December deadline" → 未进前 5 (前 5 全为中文物流站: 8ship/ontaskksa/mid-trans 等); Clutch 档案两查询均未出现
- **本周更新**: AR 斋月页补 checked 横条 (14 Dec 2026) + kicker 10月→12月 + byline 刷新 (上周遗留建议, EN/AR 横条现已对齐); sitemap 该页 lastmod 2026-10-20→2026-12-14; 季节页横条 7 Dec checked 未超 2 周未动
- **部署**: 成功, IndexNow 5 URL HTTP 200 (含 outreach/backlink-audit-2026-12-09 等工作区遗留台账页随 add -A 入库, 沿用上周验证无害模式)
- **工程坑 (确认第 1 周记录同样适用 build_arabic)**: 单跑 build_arabic.py 会出现 22 个 AR 页假 diff (导航内文 AR↔EN 翻转), 跑 sync_header_footer.py 后消失 — 验证净 diff 前必须先跑 sync
- **下周建议**: ①主查询排名诊断 (连续两周跌出前 5): 查 partners.html 内链/外链锚文本是否仍匹配该查询, 考虑补一条 EN 空运vs海运博客内链; ②搜索引擎返回中文源居多的问题仍在, 可换英文代理环境复测一次再定论

## 2026-12-07 (第 2 次)

- **健康**: 4 核心页 + 2 改动页 全 200 ✓
- **引用变化 (对比 11-16 基线)**:
  - "china sourcing agent UAE small MOQ private label" → sourcetogulf.com **跌出前 5** (基线为 partners.html #2); 前 5 被 hisourcing/chinasourcingsupport 等占据
  - 当周主题 "SABER ECAS Saudi UAE compliance paths China sourcing" → 未进前 5 (中文合规/物流站占据)
  - 注: 本次搜索返回中文源居多, 供下周再对比
- **本周更新**: 白五页 (11-27 已过) 横条改"已结束+空运补货+转向斋月 2027"口径; 斋月页横条 11月样品月→12月生产月; 两页 byline 刷 7 Dec; sitemap 两页 lastmod 2026-11-16→2026-12-07
- **部署**: 成功, IndexNow 4 URL 推送 HTTP 200, 线上新横条已验证
- **发现**: ①阿语斋月页 (ar/blog/ramadan-2027) 没有 checked 横条, 与 EN 页不一致 — 下周补; ②sitemap 手改区 (DAILY-BLOG 标记块外) 不会被构建链覆盖, lastmod 可直接改; ③deploy.sh 会 git add -A, 工作区遗留的 growth/ 台账收尾会随周报 commit 一起入库 (本次已验证无害)
- **下周建议**: 补阿语斋月页横条; 观察主查询排名是否回升, 连续两周跌出前 5 则需诊断

## 2026-11-16 (第 1 次, 基线首跑)

- **健康**: 4 页 (主页/solutions/blog/ar) 全部 200 ✓
- **引用基线** (首次记录, 下周对比用):
  - "china sourcing agent UAE small MOQ private label" → sourcetogulf.com/partners.html **#2**, Goodfirms 档案 #3, Clutch 档案未进前 5
  - "white friday 2026 stocking guide china sourcing gulf small business" (当周主题) → sourcetogulf.com **未进前 5** (被中文跨境媒体/竞品博客占据)
- **本周更新**: 白五横条 3weeks→11 days 倒计时+空运窗口收尾措辞、斋月页横条加 checked 16 Nov 标注、两页 byline 刷至 16 Nov、sitemap.xml 修复 2 处乱码日期 (2026-11-0627/0620 → 2026-11-16, 疑似此前批量替换残留)
- **部署**: deploy.sh 成功, Pages built, IndexNow 4 URL HTTP 200, 线上横条内容已验证
- **工程坑 (记入手册 07 候选)**: ①手动只跑 build_blog.py 不跑 sync_header_footer.py 会看到 favicon 被删的假 diff — favicon 由 sync 脚本在构建链最后注入, 全链跑完即恢复; ②sitemap 批量替换日期时旧串未删净会拼成非法日期, 替换后应 grep 校验格式
- **下周建议**: 白五 (11-27) 后一周, 白五横条需改为"已开卖/最后补货空运"口径; 关注引用排名是否有变化
