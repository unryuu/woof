---
project: WOOF
status: 已完成
updated: 2026-06-14
push_ready: true
pushed: 2026-06-14 https://github.com/mayunlong1994/woof
account: 个人
blocker:
---

## 目标

开源一个"自适应狗绳手柄"参考设计（玩票性质，原版 CC0，后续新增原创内容 MITNC-1.1）。核心机制是双层绳的"绳—绳摩擦自锁"（原理同攀岩 prusik/klemheist 摩擦结）：散步时松弛，狗前冲时两层绳互相挤压被动锁定，同时双层包裹分担手心压强。起源是用户家狗"汉堡"咬断的一根 P 绳被反过来改造而成。

## 现状

仓库内容完整，处于"可上传 GitHub"的待发布状态，全部产物已落盘核对：

- 根目录：`README.md`（起源故事 + V0/V1/V2 复刻指南 + 3D打印参数）、`LICENSE`（新增内容 MITNC-1.1）、`LICENSE-CC0`（原版 CC0）、`CHANGELOG.md`（伪装成版本史的起源故事）、`prior-art.md`（现有技术调研）、`.gitignore`（含彩蛋）
- `design/`：V1 八字哑铃形 + V2 三叶草形（推荐版），各含 `.py/.stl/.step/.svg` 四件套，CadQuery 已实际跑出 STL/STEP（V1 ~3.1MB、V2 ~2.2MB）
- `docs/`：`principle.md`（Capstan 受力分析）、`diy_no_hardware.md`（零五金版）、`design_tokens.md`；`diagrams/`（cover/principle/structure/structure_v2/usage 共 5 张 SVG）；`photos/`（6 张实物原型照片，微信已清空 GPS/设备/时间元数据）
- `tests/walk_test.feature`：Gherkin BDD 测试用例（程序员向梗）

末轮已补齐 LICENSE、修掉 README 与 V2 对不上的旧数字、填好 CHANGELOG 日期、去掉 cover.svg 的 `<your-handle>` 占位符。无半成品、无残留占位符。

## 待办

- [x] `git init` + 首次 commit（91ba9f2）+ 推送到 https://github.com/mayunlong1994/woof（main 分支）
- [x] 填 GitHub 用户名、建仓库（mayunlong1994/woof）
- [x] `design/` 下 *.stl/*.step 构建产物已随仓库提交（免装 CadQuery 直接打印）
- [ ] （可选，非阻塞）README 里把 V2 明确标为"推荐默认"（V2 实测更稳）

## 备注

- 本次只新增本 STATUS.md，未改动/删除目录内任何已有文件。
- 盘上核对与上一轮盘点报告完全一致，报告位置：`E:\Claude\agents\history_digest\_reports\E--Claude-WOOF.full.md`（此前无独立进度文档，已将其内容吸收进本文件）。
- 两条原计划延伸线被用户主动砍掉，不计入完工度：GPT image2 演示图（效果不理想）、小红书发文（不发了）。
- 默认公开推送（公开参考设计，无敏感内容）。`push_ready: true` 指内容已够格，git/push 由用户定夺。
