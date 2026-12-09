# 基于证据的科学写作编辑

[English](README.md) · 简体中文

**图表只能回答一部分问题时，怎么决定论文里该写什么？**

一段结果可以写得很顺，却把实验没检验过的机制写成定论。一张图也可能做得没问题，却排在读者需要用它理解比较之后。我做这个项目，是想回答一个从数据写到论文时常遇到的问题：手头的证据，到底能让读者得出什么结论？

这个 Codex Skill 把这一步放在语言润色之前。它帮助你决定哪些结果该写、先让读者看什么、每项论断能说到什么程度，以及何时已经说得足够。

[做一道编辑判断题](examples/04-water-uptake/README.zh-CN.md) · [安装和使用](#安装和使用) · [认识这套方法](#用大白话讲方法)

## 先判断一句话

**虚构教学示例。** 草稿说：“涂层封闭了孔隙，使瓷砖具备防水性。”在 23 °C 下进行的十分钟测试中，涂层组的单位暴露面积吸水量低于未涂层组。实验测量的是吸水量。

你会把哪部分留在结果里？

<details>
<summary>展开看改写和理由</summary>

> 在 23 °C 下测试 10 min 后，涂层组的单位暴露面积吸水量低于未涂层组。

这组比较支持短时吸水量较低。孔隙是否被封闭需要单独的机制证据，防水性也需要这组比较之外的测试。完整改写还保留了数值、单位、变异程度、样本数和暴露面的设置。[核对虚构证据和完整改写](examples/04-water-uptake/README.zh-CN.md)。

</details>

[看看换图序如何改变读者能做出的判断](examples/05-light-sensor/README.zh-CN.md) · [浏览全部案例](examples/README.zh-CN.md)

## 选一种工作方式

| 模式 | 什么时候用 | 会得到什么 |
| --- | --- | --- |
| **Audit（审查）** | 已有草稿，想找出哪些地方说过了头，或读者可能在哪里卡住。 | 按优先级排列、可追溯到所给证据的发现。可要求提供证据台账，逐项查看重要论断的依据和边界。原文保持原样。 |
| **Plan（规划）** | 已有结果、图表或图注，想安排章节或图的顺序。 | 建议阅读顺序，每张图或每段文字的任务，以及这条证据路线仍缺什么。 |
| **Revise（改写）** | 已有一段想修改的文字。 | 改写后的段落、重要改动的理由和仍存在的证据缺口。保留有依据的原意、数值、不确定性和技术术语。 |
| **Draft（起草）** | 有证据和笔记，需要写出第一版。 | 根据所给材料写成的正文。论断所需但缺失的证据用方括号标出。 |

## 安装和使用

准备好 Git 和 Codex 后，在你希望使用这个 Skill 的项目目录中，选择对应终端的命令。仓库只需克隆一次，放在用户主目录。命令会把完整 Skill 文件夹复制到当前项目的 `.agents/skills`。

**Windows PowerShell**

```powershell
git clone https://github.com/GuanyuZooou/evidence-based-scientific-writing-editor.git "$HOME/evidence-based-scientific-writing-editor"
New-Item -ItemType Directory -Path ".agents/skills" -Force | Out-Null
Copy-Item -Recurse "$HOME/evidence-based-scientific-writing-editor/skills/evidence-based-scientific-writing-editor" -Destination ".agents/skills"
```

**macOS 或 Linux**

```bash
git clone https://github.com/GuanyuZooou/evidence-based-scientific-writing-editor.git "$HOME/evidence-based-scientific-writing-editor"
mkdir -p .agents/skills
cp -R "$HOME/evidence-based-scientific-writing-editor/skills/evidence-based-scientific-writing-editor" .agents/skills/
```

如果希望所有项目都能调用，可以把完整 Skill 文件夹复制到 `~/.agents/skills`。在项目中打开 Codex，输入 `$` 选择 Skill，或复制下面的一条命令。列表里找不到时，重启 Codex 再试。[Codex Skill 发现和安装说明](https://developers.openai.com/codex/skills)。

使用时，提供段落、图或表，并附上解读所需的实验条件或对照。可以先用公开的[虚构瓷砖吸水数据](examples/04-water-uptake/README.zh-CN.md)练习。处理自己的研究时，只向所用的 Codex 环境提供你有权共享的材料。

**Audit（审查）**

```text
用 $evidence-based-scientific-writing-editor，依据所附表格和方法说明审查这段结果。逐项指出主要论断的证据和适用边界。请保留原文。
```

**Plan（规划）**

```text
用 $evidence-based-scientific-writing-editor，根据所给的图和图注规划结果章节。说明每张图的任务，以及读者在接受每个推断前需要理解的比较。
```

**Revise（改写）**

```text
用 $evidence-based-scientific-writing-editor 改写所给段落，保留比较关系、数值、单位、不确定性和测试条件。说明每处论断强度的变化。
```

**Draft（起草）**

```text
用 $evidence-based-scientific-writing-editor 根据所给证据起草一段结果。论断需要但材料缺失的证据，请用方括号标明。
```

## 用大白话讲方法

把读者想成一位熟悉领域、第一次看到你这个项目的同行。在第一次需要判断时解释具体怎么比。挑能帮助读者判断结果的数字。如果删掉某项校正、假设或限制会改变判断，就把它保留在读者需要的位置。

先交代测到了什么。给候选解释多强的措辞，要看它有多少独立证据。结果及幅度、解释依据、适用条件和不确定性都已清楚时，就可以停笔。

- [14 条规则的通俗解读](docs/rules.zh-CN.md) · [原始规则及置信度](skills/evidence-based-scientific-writing-editor/references/rule-catalog.csv)
- [冻结的方法文档（英文）](skills/evidence-based-scientific-writing-editor/references/editorial-method.md) · [Skill 入口（英文）](skills/evidence-based-scientific-writing-editor/SKILL.md)
- [证据台账](skills/evidence-based-scientific-writing-editor/assets/evidence-ledger.md) · [图序规划](skills/evidence-based-scientific-writing-editor/assets/figure-route.md) · [改写报告](skills/evidence-based-scientific-writing-editor/assets/revision-report.md)（英文模板）
- [行为评测用例和评分表（英文）](evaluation/README.md)

## 从一组论文中提炼方法

[提炼科学写作方法（Distill Scientific Writing Method）](https://github.com/GuanyuZooou/distill-scientific-writing-method/blob/main/README.zh-CN.md)从一组范围明确的论文出发，检验其中哪些编辑判断值得借鉴。本编辑 Skill 从你已有的证据出发，帮助你在自己的研究写作中做出编辑决定。两个 Skill 各自运行。你可以把已复核的规则作为背景，手动带入另一次编辑任务。

## 我与 AI 各做了什么

我是 Guanyu Zou，是这个项目的维护者。我明确了 Skill 要帮科研人员回答的写作问题，也设定了公开方法的取舍：编辑判断要有证据可查，保留读者作判断所需的细节，继续修改已无助于判断时就停。我要求在发布前检查 Skill 兼容性、中英文内容和公开边界。Codex 协助编写公开文档和教学案例，并执行发布检查。行为检查使用的是合成材料。论文中的证据判断和最终措辞，仍由研究作者负责。[初版 Skill](https://github.com/GuanyuZooou/evidence-based-scientific-writing-editor/commit/9421eb47414f88fedcc6c0d7bc4a332c2d5ea15b) · [发布审查](https://github.com/GuanyuZooou/evidence-based-scientific-writing-editor/pull/1)。

## 公开边界

公开内容包括可移植的编辑方法、冻结的规则表、可复用模板和虚构教学案例。私人论文稿件、用于形成方法的来源论文、指导交流记录和具有辨识度的来源表述都属于发布范围之外。用这套方法做有依据的编辑判断，保留作者的科学原意和表达。具体判断仍需研究人员结合本领域核实。方法所依据的语料主要来自材料与复合材料研究，跨学科适用性还有待测试。[方法与证据限定（英文）](skills/evidence-based-scientific-writing-editor/references/editorial-method.md)。

采用 MIT 许可。[许可原文](LICENSE)。
