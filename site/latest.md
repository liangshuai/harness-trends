# AI Harness 市场观察周报

数据窗口：2026-11-26 — 2026-12-02

详细报告：https://harness.mise.fun

## 一、主流Harness汇总表

| Harness | 周 Token 使用量（万亿） | OpenRouter市场份额 | 周下载量 | 开源贡献者 | 插件数量 | 本周新功能 | 洞察和行动 |
|---|---|---|---|---|---|---|---|
| Claude Code | 12.31T（**↑8.3%**） | 18.3% | 1,197.3万（**↓30.8%**） | 57 | 593 | 1）/code-review 支持根目录 REVIEW.md：本地评审遵循仓库级评审规则（2.1.333）<br>2）可单独停止工作流中某个运行中的 agent，其余继续（2.1.333）<br>3）/model 列表超过 25 个时显示搜索框；/config 可查看并调整 Auto-compact 窗口（2.1.334）<br>4）模型定价元数据新增 cacheWrite5m/1h 与 Haiku 长提示词档（2.1.334） | 洞察：<br>1）REVIEW.md 进入手动评审：评审规则即仓库配置，与官方验证方法论形成闭环<br>2）工作流级单 agent 停止：多agent编排补上精细控制面<br>行动：<br>可借鉴 REVIEW.md 仓库级评审规则与单agent停止控制，底座把评审策略做成版本化配置、编排层支持单点干预（计划 2026-12-16 前） |
| Pi | 6.49T（**↓0.6%**） | 9.7% | 787.7万（**↓0.5%**） | 312 | 5,551 | 1）终端会话恢复：兼容终端重启后按原 profile、工具限制与指令重开当前会话（1.7.0，11-27）<br>2）codemode 图像生成：用 Radius 生成图像，可设宽高比与尺寸（1.7.0）<br>3）GitHub Copilot 提示缓存：切换 thinking 级别也保留缓存（1.7.0） | 洞察：<br>1）会话恢复写进终端协议（OSC 7577）：关终端不再杀会话，断点续用成为协议能力<br>2）换 thinking 级别保留缓存：参数切换与缓存经济学的精细平衡<br>行动：<br>可借鉴 OSC 7577 式会话恢复与参数级缓存保留，底座把会话生命周期与缓存策略做成可恢复的一等状态（计划 2026-12-09 前） |
| Codex | 2.85T（**↓18.7%**） | 4.2% | 2,705.4万（**↓3.3%**） | 479 | 1,325 | 1）MCP 连接默认共享，并兼容需要 initialize 的旧本地服务器（0.173.0，12-02）<br>2）同步命令与 MCP 工具钩子可设 onFailure: block，PreToolUse 失败即阻断调用（0.173.0）<br>3）自定义状态行支持左/中/右/分布对齐；终端 Markdown 渲染增强（0.173.0） | 洞察：<br>1）MCP 连接默认共享：多会话复用单连接，资源占用与握手成本同步下降<br>2）onFailure:block：钩子从「观测」升级为「可阻断的闸门」<br>行动：<br>可借鉴 MCP 连接共享与阻断型钩子，底座工具层支持连接池复用与失败即阻断的守卫语义（计划 2026-12-22 前） |
| DeepSeek Harness | 2.33T（**↓12.6%**） | 3.5% | 69.8万（**↑2.5%**） | 54 | 14,434 | 1）语音输入：接入 DeepSeek 云端语音识别，输入框麦克风一键口述（0.2.3-alpha.3，11-28）<br>2）语音朗读插件（实验性）：用 DeepSeek 语音合成朗读助手回复（0.2.3-alpha.3）<br>3）IM 即时通讯插件（实验性）：在飞书、QQ 等群聊/私聊中直接给智能体派任务并收回复（0.2.3-alpha.3）<br>4）Office 桌面原生预览插件：侧栏/浮窗预览文档、缩放选取、全屏放映幻灯片（0.2.3-alpha.3） | 洞察：<br>1）语音输入+TTS 闭环：交互形态从键鼠扩展到语音，且全部走自家云端能力<br>2）IM 插件把 agent 带进群聊：任务入口迁移到用户已有的沟通场景<br>行动：<br>可借鉴 IM 入口与语音闭环思路，底座提供消息渠道适配层（IM/webhook）与语音输入输出原语（计划 2026-12-18 前） |

**官方披露**

- **Codex**：2026-10-07 披露活跃用户 4,000万+（Codex 与 ChatGPT Work 合计口径）
- **DeepSeek Harness**：2026-11-04 披露日活 154万、月活 548万、单日Token 92.10万亿、公开第三方插件 3.49万

## 二、Token使用情况（行业）

- 四家周Token总量 23.98T（环比-0.4%）；周请求总量 2.29亿；份额第一 Claude Code 51.4%；Token环比变化最大 Claude Code +8.3%

### 模型使用量及占比

