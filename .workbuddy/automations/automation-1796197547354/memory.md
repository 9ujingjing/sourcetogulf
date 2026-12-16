# 每日博客自动化 · 执行记录

## 2026-12-03
- 主题：沙特 SABER vs 阿联酋 ECAS 合规路径对比（队列第 1 条，决策类）
- 产出：blog_posts/2026-12-03-saber-vs-ecas-saudi-uae-compliance-paths.py → blog/saber-vs-ecas-saudi-uae-compliance-paths.html + ar/blog/ 同名页
- build_daily_blog.py 一次通过（EN 77KB / AR 73KB，阿语 11772 字符）
- deploy.sh 成功，GitHub Pages built；IndexNow 200（6 URL）；Bing API 提交 2/2
- 台账已标 [done 2026-12-03]；下一主题：斋月前补货倒计时检查清单
- 关键事实来源：SASO/SABER 平台费（PC 500 / SC 350 里亚尔，Traqo 2026-10 汇编）、SC 有效期 60→90 天延长、2025-10-01 起非管制产品也须 SC、Fasah 48h 预申报（美国商务部国别指南）、ECAS 1 年 CoC + 30 天续证 + 新版标志 2025-03-15 强制
- 注意：昨日文章写 SC 60 天，今日按 2026-10 新口径写 90 天（延长），无矛盾声明

## 2026-12-15
- 主题：斋月前补货倒计时检查清单——今天离海运截止还有多少天（队列第 1 条，日历/决策类）
- 产出：blog_posts/2026-12-15-ramadan-2027-restock-countdown-checklist.py → blog/+ar/blog/ 同名页
- build_daily_blog.py 一次通过（EN 71KB / AR 69KB，8968 阿语字符，FAQ 5/5）；自检无红线/无乱码
- deploy.sh 成功，GitHub Pages built；EN/AR 线上 HTTP 200；IndexNow 200（6 URL）；Bing API 提交 2/2
- 台账已标 [done 2026-12-15]；下一主题：样品全流程（付样品费前 7 件事）
- 关键事实：今天→海运安全开船(约1/15)=31 天、→站点口径 Ramadan(2/18)=65 天、→春节(2/6)=53 天、→Eid(3/20)=95 天；春节 2027 比 2026 早 11 天（theblsco/unioncargo/sorvatrade 多源）；海运25-35天、空运7-10天、5% duty on CIF（llms.txt 同源）
- ⚠️ 日期口径处理：外部天文历(Umm al-Qura/zakiego)预测 Ramadan 2/7-8、Eid 3/9，与站点 llms.txt 口径(2/18、3/20)差约 10 天。按自动化规则以 llms.txt 为准，正文/FAQ 客观说明"官方观月为准、按更早估算建计划"，未改站点既有口径
- 教训：阿语字段曾混入 "الأEarlier"、"Shحن" 两处拉丁词（机翻腔），构建前用正则扫拉丁字母捕获并修正——以后阿语字段写完必做此自检
