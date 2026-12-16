← [把答案交给规则检查](loop.md)　·　[全书目录](README.md)　·　[资料索引](sources.md)　·　[费马大定理与五张表](fermat.md) →

# 读法  /  03　多少个助手才值得开

## Codex 在哪里工作

**P08　打开什么界面，和能组织多少人，是两件事。**

先确定任务需要的工具，再决定从哪里启动。

### 分清入口

Codex 是软件工程智能体系统。可以从桌面应用中的 Codex 工作区进入，也可以在终端使用 CLI，或在开发工具中使用扩展。云端任务还有独立运行环境。不同入口对本机文件的访问能力不同。

### 分清责任

模型提出下一步，智能体调用工具并读取返回结果，调度程序分派任务、记录进度、处理失败。一个模型可以支持多个彼此隔离的工作会话。

### 从小处开始

个人可先用当前界面允许的少量助手分头查证。需要跨天保存任务、反复重试和精确控制预算时，再考虑程序调度。订阅和 API 分开计费，并发能力以实际配置和限额为准。

> 能创建多少会话，不能回答一条可靠结论需要花多少钱。

[S36 Codex 使用指南](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) · [S37 Responses API](https://developers.openai.com/api/docs/guides/responses-multi-agent) · [S38 Agents API](https://developers.openai.com/api/docs/guides/agents-api/multi-agent) · [S45 OpenAI · 账单](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform)

## “千人团队”有三种数法

**P09　先读分母，才知道规模说明了什么。**

同一张宣传图里，三种数字可以相差几个数量级。

![并发数/同一时点，任务数/整段时间，角色数/模拟人口](../figures/scale.png)

### 看实际调用

Google 的马拉松项目有一千个会话，跑者可以靠规则行动。OASIS 模拟百万用户，按概率激活其中一部分。两者都不能换算成同等数量的大模型持续推理。

### 找失败记录

Project Sid 试过上千个角色，服务器压力让部分角色失去响应。论文对大规模社会传播的具体分析采用一次五百人模拟。引用时应跟随结果所用的样本。

> 复核　找到项目中的一项成果，写出它对应的真实样本。

[S13 Google · Race Condition](https://www.youtube.com/watch?v=WSIzaih2vq4&t=197s) · [S14 Google · 减少模型调用](https://www.youtube.com/watch?v=Fzd0BWMH65s) · [S33 Race Condition · GitHub](https://github.com/GoogleCloudPlatform/race-condition) · [S43 Project Sid · 研究报告](https://arxiv.org/html/2411.00114v1) · [S44 OASIS · 研究论文](https://arxiv.org/html/2411.11581v1)

---

← [把答案交给规则检查](loop.md)　·　[全书目录](README.md)　·　[资料索引](sources.md)　·　[费马大定理与五张表](fermat.md) →
