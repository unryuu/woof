# Changelog

本文件记录本项目的所有显著变化。

格式松散参考 [Keep a Changelog](https://keepachangelog.com/),
版本号松散参考 [Semantic Versioning](https://semver.org/) —— 给一个实物加 semver 纯属恶趣味。

提交前缀沿用 Conventional Commits:`feat` `fix` `chore` `BREAKING CHANGE`。

---

## [1.1.0] — 2026-05-15

### Added
- `design/handle_hardware_v2.py`:三叶草形态(三瓣对称 + 开口卡扣孔)
- `tests/walk_test.feature`:BDD 风格的实地遛狗测试用例
- `docs/design_tokens.md`:配色 token 与命名理由
- `docs/diagrams/usage.svg`:三步上手图
- `CHANGELOG.md`(就是本文件)
- 致谢 Hamburg vom Jinghua-Hundgarten,见 README

### Changed
- 五金件**形态不再矩形**,改为三叶草凹弧过渡。理由:对称美观,挂任意角度都好看
- 推荐绳径从 12mm 调整为 10mm(田野测试反馈:12mm 绕两圈握感太鼓)

### Deprecated
- V1(8 字两孔)未删除,作为"想跨手围共用一根绳"的备选版本保留

---

## [1.0.0] — 2026-05-15

### Added
- 首次公开发布
- `design/handle_hardware.py`:8 字双孔五金件(V1)
- `docs/principle.md`、`prior-art.md`、`docs/diy_no_hardware.md`
- CC0 1.0 公共领域许可

---

## [0.2.0] — 2026-04-26 (内部原型,未公开)

### Added
- 把 v0.1.0 的废件改造成手柄端结构
- 偶然验证了"双层绳-绳摩擦自锁"在手柄端的可行性

### Known Issues
- 自由端在手心容易滑动(两端没有都被限位)→ 1.1.0 中通过三叶草+卡扣解决
- 黑色装饰方块功能不明,经核实纯装饰

---

## [0.1.0] — 2026-04-18

### Fixed
- 不适用。原 P 绳的状态是:断成两截。
- 所有后续版本都从这一版 fork。

---

## [0.0.0] — 2026-04-18 · "The Incident"

### Removed
- Dog teeth from rope (unintended removal of rope from system).

### Reporter
- Hamburg vom Jinghua-Hundgarten

### Severity
- High

### Resolution
- 不修了,改造之。本项目由此而生。
