← [研究员为何总在等待](supervision.md)　·　[全书目录](README.md)　·　[资料索引](sources.md)　·　[六个助手值得吗](trial.md) →

# 案例  /  07　每四小时交换一次发现

**公开记录**　Sergey Shirobokov、Ben Jaderberg 与 Ryan Babbush 撰文

## 一次只带走已检查的结论

**P22　Google DeepMind 与 Google Quantum AI**

当现有硬件还跑不动实验，怎样判断候选方案值得继续？

### 把设计和验证分开

多个 Gemini 团队独立寻找量子算法的改进。候选电路先由 Lean 检查相应数学命题，再把通过验证的结论写进共享笔记。约每四小时，团队集中交换一次结果。

### 比较时固定口径

在一个与聚变模拟有关的计算任务中，研究团队报告综合资源成本降到原来的约 1/11.8。所需纠错量子比特从 5,650 个降至 4,338 个。两个数字描述不同的量。

### 证据到哪里为止

综合指标还计入操作次数，因此不能只拿两个比特数相除来重算。形式化检查支持数学结论，资源估算帮助比较算法。真实设备的运行时间依然要靠上机测量。

> 证据边界　资源估算的改善不等于实测运行速度提升。

[S23 DeepMind · 量子算法](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/)

## 不同指标不能互相代替

**P23　两行分别归一化，基线均为 100%。**

这张图只比较各自的前后变化，未绘制实际运行时间。

![综合资源成本/8.5%，纠错量子比特/76.8%](../figures/quantum.png)

### 复算第二行

4,338 除以 5,650 约为 76.8%，节省约 23.2%。第一行则是用 1 除以 11.8。把原始分母和单位写在纸上，就能发现偷换指标的问题。

### 移用到研究小组

限制交流会上每组只带一条发现、一份能重算的记录和一项仍不确定的条件。接收组复算后再写入共享笔记。未通过的条目保留在争议栏。

> 练习　找出自己报告里最醒目的数字，补上基线和单位。

[S23 DeepMind · 量子算法](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/)

---

← [研究员为何总在等待](supervision.md)　·　[全书目录](README.md)　·　[资料索引](sources.md)　·　[六个助手值得吗](trial.md) →
