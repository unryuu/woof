---

# WOOF — Wrap-Once Open-source Friction-handle

一种自适应的狗绳手柄结构,通过双层绳—绳摩擦实现握感自锁。

![cover](docs/diagrams/cover.svg)

## 起源故事

我家狗咬断了一根 P 绳。

剩下半截扔了可惜,顺手把原本的颈圈端套到狗脖子上(直径意外合适),手柄那头自己改了改 —— 把废绳上原本的两个金属件(一个 B 字双孔环、一个 O 字环)凑到一起,绳子绕来绕去穿了几遍,准备凑合用。

第一次遛狗时手感不对劲:**它会自己贴上来,然后停下**。

我开始没反应过来,以为是巧合。多遛了几天才意识到,这玩意儿在做一件主流狗绳做不到的事 —— "贴合但不过紧"。后来翻了翻攀岩资料,发现原理跟 Prusik 摩擦结同源。但调研下来,这个原理用在狗绳手柄上,似乎确实没人专门做过。

所以就有了这个仓库。原型粗糙,我自己也不太会做产品,第一版就用 CC0 放出来了,谁拿去都行。

---

## 解决的问题

主流狗牵引绳的手柄端通常是两种形态:

1. **固定软圈**:尺寸出厂设定,手大握不进、手小握不稳,受力时压强集中
2. **滑动活套(P 绳式)**:无限收紧,狗一暴冲就勒手

两者都没有"贴合但不过紧"的状态。长时间遛弯时,人手是真正受罪的一端。

## 设计原理

通过三个机制叠加,让手柄自动锁定在"贴合手掌"的位置:

1. **双层包裹**:绳子绕手两圈,接触面积翻倍,单位压强减半
2. **活套主动收紧**:通过金属环让活套可滑动,狗拽时收紧贴合手型
3. **绳—绳摩擦自锁**:当两层绳子互相接触时,绳—绳摩擦系数远高于绳—金属环摩擦系数,活套自动停在贴合位置,无法继续收紧

第三点是关键。这个原理与攀岩中的 Prusik 结同源,但据现有调研,应用于狗绳手柄是新的。

详细原理与受力分析见 [docs/principle.md](docs/principle.md)。

## 与现有方案对比

| 方案 | 受力面积 | 自适应 | 防过紧 |
|---|---|---|---|
| 固定软圈手柄 | 小 | ✗ | ✓ |
| P 绳/Slip Lead 滑动活套 | 小 | ✓ | ✗ |
| Padded Handle Leash | 中 | ✗ | ✓ |
| **本设计** | **大** | **✓** | **✓** |

![三种手柄对比](docs/diagrams/principle.svg)

## 怎么用

![使用步骤](docs/diagrams/usage.svg)

核心动作就两下:**手穿进活套(一层)→ 绳尾再绕手一圈(两层)**。狗拽的时候,两层贴上就锁住了。

## 怎么复刻

四种形态,从原始到工业一字排开:

- **V0 · 被狗咬断的 P 绳现场改造版** —— 这是本项目的起点。如果你家狗也刚好咬断了 P 绳,把废件按 [docs/photos/](docs/photos/) 里的原型对着改:废 P 绳上原本的 B 字双孔环 + O 字环都凑到一起,绳子穿过去绕一绕,意外发现原理在这里就成立了。**不可复制,纪念意义为主。** 见 v0.0.0 The Incident([CHANGELOG.md](CHANGELOG.md))。
- **零五金 DIY 版** —— 一根绳 + 一个攀岩绳结(Alpine Butterfly),5 分钟搞定。见 [docs/diy_no_hardware.md](docs/diy_no_hardware.md)
- **V1 · 8 字两孔五金件** —— 适合"同一根绳子在不同手围之间共用"。见 [design/handle_hardware.py](design/handle_hardware.py)
- **V2 · 三叶草卡扣件**(推荐) —— 三孔对称,绳尾止结直接挂卡扣,两端都被限位。单人长期使用更稳。见 [design/handle_hardware_v2.py](design/handle_hardware_v2.py)

四个版本原理完全相同(双层绳-绳摩擦自锁),差别只在制造形态与初始化便利性。

