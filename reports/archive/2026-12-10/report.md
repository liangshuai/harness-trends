# AI Harness 市场观察周报

数据窗口：2026-12-04 — 2026-12-10

详细报告：https://harness.mise.fun

## 一、主流Harness汇总表

| Harness | 周 Token 使用量（万亿） | OpenRouter市场份额 | 周下载量 | 开源贡献者 | 插件数量 | 本周新功能 | 洞察和行动 |
|---|---|---|---|---|---|---|---|
| Claude Code | 17.63T（**↑37.3%**） | 23.5% | 1,264.6万（**↓3.7%**） | 57 | 658 | 1）/workflows 断点续跑：失败或手动停止的工作流按 p 恢复，已完成的 agent 不重跑（2.1.345）<br>2）被安全护栏标记为密码分析的消息自动切换降级模型：Fable 5.2→5.1、Opus 5.5→Opus 5（2.1.345）<br>3）Code Mode 新增 Remote Control、/background 与 /fork；远程会话可实时查看运行中命令输出（2.1.339）<br>4）终端 /plugin install <git 地址>：粘贴 git@/https/owner-repo 即装即用（2.1.337） | 洞察：<br>1）工作流断点续跑：编排层补上失败恢复语义，已完节点不重跑是幂等恢复的关键取舍<br>2）密码分析消息自动降级模型：安全策略从提示层下沉到模型路由层，策略可执行化<br>行动：<br>可借鉴工作流幂等续跑与策略化模型切换，底座把失败恢复（已完节点不重跑）与安全路由（按消息类别降级模型）做成编排内建能力（计划 2026-12-24 前） |
| Pi | 8.82T（**↑28.6%**） | 11.8% | 1,017.6万（**↑20.6%**） | 312 | 5,461 | 1）/login google-ai-ultra：Ultra 订阅直连 Gemini 4 Hydrogen/Neon/Carbon 与 3.5 Flash-Lite，走计划独立月度额度（1.9.0，12-09）<br>2）codemode api() 工具查询：脚本按命名空间/名称/搜索查找工具签名，MCP 工具一并列出（1.9.0）<br>3）Radius memberships 上线：Radius 以 Inference 起步扩展 pi 生态（1.9.1，12-10）<br>4）系统提示新增 model 段并跟随模型切换：修复 Qwen4 35B A3B 约半数 agent 轮次跳过推理的问题（1.9.1） | 洞察：<br>1）订阅计划直连：个人订阅成为模型分发渠道，终端 agent 变成订阅额度的消费端<br>2）model 段进系统提示：模型自知身份成为工程细节，直接改变小模型的推理行为<br>行动：<br>可借鉴 api() 工具自省与 model 自述段，底座把工具发现做成脚本可查询的一等接口、按模型身份定制系统提示（计划 2026-12-18 前） |
| Codex | 3.02T（**↑10.7%**） | 4.0% | 2,933.3万（**↑5.7%**） | 479 | 1,335 | 1）codex exec --cloud：脚本/CI 直接运行 Cloud 任务、恢复既有线程并以 JSON 流式取回结果（0.175.0，12-09）<br>2）Agent Plugins 可在 plugin.json 声明 hooks，复用既有 hook 审批流（0.175.0）<br>3）/diff 展示整个 worktree 的已暂存/未暂存/未跟踪变更，子目录下亦然（0.175.0）<br>4）自定义模型提供方的速率限制可在 /status 查看；legacy codex cloud/apply 命令移除（0.175.0） | 洞察：<br>1）exec --cloud 打通脚本与云端执行面：无人值守管道从本地 CLI 直达云端 agent<br>2）插件声明 hooks：扩展点从工具升级为生命周期钩子，生态可控性增强<br>行动：<br>可借鉴 exec --cloud 的脚本化云端执行与插件级 hooks，底座提供无人值守云端任务 API（可恢复线程+JSON流）与插件生命周期扩展点（计划 2026-12-28 前） |
| DeepSeek Harness | 2.48T（**↑5.1%**） | 3.3% | 71.2万（**↑2.0%**） | 56 | 15,381 | 1）会话续跑插件（实验性）：重启后自动或显式确认续跑被中断的会话（0.2.3-alpha.4，12-05）<br>2）Environment 插件基础能力：经 SSH 让文件读写、搜索、Shell 与程序化调用在远端主机上遵循沙箱策略执行<br>3）IM 生态扩展：新增 Telegram 适配器（机器人+用户账号、流式回复）、飞书/QQ 机器人扫码绑定、QQ 合并转发解析<br>4）桌面端更新渠道分正式/开发/每日构建三档；工作区菜单一键归档全部会话 | 洞察：<br>1）SSH 远端沙箱：执行面从本机扩展到远端主机且沙箱策略随行，远程执行与安全边界同版落地<br>2）会话续跑+IM 适配器：断点恢复与消息渠道入口两块高频拼图同版补齐<br>行动：<br>可借鉴 SSH 远端受控执行与会话续跑，底座支持策略随行的远端执行环境与中断会话的幂等恢复（计划 2026-12-26 前） |

**官方披露**

- **Codex**：2026-10-07 披露活跃用户 4,000万+（Codex 与 ChatGPT Work 合计口径）
- **DeepSeek Harness**：2026-11-04 披露日活 154万、月活 548万、单日Token 92.10万亿、公开第三方插件 3.49万

## 二、Token使用情况（行业）

