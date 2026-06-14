# -*- coding: utf-8 -*-
"""
WOOF - 手柄五金件 (8 字哑铃形单件)

将原型里的 B 字环 + O 字环合并为单件:
- 孔 1 = 锚点:绳子穿过后在背面打止结(或永久压制),受力侧不能滑动
- 孔 2 = 滑动:绳子自由端穿过,带止结防脱
- 两孔挨近,保证活套两股出来后贴合平行 -> 触发绳-绳摩擦自锁

所有参数都在文件顶部,**可截短/自由修改**。

依赖:cadquery (pip install cadquery)
运行:py design/handle_hardware.py
输出:handle_hardware.stl + handle_hardware.step (同目录下)
"""

import os
import cadquery as cq

# =========================
# 参数(可截短/调整)
# =========================
ROPE_DIAMETER     = 10.0   # 绳径 mm (默认 10mm kernmantle 绳)
HOLE_DIAMETER     = 11.0   # 孔径 mm (绳径 + 1mm 滑动顺畅,卡不死)
HOLE_SPACING      = 25.0   # 两孔圆心距 mm (保证两层绳出来贴合平行)
WALL_THICKNESS    = 4.5    # 孔外圈壁厚 mm (受力部位,不能太薄)
PLATE_THICKNESS   = 5.0    # 板厚 mm (横向硬度,握感)
EDGE_FILLET       = 1.2    # 顶/底面边缘圆角 mm (防止磨绳和割手)

# =========================
# 派生尺寸
# =========================
ring_outer_r = HOLE_DIAMETER / 2 + WALL_THICKNESS  # 单侧外半径
waist_h      = ring_outer_r * 1.35                 # 中段腰高(略窄于圆,形成 8 字感)

# =========================
# 建模
# =========================
# 1. 两个圆 + 中间矩形,先做成 2D 轮廓再拉伸
left_ring = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(ring_outer_r)
    .extrude(PLATE_THICKNESS)
)

right_ring = (
    cq.Workplane("XY")
    .center(HOLE_SPACING, 0)
    .circle(ring_outer_r)
    .extrude(PLATE_THICKNESS)
)

bridge = (
    cq.Workplane("XY")
    .center(HOLE_SPACING / 2, 0)
    .rect(HOLE_SPACING, waist_h)
    .extrude(PLATE_THICKNESS)
)

plate = left_ring.union(right_ring).union(bridge)

# 2. 钻两个孔
plate = (
    plate.faces(">Z").workplane()
    .pushPoints([(0, 0), (HOLE_SPACING, 0)])
    .hole(HOLE_DIAMETER)
)

# 3. 顶面/底面边缘倒角,防止磨绳和割手
#    只对水平面的边缘倒角,避免内孔与板面交线处出现奇异几何
plate = plate.faces(">Z").edges().fillet(EDGE_FILLET)
plate = plate.faces("<Z").edges().fillet(EDGE_FILLET)


# =========================
# 导出
# =========================
def main():
    out_dir = os.path.dirname(os.path.abspath(__file__))
    stl_path  = os.path.join(out_dir, "handle_hardware.stl")
    step_path = os.path.join(out_dir, "handle_hardware.step")

    svg_path  = os.path.join(out_dir, "handle_hardware.svg")

    cq.exporters.export(plate, stl_path)
    cq.exporters.export(plate, step_path)
    cq.exporters.export(
        plate, svg_path,
        opt={
            "width": 600, "height": 400,
            "marginLeft": 20, "marginTop": 20,
            "showAxes": False,
            "projectionDir": (1, 1, 0.6),
            "strokeWidth": 0.5,
            "strokeColor": (40, 40, 40),
            "hiddenColor": (180, 180, 180),
            "showHidden": True,
        }
    )
    print(f"OK -> {stl_path}")
    print(f"OK -> {step_path}")
    print(f"OK -> {svg_path}")


if __name__ == "__main__":
    # CQ-editor 用户可直接预览 plate,无需运行 main()
    main()
