# OS Defects Replication: RQ1 / RQ2 / RQ3

## Group 15 final report · 第 15 组英文复现报告

**Current report revision submitted to GitHub by Zhong Junhan（钟峻瀚，1230037310）.** [打开英文小组报告（7 页 PDF）](CS340_Final_Report.pdf) · [查看 PDF 提交历史](https://github.com/Asriel666/CS340-OS-Defects-Replication/commits/main/CS340_Final_Report.pdf)

12 月 12 日图表版新增 5 张图。第 2–3 页展示三系统的层次分布和标签组合，第 4 页解释触发场景相关系数为何从 0.61 变为 0.38，第 5 页比较修复规模，第 7 页展示仲裁标签对结果的影响。第 6 页列出复跑命令和小组分工。

**Experiment by Zhong Junhan · 仲裁标签敏感性实验（报告附录 A）**

钟峻瀚依据组员已确认的 36 项标签判断，用 SQLite 复核 561 个基准值，再测量 9 处标签变动的影响：552 个表格值中有 41 个改变，9 个相关系数中有 2 个改变。[实验实现与结果提交](https://github.com/Asriel666/CS340-OS-Defects-Replication/commit/0e4b924) · [逐项结果 CSV](results/dec05/sensitivity_cells.csv)

## 历次阶段提交

**2026-11-06 阶段检查提交人：1230036051 GUO HAOXUAN** · 2026-11-07 增补 Figures 2/3 分箱约定敏感性分析

**2026-11-22 更新与汇报：1230037310 钟峻瀚**。保留仓库现有提交人信息；本轮由 Codex 协助分析、实现和制作材料，实际人工核验与共同署名由成员据实确认。

**2026-11-28 更新：1230036051 GUO HAOXUAN**。上传最终版 14 页答辩 PPT，完成 17 项数值一致性核对（17/17），并提交[个人进度报告](docs/contributions/1230036051_Guo_Haoxuan_2026-11-28.md)。

**2026-12-01 更新：1230036051 GUO HAOXUAN**。完成小组展示，钟峻瀚因个人原因迟到未赶上，其 P3–P4（方法与 RQ1）由郭昊轩代讲，详见[展示记录](docs/weekly/2026-12-01.md)。

复现 [*Toward Understanding Operating System Defects*（arXiv:2608.20643v1）](https://arxiv.org/html/2608.20643v1) 的核心统计，使用作者公开的 1,500 条标签，Android、Linux、HarmonyOS 各 500 条。当前提供三个 RQ 的可运行代码、逐项对比、17 张核心图与 11 张敏感性分析图、实际运行记录、中文报告、10 页历史答辩稿与 **14 页最终版答辩 PPT**。

## 助教检查入口

**2026-12-06 · 1230036051 郭昊轩 · 四位成员贡献汇总（GitHub/展示/PPT）。**[完整贡献记录（逐人提交数、讲解分工与 PPT 署名、诚实缺口）](docs/contributions/group15_contribution_summary_2026-12-06.md)。

**2026-12-05 · 1230037310 钟峻瀚 · 发布后补充核验。** [四页英文复现与个人进度报告（PDF）](output/pdf/Zhong_Junhan_Replication_Report_2026-12-05.pdf)覆盖三个 RQ、本次实验、复跑命令和实际分工；可编辑的[打印版 HTML](docs/contributions/Zhong_Junhan_Replication_Report_2026-12-05.html)可在浏览器中直接打印为 A4 PDF。

本次按两位审核者已确认的[逐格裁定](results/dec05/review_cells.csv)，只在内存中替换 6 条缺陷的 9 个标签。独立的 SQLite 汇总先核对发布版全部 561 个值，再测量这 9 处调整的影响。41/552 个表格值改变，最大 0.4 个百分点；2/9 个相关系数改变，Android–HarmonyOS 的触发场景系数保持 0.612637。[逐项结果](results/dec05/sensitivity_cells.csv) · [汇总](results/dec05/sensitivity_summary.json) · [发布版在 Python 3.11.9 下的严格复跑记录](results/dec05/clean_run.json)。

从仓库根目录运行：

```powershell
py -3.11 verification/review_audit.py
py -3.11 verification/label_sensitivity.py
py -3.11 verification/label_sensitivity.py --offline --output-dir work/repeat
py -3.11 -m unittest discover -s verification -v
```

- **[2026-12-01 小组展示记录与代讲说明](docs/weekly/2026-12-01.md)**
- [2026-11-29 答辩演练安排（I11 集装箱学生研修室）与本周检查](docs/weekly/2026-11-29.md)
- **[最终版 14 页答辩 PPT](presentations/OS_Defects_G15_Final_2026-11-27.pptx)**、**[数值一致性审计 17/17](presentations/final_validation_2026-11-28.md)**、**[Guo Haoxuan 个人进度报告](docs/contributions/1230036051_Guo_Haoxuan_2026-11-28.md)**

- **[Personal Contributions and Progress Report by Zhong Junhan (1230037310)](docs/contributions/1230037310_Zhong_Junhan_Progress_Report_2026-11-22_EN.md)**、**[English PDF](output/pdf/1230037310_zhong_junhan_progress_2026-11-22_EN.pdf)**
- [中文报告存档](docs/contributions/1230037310_钟峻瀚_2026-11-22.md)、[中文 PDF](output/pdf/1230037310_zhong_junhan_progress_2026-11-22.pdf)
- [最新进展：2026-11-22 镜像补证、统一验证与贡献归档](docs/weekly/2026-11-22.md)、[最新验证记录](results/checkpoint_2026-11-22/verification.json)
- [个人历史五次提交及逐文件清单](results/contributions/1230037310/commit_history.json)、[CSV](results/contributions/1230037310/commit_history.csv)
- [4 条 HarmonyOS 补丁镜像补证：提交、父版本、文件哈希交叉检查](docs/review_evidence_followup_2026-11-22.md)
- [2026-11-18 第二周入口修复、实际复跑与最小收尾清单](docs/weekly/2026-11-18.md)
- [第二周入口验证：112 项测试、全新下载、离线、错误缓存拒绝](results/weekend_02/verification.json)、[本轮结果](results/weekend_02/stage_summary.json)
- [原始论文 PDF（15 页，含来源与授权）](papers/README.md)、[中文阅读笔记与原文页码](docs/paper_reading_notes.md)
- [2026-11-14 类别集合敏感性、补丁正文审计与答辩材料](docs/weekly/2026-11-14.md)
- [10 页答辩 PPT](presentations/defense_2026-11-14_v2.pptx)、[逐页讲稿](presentations/speaker_notes.md)
- [相关系数差异的候选解释：成对排除共同零类别](docs/category_policy_analysis.md)
- **[12 条补丁可读性审查已完成（11-28 确认，8+4=12/12）](docs/review_evidence_readability_closure_2026-11-28.md)**；[11 月 14 日补丁正文审计：当时 8 条真实 diff、4 条登录页](docs/review_evidence_audit.md)；11 月 22 日已补齐后四条公开镜像
- **[12-04 更新：A/B 两表均已填 12/12；A 与作者标签一致率 69.4%，B 线下审核与 A 一致 94.4%（非独立盲审）](results/review_evidence/consistency_AB_vs_paper.json)**；[A/B 表说明](review_materials/blind/README.md)、[已仲裁的逐格核验状态](results/dec05/review_summary.json)
- [2026-11-13 周五检查：Figure 4 缺口补齐分析与抽查材料](docs/weekly/2026-11-13.md)
- [2026-11-12 同步核验、文档修正与下一步安排](docs/weekly/2026-11-12.md)
- [完整复现报告：方法、结果、差异、局限与贡献](docs/reproduction_report.md)
- [运行汇总](results/full/stage_summary.json)、[实际环境与源文件摘要](results/full/environment.json)、[输入来源](results/full/source_provenance.json)
- [验证记录：109 项测试、全新下载、离线缓存、各 RQ、类别集合与审核表入口](results/full/verification.json)
- [三次运行统计](results/full/tables/repeated_run_statistics.csv)、[17 张图清单](results/full/figure_manifest.json)
- [方法附录：修复规模口径敏感性、Figure 4 缺口补齐分析与 Overall 待确认问题](docs/methods_appendix.md)
- [新增：Figures 2/3 分箱约定敏感性分析（逐柱对比与汇总）](results/repair_size/tables/convention_comparison.csv)
- [新增：Figure 4(c)/(d) 缺口补齐分析与修复规模异常证据清单](results/gap_analysis/tables/gap_analysis_summary.json)
- [前一阶段 RQ1 周报](docs/weekly/2026-11-06.md)、[提交人信息](SUBMISSION.json)

## 核心结果

| 研究问题 | 论文对象 | 比较数 | 吻合 | 不吻合 | 未确认 | 明细 |
|---|---|---:|---:|---:|---:|---|
| RQ1：五维分类分布 | Table II | 114 | 114 | 0 | 0 | [CSV](results/full/tables/table_ii.csv) |
| RQ2：三组联合分布 | Tables III–V | 438 | 438 | 0 | 0 | [CSV](results/full/tables/joint_comparison.csv) |
| RQ3：跨系统相关性 | Figure 4(a–c) | 9 | 8 | 1 | 0 | [CSV](results/full/tables/similarity_comparison.csv) |
| **合计** | **552 个表格值 + 9 个独立系数** | **561** | **560** | **1** | **0** | |

CSV 保留论文值、计算值、差值、`match` / `mismatch` / `unconfirmed` 状态和具体出处。吻合按论文两位小数比较；表格最大绝对差为 0.00 个百分点，相关系数另保留完整精度。

**唯一核心差异：** Android–HarmonyOS 的触发场景 Spearman 相关系数重算为 **0.6126374746329801**，而[论文 Figure 4(c)](https://arxiv.org/html/2608.20643v1/heatmap-c.png)为 **0.38**。输入向量、并列平均秩和结果均保存在[相似度汇总](results/full/tables/similarity_summary.json)，没有改动算法来追求吻合。差异原因仍需作者的实际计算输入或脚本确认。

**本轮找到相容的候选解释：**对每一系统对排除双方计数都为零的类别后，这一系数变为 **0.3768511731740915 → 0.38**；同一规则使全部九对均按论文显示精度吻合。唯一被排除的是 Android–HarmonyOS 的 `Mul/Loc Dep`（0/0；Linux 为 1）。这是差异出现后开展的探索性分析，尚不能证明作者采用了该规则；原固定全类别核心结果仍保留 **8/9**。详见[完整输入、平均秩、27 项比较及 SciPy 核验](docs/category_policy_analysis.md)。

![Recomputed trigger-scenario correlations](results/full/figures/rq3_trigger_scenario.png)

RQ1 前四维单标签比例合计 100%；代码元素为多标签，每类均除以 500，不要求比例之和为 100%。RQ2 每格也是“该格数量 / 500”，九张联合表均总数 500，双边际与独立单维计数一致。RQ3 使用相同类别顺序对齐计数向量，再计算平均秩的 Pearson 相关，即标准 Spearman。

## 新增分析：Figures 2/3 分箱约定敏感性

论文 Figure 2/3 每根柱子都印有精确百分比，但未说明边界归属、177 条零函数记录怎么放、7 条 `10+`/`20+`/`30+` 删失记录怎么归箱。柱标签已事先转写为独立基准（[figure_baselines.json](reference/figure_baselines.json)）；`scripts/run_repair_size.py` 读取该基准，对每种显式约定重算并逐柱对比（102 项，标注为本项目新增分析，**不计入** 561 项核心对比）：

**在已测试候选中，左闭右开口径（末箱含最终上界）配合零值计入首箱、删失记录按下界归箱，得到三个序列共 39/39 吻合。** 这是与图表相容的处理，尚不能证明作者采用了该脚本或精确取值。HarmonyOS `10-50` 箱 14 条中有 7 条删失；将它们改为未归属只改变 1/12 个函数数柱值。论文正文把 Figure 3 集中区间描述为 1–3，但该口径重算为 73.6% / 52.6% / 80.6%，与柱标签 67.0% / 75.8% / 74.4% 全部不符。已测试的右闭合实现也不能匹配：例如 Android 修改行数 `0-10` 箱论文为 34.0%，右闭合重算为 37.2%。详见[方法附录](docs/methods_appendix.md)。

```powershell
# 复算敏感性分析（三次运行语义摘要一致；--no-plots 可跳过绘图）。
py -3.13 scripts/run_repair_size.py
```

输出到 `results/repair_size/`：逐柱对比 `tables/convention_comparison.csv`（含逐行论文出处）、各约定吻合汇总 `tables/config_match_summary.csv`、机器可读结果 `tables/repair_size_sensitivity.json`、数据校验与环境记录 `data_validation.json` / `environment.json`，以及 11 张对比图（8 张单约定重算图 + 3 张“论文基准 vs 两种约定”对比图）。

## 新增分析：Figure 4 差异与修复规模证据补齐

**以下全部是本项目新增的探索性分析，不是经验证的论文复现，不计入 561 项核心对比，也不改变任何作者原值。**

```powershell
py -3.13 scripts/run_gap_analysis.py
```

- **Figure 4(c)**：原有 **144 个口径**仅比较完整类别与“三系统全为零才排除”的类别集，Android–HarmonyOS 触发场景所得值与 0.38 的最小差为 0.2326。它们**未覆盖成对排除共同零类别**，不能据此排除所有常见口径。本轮补做三种类别规则的 27 项比较，成对排除规则为 9/9 吻合；作者实际方法仍待确认。
- **Figure 4(d)**：把未定义的 Overall 输入显式枚举为 **42 个候选**（6 种拼接向量 × 2 系数 + 2 种逐维聚合），与原图 `-0.11 / 0.05 / -0.04` 相比最好的三对平均绝对差仍有 **0.0930**。**没有任何候选能复现**，逐行状态保持 `unconfirmed_candidate`，需作者确认输入向量、拼接方式、权重与系统对标注。
- **Figures 2/3 证据**：已有 177 条零函数 + 7 条删失记录共 **184 行**结构化清单。其中 81 条涉及多个文件、10 条改动 ≥50 行、9 条两者兼具；这些数量不能独自解释零值。11 月 14 日固定 12 条样本中有 8 条取得真实 diff、4 条返回登录页；11 月 22 日已从 OpenHarmony GitHub 镜像补齐后四条，累计 12/12 材料可读。新增证据支持 CVE-2023-52756 的零函数计数，并发现 CVE-2024-46740 镜像补丁 1 加 0 删与作者 `line_changes=2` 不一致。原 [Linux/Android 计数疑点](docs/review_evidence_audit.md)与[本轮补证](docs/review_evidence_followup_2026-11-22.md)分别保留；未改作者原值或填写 A/B 人工判断。

产物在 `results/gap_analysis/`：三个 CSV、机器可读汇总与环境/校验记录。详见[方法附录](docs/methods_appendix.md)。

## 本轮新增入口

```powershell
# 类别集合敏感性：三次实际计算，输出 27 项比较与 189 行类别证据。
py -3.13 scripts/run_category_policy.py --runs 3 --offline

# 可选：已有 SciPy 时，独立核对全部系数和平均秩。
py -3.13 scripts/run_category_policy.py --runs 3 --offline --cross-check-scipy

# 联网读取 12 条补丁正文；原始响应仅缓存在 work/，不执行补丁。
py -3.13 scripts/audit_review_evidence.py

# 只读核对四条 HarmonyOS 原 fork 的公开镜像、补丁及父/当前文件。
py -3.13 scripts/check_review_mirrors.py --output-dir work/mirror_recheck

# 生成分离作者答案的待填审核表；已有文件不会被覆盖。
py -3.13 scripts/manage_review.py prepare
py -3.13 scripts/manage_review.py check
```

新审核表在 `review_materials/blind/`，作者标签单独放在 `review_materials/coordinator/`。公开仓库无法技术上保证盲审。**当前状态（12-04）：reviewer A 由郭昊轩独立填完 12/12；reviewer B 由钟以恒（1240008428）线下审核填完 12/12，但 B 的 notes 有两处引用 A 的判断，属线下共同审核、非独立盲审**，A/B 94.4% 一致率不作为两人独立复核证据。两表均保存原始快照与 SHA-256。逐格对照见[consistency_AB_vs_paper.json](results/review_evidence/consistency_AB_vs_paper.json)（A 与作者标签 25/36、B 与作者标签 25/36）。空白或未确认字段不会计为标签一致。内容审计和自动校验都不能替代学生的人工判断。

## 一条命令复现

使用 Python 3.13，无需创建虚拟环境。在仓库根目录执行：

```powershell
py -3.13 scripts/run_stage.py --analysis all --runs 3
```

首次运行下载固定输入并严格校验；随后执行三次实际计算，输出 CSV、JSON、17 张 PNG、环境记录和每次运行日志到 `results/full/`。默认不会重新爬取或标注缺陷。

**绘图依赖：** 本次实际使用 Python 3.13.14、ReportLab 5.1.0、Pillow 12.3.0；Poppler 的 `pdftoppm` 需在 PATH 中。缺少 Python 绘图包时执行 `py -3.13 -m pip install -r requirements.txt`；Poppler 需另行安装。数值计算与单元测试仅使用标准库，可通过 `--no-plots` 跳过绘图。

```powershell
# 无绘图依赖也能验证全部数值，另存到新目录。
py -3.13 scripts/run_stage.py --analysis all --runs 3 --no-plots --output-dir work/counts_only

# 有经过校验的缓存后，离线复跑并保留已提交结果。
py -3.13 scripts/run_stage.py --analysis all --runs 3 --offline --output-dir work/offline_check

# 单独运行某个 RQ（rq1 / rq2 / rq3 均可）。
py -3.13 scripts/run_stage.py --analysis rq2 --runs 3 --offline

# 离线单元测试。
py -3.13 -m unittest discover -s tests -v

# 自动复制源码到临时新目录，对照仓库已保存的结果实际验证全部入口。
# 需联网；保留历史结果，新版本源码差异逐文件记录，输入/基准/数值严格检查。
py -3.13 scripts/verify_reproduction.py --output-dir results/checkpoint_2026-11-22
```

验证在临时新目录中复制当前源码，对照仓库已保存的结果实际运行；参考基准、固定输入摘要、源码快照与全部历史数值均严格比对。新记录保存在独立目录，历史验证文件保持原样。

macOS/Linux 将 `py -3.13` 换为 `python3.13`，通过系统包管理器安装 Poppler。首次下载需要网络；`--offline` 在没有缓存时明确失败。旧 `scripts/setup_venv.sh` 是历史可选辅助脚本，本次不使用。

| 入口 | 默认输出 | 范围 |
|---|---|---|
| `--analysis all` | `results/full/` | RQ1 + RQ2 + RQ3 |
| `--analysis rq1` | `results/rq1/` | 114 项 Table II |
| `--analysis rq2` | `results/rq2/` | 438 项 Tables III–V |
| `--analysis rq3` | `results/rq3/` | 9 个 Figure 4(a–c) 系数 |
| `--stage 1`、无范围参数、旧 `--all` | `results/weekend_01/` | 兼容原来的 18 项系统层次统计 |

**完整分析使用 `--analysis all`。** 旧 `--all` 保留原语义。范围选项不能混用，`--runs` 至少为 3；已有输出目录不可换成其他分析范围，另用 `--output-dir` 保存即可。

## 第二周补充入口（2026-11-18 修复）

11 月 15 日上传的根目录入口现已修复仓库和基准定位，支持从其他工作目录调用，沿用固定输入的严格 SHA-256 校验：

```powershell
py -3.13 run_weekend_02.py
py -3.13 run_weekend_02.py --offline --no-plots --output-dir work/week2_check
```

默认输出 `results/weekend_02/`，连续实际计算三次，覆盖 Table II 的 114 个值及描述性修复规模分布，含 7 张图。`--output-dir` 的相对路径以调用者当前工作目录为准，`--runs` 不得小于 3。核心 RQ1/RQ2/RQ3 仍使用上方 `scripts/run_stage.py --analysis all` 入口。

11 月 22 日新增写入前保护：拒绝源码、核心结果、根目录历史产物、其他分析标识或未标识的非空目录；使用新空目录或本入口自己标识的结果目录即可。

原根目录 `weekend_02/` 保留为历史产物；其输入摘要对应已校验原文件额外增加一个末尾 LF。本轮新结果使用正确固定摘要，114 个 Table II 值与原产物及核心结果全部一致。该入口的修复规模使用自定义分箱，不作 Figures 2/3 精确比较；原图逐柱敏感性分析仍见 `results/repair_size/`。

本轮 [112 项测试及实际运行检查](results/weekend_02/verification.json)通过：含图离线、新目录空缓存联网、外部工作目录离线、错误摘要拒绝。成功场景均进行了三次实际计算。验证由 Codex 自动执行，不能代替另一成员亲自复跑或两人独立标签审核。

## 输入与验证

固定[作者数据](https://raw.githubusercontent.com/zuohongyao/zuohongyao.github.io/832d536f5d381d428a887e59ceeacc90a40e3b7e/index.html)：

- Commit：`832d536f5d381d428a887e59ceeacc90a40e3b7e`。
- CRLF/CR 统一为 LF 后：766,561 字节。
- SHA-256：`3794ff8c39e975ff457f264cb863f6e191297614dc0273f04c09ac654962eed5`。

早期摘要错误来自额外补入末尾换行，本项目已更正为固定源文件的真实摘要并保持严格校验。缓存损坏时先保留备份，再移走旧缓存重新下载；不要修改原始字节来凑摘要。

11 月 14 日的 109 项测试全部通过，覆盖输入摘要、重复 ID、未知标签、多标签分母、联合表边际、平均秩、参考数组缺项、分箱边界、类别集合、补丁登录页假阳性及人工表保护等，日志见[当时验证记录](results/full/verification.json)。11 月 18 日为 [112 项测试](results/weekend_02/verification.json)；11 月 22 日新增输出保护、验证快照、补丁身份与贡献提取回归，最新数量和完整日志见[本次记录](results/checkpoint_2026-11-22/verification.json)。统一验证保留六种核心场景及类别集合分析，每种三次，并检查空白 A/B 表待审核状态；新增第二周首次下载、外部目录离线三次计算和错误缓存拒绝。原全量三次运行的 561 项统计标准差均为零。这验证执行稳定性，不代表原始标注正确或真人独立复跑已完成。

`data/` 原始缓存、派生数据与旧模板不提交 Git；本轮公开的空白 A/B 材料在 `review_materials/`。原数据异常保留在[数据审计记录](results/full/data_validation.json)中，不为匹配论文静默修正。旧 `results/rq1/` 和 `results/weekend_01/` 保留阶段历史，**本次核心证据以 `results/full/` 为准**。

## 文件与复现边界

- `src/osdefects/`：读取、校验、五维统计、联合分布、Spearman、修复规模敏感性分析、Figure 4 缺口探索、绘图和日志。
- `reference/`：独立整理的论文基准与来源，不由重算结果反填；`figure_baselines.json` 为 Figure 2/3 柱标签的逐项转写，Figure 4(d) 原图值在 `similarity_baselines.json` 的 `excluded.overall`。
- `tests/`、`scripts/verify_reproduction.py`：单元测试与新目录复跑。
- `results/full/`：核心结果与验证；`results/repair_size/`：分箱敏感性；`results/gap_analysis/`：旧候选与异常清单；`results/category_policy/`：三类规则比较；`results/review_evidence/`：正文审计；`results/human_review/`：人工填写状态。
- `presentations/`：10 页可编辑 PPT、逐页讲稿与制作说明。
- `results/checkpoint_2026-11-22/`：当前版本统一验证；`results/review_evidence_followup/`：四条镜像补证；`results/contributions/1230037310/`：固定基线的个人历史提交清单。
- `docs/`：报告、差异与方法附录；`docs/contributions/` 与 `output/pdf/`：个人详细进度报告及打印版。

个人报告以英文版为优先检查入口，标题、作者栏和每页页脚均标明 **Zhong Junhan (1230037310)**。执行 `py -3.13 scripts/build_progress_report.py --language en` 可从英文 Markdown 重建英文 PDF；不带语言参数时仍生成中文存档版。英文版引用 11 月 22 日已通过的计算验证，本次翻译与排版不另计实验或人工审核。

**代码与文档交付范围（本次已完成）**：核心统计、新增分析、证据可读性与数值审计均已入库并通过验证。答辩材料包含 **14 页最终版 PPT**（11-27）与 10 页历史版（11-14）；最终版 17 项数值断言已核对通过，12 条补丁证据可读（8+4=12/12）。四条 Gitee 原地址仍需登录，公开镜像补证已完成，其中一条保留原短 SHA 的身份限制。

**真人任务边界（成员线下完成，不属代码交付，当前状态如实列示）**：

- **作者方法确认**：Figures 2/3 的分箱脚本、Figure 4(c) 是否按系统对排除共同零类别、Figure 4(d) 的 Overall 定义与系统对标注。[询问草稿](docs/author_questions.md)已备好但未发送，作者未确认前所有候选解释维持"项目新增分析"身份。
- **双人标签抽查**：12 条固定样本 A/B 两表均填 12/12（含原始快照与 SHA-256）。A 由郭昊轩独立填写；B 由钟以恒线下审核，notes 两处引用 A，属**线下共同审核、非独立盲审**。A/B 一致率 94.4%、A 与作者标签 69.4%、B 与作者标签 69.4%；11 处与作者标签的分歧已由两人线下逐格仲裁并确认（去重 12 格：9 处采审核者标签、3 处采作者标签），最终裁定见[仲裁记录](review_materials/arbitration_draft_2026-12-04.md)，本地 `rq123_label_review.csv`（[仓库可复核的逐格裁定](results/dec05/review_cells.csv)） 状态为 `adjudicated`。
- **异常记录核实**：184 条零函数/删失记录的结构化证据清单已导出，逐条查阅公开补丁的人工核实尚未开始。
- **独立复跑与演练**：需真实成员按 README 独立复跑并完成答辩演练；自动验证不替代人工操作。

这些任务由成员本人完成，仓库只提供材料与状态记录；AI 预填判断或把材料生成记作人工复核均不被允许。

结论是**作者发布标签的核心统计得到重算检验；一项相关系数差异可由类别集合选择解释，但作者实际方法尚待确认**。Linux 是 Launchpad/Ubuntu 生态样本，不是纯内核样本；不同来源的比例不能直接用于系统质量排名。

源数据与标签归原作者，上游材料遵循原作者授权声明。提交人信息见 [SUBMISSION.json](SUBMISSION.json)。Codex 协助实现、计算、基准核对与文档，实际人工检查和个人贡献应据实记录。
