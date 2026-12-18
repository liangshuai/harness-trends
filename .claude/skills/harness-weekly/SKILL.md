---
name: harness-weekly
description: 生成或更新 Harness 市场观察周报（Codex/Claude Code/Pi/DSH 双格式报告）：脚本采集、网络检索、编辑笔记生成、渲染、校验、提交推送与线上发布的完整操作手册。凡涉及 run_report.py、任何取数逻辑、周报内容修改、周期性更新或在新机器复现周报时使用本 skill。
---

# Harness 周报完整操作手册

## 0. 报告由三类工作构成（先分清）

| 类别 | 内容 | 谁来做 | 章节 |
|---|---|---|---|
| A 脚本采集 | 报告里**所有数字**：Token、下载、贡献者、插件数、活跃用户披露、新功能原文 | `run_report.py` 一条命令 | §2 |
| B 网络检索 | 四家本周新功能的第三方报道与官方发布说明交叉材料；Top 10 新应用的定位核实；AI Coding 行业资讯（先跑 `python3 -m harness_trends.vendor_feeds` 扫头部厂商官方源，再按 tech-briefing 方法论检索） | Agent 联网搜索 | §3 |
| C Agent 生成 | 本周新功能中文摘要（features）、洞察（借鉴价值/共性需求）、takeaways（结尾总结）、网络检索核实结论 → `data/editorial/<窗口结束日>.json`；Top 10 应用类型标注 → `data/app_types.json`；AI Coding 行业资讯 → `industry_briefing` | Agent 按规则撰写 | §4 |

每周流程固定顺序：**A 采集 → B 检索 → C 写笔记 → A' 重跑嵌入 → 校验 → 提交推送**。
换机器跑同样报告：先做 §1 初始化，再按 §2→§6 顺序执行，任何一步都不允许跳过或改序。

## 0.5 本 skill 是自包含的（只拿到 skill 文件夹也能用）

```
harness-weekly/
├── SKILL.md            本手册
├── scripts/            全部运行代码的内联副本（run_report.py、harness_trends/、tests/、config.json、.env.example、deploy_report.py、data/app_types.json、Harness-资料/raw 披露原图）
├── examples/           范本：编辑笔记 editorial-*.json、示例报告 report-latest.md
└── sync.sh             仓库→skill 同步脚本
```

两种使用方式：
- **在本仓库内**（正常情况）：直接用仓库根目录的脚本（§2 的命令在仓库根执行）。根目录是唯一权威版本。
- **只拿到本 skill 文件夹**（分发给他人在别的机器/项目用）：

```sh
mkdir harness-trends && cp -r <skill路径>/scripts/. harness-trends/ && cd harness-trends
cp .env.example .env && 编辑 .env 填密钥（见 §1）
python3 run_report.py --refresh          # 之后按 §2→§7 正常执行
python3 -m unittest discover -s tests    # 副本内运行会自动跳过与仓库比对的一致性测试
```

**维护规则**：在本仓库改了任何代码/配置/测试后，必须执行 `sh .claude/skills/harness-weekly/sync.sh` 同步内联副本；根目录测试 `test_skill_bundle_matches_repo_sources` 会逐文件比对，漏同步直接挂测试。examples/ 里的范本随 sync 自然更新，不要求与当期一致。

## 核心原则（不可违背）

1. **数字只由脚本采集**（A 类），永远不手工填写/修改报告中任何数字。Agent 只产出 C 类定性内容。
2. **编辑与数据分离**：编辑内容（features/洞察/takeaways/核实结论）只存在于 `data/editorial/<窗口结束日>.json`，运行时嵌入快照；洞察基于新增功能分析，不评述数据波动（第三方产品数据无法溯源）。
3. **缺失不是 0**：任何来源失败渲染 `—` 并记 reason，不补零、不臆造、不用页面数据顶替。
4. **口径不混排**：OpenRouter 渠道量 ≠ 全市场；活跃用户只列官方披露（合计与单品分开、只计一次）；四家插件目录口径不同不横向排名；厂商披露与估算情景分列。
5. **全留档**：原始响应、缓存、run JSON、报告全部进 git；历史披露保留原披露日期，不重写成本周数据。
6. 密钥只经 `.env` 进请求头，绝不进报告、快照或 git。
7. **`reports/latest.md` 总字符数 ≤ 5000**（按字符计，`harness_trends.markdown_report.MD_CHAR_BUDGET`）：MD 是一页纸简报，完整内容在 HTML。超限由测试与 `deploy_report.py` 发布前校验拦截。预算分配：汇总表 ≤1850（每家新功能 3 条、每条 ≤40 字；洞察 2 条、每条 ≤30 字；行动 ≤40 字）、Token 节 ≈713（固定）、Top 10 动向 ≈300（固定）、行业资讯 10 条 ≤1650（每条 ≤85 字，含来源链接）、口径与来源 ≈435（固定）。

