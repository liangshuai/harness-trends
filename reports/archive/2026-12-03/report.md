# AI Harness 市场观察周报

数据窗口：2026-11-27 — 2026-12-03

详细报告：https://harness.mise.fun

## 一、主流Harness汇总表

| Harness | 周 Token 使用量（万亿） | OpenRouter市场份额 | 周下载量 | 开源贡献者 | 插件数量 | 本周新功能 | 洞察和行动 |
|---|---|---|---|---|---|---|---|
| Claude Code | 12.84T（**↑11.2%**） | 18.8% | 1,197.3万（**↓17.3%**） | 57 | 593 | 1）claude mcp add --web：从终端直接把远程 MCP 服务器注册为 claude.ai 连接器（2.1.335）<br>2）/model、/effort、/mcp 等斜杠命令支持 Tab 参数补全（2.1.335）<br>3）Bedrock、Mantle、Google Agent Platform、Foundry 连接支持 base URL；企业代理 IdP 登录（2.1.336）<br>4）组织管理设置支持 hooks 与状态行（2.1.336） | 洞察：<br>1）mcp add --web 打通终端与 claude.ai 连接器：MCP 配置从本地走向跨端同步<br>2）多云 base URL + IdP 代理登录：企业私有化接入面持续完善<br>行动：<br>可借鉴 MCP 跨端同步（终端注册→云连接器）与多云 base URL 抽象，底座 MCP 配置层支持一次注册多端生效（计划 2026-12-17 前） |
| Pi | 6.86T（**↑6.6%**） | 10.1% | 787.7万（**↑1.0%**） | 312 | 5,514 | 1）Pi 支持无状态 MCP 修订版：可直接对话拒绝 initialize 的服务器（1.8.0，12-03）<br>2）mcp.json 新增官方 $schema 校验，编辑器内自动补全与验证（1.8.0）<br>3）终端会话恢复（OSC 7577）：关终端不杀会话，按原 profile 与工具限制重开（1.7.0）<br>4）codemode 图像生成（Radius，可设宽高比尺寸）；GitHub Copilot 提示缓存（1.7.0） | 洞察：<br>1）无状态 MCP：跳过 initialize 握手直连服务器，协议兼容面再扩大<br>2）$schema 进 mcp.json：配置文件走「有校验的代码」路线，编辑时即发现错误<br>行动：<br>可借鉴 mcp.json $schema 与无状态 MCP 兼容，底座配置层提供 schema 校验、MCP 层兼容有状态/无状态两种握手（计划 2026-12-10 前） |
| Codex | 2.73T（**↓19.6%**） | 4.0% | 2,705.4万（**↓0.9%**） | 479 | 1,327 | 1）MCP 连接默认共享，并兼容需要 initialize 的旧本地服务器（0.173.0，12-02）<br>2）同步命令与 MCP 工具钩子可设 onFailure: block，PreToolUse 失败即阻断调用（0.173.0）<br>3）自定义状态行支持左/中/右/分布对齐；终端 Markdown 渲染增强（0.173.0） | 洞察：<br>1）MCP 连接默认共享：多会话复用单连接，资源占用与握手成本同步下降<br>2）onFailure:block：钩子从「观测」升级为「可阻断的闸门」<br>行动：<br>可借鉴 MCP 连接共享与阻断型钩子，底座工具层支持连接池复用与失败即阻断的守卫语义（计划 2026-12-22 前） |
| DeepSeek Harness | 2.36T（**↓10.2%**） | 3.5% | 69.8万（**↑5.9%**） | 54 | 14,434 | 1）语音输入：接入 DeepSeek 云端语音识别，输入框麦克风一键口述（0.2.3-alpha.3，11-28）<br>2）语音朗读插件（实验性）：用 DeepSeek 语音合成朗读助手回复（0.2.3-alpha.3）<br>3）IM 即时通讯插件（实验性）：在飞书、QQ 等群聊/私聊中直接给智能体派任务并收回复（0.2.3-alpha.3）<br>4）Office 桌面原生预览插件：侧栏/浮窗预览文档、缩放选取、全屏放映幻灯片（0.2.3-alpha.3） | 洞察：<br>1）语音输入+TTS 闭环：交互形态从键鼠扩展到语音，且全部走自家云端能力<br>2）IM 插件把 agent 带进群聊：任务入口迁移到用户已有的沟通场景<br>行动：<br>可借鉴 IM 入口与语音闭环思路，底座提供消息渠道适配层（IM/webhook）与语音输入输出原语（计划 2026-12-18 前） |

**官方披露**

- **Codex**：2026-10-07 披露活跃用户 4,000万+（Codex 与 ChatGPT Work 合计口径）
- **DeepSeek Harness**：2026-11-04 披露日活 154万、月活 548万、单日Token 92.10万亿、公开第三方插件 3.49万

## 二、Token使用情况（行业）

- 四家周Token总量 24.79T（环比+3.3%）；周请求总量 2.35亿；份额第一 Claude Code 51.8%；Token环比变化最大 Claude Code +11.2%

### 模型使用量及占比

