← [多少个助手才值得开](scale.md)　·　[全书目录](README.md)　·　[资料索引](sources.md)　·　[两千个助手与一张截图](browser.md) →

# 案例  /  01　费马大定理与五张表

**公开记录**　Lance Martin 演讲，Anthropic 团队实验

## 谁在给 999 个助手派活

**P10　Anthropic · 已有数学证明的形式化**

一位负责人、九百九十九名助手，共用一个仓库和一个数据库。

### 起点已经有多少知识

实验提供了六十个待证命题、经典路线的一句话提示、相关定义和四十七条已证引理。任务是将已有证明写成 Lean 能逐步检查的形式。把这写成“重新发现费马大定理”，就换掉了研究问题。

### 一次调动

负责人先按命题组织小组，再把空闲助手调往难题。约第十八小时，团队从保存点恢复。约七百五十名助手被调往 Langlands–Tunnell 命题，难题又被分成两千四百多个小任务。

### 怎样算完成

第 28.7 小时，最终定理通过检查。报告图 6 显示 60 项中完成了 54 项，另有 5 条替代路线不再需要，1 项被放弃。最终证明成立与清空所有待办，是两个不同的完成条件。

> 证据边界　有明确的验收器，也有重要的前置知识。

[S18 Anthropic · 千人协作](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/) · [S08 Anthropic · 费马大定理](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=147s) · [S26 Claude Fable 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2)

## 把分工写进五张表

**P11　主智能体在最初十分钟建好了协作记录。**

原报告图 3 展示数据库，图 5 展示任务树，图 6 展示人员流动。

![指令/Announce，分工/Assign，笔记/Notes，子任务/Subtasks，已提交/Landed](../figures/fermat.png)

### 在哪里交接

每个助手有独立工作空间和分支。领取子任务后先本地检查，再提交合并请求。共享记录使其他人能够看到谁在处理、证据在哪里、还差哪一步。

### 缩成一张表

小团队可以只保留任务号、负责人、状态、证据、验收人五列。提交以后先标“待验收”，由另一位成员打开证据再改为“通过”。

> 练习　划掉一条不再需要的支线，写下放弃它的理由。

[S18 Anthropic · 千人协作](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/) · [S08 Anthropic · 费马大定理](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=147s)

---

← [多少个助手才值得开](scale.md)　·　[全书目录](README.md)　·　[资料索引](sources.md)　·　[两千个助手与一张截图](browser.md) →