---

## 1. 新机器初始化（换机复现的前提）

```sh
git clone git@github.com:liangshuai/harness-trends.git   # 或 https://github.com/liangshuai/harness-trends.git
cd harness-trends
cp .env.example .env
# 编辑 .env，填两个键：
#   OPENROUTER_API_KEY=sk-or-v1-...   必需。https://openrouter.ai/settings/keys 创建。
#     没有它 Token 列全空（口径不允许用网页数据补），报告就不完整。
#   GITHUB_TOKEN=ghp_...              强烈建议。github.com → Settings → Developer settings →
#     Personal access tokens (classic)，勾 public_repo 只读即可。没有它容易触发匿名限流（403）。
python3 --version        # 必须 ≥3.10，<3.12（无第三方依赖，无需 pip install）
python3 -m unittest discover -s tests   # 应输出 34 tests OK
```

线上发布（可选）额外需要：本机 `vercel` 已登录且项目已关联（只在原机器保留；新机器不发布会影响 git 内报告）。

---

## 2. A 类：脚本采集（严格按序执行）

### 2.1 主命令

```sh
python3 run_report.py --refresh
```

**默认窗口终点=北京时间的昨天**（面向国内读者；UTC 在北京时间 0-8 点仍是"前一天"，用 UTC 昨天会把终点拖后一天）。npm 末日未结算时由默认规则单独偏移取 7 个已结算日，**不改变窗口终点**。

每周正式更新用 `--refresh`（忽略跨轮缓存全量重采，约 3–8 分钟：Pi 目录约 108 页 + GitHub 采样 + OpenRouter 多窗口）。
改代码或加了编辑笔记后重渲染用**不带参数**的 `python3 run_report.py`（24h 缓存复用，秒级）。

### 2.2 逐行核对预期输出

```
采集 Codex：npm窗口与公开插件样本…
  验证插件 13；参与账号 14；采集状态 partial     ← 插件验证数 7~300 均正常（claude 最高）
采集 Claude Code / DeepSeek Harness / Pi …
读取 OpenRouter 指定窗口…
模型v2：采集跨仓库发布者并集及产品自身历史基准…
  <产品> 发布者核验：~500仓库 / ~400个去重发布者身份
  采集Pi官网完整目录与作者字段…（读到约108页）
检查历史披露源并生成全报告数据清单…
采集插件市场目录计数、官方仓库贡献者与窗口内发布…
  Codex 官方仓库贡献者 478（ok）；窗口内发布 N 个
  Claude Code 官方仓库贡献者 56（ok）；窗口内发布 N 个
  DSH 官方仓库贡献者 50（ok）；窗口内发布 N 个
  Pi 官方仓库贡献者 306（ok）；窗口内发布 N 个
完成：reports/latest.html 与 reports/latest.md
```

### 2.3 异常处理表

| 现象 | 处理 |
|---|---|
| GitHub 状态 missing，reason 含 403/预算 | 检查 `GITHUB_TOKEN` 是否生效；直接重跑一次；仍失败则记缺失照常出报告，绝不能手填 |
| npm 报"连续三个UTC日的npm哨兵包均返回零" | npm 日结延迟，等几小时或次日重跑 |
| OpenRouter 状态 missing_key | `.env` 未配置 key，回到 §1 |
| 某市场计数 missing（页面结构变化） | 修 `marketplaces.py` 对应解析正则 → 补/改 tests 里对应 fixture → 重跑。改口径前先看 §5 模板 |
| Pi 目录 partial | 记录 errors 照常出报告；下轮自动重试 |

### 2.4 产物清单（全部要进 git）

- `data/latest.json`：当轮结构化快照（报告全部数字的来源）
- `data/runs/<窗口>_<时间戳>.json`：历史快照
- `reports/latest.html`、`reports/latest.md`：两份报告
- `data/raw/`、`data/cache/`：原始响应与缓存

---

## 3. B 类：网络检索（每家依次执行，不可省略）

先从快照取窗口内版本号作为检索关键词：

```sh
python3 -c "
import json;r=json.load(open('data/latest.json'))
for pid,u in r['product_updates'].items():
    print(pid,[x['version'] for x in u['releases']])"
```

然后**按固定顺序 claude → codex → pi → dsh** 逐家检索：

| 家 | 检索词（依次尝试，命中即止） | 核对基准（脚本已采好原文） |
|---|---|---|
| Claude Code | ① `Claude Code <最新版本号> release new features` ② `Claude Code changelog <年月>` | `product_updates.claude.changelog.sections`（CHANGELOG.md 原文） |
| Codex | `OpenAI Codex CLI <stable版本> release notes new features`（**只搜 stable，如 0.167.0**；alpha 正文是占位文本） | releases 里 body_chars≥80 的 stable 版正文 |
| Pi | ① `pi coding agent <版本> release new features` ② `site:pi.dev changelog` | v1.5.0 等 release 正文 + pi.dev/changelog |
| DSH | `DeepSeek Harness <版本号> release new features` | release 正文（中文，直接引用） |