## 结构示意

V2 三叶草卡扣版(推荐):

![V2 走线示意图](docs/diagrams/structure_v2.svg)

V1 八字两孔版:

![V1 走线示意图](docs/diagrams/structure.svg)

## 仓库内容

- `design/handle_hardware.py` — V1 · 8 字两孔五金件 CadQuery 模型
- `design/handle_hardware_v2.py` — V2 · 三叶草卡扣五金件 CadQuery 模型
- `docs/principle.md` — 原理详解与受力分析
- `docs/diy_no_hardware.md` — 零五金件 DIY 版本(绳结替代)
- `docs/design_tokens.md` — 配色 token 与命名(给设计师朋友看着会心一笑用)
- `docs/diagrams/` — 结构示意图、对比图、封面图、使用步骤图
- `docs/photos/` — 实物原型照片
- `tests/walk_test.feature` — BDD 风格的实地遛狗测试用例
- `CHANGELOG.md` — 版本史(包括 v0.0.0 "The Incident")
- `prior-art.md` — 现有技术调研

## 关键参数(全部可调)

| 参数 | 默认值 | 说明 |
|---|---|---|
| 绳径 | 10 mm | kernmantle 编织绳,可换 8–12mm |
| 绳子总长 | 180 cm | 可截短,小型犬 150cm 也够 |
| 尾段长度 | 25 cm | 五金件到止结距离,可截短 |
| 五金件孔径 | 11 mm | = 绳径 + 1mm |
| V1 两孔圆心距 | 25 mm | 几何关键参数,影响锁定效果 |
| V2 瓣中心距 | 15 mm | 三瓣紧凑,孔比例显眼 |
| 板厚 | 5 mm | |

## 3D 打印参数

V2 三叶草五金件实测打印参数,V1 同理。

| 项 | 推荐 | 备注 |
|---|---|---|
| 材料 | **PETG** | PLA 在 30°C+ 户外可能软化;PETG 户外耐用度更高 |
| 层高 | 0.20mm | 0.16 更细但耗时翻倍,这件没必要 |
| 壁数(perimeters) | **4** | 受力件,壁数比填充重要 |
| 填充 | 40% gyroid | 或直接 100%,材料不多 |
| 支撑 | 不需要 | 板薄,平放即可 |
| 打印方向 | 平放(板面贴热床) | 层间方向与受力垂直,更结实;楔形开口无需支撑 |
| 估计耗时 | Bambu A1 ≈ 30min · Ender 3 ≈ 1.5h | |

**已测打印机**:
- ✅ Bambu Lab A1(PETG, 0.20mm)— 提交者 Hamburg vom Jinghua-Hundgarten(代主人测试)

欢迎在 issue 区贴你的打印机和参数,我合并进这张表。

## 许可

截至 [这次提交](https://github.com/unryuu/woof/tree/30e7ff2fb6f28e5cee392f25918d62a0d3077821) 已按 [CC0 1.0](LICENSE-CC0) 发布的内容仍可自由使用。此后作者新增的受版权保护的原创部分采用 [MITNC-1.1](LICENSE)。

## 状态

早期公开版本,欢迎厂家、设计师、训犬师、攀岩玩家参与改进。Issue 和 PR 都接受。

如果你拿去做了产品 / 改了设计 / 复刻成功了,在 issue 区贴张图,我会很开心。

## Acknowledgments

- **Hamburg vom Jinghua-Hundgarten** ——
  - **V0 测试员**:在 v0.0.0 The Incident 中首次以全身重量验证了"原 P 绳手柄端在反复牙咬载荷下的失效模式",并完成了 V0 的初代田野测试(参见 [docs/photos/](docs/photos/)),包括"散步松、暴冲紧"全过程
  - **初始漏洞发现者**:CVE-2026-WOOF-001 "P-Lead Chewability under Teeth Load"。没有他贡献的咬断动作,本项目不会存在
  - **V2 三叶草版首位 system-under-test 操作员**,见 [tests/walk_test.feature](tests/walk_test.feature)
- 攀岩界自十九世纪以来对 friction hitch 的所有研究 —— 我只是把同一类原理换了个场景。

---
