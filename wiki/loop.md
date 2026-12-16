← [从视频回到原话](reading.md)　·　[全书目录](README.md)　·　[资料索引](sources.md)　·　[多少个助手才值得开](scale.md) →

# 读法  /  02　把答案交给规则检查

## 排班表里的漏洞

**P06　把“再想想”改成一条检查规则。**

从一张很像正确答案的排班表，理解自主迭代。

### 现场

伦敦 Code with Claude 的演讲中，Margot van Laar 展示了零售员工排班。她先比较不同模型和提示方式，随后把工作拆成初稿、评价和修复。视频 29 分 41 秒处，可以看到这个变化。

### 谁负责找错

第一步只负责排班。第二步逐条检查约束，指出哪一天、哪名员工、哪条规定发生了冲突。第三步只根据这些违规记录修改，再把新版本交回去检查。

### 不能省去的条件

演示中的检查者也是语言模型，可能和生成者犯同样的错。工时、重班、人数可以直接用程序计算。对“尽量公平”这样的偏好，再请人解释取舍。

> 同一个结果，能用算式检查的部分就先用算式。

[S05 Margot 的验证循环](https://www.youtube.com/watch?v=G2B0YWuJUgI&t=1781s) · [S42 Claude · 排班演讲记录](https://ulisten.ai/channels/claude/the-prompting-playbook_G2B0YWuJUgI/transcript) · [S46 Claude · 伦敦场](https://claude.com/code-with-claude/session/ldn-the-prompting-playbook)

## 一轮修复怎样验收

**P07　下面是本书设计的最小排班题。**

三位同事，一天两个班，每人最多上一班。甲只能上早班。

![生成草案/早甲  晚甲，检查冲突/甲上了两班，定向修复/早甲  晚乙](../figures/loop.png)

### 先列硬条件

早晚班各有一人、同一人不能重班、甲不上晚班。初稿同时违反后两条。把晚班改给乙以后，三条都要重算，防止修好一处又产生新问题。

### 给循环一个出口

约定最多修改两次。假如乙、丙都请假，请输出“缺一名晚班人选”并停止。能准确说明无解，比交一张违规的完整表更有用。

> 练习　再给乙加一条限制，写出可行方案或无解原因。

[S05 Margot 的验证循环](https://www.youtube.com/watch?v=G2B0YWuJUgI&t=1781s) · [S42 Claude · 排班演讲记录](https://ulisten.ai/channels/claude/the-prompting-playbook_G2B0YWuJUgI/transcript)

---

← [从视频回到原话](reading.md)　·　[全书目录](README.md)　·　[资料索引](sources.md)　·　[多少个助手才值得开](scale.md) →