每家记录四样东西，供 §4 使用：
1. 功能要点清单（逐条，带来源 URL）；
2. 与脚本采集原文**逐条比对**的结论：一致 / 有出入（写明差异）/ 检索不到；
3. 第三方报道的头条角度（如有）；
4. 来源 URL 列表（官方 1 条 + 第三方 0–2 条）。

判定规则：检索结果与 CHANGELOG/Release 原文一致 → feature_summary 写"网络检索与<源>一致"；有出入 → 写明差异并附来源，**以官方原文为准**；检索不到 → 写"未检索到第三方报道，以官方发布说明为准"。

---

## 4. C 类：Agent 生成编辑笔记

写到 `data/editorial/<窗口结束日>.json`（窗口结束日 = `data/latest.json` 的 `window.end`，如 `2026-11-08`；独立分发的副本无历史范本时，参考 `examples/editorial-*.json`）。

### 4.1 完整 JSON 结构（字段必填情况与写法公式）

```json
{
  "window_end": "<window.end>",
  "prepared_at": "<撰写日 YYYY-MM-DD>",
  "note": "编辑内容：洞察/行动/feature_summary为人工与网络检索观点，仅本文件；报告全部数字由脚本按当轮快照采集，不手工填写。",
  "general_sources": ["四家 releases 页共4-5条URL"],
  "products": {
    "claude": {
      "insight": ["…", "…", "…"],
      "action": "…",
      "feature_summary": "…",
      "sources": ["…"]
    },
    "codex": { … }, "pi": { … }, "dsh": { … }
  }
}
```

### 4.2 逐字段生成规则

- **features**（数组，每家 3 条、每条 ≤40 字，中文）：本周新功能列的内容，**AI 从脚本采集的官方发布原文要点中总结挑选**最重要的几个，每条一个功能点（条数与字数受 latest.md 5000 字符总上限约束）；
  - 写法公式：`<功能名/能力>：<做了什么/对用户的价值>`，如 `"Agent Command Center（codex agents --no-daemon）集中管理多个 agent，未读结果标记"`；
  - 必须能在该家 releases/changelog 原文中找到对应依据（§3 核实过）；不含用量数字；
  - 无编辑笔记的周次自动降级为脚本原文摘录（`1）<版本>：<英文原文截断>`），优先级在 `metrics.feature_lines`。
- **insight**（数组，每家 2 条、每条 ≤30 字，中文，简要）：洞察列内容——**值得同行借鉴的价值点与共性需求**，只挑最重要的，一句话一条；
  - 写法公式：`<点子>：<为什么值得借鉴/是什么共性需求>`，如 `"无人值守权限策略值得借鉴：把不可判定权限显式降级为「拒绝并继续」，是自动化场景的通用解法"`；
  - 只谈功能设计层面，不写数据涨跌（表下已注明第三方数据波动无法溯源）。
- **action**（每家 1 句、≤40 字，中文，简要）：「行动」内容——**可借鉴到企业级Agent通用底座的点**，一句话，紧跟该家洞察之后渲染；
  - 写法公式：`可借鉴<功能点>，<对底座的具体做法/价值>`，如 `"可借鉴会话统一配置（--settings）与无人值守权限策略，做底座的集中配置下发与可审计的权限管理"`；
  - 不用"受X启发"类措辞，直接陈述借鉴点；不复述数据；
  - **action_due**（日期字符串，与 action 配套）：行动时间计划，按难易在**窗口结束后 7~30 天**内选定（简单的早、复杂的晚），渲染为 `（计划 <日期> 前）` 追加在行动句后；一次选定写入本文件，不随渲染随机变化（保证报告可复现）。
- **takeaways**（已停用）：行动已并入汇总表「洞察和行动」列（action 字段）；历史编辑文件中的 takeaways 不再渲染，新周次无需填写。
- **feature_summary**（每家 1 段）：套用 `"网络检索与<官方源>一致：<要点1>；<要点2>。第三方报道以<X>为头条。"`；差异与缺失按 §3 判定规则写。
- **sources**：该家检索实际用到的 URL 数组。
- 完整真实范本：`data/editorial/2026-11-08.json`（结构与口径以它为准）。

### 4.3 生成后自检

```sh
python3 -c "import json;d=json.load(open('data/editorial/<日期>.json'));print(sorted(d['products']),all(isinstance(p['insight'],list) and len(p['insight'])>=2 for p in d['products'].values()))"
# 应输出四家 id 且 insight 全为数组
```

### 4.4 嵌入与重渲染

```sh
python3 run_report.py          # 缓存模式，把编辑笔记写进快照并重渲染两份报告
```

