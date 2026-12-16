[![AI智能体自主研究Playbook——一线工程师与研究团队的七个优秀实践案例](figures/cover.svg)](wiki/README.md)

[**在线读 Wiki**](wiki/README.md)　·　[**下载 A5 阅读版**](https://github.com/rug-lizi/Autonomous-Research-Playbook/raw/refs/heads/main/book/Playbook-A5.pdf)　·　[**下载 A4 双面打印版**](https://github.com/rug-lizi/Autonomous-Research-Playbook/raw/refs/heads/main/book/Playbook-A4.pdf)　·　[查 46 项资料](wiki/sources.md)

# AI智能体自主研究Playbook——一线工程师与研究团队的七个优秀实践案例

**一千个智能体做一道题，谁来判断可以收工了？**

Anthropic 团队把费马大定理的已有证明交给智能体，要求它们写成能被 Lean 检查的形式。约 28.7 小时后，最终定理通过了检查。再看[原报告图 6](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)，60 项任务只完成了 54 项。另有 5 条替代路线已无须继续，1 项被放弃。

这个细节值得带回自己的项目。下次把任务交给 AI 之前，先写下**哪一项检查通过后，其他人就可以停下来**。

[读这个案例](wiki/fermat.md)　·　[从 02:27 看演讲](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=147s)　·　[直接复制研究委托单](wiki/brief.md)

## 七次实践，七个值得追问的细节

| 案例 | 团队 | 点击问题阅读 | 查证 |
|:--|:--|:--|:--|
| 01 | Anthropic | [任务清单还没清空，证明为什么可以结束？](wiki/fermat.md) | [原始记录](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/) |
| 02 | Cursor | [两千个智能体一起写浏览器，谁检查按钮能不能用？](wiki/browser.md) | [原始记录](https://simonwillison.net/2026/jan/23/fastrender/) |
| 03 | OpenAI | [为什么把一部分算力专门留给寻找反例的人？](wiki/routes.md) | [原始记录](https://openai.com/index/navier-stokes-solution/) |
| 04 | Anthropic | [服务不停机，怎么判断重写的程序和原来一样？](wiki/replay.md) | [原始记录](https://www.anthropic.com/research/migrating-api-to-rust) |
| 05 | Anthropic × Diode | [尺寸完全吻合的电路板，为什么装不进外壳？](wiki/hardware.md) | [原始记录](https://www.anthropic.com/research/claude-electronics-design) |
| 06 | Third Moment Research | [回测从三小时缩到几分钟，时间究竟省在哪里？](wiki/supervision.md) | [原始记录](https://openai.com/index/third-moment-research/) |
| 07 | Google DeepMind × Quantum AI | [资源成本降到原来的 8.5%，为什么不能说快了近十二倍？](wiki/quantum.md) | [原始记录](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/) |

七个案例涵盖不同规模的项目。文中分别标明团队报告、访谈记录和教学练习。并发峰值、累计任务量与模拟角色数各有含义，[这里有三个例子](wiki/scale.md)。本书没有独立复现这些实验。

## 先翻两页

[![第 10–11 页，左页为千人协作记录，右页为五张表的分工图解](figures/preview.jpg)](book/Playbook-A5.pdf)

**左页读经过，右页试方法。** 电子版可点目录和来源编号。纸书可扫页脚二维码，或按外侧编号回到[资料索引](wiki/sources.md)。

## 把这本书装订起来

| 想怎么读 | 打开文件 | 用法 |
|---|---|---|
| 手机或电脑 | [在线目录](wiki/README.md) | 按问题选读，随时查看原文 |
| 平板批注、逐页打印 | [A5 顺页 PDF](https://github.com/rug-lizi/Autonomous-Research-Playbook/raw/refs/heads/main/book/Playbook-A5.pdf) | 含封面共 32 页。用 A5 纸时选实际大小、双面长边翻转 |
| 8 张纸装订成册 | [A4 横向 PDF](https://github.com/rug-lizi/Autonomous-Research-Playbook/raw/refs/heads/main/book/Playbook-A4.pdf) | 已拼好 16 面，双面短边翻转，关闭小册子与多合一 |

先用一张 A4 纸试印文件的第 1–2 面。正面左封底、右封面，翻面左 2、右 31。确认方向后再印余下部分，从外到内套叠，对折，沿中缝装订。普通打印机会在深色封面四周留白。

想实际比较 1 个和 6 个助手？从[对照实验](wiki/trial.md)开始，再单印 A5 顺页版第 28–29 页的任务单和匿名验收单。

[编排源文件与重建说明](source/README.md)　·　简体中文第一版　·　2026 年 12 月 17 日
