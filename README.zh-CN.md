# DCFG 3P 数据中心程序评审

[English](README.md) · [下载统一插件](https://github.com/geese1028/dcfg-3p-review/raw/refs/heads/main/downloads/dcfg-3p-review.zip) · [下载四个独立 Skill](https://github.com/geese1028/dcfg-3p-review/raw/refs/heads/main/downloads/dcfg-3p-skills.zip) · [查看中文报告](examples/sample-report.md)

适用于数据中心的日常操作程序（SOP）、计划作业程序（MOP）和应急操作程序（EOP）。评审从一个问题开始。**照着原文往下走，哪一步可能在证据不足时被判为通过？**

拿[值班交接样稿](examples/sample-sop.md)试一下。交班截图显示正常、零告警，时钟也准确。接班人逐项核对，记录完全一致，可以确认交接吗？

原文写明，窗口恢复时会先显示缓存，时钟却一直在走。截图时间只能证明何时截图。还得知道总览和告警数是否都来自交班时段内的有效采样。[完整报告](examples/sample-report.md)给出 **3.5/10，建议退修**。三路评审指出了同一次误判，汇总后只列一条 P1。复验时把其余条件固定，只改变采样证据，检查能不能拦住旧画面。

## 用自己的模型试一次

### Codex

在支持插件的 [Codex CLI](https://developers.openai.com/plugins/build/plugins) 中运行以下命令。

```sh
codex plugin marketplace add https://github.com/geese1028/dcfg-3p-review.git
codex plugin add dcfg-3p-review@dcfg
```

新开会话，先用内置样稿。无需提供现场文件。

> $dcfg-3p-review:dcfg-3p 用内置的虚构交接样稿做一次完整评审。用中文给出评分、最重要的误判、修订建议和纸面复验，注明本次角色是否独立。

评自己的文件时，选定获准使用的脱敏版本，附上相关图页。复验修订效果时，带上新旧版本和上一轮意见。

> $dcfg-3p-review:dcfg-3p 评审我选中的程序。若支持独立子代理，请让前三个角色分别审阅，第四个角色独立汇总。先给最值得修改的三处，再给完整报告。注明哪些图已核实，哪些缺证。每条意见都要能回到原文复验。

### ChatGPT 和其他客户端

- **ChatGPT 网页版**。如果[账号及工作区允许导入 ZIP](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)，在 Plugins 中选择 Add ZIP file，导入 [dcfg-3p-review.zip](https://github.com/geese1028/dcfg-3p-review/raw/refs/heads/main/downloads/dcfg-3p-review.zip)。选择 DCFG 3P Review 后，直接说“用内置样稿演示一次评审”。GitHub 的源码压缩包不能直接当插件导入。
- **想分开调用四个角色**。解压 [dcfg-3p-skills.zip](https://github.com/geese1028/dcfg-3p-review/raw/refs/heads/main/downloads/dcfg-3p-skills.zip)，把所需角色目录放入客户端支持的技能目录，按[四角色评审流程](docs/workflow.zh-CN.md)运行。已有同版的三路评审意见时，可以单独重跑汇总。
- **手动使用**。把[总说明](plugins/dcfg-3p-review/skills/dcfg-3p/SKILL.md)及其[引用文件](plugins/dcfg-3p-review/skills/dcfg-3p/references)一并交给支持中文的模型。每次都要说明实际使用的评审方式。

## 全部判断依据

| 角色 | 主要判断 |
| --- | --- |
| [完备性](plugins/dcfg-3p-review/skills/dcfg-3p/references/review.md) | 对照[十项评分判据](plugins/dcfg-3p-review/skills/dcfg-3p/references/scoring.md)，逐项查五个工程逻辑问题和四个关键退修条件。只有这一路打分。 |
| [专业工程师](plugins/dcfg-3p-review/skills/dcfg-3p/references/discipline.md) | 按暖通、电气、弱电、消防或数据中心经理的职责，核对操作内容、专业判断和交接依据。 |
| [当班工程师](plugins/dcfg-3p-review/skills/dcfg-3p/references/walkthrough.md) | 先走有利情形，再只改变一项事实，找出第一处必须猜测或可能误判的地方。 |
| [独立汇总](plugins/dcfg-3p-review/skills/dcfg-3p/references/synthesis.md) | 回查反证，按决定合并问题。逐个判断某条修订完成后，下一条还能独立防住哪次误判。 |

总分固定 **10 分**，单项只给 0、0.5 或 1 分。04 操作步骤与预期结果、05 当时记录、06 不符合与回退各自要有能支撑该项的图证才可满分。只有文字最高 0.5 分，未满足半分条件仍为零。图看不清须列为待核。已经证实的关键缺陷可以单独触发退修。

前三路读同一版材料，互不传阅意见。协调人打乱顺序、隐藏角色和分数，第四路独立裁决并锁定顺序后再恢复来源。若只能在同一上下文分四轮完成，报告须明确标注。安装插件本身不能保证角色隔离。

三层报告共用一份排序。管理摘要列前三条，另列其余 P0 和关键待核。工程清单突出前五条，列全已证实的问题。审计附录保留评分、原意见、分歧和去向。条目不足时不凑数。

## 数据与使用边界

无需接入 DCFG 服务器。插件不含遥测、远端评分接口或模型。模型用量由你选择的账号或运行环境承担。使用云模型时，客户端及模型服务商仍可能处理材料。请先确认组织授权并脱敏，不要在公开 Issue 或提交中附真实程序、报告、账号或凭据。评审只判断文件质量，现场许可与操作决定仍由获授权人员负责。

## 自行修改和验证

评审正文集中在 [references](plugins/dcfg-3p-review/skills/dcfg-3p/references)，独立技能的名称和调用说明在 [roles](roles)。两种下载包共用同一套正文。用 Python 3.9 及以上版本即可构建，无需安装第三方库。

```sh
python3 tools/build.py
python3 tools/build.py --check
python3 -B -m unittest discover -s tests -v
python3 -B tests/score.py tests/demo/order.json tests/demo/judgments.json
```

本地调试可在源码根目录用 `codex plugin marketplace add .` 替代上面的远程添加命令。

[评测说明](docs/evaluation.md)包含虚构的 [SOP](examples/sample-sop.md)、[MOP](tests/cases/sample-mop.md) 和 [EOP](tests/cases/sample-eop.md)。先由独立审阅者判断语义是否命中，再用脚本统计前三、前五和全量覆盖率。演示数据只用于验证算法，不能用来宣传模型效果。

[MIT 许可证](LICENSE) · [Data Center Field Guides](https://datacenterfieldguides.com)