缺失编辑笔记的周次：洞察列 `—`、结尾无行动列表、本周新功能降级为脚本提取的原文摘录，不阻塞。

### 4.5 插件榜中文简介（`data/plugin_rankings/translations.json`，随窗口增量维护）

HTML「Harness Top10 插件观察」的功能介绍列优先用中文：键=插件详情页 URL，值为一句中文介绍（简要概括，不逐词直译）。

- **何时更新**：脚本跑完后对照快照 `plugin_rankings.products.<pid>.entries`，凡 URL 没有收录的就按来源原文补一句中文；
- 未收录的条目自动回退显示来源原文，不阻塞报告；
- 插件排名每周变化，旧条目保留（同一插件 URL 稳定），只增量补新进榜的。

### 4.6 AI Coding 行业资讯（editorial 顶层字段 `industry_briefing`，按 tech-briefing 方法论撰写）

「AI Coding 行业资讯」模块的内容由 Agent 按 `tech-briefing` 技能的方法论联网检索撰写（方法要义已内化如下，独立副本无该技能也可执行）：

- **只收报告窗口内发布的材料**；超窗的剔除，或明确标注「超窗，供参考」。
- **时间必须核实到原文发布日**，不把解读文章日期当原报告日期；二手解读标注「据 XX 解读」。
- **不虚构时间承诺**：指引用「建议优先对标 X」「应增加 Y 检查」等可执行动作，不写「本周可做」。
- **条目结构**（写进 editorial 顶层 `industry_briefing` 数组，每期 3–10 条）：
  - `text`：**50–85 字单句** = 谁 + 日期 + 事件 + 关键数字/做法 + 一句指引（「建议…」），不用分点、不写补充段（latest.md 总量 ≤5000 字符，资讯 10 条时每条控制在 85 字内）；
  - `sources`：该条核实用到的 URL（渲染时取第一条附尾）；
  - 旧快照的 `headline/points/note` 长格式自动降级渲染，新周次一律写紧凑格式。
- **检索关键词参考**：中文「AI Coding 实践 / 研发效能 报告 / 代码生成 度量」；英文「AI coding productivity report / agentic coding case study / coding agent release」。
- **国内动态为硬性要求：每期至少 2 条国内条目**（阿里 Qoder/码上大会、腾讯 CodeBuddy、字节 Trae、百度文心快码等厂商动态与用户量/营收/获奖数据；通义灵码已更名 Qoder，两个名字都要检索；渠道含阿里云开发者社区、腾讯云社区、InfoQ中文、量子位、机器之心、晚点；大会日历：码上嘉年华、云栖、AICon、中国AI智能体大会、乌镇、re:Invent）。
- **渠道要求（每期至少覆盖3类渠道、来源≥5个不同域名，条目目标5–10条）**：Hacker News（Algolia API 按窗口+points>30 精确检索，可脚本化）、**X**（官方账号 @AnthropicAI/@CodexReleases/@PiChangelog/@deepseek_ai 等与从业者 @swyx/@addyosmani 等，`site:x.com` 检索+趋势页）、**InfoQ 中英文**（AI编程/Agent/研发效能专题，产业与协作范式议题）、Reddit（r/ClaudeAI、r/ChatGPTCoding、r/CodexAutomation、r/LocalLLaMA）、官方 changelog/RSS（code.claude.com、learn.chatgpt.com、pi.dev、github.blog）、arXiv 与研究机构（METR/DORA/GitClear/Octoverse）、企业工程博客（Thoughtworks/Netflix/Meta）、社区聚合（lobste.rs、dev.to、Product Hunt）、中文媒体（InfoQ中文/量子位/机器之心/晚点，区分转述与原文）。
- **内容构成以方法论为主**（方法论/实践类目标 ≥5 条，工具产品与行业动态为辅；方法论按 tech-briefing 的五层分类每周挑有动静的：需求/规格层（SDD、spec-kit/Kiro）、执行层（agentic 工作流、subagent 编排、skills/rules 工程化、多仓工作区）、上下文层（context engineering、记忆管理）、质量层（AI 代码评审、属性测试与形式化验证）、团队层（知名团队/从业者规模化实践及其交付/回滚数据））。从业者分享标注「实践分享」，量化与可落地步骤必须有，概念不复读；无本周新发布的方法论主题可标「方法论背景，非本周新闻」收录。
- **主题门槛（硬性，第一道关）**：每条必须直接属于 AI Coding——编码 Agent/Harness/IDE/CLI 的工具产品动态、编码模型发布与评测、AI 编码的量化研究与企业落地实践、研发方法论（规格/执行/上下文/质量/团队五层）。**不收泛 AI 新闻**：融资/IPO/估值、监管立法、AI 安全政策与攻防评测、非编码领域的模型与科研突破、算力芯片硬件。判别法：把条目里的公司名换成任意 AI 公司是否仍然成立——成立即与 AI Coding 无关，剔除。模型类条目须写明与编码的关联点（编码基准成绩、被编码 Agent 接入或适配、面向 agent 训练）才收录。
- **头部厂商官方源优先（每期必扫，写资讯前第一步）**：先跑 `python3 -m harness_trends.vendor_feeds`（默认取当前快照窗口，列出各官方源窗口内发文，`*` 仅为标题疑似 AI Coding 的提示），逐条过 OpenAI News、GitHub Blog、Google Developers Blog、Cursor Changelog、JetBrains Blog、Hugging Face Blog、Google DeepMind Blog，再人工打开脚本提醒的无 RSS 官方页：Anthropic News/Engineering、Claude Code/Codex/Pi Changelog、DeepSeek Harness Releases，以及国内官方源（阿里云开发者社区、Qoder/Qwen 官博、腾讯云 CodeBuddy、Trae 更新日志）。官方源中与 AI Coding 相关的发文（产品发布、工程文章、客户案例、方法论）优先级高于社区热帖；官方源当期无相关发文则如实记录（如「Anthropic 本期无 AI Coding 发文」），**不用泛 AI 官方发文（融资、监管、安全声明、非编码研究）充数**。HN/Reddit/X 等社区渠道只作补充。
- **宏观性门槛（硬性，第二道关）**：在 AI Coding 主题内，条目须是值得同行关注的动态或洞察——工具产品的重大发布与形态变化、编码模型发布与评测结果、有量化结论的研究与企业落地实践、跨厂商的范式迁移、与 AI Coding 直接相关的协作规范（如开源项目的 AI 贡献政策）。**不收单个产品的 bug/配额类个案或个别开发者吐槽**（如某功能异常、成本翻倍类投诉），除非已引发多方平台跟进或行业级连锁反应。
- 优先覆盖：头部厂商官方博客的 AI Coding 发文、新编码模型发布与定价、平台汰换、量化生产力研究、大厂 AI Coding 实践、当周方法论动态。数字必须来自来源原文，不自行推算。
- 无合适材料时整组留空（`[]` 或缺省），报告自动省略该节，不阻塞。