- 四家周Token总量 31.95T（环比+28.9%）；周请求总量 3.05亿；份额第一 Claude Code 55.2%；Token环比变化最大 Claude Code +37.3%

### 模型使用量及占比

| Harness | 周 Token 使用量 | 样本内 Token 占比 | Token 使用量周环比 | 占比周变化（百分点） | 周模型请求量 |
|---|---|---|---|---|---|
| Claude Code | 17.63T | 55.2% | +37.3% | +3.4 | 1.46亿 |
| Pi | 8.82T | 27.6% | +28.6% | -0.1 | 1.01亿 |
| Codex | 3.02T | 9.4% | +10.7% | -1.6 | 4,113.1万 |
| DSH | 2.48T | 7.8% | +5.1% | -1.8 | 1,666.9万 |

### 近四周 Token 使用量趋势（连续七天窗口，Token）

| Harness | 11-19 | 11-26 | 12-03 | 12-10 |
|---|---|---|---|---|
| Claude Code | 11.14T | 11.55T | 12.84T | 17.63T |
| Pi | 4.92T | 6.44T | 6.86T | 8.82T |
| Codex | 2.91T | 3.39T | 2.73T | 3.02T |
| DSH | 2.33T | 2.62T | 2.36T | 2.48T |

## 三、OpenRouter Top 10 动向

- 本周 Top 10 无新增应用。
- **本周增长最多**：Claude Code（第1名 · 周 Token 17.63T，环比↑37.3%）——CLI：Anthropic 官方编码 agent，npm CLI + Agent SDK 双形态

## 四、AI Coding 行业资讯

1）路透12-10独家：DeepSeek拟以约2500亿美元估值赴上海科创板IPO、2027年2月6日（春节）前递表并争取年中挂牌；其6月与10月两轮融资估值分别为520亿/900亿美元，AI底座选型可关注上市后披露与治理变化（来源：https://www.cls.cn/detail/2558772 ）

2）阿里12-04开源Qwen4-35B-A3B：总参35B/推理激活3B的MoE、原生多模态、百万Token上下文，部分能力媲美千亿旗舰且成本约1/6；3-bit量化后18GB内存即可本地运行，自托管编码模型建议纳入评测（来源：https://www.ithome.com/1/036/777.htm ）

3）美国前沿AI监管密集：参院12-03提MONITOR Act（前沿模型发布需联邦许可+驻厂监察，超窗1天标注），众院SAFE AI Act草案（12-02）拟限制前沿开放权重发布，12-10 HN持续热议；开放权重相关条款值得合规侧跟踪（来源：https://www.schiff.senate.gov/news/press-releases/news-sen-schiff-introduces-major-ai-safety-package-to-place-guardrails-on-frontier-development ）

4）Anthropic 12-09为Claude全线扩展网络安全防护并更新使用政策：禁止用于寻找破解现实加密的新方法；NSA同周称头部厂商未披露的发现或对敏感系统构成重大威胁——模型安全从研究自律走向使用政策硬约束（来源：https://www.bbc.com/news/articles/cmg46px4gee7o ）

5）Google 12-09试点AI Ultra订阅直连第三方编码agent：Amp、OpenCode、Pi等7家免API key使用Gemini 4并享独立月度额度（至2027-01-09）；订阅打包成为模型分发新渠道，编码agent接入面扩大（来源：https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/ ）

6）英国AI安全研究所12-09发布新网络攻防靶场评测：Kimi K3.1 Pro与Claude Mythos 5表现相当；国家级评测机构开始建实战化攻防基准，安全评测结果可纳入模型选型参考（来源：https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges ）

7）Zyphra 12-10发布ZAYA1.5-8B-Diffusion：8B扩散式编码模型SWE-bench Verified 61.1%、解码提速2.1倍（HN 104分）；扩散语言模型进入编码实用区间，建议纳入评测集持续观察（来源：https://www.zyphra.com/our-work/zaya1.5-8b-diffusion ）

8）Grafana 12-10发布可观测领域专用开放权重模型与决策模型（HN 189分）；开放权重+垂直小模型路线从编码向运维观测扩散，平台厂商自研专用小模型渐成标配（来源：https://grafana.com/press/2026/12/10/grafana-labs-introduces-specialized-open-weight-and-decision-models/ ）

9）实践分享12-09：Claude插件atlas把仓库画成容器-关系图并叠加最近100次提交，缓解LLM文本倾倒带来的理解疲劳（HN 173分）；底座可把架构可视化做成评审面板标配（来源：https://www.robimoller.com/blog/article/2026/12/visualizing-code-helps-a-lot ）

## 五、口径与来源

- **周 Token 使用量**：OpenRouter app-rankings 数据集，canonical app ID，窗口 2026-12-04 — 2026-12-10；只含OpenRouter可归因渠道，不代表全市场用量。Source: OpenRouter (openrouter.ai/apps), CC BY 4.0.
- **OpenRouter市场份额**：该应用周Token ÷ 榜单全部应用周Token合计，非四家内部占比（本轮已取得 200 个应用）。
- **周下载量**：npm downloads API 逐日加总的主包七天下载，含更新、CI 与重复下载，不等于活跃用户。
- **开源贡献者**：官方公开仓库的 GitHub contributors 数量（非匿名账号，与官网UI同口径）；仅统计公开官方仓库，闭源/内部镜像开发不计入。
- **插件数量**：来自各产品对应插件市场的公开计数，口径互不相同。
