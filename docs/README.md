# MBA 文档目录

本目录覆盖 MBA(Metric Brand Auditor)当前代码库的完整设计与实现说明。

## 阅读顺序

新人推荐顺序:**01 → 02 → 03 → 04 → 06 → 05**(产品 → 技术 → 用)。定位 / 目标 / 愿景的可回看汇总见 [31-positioning-vision.md](31-positioning-vision.md)(不替代 README 与 01)。

| 编号 | 文档 | 受众 | 一句话 |
|---|---|---|---|
| - | [`../README.md`](../README.md) | 所有人 | 项目门面、5 分钟概览 |
| 01 | [01-prd.md](01-prd.md) | 产品 / 决策者 | 解决什么问题、目标用户、成功指标、范围边界 |
| 02 | [02-product-design.md](02-product-design.md) | 设计 / PM | 用户旅程、报告产物、评委卡片、维度语义 |
| 03 | [03-architecture.md](03-architecture.md) | 工程 | 仓库分层、模块依赖、数据流、关键 abstraction |
| 04 | [04-pipeline.md](04-pipeline.md) | 工程 | 5 阶段流水线的实现细节(每 phase 的输入/输出/坑) |
| 05 | [05-usage.md](05-usage.md) | 用户 | 怎么调、参数清单、5 个完整示例、FAQ |
| 06 | [06-installation.md](06-installation.md) | 用户 | 环境前置、克隆、配 .env、校验、故障排除 |
| 07 | [07-code-standards.md](07-code-standards.md) | 贡献者 | SKILL.md 写法、命名、commit、Python 风格 |
| 08 | [08-extending.md](08-extending.md) | 贡献者 | 加品牌 / 评委 / 维度 / 改 HTML 模板 |
| 09 | [09-agent-api.md](09-agent-api.md) | 集成方 / 贡献者 | For-Agents 机读层:/api 端点契约、生成器、CI 漂移守卫 |
| 10 | [10-deepening-perspectives.md](10-deepening-perspectives.md) | 贡献者 | seed → full tier 深化 SOP + 43 评委 tier 进度表 + Wuying 取数前提 |
| 11 | [11-roadmap.md](11-roadmap.md) | 全员 | **开发路线图 + 进度日志**：P0-P3 优先级计划、当前阻断项、每次开发动作记录 |
| 12 | [12-evolution-tracking.md](12-evolution-tracking.md) | 贡献者 | P3-B 报告订阅与品牌演化追踪设计 + 实现（触发器 / delta / 增量重跑 / 通知） |
| 13 | [13-mcp-quickstart.md](13-mcp-quickstart.md) | **用户 / 集成方** | MCP server 快速上手：安装、一次完整审计、演化订阅、舆情信号、16 工具参考 |
| 14 | [14-deepening-summary.md](14-deepening-summary.md) | 全员 | Perspective 深化收尾点时快照(2026-07-10):全景 + 坑记录,**非 live tracker**(权威 tier 名单以 docs/10 §6 / panels/*.yaml 为准) |
| 15 | [15-brand-watch-prd.md](15-brand-watch-prd.md) | 产品 / 决策者 | **品牌舆情监控(Brand Watch)需求分析 PRD**:9 监控维度(招投标 W3 深潜)、事件模型与 P0-P3 分级、舆情→EVOLUTION 触发规则、13 品牌适用性矩阵 |
| 16 | [16-brand-watch-implementation.md](16-brand-watch-implementation.md) | 贡献者 | **Brand Watch 实现与过程记录**:W 系列开发计划、数据层与校验器实现、源可达性验证表(含 b2b.10086.cn TLS workaround)、试点采集记录与 SOP;**做一项记一项** |
| 17 | [17-logo-design.md](17-logo-design.md) | 设计 / 对外 | 站标设计说明与使用规范:五镜头雷达 glyph + 字标(线上版 [mbabrand.com/logo-design.html](https://mbabrand.com/logo-design.html)) |
| 18 | [18-social-fulltext.md](18-social-fulltext.md) | 贡献者 / 运维 | 中文社媒正文(知乎/微博/小红书)免费方案调研(无影平替)+ 本机 Playwright 抓取脚本(`scripts/social-fetch/`);线上版 [mbabrand.com/social-fetch.html](https://mbabrand.com/social-fetch.html) |
| 19 | [19-feishu-notify.md](19-feishu-notify.md) | 运维 / 用户 | **飞书群推送**:品牌监控/舆情信号有变化(新增 P0/P1 事件 / 建议重审 / 评分变动)时,CI 合并到 main 自动推一张飞书卡片;配置(webhook + 可选签名)、门槛、卡片格式、`--dry-run` 调试 |
| 20 | [20-sentiment-cockpit-mapping.md](20-sentiment-cockpit-mapping.md) | 产品 / 决策者 / BD | **舆情驾驶舱需求 × MBA 能力映射**:企业级舆情监测的通用需求(主体/数据源/7 标签/看板/分层预警)逐项对照 MBA Brand Watch,标 ✅可复用/🔧需适配/➕增量/⚠️共同缺口;含覆盖度速览 |
| 21 | [21-founder-dimension.md](21-founder-dimension.md) | 产品 / 贡献者 | **创始人维度**:梳理品牌创始人履历 + 从人物角度看创始人↔品牌关系(按 5 镜头);`founders/<slug>.yaml` 数据层 + `build_founder_pages.py` 生成独立创始人页 + `validate_founders.py` 硬 gate;含 schema、SOP、反捏造约定、开发计划存档 |
| 22 | [22-founder-dinner.md](22-founder-dinner.md) | 产品 / 贡献者 | **创始人晚餐(品牌×品牌合作推演)**:把两位创始人放一桌,按 5 镜头假想推演合作;`collabs/<a>--<b>.yaml` + `build_collab_dinners.py`(晚餐页+组合器)+ `validate_collabs.py` 硬 gate;**反捏造:AI 演绎/非真实合作/诚实盒强制**;含 schema、SOP、开发计划存档 |
| 23 | [23-industry-dimension.md](23-industry-dimension.md) | 产品 / 贡献者 | **产业维度**:按产业给 17 品牌分 6 大类(AI/消费/硬科技·航天/智能制造·硬件/企业服务·安全/教育);`reports-meta.yaml` 的 `industry` 字段单一真源 + 首页产业筛选/卡片标签(`build_home_cards.py`)+ `check_consistency` 第 10 格硬 gate;含分类表、schema、开发计划存档 |
| 24 | [24-site-qa.md](24-site-qa.md) | 贡献者 / 运维 | **全站功能巡检与修复**:一次系统性 click/execute/verify(Playwright 爬 177 页 + 交互测试)找出并修复 4 个真实缺陷(2 处死链 + 版本快照断图 + redirect 目标错);含可复现方法、CDN 环境假阳性说明、11/11 交互测试结果 |
| 25 | [25-superpowers-checklist.md](25-superpowers-checklist.md) | 贡献者 | **Superpowers 本地 checklist**:web 环境 `/plugin` 装不了插件,把 obra/superpowers 的方法论与铁律(七阶段工作流 + verification/TDD 两条 Iron Law 逐字转写)蒸馏成本地对照表 + MBA 适配(报告/YAML 的等价「测试」=本项目门禁)+ §4 每次开发收尾自检模板;用户 standing rule「每次开发验证 Superpowers」的落地 |
| 26 | [26-system-overview.md](26-system-overview.md) | 所有人(入门) | **系统如何运作**:全景视角——两个输入(慢变量人物语料 / 快变量舆情信号)、一个核心(panel 编组 → 7 维×5 镜打分)、三个出口(网站 / JSON API / MCP);两个循环(审计循环人驱动 · 舆情循环每日机器驱动)如何交汇于「触发重审」;L1 预筛这道便宜闸门的设计要点;六道门禁 + 「分数从不自动变、合并 PR = 人工闸门」这条铁律;数字快照。网页版 mbabrand.com/system |
| 27 | [27-rsshub-local-setup.md](27-rsshub-local-setup.md) | 用户 / 运维 | **本机自托管 RSSHub 操作手册**(免费社媒线 ②):docker 起服务 → 验微博路由(uid 自查) → Cloudflare Tunnel(推荐,含 ACCESS_KEY 加固)或本地 cron 推候选 → `rss_feeds` 填 URL 打通 → 哨兵维护与升级;含平台 ToS/账号风控/隧道安全的风险签收清单。对应 docs/16 §9.9 计划的用户侧步骤 |
| 28 | [28-investor-dimension.md](28-investor-dimension.md) | 产品 / 贡献者 | **投资人维度**:`investors/<slug>.yaml` 按**人**建索引(founders 是按品牌,投资人不隶属被审品牌、放不进去);schema 与 founders 同构 + `firm`/`portfolio`,履历与投资案例强制带 evidence、relation 强制「分析:」;「创始人晚餐」放宽为**创始人 × 投资人**可配对(渲染侧投资人互链走评委视角,避免死链);`validate_investors.py` 12 组自测 + `check_consistency` 第 15 格 |
| 29 | [29-cloudflare-named-tunnel.md](29-cloudflare-named-tunnel.md) | 用户 / 运维 | **命名隧道 + RSSHub 加固操作手册**(免费社媒线正式接线):先上锁(`ACCESS_KEY`,以 curl 返回码为准而非手册)→ Zero Trust 控制台建命名隧道(**避开要 sudo 的 `service install`**)→ macOS 免 sudo LaunchAgent 常驻 → **公网侧三段验收**(本机通 ≠ 云上通)→ 密钥走 GitHub secrets + meta 只存 `${RSSHUB_KEY}` 占位符(公开仓库不能存明文)→ 排错表 / 安全边界 / CLI 附录 |
| 30 | [30-online-operation.md](30-online-operation.md) | 所有人 | **MBA 完全线上运行(零本机依赖)**:云端跑什么(时刻表:每日 10:17 舆情发现自动入库 · 09:00 日报盘点 · PR 门禁 · Pages 部署)、哪些事**不在**云上(评委重审由人发起 = 设计如此;一手取数是开发动作)、**社媒线为什么暂缓**(它要一台 24×7 醒着的机器,与零本机依赖冲突——附代价/收益对照表)、想开时的两步接线、什么时候值得开。网页版 mbabrand.com/runtime.html |
| 31 | [31-positioning-vision.md](31-positioning-vision.md) | 所有人 | **定位 · 目标 · 愿景(可回看汇总)**:把 README「定位与愿景」与 01-prd 的产品愿景 / 目标用户 / 成功指标收成一篇短文;汇总不替代门面与 PRD,并标明推断与原文 |
| 32 | [32-standard-tracking.md](32-standard-tracking.md) | 贡献者 / 运维 | **上游标准版本跟踪机制**:跟踪对象(OpenUI · Claude Code skills 文档 · Cursor 插件规范 · 官方插件 marketplace)、每月 1 号例行检查与责任人约定、变更评估 → 排期流程;配套 `scripts/check_standard_updates.py` 与快照 `standards-snapshot.json` |
| - | [testing.md](testing.md) | 贡献者 / 新人 | **测试说明**(PRD-022/T5):测什么 / 不测什么(为什么不测真实打分) / 怎么跑(3 条命令一次跑通 72 个 panel 测试) / CI 规则(panel-validation.yml 触发时机、meta-review job 只报告不设门禁) |
| - | [wuying-usage.md](wuying-usage.md) | 用户 / 运维 | 阿里云无影 AgentBay 云浏览器 leg 的实操参考 |
| - | [mcp-server-design.md](mcp-server-design.md) | 未来贡献者 | MBA → MCP server 的设计与开发手册(原始设计草案) |
| - | [hackathon/](hackathon/) | 对外 | 5 分钟 pitch + overview deck(Markdown / HTML / PPTX) |
| - | [daily/](daily/) | 全员 | **每日工作日报**:每天盘点前一天合并到 main 的提交/PR(`scripts/new_daily.py`,cron 自动落库);`week` 子命令合成周报草稿 |
| - | [weekly/](weekly/) | 全员 | 每周进展周报(`scripts/new_weekly.py`,Markdown 单一真源 → `site/weekly.html`) |

> 与代码并存的两份"局部 README"也是一等文档:`metric-brand-auditor/panels/README.md`(panel
> 字段与 resolver)和 `site/README.md`(mbabrand.com 发布流程)。

## 维护原则

- **单一事实源**:行为以 `metric-brand-auditor/SKILL.md` 为准。文档解释 SKILL.md,不替代它。
- **两种形态**:01-08 描述 Claude Code skill 模型;12-13 + `packages/mcp-server/` 是已实现的 MCP server 形态(mba-mcp-server v0.2.0,16 工具),`mcp-server-design.md` 是其原始设计草案。二者共享同一条 5 阶段流水线逻辑。
- **改 SKILL.md 之后**:对应章节也要更新(主要影响 03 / 04 / 08)。
- **每个文件顶部 Status / Last verified**:从 v0.3 起强制(本批次先发,后续补)。