### 4.7 Top 10 应用类型标注（`data/app_types.json`，随窗口增量维护）

「OpenRouter Top 10 动向」模块与 HTML 榜单类型标签依赖编辑维护的 `data/app_types.json`（键=数据集 `app_id` 字符串）：

- **何时更新**：跑完脚本后对照 `data/latest.json` 的 `openrouter_current.top_apps`，凡出现文件中没有的 `app_id` 就网络检索其定位并补一条；类型定级变化（如某产品新出 SDK）时修订原条目。
- **字段**：`name`（展示名）/ `type`（CLI=命令行引擎、SDK=可嵌入开发库、IDE插件=依附IDE宿主、产品=终端用户产品、工具=领域专用、服务=托管API、未标注）/ `note`（一句话定位，中文）/ `fit`（作为自有产品 agent 执行引擎集成的评估，一句）/ `sources`（核实来源 URL）。
- **目的**：评估该应用能否方便地整合为自有产品的 agent 执行引擎（如 pi/DSH 有 SDK、Codex 是 CLI 可直接调度；OpenClaw 是产品不适合）。
- 未收录的应用自动渲染为 `未标注`，不阻塞报告；核实后补录。

---

## 5. 报告模板（结构与格式基准，改版式不得偏离）

成品实例见 `examples/report-latest.md`（Markdown 版完整样例；HTML 结构见 5.2 描述）。

### 5.1 Markdown（`reports/latest.md`）逐节模板

