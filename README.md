# ai-learning-5-bin

个人 AI 学习作业仓库，收录 [learn-AI 2026 Foundation](https://github.com/5-bin/learn-AI/tree/main/docs/work-2026/foundation) 中 Foundation 0–3 的作业：从 Python 基础、面向对象、数据采集与分析，到 AI 原理实验和 Vibe Coding。每个作业的思路、问题排查和验证记录写在各自目录的 README 中，本文提供导航和完成情况。

目录 `foundation0`–`foundation3` 与题目 Foundation 0–3 一一对应；CS61A 自学是 Foundation 1 的 Bonus，放在 `foundation1/cs61a-fa26/`。

## 完成情况总览

状态核对日期：2026-12-18。✅ 完成，🟡 进行中，⬜ 未做，➖ 不适用（题目已废弃）。做过的作业即记为完成，不逐条对照题目细则，也不随题目后续改动调整。

| 目录                          | 题目                                                                                                   | 主题              | 必做部分             | 选做与 Bonus             |
| --------------------------- | ---------------------------------------------------------------------------------------------------- | --------------- | ---------------- | --------------------- |
| [foundation0](foundation0/) | [Foundation 0](https://github.com/5-bin/learn-AI/blob/main/docs/work-2026/foundation/foundation0.md) | 环境搭建与 Python 基础 | ✅ 全部完成           | ✅ 全部完成，共 13 题         |
| [foundation1](foundation1/) | [Foundation 1](https://github.com/5-bin/learn-AI/blob/main/docs/work-2026/foundation/foundation1.md) | 语法基础与面向对象       | ✅ 全部完成           | 🟡 CS61A 进行中，作业 4 未做  |
| [foundation2](foundation2/) | [Foundation 2](https://github.com/5-bin/learn-AI/blob/main/docs/work-2026/foundation/foundation2.md) | 网络爬虫与数据分析       | ✅ 全部完成           | ✅ 申请书 PDF 下载，其余 4 项未做 |
| [foundation3](foundation3/) | [Foundation 3](https://github.com/5-bin/learn-AI/blob/main/docs/work-2026/foundation/foundation3.md) | 简单 AI 认识        | ✅ 全部完成（作业 3 已废弃） | ✅ 作业 1 已完成            |

### 未做的选做项

- Foundation 1：作业 4（自选小项目）。作业 2–4 至少选两个的要求已由作业 2、3 满足。
- Foundation 2：教务通知附件下载、B-Wiki 爬取、历年培养方案、NumPy 图像处理。

## Foundation 0：环境搭建与 Python 基础

| 作业                                                | 状态  | 说明                            |
| ------------------------------------------------- | --- | ----------------------------- |
| 作业 1：环境搭建                                         | ✅   | 环境类任务，没有单独的提交物                |
| [作业 2：第一份 Markdown](foundation0/作业2/crazy-day.md) | ✅   | 《我的疯狂一天》包含标题、图片、链接、代码块、表格和 Git 操作截图 |
| [作业 3：Hello World](foundation0/作业3/HelloWorld.py) | ✅   | 输出 `Hello, World!`            |
| [作业 4：OI](foundation0/作业4/)                       | ✅   | 共 5 题：A+B、陶陶摘苹果、闰年展示、素数判断、`I_love_` 改名 |
| [Bonus：基础程序](foundation0/Bonus-基础/)               | ✅   | 共 8 题，均有代码                    |
| [Bonus：进阶程序](foundation0/Bonus-进阶/)               | ✅   | 5 题：装饰器、排序发牌、列表推导式、魔术方法、正则表达式 |

每道题的说明见 [Foundation 0 README](foundation0/README.md)。

## Foundation 1：语法基础与面向对象

题目要求完成两份文档和作业 1，并从作业 2–4 中至少选两个。

| 作业                                                            | 状态  | 说明                                                                                              |
| ------------------------------------------------------------- | --- | ----------------------------------------------------------------------------------------------- |
| [文档 1：语法笔记](foundation1/文档一/Task1-文档1-Python语法与面向对象学习笔记.md)   | ✅   | 索引加专题笔记，覆盖题目列出的容器、函数、面向对象、正则、类型注释和生成器                                                           |
| [文档 2：终端的基本使用](foundation1/文档二/Task1-文档2-终端基本使用与问题总结.md)      | ✅   | 终端问题总结，以及编辑器运行按钮的含义                                                                             |
| [作业 1：娜比娅偷吃事件](foundation1/Nabia_Snack_Incident_副本/README.md) | ✅   | 补全 12 个函数，自带检查脚本 11 / 11 项通过                                                                    |
| [作业 2：校园·if 恋](foundation1/Campus_IF_Love_副本/README.md)       | ✅   | 三条角色路线、聊天与送礼、模块拆分；Bonus 的存档、读档和即时存档也已实现，见[开发问题记录](foundation1/Campus_IF_Love_副本/项目说明与开发问题记录.md) |
| [作业 3：宝可梦对战](foundation1/Pokemon_Example_副本/README.md)        | ✅   | 三对三对战，题目给出的 4 种宝可梦加自行设计的喵喵，支持先手值与主动换人                                                           |
| 作业 4：好玩的东西                                                    | ⬜   | 选做，未做                                                                                           |
| [Bonus：CS61A](foundation1/cs61a-fa26/README.md)               | 🟡  | 长期任务，进行中                                                                                        |

## Foundation 2：网络爬虫与数据分析

### 爬虫

| 作业                                                | 状态  | 结果                                                           |
| ------------------------------------------------- | --- | ------------------------------------------------------------ |
| [作业 1：教务通知](foundation2/作业1_教务通知/README.md)       | ✅   | Requests + lxml，987 条通知（要求至少 500 条）、797 条附件记录；另有 13 条候选未采集成功 |
| 作业 1 Bonus：爬取附件                                   | ⬜   | 未做                                                           |
| [作业 2：知乎话题](foundation2/作业2_知乎话题/README.md)       | ✅   | Selenium，20 个问题，每题 10 条回答                                    |
| [作业 3：开源之夏](foundation2/作业3_开源之夏/README.md)       | ✅   | 直接请求 JSON 接口，103 个项目                                         |
| 作业 3 Bonus：下载申请书 PDF                              | ✅   | 下载程序已完成，PDF 不提交                                              |
| [作业 4：Open-Meteo](foundation2/作业4_天气数据/README.md) | ✅   | 只发一次请求，2024 年 8,784 行小时数据、366 行每日数据                          |
| Bonus：B-Wiki                                      | ⬜   | 未做                                                           |
| Bonus：历年培养方案                                      | ⬜   | 未做                                                           |

### 数据分析

| 作业                                                         | 状态  | 结果                                        |
| ---------------------------------------------------------- | --- | ----------------------------------------- |
| [作业 1：教务通知分析](foundation2/数据分析1_教务通知分析/README.md)          | ✅   | Pandas 分析通知人占比、课程调整、附件下载量、发布高峰，自由探索选了星期分布 |
| [作业 2：Logistic 函数](foundation2/数据分析2_Logistic函数/README.md) | ✅   | Matplotlib 绘制标准曲线与 L、k、x0 三个参数的对比         |
| [作业 3：矩阵操作](foundation2/数据分析3_矩阵操作/README.md)              | ✅   | 3.1 NumPy 基本使用、3.2 广播与向量化距离计算             |
| 作业 3 Bonus：图像处理                                            | ⬜   | 未做                                        |

## Foundation 3：简单 AI 认识

| 作业                                                       | 状态  | 说明                                                                                                                             |
| -------------------------------------------------------- | --- | ------------------------------------------------------------------------------------------------------------------------------ |
| [作业 1：鲸鱼小姐迷糊日](foundation3/作业1_AI压力测试/README.md)         | ✅   | DeepSeek 深度思考、关闭联网，5 个问题均有截图和判断                                                                                                |
| [作业 2：AI 原理实验](foundation3/作业2_AI原理实验/README.md)         | ✅   | 本地运行零样本分类、BERT 填空、Qwen 系统提示词三个实验，并写出理解                                                                                         |
| 作业 3：雪人三项与女娲 skill                                       | ➖   | 题目已废弃，未做                                                                                                                       |
| [作业 4：Vibe Coding](foundation3/作业4_VibeCoding/README.md) | ✅   | 用 DeepSeek Harness 和 Claude Code 各完成一版 FastAPI + Vue 3 的 TODO List，附完整对话记录；6 个问题的回答见[思考文档](foundation3/作业4_VibeCoding/思考文档.md) |

作业 4 两个 `todo-app/` 目录中的代码由 AI 生成，验收清单、复验和思考文档单独记录在该作业目录下。

## 快速开始

多数作业在 macOS、Python 3.13 上完成。克隆仓库后，以下命令都从仓库根目录开始执行。

```bash
git clone https://github.com/5-bin/ai-learning-5-bin.git
cd ai-learning-5-bin
```

### Foundation 0、Foundation 1

只用 Python 标准库，不需要安装依赖。宝可梦对战要求 Python 3.10 及以上。

```bash
python3 foundation0/Bonus-基础/2-九九乘法表.py
```

```bash
python3 foundation1/Pokemon_Example_副本/play.py
```

```bash
python3 foundation1/Campus_IF_Love_副本/Campus_IF_Love.py
```

```bash
python3 foundation1/Nabia_Snack_Incident_副本/start_the_battle.py
```

### Foundation 2

各作业共用 `foundation2/.venv`，依赖按作业分别安装。下面以天气数据为例，它读取仓库内的原始响应，不需要联网采集：

```bash
cd foundation2
python3 -m venv .venv
.venv/bin/python -m pip install -r 作业4_天气数据/requirements.txt
.venv/bin/python 作业4_天气数据/export.py
```

数据分析作业是 Jupyter Notebook，安装对应目录的 `requirements.txt` 后，在 `foundation2` 目录执行 `.venv/bin/jupyter lab` 打开。知乎采集需要先手动启动 Chrome 并登录，步骤见该作业的 README。

### Foundation 3

- 作业 2：首次运行会从 Hugging Face 下载模型，环境准备见 [Foundation 3 README](foundation3/README.md)。
- 作业 4：需要 Python 3.11 及以上、Node.js 22.12 及以上，部署步骤见 [DeepSeek 版](foundation3/作业4_VibeCoding/01-DeepSeek版/todo-app/README.md)和 [Claude 版](foundation3/作业4_VibeCoding/02-Claude版/todo-app/README.md)的 README。

## 数据说明

- 仓库中的采集数据是 2026 年 11 月的快照，只用于学习。网站内容会变化，重新采集的结果可能不同。
- 采集内容的权利归原网站和原作者所有。
- 登录资料、教务通知与开源之夏的原始响应、申请书 PDF 不提交到仓库。
