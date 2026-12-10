# AI 学习实践手册

我把自己用 AI 学大学课程、查论文和整理笔记的经历写成了这份手册。里面有可以照着做的步骤、真实的对话案例，以及做完后可以自己对答案的练习。

我最想解决的是一个很具体的问题：**听懂了 AI 的讲解，关掉对话以后，我还能自己做一道新题吗？**

## 从这里开始

**手头有一道题？** 带上题目、相关课件和你已经写出的步骤。打开[快速开始](guide/quick-start.md)，复制里面的提示词，让 AI 从你卡住的地方讲起。

**想先看看怎么做？** 读[深度学习备考案例](cases/15-deep-learning-quiz.md)，看看当场怎么答、哪里答错。然后自己做[一道新题](practice/transfer.md)，做完再看答案。有需要的话，用[试用记录](practice/record.md)写下用了哪些提示、下次从哪里接上。

| 我现在想做什么 | 从哪里开始 |
|---|---|
| 拿历年真题复习 | [从一道真题学起](guide/quick-start.md#从真题开始) |
| 查出之前的复习漏了什么 | [化学期中错题复盘](cases/04-chemistry-midterm-audit.md) |
| 进入陌生领域、找论文 | [从问题出发找论文](guide/explore.md) |
| 接着上次的学习继续 | [复盘与接续指南](guide/reflect.md) |

直接用你已有的聊天工具就可以试。练习也可以用纸笔完成。

## 还有什么可以看

- 想了解整个过程，可以从[学习、探索与复盘](guide/full-workflow.md)开始。
- 想多看几个真实案例，可以查[案例目录](guide/case-selection.md)。想自己做题，可以从[专题练习](practice/questions.md)开始，做完再看[答案](practice/answers.md)。
- 已经在用支持 Skill 的工具，可以查看[结合材料讲题的 Skill](skills/source-grounded-tutor/SKILL.md)、[高中衔接化学教练](skills/chemistry-bridge-tutor/SKILL.md)、[CNKI 文献三问框架](skills/cnki-domain-trilogy/SKILL.md)和[课堂录音三层纪要](skills/qwen-recording-summary/SKILL.md)。
- 有现成的学习工具包，也可以参考[怎么选流程和模板](guide/toolkit-use.md)。
- 需要在平板手写批注时给 PDF 右侧或四周留白，可使用[PDF 留白脚本](tools/pad_pdf_margin.py)（依赖 `pymupdf`，默认右侧扩展 40% 空白且保持原题缩放不变）。

## 这些案例从哪里来

案例根据我的学习对话整理，保留了具体的卡点、作答和纠错过程。比如深度学习那次，我答了五道小测，批改指出了两处误解。后来换题能不能独立答对，现有记录还没回答。新编练习、隔天复测和其他读者的试用也还有待记录。更多背景见[项目说明](PROJECT.md)。

## 开源协议与反馈

本仓库采用 [Apache-2.0 License](LICENSE) 开源，欢迎阅读、试做练习、改编 Skill 与学习方法。

试过以后，欢迎在 Issues 留下一个具体片段：你做的是什么任务，哪里卡住了，哪一步帮你继续，或者哪一步增加了负担。也可以用[试用记录](practice/record.md)整理反馈。提交前请删掉身份信息和私人材料。