```
# AI Harness 市场观察周报
数据窗口：<start> — <end>
详细报告：https://harness.mise.fun        ← config.json report.detail_url，仅 MD 引用（HTML 本身即详细报告，不加自指链接）

## 一、主流Harness汇总表
| Harness | 周 Token 使用量（万亿） | OpenRouter市场份额 | 周下载量 | 开源贡献者 | 插件数量 | 本周新功能 | 洞察和行动 |
（行序：按 OpenRouter市场份额 从大到小，`metrics.summary_rows` 统一排序，MD/HTML 同序；缺份额数据的行保持简报序排最后）

**官方披露**                        ← 汇总表下方，按 Harness 分组的无表格要点列表，每家只留最新一次披露
- **Codex**：2026-10-07 披露活跃用户 4,000万+（Codex 与 ChatGPT Work 合计口径）
- **DeepSeek Harness**：2026-11-04 披露日活 154万、月活 548万、单日Token 92.10万亿、公开第三方插件 3.49万

## 二、Token使用情况（行业）
- KPI 一行：四家周Token总量 X（环比x%）；周请求总量 X；份额第一 <家> x%；Token环比变化最大 <家> x%
### 模型使用量及占比                  ← 6列表：周 Token 使用量/样本内 Token 占比/Token 使用量周环比/占比周变化（百分点）/周模型请求量
### 近四周 Token 使用量趋势（连续七天窗口，Token）   ← 行=四家，列=四个窗口结束日(MM-DD)

## 三、OpenRouter Top 10 动向
- **新进入 Top 10**：<app>（第N名 · 周 Token X）——<类型>：<一句话定位>（类型与定位取 data/app_types.json）
  - 集成视角：<能否作为 agent 执行引擎集成的评估>
- **本周增长最多**：<app>（第N名 · 周 Token X，环比↑x%）——<类型>：<定位>
- **退出 Top 10**：<app>（上期第N名）        ← 无新增应用时写"本周 Top 10 无新增应用。"

## 四、AI Coding 行业资讯                      ← editorial.industry_briefing（§4.6，tech-briefing 方法论）
1）<谁+日期+事件+关键数字/做法+一句指引，50–100字>（来源：URL ）← URL后必须留一个空格再闭合括号，防止渲染器把）并入链接导致404
2）…（每期3–10条，新闻限窗口内，方法论取近一月动态）
（无资讯时整节省略，编号顺延）

## 五、口径与来源                              ← 有行业资讯时为「五」，无时为「四」
- 周 Token 使用量 / OpenRouter市场份额 / 周下载量 / 开源贡献者 / 插件数量 各一条
```

**表格行序硬约束**：报告中所有四家 Harness 的表格/面板（汇总表、模型使用量及占比、近四周趋势、HTML用量表、本周新功能面板等）**必须统一按 OpenRouter 市场份额降序**，一律复用 `metrics.share_ordered_pids(run)`；禁止在渲染器里写死 `SUMMARY_ORDER` 或临时排序新增表格。`tests.test_all_four_harness_tables_share_the_market_share_row_order` 会跨表校验一致性，新增任何四家表格必须挂进该测试。

**每列单元格格式**（汇总表，number() 规则：≥1e12→`x.xxT`；≥1e9→`x.xxB`；≥1e8→`x.xx亿`；≥1e4→`x.x万`）：

| 列 | 格式示例 |
|---|---|
| 周 Token 使用量（万亿） | `10.56T（**↑1.1%**）`（环比只用加粗 ↑↓ 箭头+百分数，降为 `（**↓33.3%**）`；无对照时只有数值；HTML 同款加粗箭头） |
| OpenRouter市场份额 | `16.5%`（分母=榜单全部应用周Token合计 `slice_total_tokens`，非四家内部占比） |
| 周下载量 | `1,625.4万（**↑22.1%**）` |
| 开源贡献者 | `477`（纯数字，不写仓库名） |
| 插件数量 | `1,269`（纯数字，无来源标注） |
| 本周新功能 | 编辑中文摘要优先：`1）denyInsteadOfPrompting：权限提示改为策略化拒绝<br>2）…`；无编辑笔记时降级为脚本原文摘录 `1）0.167.0：Open the agent…`；纯文本编号+换行，**不用列表标签**，无内容 `—` |
| 洞察和行动 | `洞察：<br>1）xxx<br>2）yyy<br>行动：<br><一句话>（计划 <日期> 前）`（标签后换行再接内容）；行动取编辑 action，日期取 action_due；缺日期则不加计划后缀；缺行动时只有洞察部分，全缺 `—`；HTML 同款（标签加粗、后换行） |

活跃用户不设 MD 表格列（HTML 汇总表保留该列，同样只显示各家最新一次披露）：官方披露统一进 MD 汇总表下方的「官方披露」分组列表，每家一行、只留最新披露日期与当次披露的指标；Claude Code 与 Pi 暂无披露则整组不出现。

正式文案禁则：不出现"Markdown 版"类格式标签、仓库文件路径、字段名、"按用户指定"类实现措辞；汇总表单元格内不用真实 `<ol>/<ul>`（正文与 takeaways 允许真实列表）。

### 5.2 HTML（`reports/latest.html`）结构

导航：核心数据 → 用量份额 → 规模与增长 → 四周趋势 → 生态与用户 → 插件 Top 10 → 本周新功能 → 行业资讯 → 规模估算 → 数据附录。