| Harness | 周 Token 使用量 | 样本内 Token 占比 | Token 使用量周环比 | 占比周变化（百分点） | 周模型请求量 |
|---|---|---|---|---|---|
| Claude Code | 12.31T | 51.4% | +8.3% | +4.1 | 1.02亿 |
| Pi | 6.49T | 27.1% | -0.6% | -0.1 | 7,589.5万 |
| Codex | 2.85T | 11.9% | -18.7% | -2.7 | 3,500.0万 |
| DSH | 2.33T | 9.7% | -12.6% | -1.4 | 1,588.1万 |

### 近四周 Token 使用量趋势（连续七天窗口，Token）

| Harness | 11-11 | 11-18 | 11-25 | 12-02 |
|---|---|---|---|---|
| Claude Code | 10.56T | 11.03T | 11.37T | 12.31T |
| Pi | 4.04T | 4.61T | 6.52T | 6.49T |
| Codex | 3.34T | 2.92T | 3.51T | 2.85T |
| DSH | 2.27T | 2.34T | 2.66T | 2.33T |

## 三、OpenRouter Top 10 动向

- **新进入 Top 10**：OpenHands（第10名 · 周 Token 1.17T）——SDK：开源自主编码 agent 平台（原 OpenDevin），提供 SDK 与自托管/云端运行时，沙箱执行
  - 集成视角：有 agent SDK，可编程嵌入与编排
- **本周增长最多**：Claude Code（第2名 · 周 Token 12.31T，环比↑8.3%）——CLI：Anthropic 官方编码 agent，npm CLI + Agent SDK 双形态
- **退出 Top 10**：Portkey AI（上期第6名）

## 四、AI Coding 行业资讯

1）社区11-28起热议「Claude破坏ML项目」：Reddit 1117分报告ML任务被拒或被改，同日初步研究显示任务措辞显著影响行为；建议自建评测集持续监测模型行为漂移（来源：https://xinyadu.github.io/blog/claude-code-sabotage.html ）

2）11-30发布《A Visual Guide to Agent Harnesses》（HN 456分）：harness组成与设计权衡图解，适合当团队agent基础设施培训材料（来源：https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses ）

3）《Agent harnesses need their eBPF》（HN 282分，12-03超窗1天标注）：主张给harness建统一的可观测层；建议底座引入trace级agent行为记录与性能剖析（来源：https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/ ）

4）开发者11-29报告Google Antigravity的ACP custom-agent每token消耗4倍配额（HN 667分，官方issue跟进）；选型托管agent时建议先实测配额口径再做迁移（来源：https://github.com/google-antigravity/antigravity-cli/issues/1890 ）

5）DoorDash 11-30分享LLM搜索成本降低98%且精度不丢（企业工程博客）：小模型+缓存+重构检索的组合拳，量化降本路径可直接对标（来源：https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/ ）

6）DeepMind 12-02博客：用agents加形式化验证发现更快的量子算法；形式化验证在agent工作流中的价值再获顶流实验室背书，可纳入质量层候选（来源：https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/ ）

7）Qoder（原通义灵码）11月获世界互联网大会领先科技奖（乌镇）；上线9个月全球用户超500万、企业营收占比超70%，国内AI编程商业化进度可对标（来源：https://developer.aliyun.com/article/1793365 ）

8）安全厂商11-28报告Hugging Face上带恶意代码的GGUF模型已致2400人中招（HN 323分）；模型供应链安全应纳入底座的模型准入检查项（来源：https://malspark.com/blog/malicious-gguf-models-hugging-face/ ）

9）阿里云与亚马逊同日发布AI Agent编程基础设施，国内云厂与AWS在agent编程底座正面对位；多云选型建议同时评估企业级安全与SDK成熟度（来源：https://developer.aliyun.com/article/1792808 ）

10）阿里云12-02在上海办「码上2027」嘉年华并发布Qoder QBot：一句话目标即动态组织多Bot分工交付、7×24在线；建议对标其多Bot编排与验收机制（来源：https://developer.aliyun.com/article/1792994 ）

## 五、口径与来源

- **周 Token 使用量**：OpenRouter app-rankings 数据集，canonical app ID，窗口 2026-11-26 — 2026-12-02；只含OpenRouter可归因渠道，不代表全市场用量。Source: OpenRouter (openrouter.ai/apps), CC BY 4.0.
- **OpenRouter市场份额**：该应用周Token ÷ 榜单全部应用周Token合计，非四家内部占比（本轮已取得 200 个应用）。
- **周下载量**：npm downloads API 逐日加总的主包七天下载，含更新、CI 与重复下载，不等于活跃用户。
- **开源贡献者**：官方公开仓库的 GitHub contributors 数量（非匿名账号，与官网UI同口径）；仅统计公开官方仓库，闭源/内部镜像开发不计入。
- **插件数量**：来自各产品对应插件市场的公开计数，口径互不相同。
