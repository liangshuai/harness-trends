# AI Harness 市场观察周报

数据窗口：2026-12-11 — 2026-12-17

详细报告：https://harness.mise.fun

## 一、主流Harness汇总表

| Harness | 周 Token 使用量（万亿） | OpenRouter市场份额 | 周下载量 | 开源贡献者 | 插件数量 | 本周新功能 | 洞察和行动 |
|---|---|---|---|---|---|---|---|
| Claude Code | 18.91T（**↑7.2%**） | 20.8% | 1,498.3万（**↑23.7%**） | 57 | 2,129 | 1）/eval-builder（beta）：用历史 PR 回放检验 /code-review 与 REVIEW.md 调整效果（2.1.347）<br>2）/code-review --stack：一次评审整条堆叠分支链，发现按分支归位（2.1.352）<br>3）MCP 工具参数级权限：可对单个参数写 deny/ask 规则（2.1.352） | 洞察：<br>1）评审规则当假设：用历史 PR 回放验证，规则改动也过回归评测<br>2）参数级权限与插件重定向：治理下沉到参数与组织策略层<br>行动：<br>可借鉴历史回放评测与参数级权限，底座把规则变更纳入回归评测、权限做到参数粒度（计划 2026-12-30 前） |
| Pi | 11.59T（**↑31.3%**） | 12.8% | 1,031.8万（**↓2.3%**） | 313 | 5,623 | 1）GPT-6.3 Astra 上线 openai 与 openai-codex provider（1.10.0，12-11）<br>2）待就绪命名空间：codemode 脚本不再等 MCP 服务器连上才启动（1.10.0）<br>3）llama.cpp 思考档位读自 chat template，选档即开思考（1.10.0） | 洞察：<br>1）待就绪命名空间：「工具还没到」成一等状态，慢速 MCP 不阻塞<br>2）思考档位由模型模板自述：harness 不再硬编码<br>行动：<br>可借鉴待就绪命名空间，底座把延迟就绪的工具做成可等待的一等对象（计划 2026-12-25 前） |
| Codex | 5.17T（**↑71.2%**） | 5.7% | 3,309.8万（**↑11.9%**） | 478 | 1,408 | 1）/goal 与 Persistent 模式：先发目标再发任务，Tab 可在休眠时改向（0.178.0，12-15）<br>2）新会话默认 GPT-6.3 Astra，可选仅当前线程切换（0.178.0）<br>3）/status 显示月度支出，达限额 70%/85% 预警（0.178.0） | 洞察：<br>1）目标驱动长任务：Agent 围绕目标自主工作，休眠中仍可改向<br>2）支出可见性进 CLI：Agent 用量的成本治理前移到工具层<br>行动：<br>可借鉴目标驱动与支出预警，底座支持可休眠可改向的长任务并做预算提醒（计划 2026-12-31 前） |
| DeepSeek Harness | 3.30T（**↑33.3%**） | 3.6% | 87.0万（**↑22.8%**） | 59 | 16,018 | 1）0.3.0 进入 RC：新增连接器管理，可从 Codex、Claude Code 导入 MCP 服务器（12-12）<br>2）侧栏对话（实验性）：/side 从当前会话派生并在右侧栏继续（0.3.0-rc.1）<br>3）导入 DeepSeek 会话并提供「聊天模式」（0.3.0-alpha.1，12-11） | 洞察：<br>1）MCP 配置跨 Agent 导入：迁移成本被产品化，连接器层成入口<br>2）待办提醒：给 Agent 加「自我进度核对」原语<br>行动：<br>可借鉴 MCP 配置跨 Agent 导入与待办自检，底座提供迁移工具与进度自检钩子（计划 2026-12-29 前） |

**官方披露**

- **Codex**：2026-10-07 披露活跃用户 4,000万+（Codex 与 ChatGPT Work 合计口径）
- **DeepSeek Harness**：2026-11-04 披露日活 154万、月活 548万、单日Token 92.10万亿、公开第三方插件 3.49万

## 二、Token使用情况（行业）

- 四家周Token总量 38.97T（环比+22.0%）；周请求总量 3.25亿；份额第一 Claude Code 48.5%；Token环比变化最大 Codex +71.2%

### 模型使用量及占比

| Harness | 周 Token 使用量 | 样本内 Token 占比 | Token 使用量周环比 | 占比周变化（百分点） | 周模型请求量 |
|---|---|---|---|---|---|
| Claude Code | 18.91T | 48.5% | +7.2% | -6.7 | 1.46亿 |
| Pi | 11.59T | 29.7% | +31.3% | +2.1 | 1.12亿 |
| Codex | 5.17T | 13.3% | +71.2% | +3.8 | 4,819.0万 |
| DSH | 3.30T | 8.5% | +33.3% | +0.7 | 1,885.3万 |

