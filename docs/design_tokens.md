# Design Tokens

颜色按"用一周后实际长成的样子"来命名,不按 Pantone。

## Palette

| Token              | Hex       | 在哪儿出现             | 为什么这个名字 |
|--------------------|-----------|------------------------|----------------|
| `field-olive`      | `#6A7A3E` | 主绳第一层             | kernmantle 绳在郊外土路上沾一周灰之后的颜色 |
| `field-olive-deep` | `#5A6A30` | 主绳第二层             | 同一根绳子,常年朝下、晒不到太阳的那一侧 |
| `stoneware-gray`   | `#9A9A9A` | 五金件                 | 刻意做不到镜面,接近粗陶釉色 |
| `stopper-black`    | `#1A1A1A` | 止结/绳尾              | Figure-8 反复手撸之后的颜色 |
| `paper-warm-white` | `#FAFAF6` | 所有背景               | 你在厨房桌上画第一版草图时用的笔记本纸 |
| `caution-rust`     | `#C44`    | 警告/失败/勒手提示     | 掌心被勒红的极限色 |
| `go-lichen`        | `#3A7A3A` | 成功/锁定/确认         | 朝北墙根上那块湿苔藓 |
| `paw-tan`          | `#C39A6B` | 狗本人                 | 偏黄系,适配大多数本土小型犬;深色犬可换 `#5A3A1F` |

## Typography

系统字体栈,不引网络字体。这是周六下午开源,不是品牌发布会。

```css
font-family:
  -apple-system,
  "PingFang SC",
  "Microsoft YaHei",
  "Helvetica Neue",
  Helvetica,
  Arial,
  sans-serif;
```

- 标题:700 字重,字距 +2 到 +6
- 正文:400 字重,字距默认
- 数字/参数:tabular-nums,对齐

## Logo / Wordmark

**没有 logo。** Wordmark 就是字母 **WOOF**,粗黑无衬线,字距 +6。

实在要画个图标,推荐**用三股绳子拧成的爪印**形态。**不要注册商标**,这是 CC0。

## 不打算做的

- 配套子色系
- 暗黑模式
- 节日主题
- 任何"系统化"的设计动作

设计 token 的存在感应该到这页为止。继续扩,稀释了名字"WOOF"自带的玩票感。
