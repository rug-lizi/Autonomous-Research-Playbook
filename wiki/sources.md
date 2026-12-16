[全书目录](README.md)　·　[仓库首页](../README.md)

# 来源索引

按纸书页边的 S 编号查找。页码链接指向对应章节。“延伸”表示该条保留在资料库，未用作正文依据。产品功能与用量以原站当前说明为准。

## 演示与访谈

| 编号 | 打开资料 | 重点 | 书页 |
|---|---|---|---|
| S01 | [Karpathy · B 站双语](https://www.bilibili.com/video/BV1X893Y8E5Y/) | 如何使用大语言模型，完整实操 | [4](reading.md) |
| S02 | [How I use LLMs](https://www.youtube.com/watch?v=EWvNQjAaOHw) | Karpathy 本人演示，2 小时 11 分钟 | [4](reading.md) |
| S03 | [Karpathy · X 中文帖](https://x.com/huxlab/status/2133099976179990592) | 找回中文圈转发的版本 | [4](reading.md) |
| S04 | [The Prompting Playbook](https://www.youtube.com/watch?v=G2B0YWuJUgI&t=1409s) | 23:29 从排班题开始构建 Agent | [5](reading.md) |
| S05 | [Margot 的验证循环](https://www.youtube.com/watch?v=G2B0YWuJUgI&t=1781s) | 29:41 生成排班、检查冲突、定向修复 | [5](reading.md)、[6](loop.md)、[7](loop.md) |
| S06 | [Anthropic · X 短版](https://x.com/huxlab/status/2117087238526038392) | 中文转发线索，文案可能夸大 | 延伸 |
| S07 | [Anthropic · X 长版](https://x.com/huxlab/status/2116793370647679402) | 半小时演讲的中文转发线索 | 延伸 |
| S08 | [Anthropic · 费马大定理](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=147s) | 02:27 看 1,000 个智能体怎样分工 | [10](fermat.md)、[11](fermat.md) |
| S09 | [Cursor · FastRender](https://www.youtube.com/watch?v=bKrAcTf2pL4&t=392s) | 06:32 看运行中的浏览器开发调度终端 | [12](browser.md) |
| S10 | [Noam Brown 访谈](https://www.youtube.com/watch?v=6AgOfiZOWiY) | 前 15 分钟看 OpenAI 万人协作与成本 | [15](routes.md) |
| S11 | [Third Moment Research](https://www.youtube.com/watch?v=cXNKBqXQwd8) | 二手讲解，长时间研究与任务监督 | [20](supervision.md) |
| S12 | [Imbue · mngr](https://www.youtube.com/watch?v=0BmBs6MPCbw) | 演示本地及云端批量管理智能体 | 延伸 |
| S13 | [Google · Race Condition](https://www.youtube.com/watch?v=WSIzaih2vq4&t=197s) | 03:17 看马拉松模拟系统的四层架构 | [9](scale.md) |
| S14 | [Google · 减少模型调用](https://www.youtube.com/watch?v=Fzd0BWMH65s) | 何时用确定性代码代替模型推理 | [9](scale.md) |
| S15 | [CAMEL · OASIS](https://www.youtube.com/watch?v=wjLHrdZ1Smk) | 百万模拟用户按概率激活，非同时推理 | 延伸 |
| S16 | [Altera · Project Sid](https://www.youtube.com/watch?v=3DJ21BeoeoY) | 千人实验有卡顿，主要分析采用 500 个角色 | 延伸 |

## 工程报告与评测

| 编号 | 打开资料 | 重点 | 书页 |
|---|---|---|---|
| S17 | [Anthropic · 硬件报告](https://www.anthropic.com/research/claude-electronics-design) | 从元器件选型到 PCB、外壳和固件 | [18](hardware.md)、[19](hardware.md)、[27](brief.md) |
| S18 | [Anthropic · 千人协作](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/) | 数据库表、任务树与动态调度回放 | [10](fermat.md)、[11](fermat.md) |
| S19 | [Anthropic · Rust 迁移](https://www.anthropic.com/research/migrating-api-to-rust) | 沙盒验证、生产流量对照、经验记录 | [16](replay.md)、[17](replay.md) |
| S20 | [OpenAI · 芯片设计](https://openai.com/index/advancing-chip-design-with-our-models/) | 模型提出的电路优化与硅片验证 | 延伸 |
| S21 | [OpenAI · 流体力学](https://openai.com/index/navier-stokes-solution/) | 纳维–斯托克斯方程研究过程与验证 | [14](routes.md) |
| S22 | [Third Moment · 原始案例](https://openai.com/index/third-moment-research/) | 回测优化与未完成任务的处理 | [20](supervision.md)、[21](supervision.md) |
| S23 | [DeepMind · 量子算法](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/) | 多团队竞争、交换结果与形式化验证 | [22](quantum.md)、[23](quantum.md) |
| S24 | [Epoch AI · 独立评测](https://epoch.ai/publications/how-good-are-fable-5-2-and-gpt-6-2-astra-at-real-work) | 用真实工作任务检验研究质量 | [24](trial.md)、[25](trial.md)、[28](worksheet.md)、[29](worksheet.md) |

## 产品发布与技术背景

| 编号 | 打开资料 | 重点 | 书页 |
|---|---|---|---|
| S25 | [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 持续工作模式与音视频理解 | 延伸 |
| S26 | [Claude Fable 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 数学、科研、硬件与编程案例 | [10](fermat.md)、[18](hardware.md) |
| S27 | [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | 多模态材料的批量评价和分类 | 延伸 |
| S28 | [GLM-5.4](https://z.ai/blog/glm-5.4) | 模型内部的 Loop Transformer 循环计算 | 延伸 |
| S29 | [Genie 4](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/) | 实时交互世界模型 | 延伸 |
| S30 | [Gemini Robotics 2.5](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/) | 机器人精细操作与现场试验 | 延伸 |
| S31 | [Skydive](https://openai.com/index/meet-skydive/) | 语音操控电脑的演示 | 延伸 |

## 代码与工具

| 编号 | 打开资料 | 重点 | 书页 |
|---|---|---|---|
| S32 | [FastRender · GitHub](https://github.com/wilsonzlin/fastrender) | 浏览器引擎源码，未含完整调度系统 | [12](browser.md)、[13](browser.md) |
| S33 | [Race Condition · GitHub](https://github.com/GoogleCloudPlatform/race-condition) | 调度、通信及零模型调用的基准版本 | [9](scale.md) |
| S34 | [OASIS · GitHub](https://github.com/camel-ai/oasis) | 开源社会模拟平台 | 延伸 |
| S35 | [OpenAI · Lean 证明](https://github.com/openai/NavierStokesAndEuler) | 数学研究成果与验证文件 | [14](routes.md) |
| S36 | [Codex 使用指南](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) | 桌面端、CLI 命令行、IDE 插件与云端 | [8](scale.md) |
| S37 | [Responses API](https://developers.openai.com/api/docs/guides/responses-multi-agent) | 多智能体并行、任务分派和结果汇总 | [8](scale.md)、[26](brief.md) |
| S38 | [Agents API](https://developers.openai.com/api/docs/guides/agents-api/multi-agent) | 配置子智能体与并发数，API 单独计费 | [8](scale.md)、[26](brief.md) |

## 补充记录与研究文献

| 编号 | 打开资料 | 重点 | 书页 |
|---|---|---|---|
| S39 | [Cursor · 技术报告](https://cursor.com/blog/scaling-agents) | 长期运行的规划者与执行者如何协作 | [12](browser.md) |
| S40 | [Wilson Lin 访谈记录](https://simonwillison.net/2026/jan/23/fastrender/) | 峰值并发、分工和截图反馈 | [12](browser.md)、[13](browser.md) |
| S41 | [Noam Brown 访谈记录](https://www.dwarkesh.com/p/noam-brown) | 并行代价与对照实验 | [14](routes.md)、[15](routes.md)、[24](trial.md) |
| S42 | [Claude · 排班演讲记录](https://ulisten.ai/channels/claude/the-prompting-playbook_G2B0YWuJUgI/transcript) | 29:41 生成、评价、修复 | [6](loop.md)、[7](loop.md) |
| S43 | [Project Sid · 研究报告](https://arxiv.org/html/2411.00114v1) | 区分千人尝试与 500 人分析 | [9](scale.md) |
| S44 | [OASIS · 研究论文](https://arxiv.org/html/2411.11581v1) | 用概率控制百万模拟角色的活跃程度 | [9](scale.md) |
| S45 | [OpenAI · 账单](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform) | API 与订阅分开计费 | [8](scale.md) |
| S46 | [Claude · 伦敦场](https://claude.com/code-with-claude/session/ldn-the-prompting-playbook) | 演讲者 Margot van Laar 与会议资料 | [5](reading.md)、[6](loop.md) |
