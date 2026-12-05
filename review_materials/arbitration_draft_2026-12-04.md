# 分歧仲裁记录（2026-12-04）

**状态：`adjudicated`——郭昊轩（reviewer A）与钟以恒（reviewer B）已于 2026-12-04 线下逐格确认本表全部裁定**，结论已回写 本地 `rq123_label_review.csv`（[仓库可复核的逐格裁定](../results/dec05/review_cells.csv)）（`adjudication` 列末尾附确认记录）。本文件由逐格证据对照起草、经两人确认后作为最终仲裁记录；确认时未推翻任何一格。

## 裁定规则

- **受影响功能**按改动代码所在功能子系统归类，不按缺陷类型归类（内存破坏 ≠ Mem/Res Mng）。
- **触发场景**按实际触发缺陷的条件归类，越界读/写本身是结果不是触发条件。
- **图形 framebuffer 驱动**的 probe/构建层缺陷归 `Dev/Drv`；`Gra/Ren` 保留给渲染/显示逻辑本身。
- 每格独立裁定，不受多数票或作者标签倾向影响；可辩护的落选标签在依据中注明。

## 分歧格裁定（A vs 作者标签 11 处、B vs 作者标签 11 处，去重后 12 个不同格）

| # | bug_id | 维度 | A | B | 作者标签 | 裁定 | 依据 |
|---|---|---|---|---|---|---|---|
| 1 | A-297517712 | 受影响功能 | Com/Adp | Com/Adp | Pro/Tas Sch | **Com/Adp** | diff 仅改 mimeGroup 变更后补发 ACTION_PACKAGE_CHANGED 广播，无任何调度代码；Pro/Tas Sch 无证据 |
| 2 | A-297517712 | 触发场景 | Reg Ope | Reg Ope | Sta Dep | **Reg Ope** | 触发条件是 owner 调用 setMimeGroup 的常规设置操作；Sta Dep 可辩护但较弱，changed 只是分支条件 |
| 3 | A-333681693 | 系统层次 | Application | Application | SystemService | **Application** | 改动在 packages/PackageInstaller 的 UninstallerActivity，属带 UI 的系统应用；SystemService 为基础设施视角，可辩护但不采纳 |
| 4 | A-260230151 | 受影响功能 | Net/Com | Net/Com | Mem/Res Mng | **Net/Com** | 受影响功能是 A2DP 配置通信路径；作者按内存缺陷类型归类，与本维度语义不符（两条蓝牙 OOB 均如此，属系统性口径差异） |
| 5 | A-260230151 | 触发场景 | Sta Dep | Sta Dep | Bor Con | **Sta Dep** | 越界读取决于 union 当前实际成员的调用路径状态；Bor Con 描述的是结果而非触发条件 |
| 6 | A-323850943 | 受影响功能 | Net/Com | Net/Com | Mem/Res Mng | **Net/Com** | 受影响功能是 GATT 通信路径；同 #4 口径差异 |
| 7 | 2063344 | 受影响功能 | Dev/Drv | Gra/Ren | Dev/Drv | **Dev/Drv** | 图形 framebuffer 驱动的 probe/构建层缺陷归 Dev/Drv；B 的 Gra/Ren 可辩护但不采纳 |
| 8 | 2076398 | 触发场景 | Env Dep | Sta Dep | Sta Dep | **Sta Dep** | 根因是 pcap_set_datalink 改写 linktype 后 vlan_offset 内部状态未同步；VLAN 接口只是外部条件（B 与作者标签一致，A 修正） |
| 9 | 2072772 | 系统层次 | Application | Application | Framework | **Application** | gnome-control-center 是桌面设置应用，改动在应用面板代码 |
| 10 | 2072772 | 受影响功能 | Sec/Perm | Sec/Perm | Gra/Ren | **Sec/Perm** | 缺陷影响家长控制过滤与应用列表；Gra/Ren 与 diff 内容（malcontent 条件编译）无对应，疑为作者归类偏差 |
| 11 | CVE-2024-39475 | 受影响功能 | Gra/Ren | Gra/Ren | Dev/Drv | **Dev/Drv** | 与 #7 同一规则：fbdev savage 驱动 probe 路径缺陷归 Dev/Drv（两位审核者均修正） |
| 12 | CVE-2024-46740 | 受影响功能 | Net/Com | Net/Com | Sec/Perm | **Net/Com** | 缺陷在 binder 事务缓冲拷贝的 IPC 通信路径；Sec/Perm 可辩护（binder 亦为安全边界）但本缺陷不在权限检查代码 |

**小结**：12 个分歧格中 9 处裁定采审核者标签（作者标签按缺陷类型归类或证据不足），3 处采作者标签（#7、#8、#11，其中 #11 两位审核者均修正）。逐格证据链接见 [consistency_AB_vs_paper.json](../results/review_evidence/consistency_AB_vs_paper.json) 与两份 reviewer 表。

## 一致格

其余 24 格三方一致（含 2063344/2076398 之外的全部系统层次、CVE-2023-52756 与 CVE-2024-43882 三维全对），仲裁结论直接沿用，无改动。

## 确认流程（已执行）

1. 两人线下逐格过一遍裁定表：郭昊轩、钟以恒于 2026-12-04 完成，未推翻任何一格；
2. 本地 `rq123_label_review.csv`（[仓库可复核的逐格裁定](../results/dec05/review_cells.csv)） 全部 `status` 已由 `adjudication_proposed` 改为 `adjudicated`，`adjudication` 列末尾已追加“两人已确认”与日期；
3. README.md、docs/reproduction_report.md、docs/weekly/2026-12-01.md 的“待仲裁/草案”表述已同步更新为“已仲裁”；
4. 与作者标签一致不等于标签正确，反之亦然——本裁定只是两人复核后的最终标签，不构成对论文 1,500 条标注整体质量的判断。