### 近四周 Token 使用量趋势（连续七天窗口，Token）

| Harness | 11-26 | 12-03 | 12-10 | 12-17 |
|---|---|---|---|---|
| Claude Code | 11.55T | 12.84T | 17.63T | 18.91T |
| Pi | 6.44T | 6.86T | 8.82T | 11.59T |
| Codex | 3.39T | 2.73T | 3.02T | 5.17T |
| DSH | 2.62T | 2.36T | 2.48T | 3.30T |

## 三、OpenRouter Top 10 动向

- **新进入 Top 10**：Portkey AI（第9名 · 周 Token 2.02T）——服务：AI 网关/控制平面：路由、缓存、守护与可观测，面向企业 LLM 流量
  - 集成视角：托管API网关，可作推理接入层而非执行引擎
- **本周增长最多**：Codex（第5名 · 周 Token 5.17T，环比↑71.2%）——CLI：OpenAI 开源 Rust CLI（npm @openai/codex），另有 SDK
- **退出 Top 10**：OpenHands（上期第10名）

## 四、AI Coding 行业资讯

1）Go团队12-14披露：近三个月CL同比翻倍以上，「随意贡献」合入率降至30%；新规要求贡献者自查并理解贡献、AI不得列为共同作者；建议开源协作对标（来源：https://go.dev/blog/llm-era ）

2）JetBrains 12-16实验：不同厂商模型互评代码，有人把关时Astra与Fable交叉评审多救回11.1%（同厂商6.3%），无人把关净收益为零；建议评审加人工过滤（来源：https://blog.jetbrains.com/research/2026/12/multi-code-review/ ）

3）OpenAI官博12-15：Meesho用Codex SDK建mReview，多Agent找缺陷，独立Agent沿调用链取证后才写入PR，低风险PR由AI放行；建议评审先取证（来源：https://openai.com/business/customer-stories/meesho-code-review-codex/ ）

4）实践分享：Oxide技术评审RFD（HN 513分）——产物须为人可读、提交前充分自查、评审意见不得由LLM生成；建议把自查纳入评审门禁（来源：https://rfd.shared.oxide.computer/rfd/0801 ）

5）GitHub 12-16发布Copilot Evals指南：把技能职责、好结果标准写成eval，先跑出问题再修技能，并跨模型比较；建议给底座技能配回归eval（来源：https://blog.github.com/ai-and-ml/github-copilot/how-to-use-evals-to-make-github-copilot-more-effective/ ）

6）GitHub 12-17提出software factory：把团队标准、检查与评审固化成Agent全天运行的流程；Copilot Fusion能耗较Claude Code低41%（来源：https://blog.github.com/ai-and-ml/how-github-copilot-fusion-picks-a-model-and-other-questions-from-github-copilot-day/ ）

7）JetBrains 12-17：80%的Rust开发者每周使用终端AI Agent（其他开发者73%）；终端Agent已成主流，建议默认纳入研发流程设计（来源：https://blog.jetbrains.com/rust/2026/12/17/state-of-rust-2026/ ）

8）OpenAI 12-11发布GPT-6.3 Astra：Terminal-Bench 4.1得67.3%，单任务成本约为Fable 5.2的十分之一；建议纳入编码底座模型评测（来源：https://openai.com/index/introducing-gpt-6-3-astra/ ）

9）DeepSeek 12-12开源V4.1-Flash-1214：Requesty实测129个真实Go任务解出87.6%、并列第4，单任务0.13美元；建议纳入评测（来源：https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 ）

10）JetBrains 12-17：Qwen4-35B-A3B可在12GB GPU上以FP8满编码质量运行、上下文50万token；国产模型做本地编码Agent建议实测（来源：https://blog.jetbrains.com/junie/2026/12/qwen4-35b-junie-local/ ）

## 五、口径与来源

- **周 Token 使用量**：OpenRouter app-rankings 数据集，canonical app ID，窗口 2026-12-11 — 2026-12-17；只含OpenRouter可归因渠道，不代表全市场用量。Source: OpenRouter (openrouter.ai/apps), CC BY 4.0.
- **OpenRouter市场份额**：该应用周Token ÷ 榜单全部应用周Token合计，非四家内部占比（本轮已取得 200 个应用）。
- **周下载量**：npm downloads API 逐日加总的主包七天下载，含更新、CI 与重复下载，不等于活跃用户。
- **开源贡献者**：官方公开仓库的 GitHub contributors 数量（非匿名账号，与官网UI同口径）；仅统计公开官方仓库，闭源/内部镜像开发不计入。
- **插件数量**：来自各产品对应插件市场的公开计数，口径互不相同。