1. **核心数据**：4 张 KPI 卡（周Token总量/请求总量/份额第一/增长最快）+ **主流Harness汇总表**（与 MD 同源，共享 `metrics.summary_rows`；列含 活跃用户，与 MD 版列集不同属预期；洞察和行动列含加粗 ↑↓ 箭头与「洞察：/下一步行动：」标注，活跃用户列只显示各家最新一次披露）；
2. 用量份额（环形图 ×2）。其中「公开应用榜单Top10」图例有**专门的类型标签列**（tag 药丸样式，`data/app_types.json`，悬停显示作为 agent 执行引擎的集成评估；图下脚注说明标签口径）；同区下方「Top 10 动向」panel 列出本周新进榜应用（类型+定位+集成视角）、增长最多应用与退出应用（与 MD 第三节同源，共享 `metrics.top10_changes`）；
3. 规模与增长（Token/请求条形）；四周趋势（折线）；
4. 生态与用户（npm 下载条形、DSH 披露卡；GitHub 样本明细表已去掉，仅数据附录保留采集状态）；
5. **Harness Top10 插件观察**：四家各一张同构表（榜内名次/插件/指标列名随产品：累计安装量、npm 月下载量、目录排名、npm 近30天下载量/功能介绍），无跨产品对比总表；功能介绍优先用 `data/plugin_rankings/translations.json` 中文简介（§4.5），未收录回退源站原文；
6. **AI Coding 行业资讯**（06）：每条一个 panel（一句话简述 + ①②③分点 + 补充 + 来源链接），取 editorial `industry_briefing`（§4.6），无内容整节省略；
7. **本周新功能特性**（05）：每家一个 panel = 窗口内发布版本行 + **编辑整理的中文功能摘要**（`<ol>`，取 editorial `features`）+ 折叠的「官方发布原文（脚本采集，核对用）」+ `编辑` 徽标的"网络检索核实"段 + 来源链接；无编辑摘要的周次退回显示脚本采集原文并注明"编辑中文摘要待补"；
8. 规模估算、数据附录（含全量采集状态清单）。

渲染代码约束：汇总行构建与降级在 `metrics.py`（`summary_rows/feature_lines/user_cell/official_disclosure_groups/top10_changes/load_app_types`），HTML 渲染 `executive.py`（类型标签样式 `type_tag`+`TYPE_CLASSES`），MD 渲染 `markdown_report.py`；**executive 与 markdown_report 不得互相 import**（共享逻辑一律放 metrics.py，否则循环依赖；MD 只从 executive 取 `NAMES/number` 常量与格式函数）。

### 5.3 报告归档与目录首页（每轮自动执行）

- 每轮渲染后写入 `reports/archive/<窗口结束日>/`：规范副本 `report.html|.md` 与本轮时间戳副本 `<run_id>.html|.md`；**旧时间戳副本自动清理**（每窗口只保留规范副本+最新一轮，避免同窗口反复渲染产生大量近似重复文件；逐轮完整审计在 `data/runs` 快照，可随时 `--render-only` 重渲染）；`reports/latest.*` 始终是最近一轮。
- 每次开跑前 `run_report.archive_current` 会先把现存 `latest.*` 归档进其所属窗口文件夹（取 `data/latest.json` 的窗口；快照损坏时跳过不阻塞），任何一轮都不会被覆盖丢失。
- **目录首页 `reports/index.html`**（`harness_trends.report_index`，随发布每轮重建）：最新一期卡片（latest.html/latest.md/存档副本）+ 全部历史期数表（每期 HTML 与 Markdown 链接，早期仅 HTML 的期 MD 列为 —），全部相对链接，`reports/` 目录可直接作为静态站点部署。
- **期页导航**：每期 HTML 导航尾部有「查看历史」（回首页）与「MD 版」（看该期 Markdown）；根目录 latest 版链接指向 `index.html`/`latest.md`，存档副本由 `run_report.rewrite_issue_links` 自动改写为 `../../index.html`/同目录 `report.md`。
- `--render-only` 重建同样写入归档目录并刷新首页。

---

## 6. 校验清单（换机零偏差验证，全过才算完成）

```sh
python3 -m unittest discover -s tests          # 47 项全 OK
python3 - <<'EOF'
import json;d=json.load(open('data/latest.json'))
assert d['openrouter_current']['status']=='ok'
assert all(v['status']=='ok' for v in d['marketplaces'].values())
assert all(v['status']=='ok' for v in d['official_repos'].values())
assert all('releases' in u for u in d['product_updates'].values())
print('快照校验通过',d['window'])
EOF
head -30 reports/latest.md                      # 汇总表4行8列、官方披露块、无内部路径/格式标签
python3 -c "n=len(open('reports/latest.md').read());assert n<=5000,n;print('MD 字符数',n)"   # ≤ 5000，超限先精简 features/insight/action/industry_briefing 再重跑
python3 -c "page=open('reports/latest.html').read();assert 'summary-table' in page and 'id=\"features\"' in page and 'type-tag' in page and 'Top 10 动向' in page;print('HTML校验通过')"
grep -c '（合计与单品分开）\|配套完整报告\|按用户指定\|不反映数据变化情况' reports/latest.md   # 应为 0
ls reports/archive/$(python3 -c "import json;print(json.load(open('data/latest.json'))['window']['end'])")/   # 该窗口 html+md 均已归档
```

## 7. 提交与发布

