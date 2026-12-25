# Foundation 0：环境搭建与 Python 基础

题目：[foundation0.md](https://github.com/5-bin/learn-AI/blob/main/docs/work-2026/foundation/foundation0.md)。本目录收录 Markdown 与 Python 基础练习，包括基础作业和 Bonus 练习。

## 作业导航

| 目录 | 内容 |
| --- | --- |
| [作业2](作业2/) | Markdown 文章《我的疯狂一天》，练习标题、图片、链接、代码块、表格和列表，附 Git 操作截图 |
| [作业3](作业3/) | 第一个 Python 程序：输出 `Hello, World!` |
| [作业4](作业4/) | A+B、陶陶摘苹果、闰年展示、素数判断、`I_love_` 改名 |
| [Bonus-基础](Bonus-基础/) | 排序、循环、字符串、列表、字典、函数、类与文件读写 |
| [Bonus-进阶](Bonus-进阶/) | 装饰器、排序发牌、列表推导式、魔术方法、正则表达式 |

## Bonus 练习内容

### 基础练习

1. **xyz 排序**：输入三个整数，按从大到小的顺序输出。
2. **九九乘法表**：使用嵌套循环输出乘法表。
3. **字符串处理**：将 `ol` 替换为 `fzu`，再反向输出字符串。
4. **输入列表**：筛选列表中的整数并排序。
5. **创建字典**：遍历字典并删除编号为偶数的条目。
6. **函数**：统计输入中各元素出现的次数。
7. **商品类**：封装商品信息，实现信息展示、修改和销售收入计算。
8. **斗地主发牌**：随机分发 54 张牌，为三名玩家各分配 17 张牌，并保留 3 张底牌。

### 进阶练习

1. **装饰器**：记录函数名称、开始时间、结束时间和运行时长。
2. **斗地主发牌**：在随机发牌的基础上，按牌面大小对每手牌排序。
3. **列表推导式**：创建二维列表并进行转置。
4. **类的魔术方法**：通过 `MyZoo` 练习 `__init__`、`__str__`、`__eq__` 和 `__len__`。
5. **正则表达式**：使用 `re.fullmatch` 校验输入的密码格式。

## 运行方式

安装 Python 3 后，在仓库根目录运行对应脚本。当前练习仅使用 Python 标准库，无需安装第三方依赖。

```bash
# Hello, World!
python3 foundation0/作业3/HelloWorld.py

# A+B：运行后输入两个整数，例如 3 5，程序输出 8
python3 foundation0/作业4/1-AplusB.py

# I_love_ 改名：用管道传入题目样例 2，程序输出 I_love_evol_I
printf '2\nMikhailRubinchik\nevol_I\n1\n1 2\n' | python3 foundation0/作业4/5-I_love改名.py

# 九九乘法表
python3 foundation0/Bonus-基础/2-九九乘法表.py

# 带排序的斗地主发牌
python3 foundation0/Bonus-进阶/2-斗地主发牌/main.py
```

需要输入的练习会在终端等待输入。

两个斗地主脚本都会在各自脚本所在目录生成或覆盖 `player1.txt`、`player2.txt`、`player3.txt` 和 `others.txt`，分别保存三名玩家的手牌和底牌。

## Markdown 作业

可直接在 GitHub 阅读 [《我的疯狂一天》](作业2/crazy-day.md)。作业正文和配图都在 `作业2/` 目录中。