| Harness | 周 Token 使用量 | 样本内 Token 占比 | Token 使用量周环比 | 占比周变化（百分点） | 周模型请求量 |
|---|---|---|---|---|---|
| Claude Code | 12.84T | 51.8% | +11.2% | +3.7 | 1.04亿 |
| Pi | 6.86T | 27.7% | +6.6% | +0.9 | 7,949.0万 |
| Codex | 2.73T | 11.0% | -19.6% | -3.1 | 3,486.8万 |
| DSH | 2.36T | 9.5% | -10.2% | -1.4 | 1,616.5万 |

### 近四周 Token 使用量趋势（连续七天窗口，Token）

| Harness | 11-12 | 11-19 | 11-26 | 12-03 |
|---|---|---|---|---|
| Claude Code | 10.36T | 11.14T | 11.55T | 12.84T |
| Pi | 3.98T | 4.92T | 6.44T | 6.86T |
| Codex | 3.59T | 2.91T | 3.39T | 2.73T |
| DSH | 2.29T | 2.33T | 2.62T | 2.36T |

## 三、OpenRouter Top 10 动向

- **新进入 Top 10**：OpenHands（第10名 · 周 Token 1.19T）——SDK：开源自主编码 agent 平台（原 OpenDevin），提供 SDK 与自托管/云端运行时，沙箱执行
  - 集成视角：有 agent SDK，可编程嵌入与编排
- **本周增长最多**：Claude Code（第1名 · 周 Token 12.84T，环比↑11.2%）——CLI：Anthropic 官方编码 agent，npm CLI + Agent SDK 双形态
- **退出 Top 10**：Portkey AI（上期第5名）

## 四、AI Coding 行业资讯

1）央视财经12-02：我国活跃智能体已达495万余个，AI从「听指令的工具」变为「数字员工」；算力评估报告预测2026—2030年复合增速超150%，业内预计一至两年内现智能体淘汰浪潮（来源：https://www.chinanews.com.cn/cj/2026/12-02/10741256.shtml ）

2）11-30发布《A Visual Guide to Agent Harnesses》（HN 456分）：harness组成与设计权衡图解，适合当团队agent基础设施培训材料（来源：https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses ）

3）Anthropic 11-30发布四篇格密码论文（541页+Lean4证明，不威胁现行标准），OpenAI随即限制密码破解类研究；agents+形式化验证正外溢到安全域（来源：https://cacm.acm.org/blogcacm/what-happened-in-fall-2026-ai-and-p-vs-np ）

4）Forbes等12-03分析：Ergo以每百万Token输入1/输出3美元定价入场，企业级AI与托管编码agent API或迎价格战（分析预计未来6-12个月）；买方受益但应评估厂商毛利与服务连续性（来源：https://www.forbes.com/sites/rscottraynovich/2026/12/03/amazon-positions-for-enterprise-ai-and-potential-ai-price-war ）

5）DoorDash 11-30分享LLM搜索成本降低98%且精度不丢（企业工程博客）：小模型+缓存+重构检索的组合拳，量化降本路径可直接对标（来源：https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/ ）

6）DeepMind 12-02博客：用agents加形式化验证发现更快的量子算法；形式化验证在agent工作流中的价值再获顶流实验室背书，可纳入质量层候选（来源：https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/ ）

7）Qoder（原通义灵码）11-02获世界互联网大会领先科技奖（乌镇，全球20项入选、国内唯一通用Agent）；官方口径全球用户超800万、企业客户超10万家，国内AI编程商业化可对标（来源：https://finance.sina.com.cn/stock/t/2026-11-02/doc-inixiynw2801723.shtml ）

8）安全厂商11-28报告Hugging Face上带恶意代码的GGUF模型已致2400人中招（HN 323分）；模型供应链安全应纳入底座的模型准入检查项（来源：https://malspark.com/blog/malicious-gguf-models-hugging-face/ ）

9）亚马逊12-02在re:Invent发布开放权重模型Ergo：1.1万亿参数MoE、百万Token上下文、主打Agent编程，与阿里云「码上2027」同日对位；多云选型建议实测自托管与Bedrock成本（来源：https://article.pchome.net/content-2198494.html ）

10）阿里云12-02在上海办「码上2027」嘉年华并发布Qoder QBot：一句话目标即动态组织多Bot分工交付、7×24在线；建议对标其多Bot编排与验收机制（来源：https://developer.aliyun.com/article/1792994 ）

## 五、口径与来源

- **周 Token 使用量**：OpenRouter app-rankings 数据集，canonical app ID，窗口 2026-11-27 — 2026-12-03；只含OpenRouter可归因渠道，不代表全市场用量。Source: OpenRouter (openrouter.ai/apps), CC BY 4.0.
- **OpenRouter市场份额**：该应用周Token ÷ 榜单全部应用周Token合计，非四家内部占比（本轮已取得 200 个应用）。
- **周下载量**：npm downloads API 逐日加总的主包七天下载，含更新、CI 与重复下载，不等于活跃用户。
- **开源贡献者**：官方公开仓库的 GitHub contributors 数量（非匿名账号，与官网UI同口径）；仅统计公开官方仓库，闭源/内部镜像开发不计入。
- **插件数量**：来自各产品对应插件市场的公开计数，口径互不相同。