```sh
git add -A && git commit -m "update: 刷新周报数据至<窗口>窗口" && git push origin main
python3 deploy_report.py    # 可选，发布 https://harness.mise.fun
                            # 上传 reports 目录静态站点：首页 index.html + latest.* + 每期 archive/**/report.{html,md}
                            # 逐轮副本与数据目录不上线；所有待发布文件均过密钥扫描
                            # latest.md 超过 5000 字符时直接拒发（MD_CHAR_BUDGET）
```

commit 信息按当轮实际内容写（数据刷新 / 版式修改 / 逻辑修改 分开描述）。

## 8. 取数逻辑速查（改采集逻辑时对照）

| 指标 | 实现 | 关键口径 |
|---|---|---|
| OpenRouter Token/份额 | `collect.openrouter_window` | canonical app ID 在 `config.json openrouter.app_ids`；四家齐全才算样本内份额 |
| OpenRouter市场份额 | `metrics.summary_rows` 的 `share_market` | 分母=`slice_total_tokens`（榜单全部应用合计，本轮最多200个），非四家内部 |
| Top 10 动向 | `metrics.top10_changes` | 新进/退出按上期 Top 10 名单比对；增长最多仅在上期 Top 10 内可算环比 |
| Top 10 类型标签 | `metrics.load_app_types` ← `data/app_types.json` | 编辑维护（§4.5）；未收录显示 `未标注` |
| 官方披露块 | `metrics.official_disclosure_groups` | 新闻源/厂商披露全指标，按 Harness 分组，合计与单品口径各自注明 |
| npm 下载 | `collect.npm_downloads` | 逐日必须完整否则 missing；结算探测自动回退 |
| GitHub 插件样本 | `collect.github_ecosystem` | topic 搜索前100哈希抽样；官方仓库排除 |
| Pi 目录 | `catalogs.collect_pi_catalog` | 官网全分页、跨包去重、作者归一 |
| 三家市场计数 | `marketplaces.collect_marketplaces` | URL 在 `config.json marketplaces`；解析失败 fail closed |
| 开源贡献者 | `collect.official_repo` | `per_page=1&anon=false`，Link 头 last 页码=精确值；表中只显示数量 |
| 窗口内发布 | `changelog.collect_product_updates` | 只认 `rust-v/dsh-v/v` 前缀标签；正文<80字为占位不提要点 |
| 活跃用户披露 | `metrics.user_disclosure_rows` / `user_cell` | 只用官方披露，合计与单品分开（HTML 汇总表列用） |
| 报告归档 | `run_report.archive_dir` / `archive_current` | `reports/archive/<窗口结束日>/`；开跑前先归档旧 latest |
| 规模估算 v2 | `models_v2.py` | 参数固定 config，不随周更调参 |

## 9. 常见坑

- Python 3.10：`fromisoformat` 不认 `Z` 后缀（代码已处理），别引入回归。
- codex alpha 版正文是 "Release x.y.z" 占位符，无功能信息；只有 stable 版有完整 notes。
- mcptop 页面有 Plugins 分类计数与目录全量两个数，汇总表取**分类计数**（全量在快照 `directory_total`）。
- 两种"份额"分母不同不可混用：MD 汇总表「OpenRouter市场份额」分母是榜单全部应用；「样本内 Token 占比」分母是四家合计。
- OpenRouter 上一窗口只保留 Top 10 名单，新进榜应用算不出环比（模块里只报名次与Token）。
- Top 10 出现 `data/app_types.json` 没有的应用属正常：渲染为 `未标注`，当轮补录即可（§4.5）。
- anthropics/claude-code 公开仓贡献者仅几十人是正常的（闭源镜像开发），口径已注明。
- `--render-only` 仅供版式/审计，不能当周更命令。
- 旧快照缺新字段（如 `product_updates`）时渲染器必须优雅降级（有测试覆盖）。
- npm 末日未结算**不再回退整个窗口**：默认只对 npm 用周区间前移取 7 个已结算日，报告窗口与其他数据源照常以昨日为终点。


## 插件 Top 10 固定模块

全报告 `python3 run_report.py --refresh` 自动采集并在 HTML 中渲染 `plugin_rankings`：Claude Code 官方结构化累计安装量（仅明确支持 claude-code）、Pi 官方月下载量、DSH 近30天 npm 下载量、Codex 目录排名。各取10条，指标不可跨产品横排。HTML 区块标题「Harness Top10 插件观察」，四张表同构（榜内名次/插件/指标列名随产品/功能介绍），无跨产品对比总表；功能介绍列优先用 `data/plugin_rankings/translations.json` 的中文简介（§4.5），未收录回退源站原文。缺失显示原因，旧快照显示待采集。

仅刷新此模块：`python3 refresh_plugins.py --update-report`，共用运行锁、留存原始响应/独立榜单快照/运行快照与 HTML 归档，不重写其他模块的统计日期。离线复现追加 `--offline`。新增解析测试 `tests/test_plugin_rankings.py` 随 sync.sh 一同分发。
