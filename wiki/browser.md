← [费马大定理与五张表](fermat.md)　·　[全书目录](README.md)　·　[资料索引](sources.md)　·　[让证明与反例同时出发](routes.md) →

# 案例  /  02　两千个助手与一张截图

**公开记录**　Wilson Lin 受访，Simon Willison 记录

## 页面打开了，算成功吗

**P12　Cursor · FastRender 实验性浏览器**

同一张网页，编译器、浏览器和肉眼能发现不同的错误。

### 一次演示里的细节

在 Simon Willison 的采访中，Wilson Lin 打开几个真实网页。到 04:02，听众发现 JavaScript 被放到了功能开关后面。静态画面可以很完整，交互功能却可能没有启用。

### 为什么没有挤在一起

规划者沿着 CSS、HTML、渲染等范围继续拆分，执行者各取一小块。把规范一并放入仓库，助手能找到共同参照。修改范围重叠越少，合并时越少需要猜测彼此的意图。

### 读懂峰值

按开发者访谈，一次稳定运行约一周，峰值约两千个智能体同时工作。06:32 的终端只展示其中一台机器。没有证据说明每一秒都保持峰值，也不能用提交数评价浏览器成熟度。

> 证据边界　可以查看原型源码，无法仅凭它重建全部调度设施。

[S40 Wilson Lin 访谈记录](https://simonwillison.net/2026/jan/23/fastrender/) · [S09 Cursor · FastRender](https://www.youtube.com/watch?v=bKrAcTf2pL4&t=392s) · [S32 FastRender · GitHub](https://github.com/wilsonzlin/fastrender) · [S39 Cursor · 技术报告](https://cursor.com/blog/scaling-agents)

## 给界面准备三把尺子

**P13　给页面做一次可以重复的验收。**

下面是本书为教学工单系统设计的测试，不属于原项目基准。

![编译/语法与类型，对照截图/位置与遮挡，实际操作/状态与结果](../figures/browser.png)

### 准备一张坏样本

输入一条很长的设备名，让它挤占右侧按钮。编译可能照样通过。固定窗口宽度和测试数据，保留改动前的截图，给出按钮应当可见的区域。

### 补上行为测试

点击“提交”，刷新页面再读取记录。对照工单号和状态，确认没有重复创建。截图可以验证按钮露出来了，只有第二步能验证提交生效。

> 练习　找一个肉眼看不出、刷新后才能发现的错误。

[S40 Wilson Lin 访谈记录](https://simonwillison.net/2026/jan/23/fastrender/) · [S32 FastRender · GitHub](https://github.com/wilsonzlin/fastrender)

---

← [费马大定理与五张表](fermat.md)　·　[全书目录](README.md)　·　[资料索引](sources.md)　·　[让证明与反例同时出发](routes.md) →
