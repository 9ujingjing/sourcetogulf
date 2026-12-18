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

## 2026-12-16
- 主题：样品全流程——付样品费前该确认的 7 件事（队列第 1 条，实操/信任类）
- 产出：blog_posts/2026-12-16-sample-fee-before-you-pay-7-checks.py → blog/+ar/blog/ 同名页
- build_daily_blog.py 一次通过（EN 约 72KB / AR 约 69KB，9808 阿语字符，FAQ 5/5）；自检无红线/无乱码
- build_blog_images.py MAP 加一行：该 slug → sampletable/samplerack/swatches 三张自有实拍
- deploy.sh 成功，GitHub Pages built；EN/AR 线上 HTTP 200；IndexNow 200（6 URL）；Bing API 提交 2/2
- 台账已标 [done 2026-12-16]；下一主题：中国-海湾 FTA 产地证（COO）实操
- 关键事实：Alibaba.com 2026-11-02 批发指南建议买家书面确认样品费能否抵首单（经 Koala Global 转述）；抵扣三要素=抵哪张单/哪笔费用(制作费 vs 快递费)/哪个币种；Golden sample 封样规范（SizeMarker/CindySourcing：双方签字+日期+实测尺寸公差+版本号+多角度照片+保留至停产）；两件样看离散（StartMade）；UAE courier de minimis≤AED1000(~US$273,仅个人非商业)、2025-01-01 起 GCC 12 位 HS（FreightAmigo）；站点口径 $125/AED459 全额抵扣、样品+设计费抵首单、70/30、报价 1 周、from 10pcs、空运 7-10天（llms.txt）
- 教训复用：阿语字段写完仍混入 "tell"/"mientras" 两处拉丁词，构建前正则扫描（白名单 SourceToGulf/LCL/HS/CIF/DDP/AED/SKU/数字实体）成功捕获并修正——该自检已固化为必做步骤，两次都靠它拦下机翻腔

## 2026-12-17
- 主题：中国-海湾 FTA 产地证（COO）实操——1420 个税号怎么查、怎么省 7.4 个点（队列第 1 条，合规/实操类）
- 产出：blog_posts/2026-12-17-china-gcc-fta-coo-certificate-of-origin-how-to-claim.py → blog/+ar/blog/ 同名页
- build_daily_blog.py 一次通过（EN 77794B / AR 74147B，12101 阿语字符，FAQ 5/5）；自检无红线/无乱码；8 section EN/AR 对齐、4 内链全部存在
- build_blog_images.py MAP 加一行：该 slug → certs/cartons/labels 三张自有实拍；EN og:image 已换成 factory-certificates.jpg
- deploy.sh 成功，GitHub Pages built；EN/AR 线上 HTTP 200；IndexNow 200（6 URL）；Bing API 提交 2/2
- 台账已标 [done 2026-12-17]；下一主题：阿拉伯语标签怎么做才不卡海关
- 关键事实：站点口径优先——FTA 框架 2025-07 签署+临时适用、1420 HS 码平均降 7.4 点、7.4 为均值非统一税率、无 COO 按 GCC 5% CET on CIF（llms.txt + 已发布 fta 文 + ESTREL 2026-03-28 独立印证）；覆盖 HS33/85/84；签证机构=海关+CCPIT（海关总署令270号 2024-09 起，2 工作日审核，装运前/时申请，证书存 3 年）；RVC=(FOB−非原产材料)/FOB；贴标/换包装不取得原产资格（GCC 海关联盟口径）
- ⚠️ 口径冲突处理：外部多源（CGTN/中国日报 2025-12、chenxincargo/almuhannad）称 FTA 仍在谈判未签署，与站点 llms.txt「2025-07 已签+临时适用」冲突。按自动化规则以 llms.txt 为准，正文加「check your destination customs current implementation notice」兜底，未改站点口径
- 教训复用：阿语草稿又混入 "many"/"adr" 两处拉丁词（另修 "المتى"→"متى" 拼写），构建前正则扫描成功捕获——该自检第三次拦下机翻腔，务必保留
- 注意：AR 页 og:image 全站惯例为 og-default.jpg（build_blog_images.py 只处理 EN blog/ 不处理 ar/blog/），非本次回归，未改共享配图架构
