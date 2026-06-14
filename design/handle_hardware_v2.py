# -*- coding: utf-8 -*-
"""
WOOF - 手柄五金件 V2 (三叶草 + 75° 楔形卡扣)

三瓣对称,瓣间凹弧过渡。开孔那一侧(右瓣)从孔到瓣外沿挖一个 75° 楔形缺口,
等于在两个同心圆(孔 + 瓣外沿)之间切除一块扇形。楔形 4 个尖角用 fillet 倒圆。

依赖:cadquery
运行:py design/handle_hardware_v2.py
"""

import math
import os
import cadquery as cq

# ============== 参数 ==============
# 瓣外圆 / 壁厚 恢复,瓣中心距进一步缩小 -> 三瓣更紧凑,孔比例不变
ROPE_DIAMETER       = 10.0
HOLE_DIAMETER       = 11.0
WALL_THICKNESS      = 4.5     # 恢复
PLATE_THICKNESS     = 5.0
EDGE_FILLET         = 1.0

LOBE_OUTER_RADIUS   = HOLE_DIAMETER / 2 + WALL_THICKNESS   # 10mm (恢复)
LOBE_DISTANCE       = 15.0    # 进一步缩小,三瓣靠得更近
BITE_RADIUS         = 5.0     # 几何受限:LOBE_DIST 缩到 15 时,BITE_R 跟着减小
CENTRAL_BRIDGE_R    = 12.0    # 大于 bite 内沿(r=10),让 bite 切到 bridge 形成凹弧

# BITE_DISTANCE 由相切条件解出: sqrt(L² + B² - LB) = R_l + R_b -> 大根
def _solve_bite_distance(L, R_l, R_b):
    target_sq = (R_l + R_b) ** 2
    disc = L**2 - 4 * (L**2 - target_sq)
    if disc < 0:
        raise ValueError(f"No tangent solution: L={L}, R_l={R_l}, R_b={R_b}")
    return (L + math.sqrt(disc)) / 2

BITE_DISTANCE = _solve_bite_distance(LOBE_DISTANCE, LOBE_OUTER_RADIUS, BITE_RADIUS)

# --- 75° 楔形卡扣 ---
WEDGE_ANGLE_DEG     = 75.0
WEDGE_FILLET        = 0.8     # 楔形深度只有 2.5mm,倒圆半径相应缩小

# ============== 建模 ==============
lobe_angles_deg = [0, 120, 240]
bite_angles_deg = [60, 180, 300]

lobe_positions = [
    (LOBE_DISTANCE * math.cos(math.radians(a)),
     LOBE_DISTANCE * math.sin(math.radians(a)))
    for a in lobe_angles_deg
]
bite_positions = [
    (BITE_DISTANCE * math.cos(math.radians(a)),
     BITE_DISTANCE * math.sin(math.radians(a)))
    for a in bite_angles_deg
]

# 1. 三个瓣圆 + 中心过渡圆
lobes = (
    cq.Workplane("XY")
    .pushPoints(lobe_positions)
    .circle(LOBE_OUTER_RADIUS)
    .extrude(PLATE_THICKNESS)
)
bridge = (
    cq.Workplane("XY")
    .circle(CENTRAL_BRIDGE_R)
    .extrude(PLATE_THICKNESS)
)
plate = lobes.union(bridge)

# 2. 切除圆做凹弧
bites = (
    cq.Workplane("XY")
    .pushPoints(bite_positions)
    .circle(BITE_RADIUS)
    .extrude(PLATE_THICKNESS)
)
plate = plate.cut(bites)

# 3. 钻三个 11mm 孔
plate = (
    plate.faces(">Z").workplane()
    .pushPoints(lobe_positions)
    .hole(HOLE_DIAMETER)
)

# 4. 在 +X 瓣上切 75° 楔形(从孔径到瓣外沿)
hole_r          = HOLE_DIAMETER / 2
lobe_r          = LOBE_OUTER_RADIUS
half_rad        = math.radians(WEDGE_ANGLE_DEG / 2)
cos_h, sin_h    = math.cos(half_rad), math.sin(half_rad)
cx              = LOBE_DISTANCE

# 楔形 4 个顶点(顺时针:A 内上 -> B 外上 -> C 外下 -> D 内下)
A = (cx + hole_r * cos_h,  hole_r * sin_h)
B = (cx + lobe_r * cos_h,  lobe_r * sin_h)
C = (cx + lobe_r * cos_h, -lobe_r * sin_h)
D = (cx + hole_r * cos_h, -hole_r * sin_h)

# 楔形轮廓:两条径向直线 + 外圆弧 + 内圆弧
plate = (
    plate.faces(">Z").workplane()
    .moveTo(*A)
    .lineTo(*B)
    .threePointArc((cx + lobe_r, 0), C)   # 外沿弧(顺着瓣外圆)
    .lineTo(*D)
    .threePointArc((cx + hole_r, 0), A)   # 内沿弧(顺着孔圆)
    .close()
    .cutThruAll()
)

# 5. 楔形 4 个尖角倒圆(板厚中点附近找 vertical edge)
for corner in [A, B, C, D]:
    try:
        plate = (
            plate.edges(
                cq.selectors.NearestToPointSelector(
                    (corner[0], corner[1], PLATE_THICKNESS / 2)
                )
            )
            .fillet(WEDGE_FILLET)
        )
    except Exception:
        pass

# 6. 完整圆孔(孔 1/2)倒角,孔 3 已不是完整圆,跳过
try:
    plate = (
        plate.edges(cq.selectors.RadiusNthSelector(0))
        .fillet(EDGE_FILLET)
    )
except Exception:
    pass


# ============== 导出 ==============
def main():
    out_dir   = os.path.dirname(os.path.abspath(__file__))
    stl_path  = os.path.join(out_dir, "handle_hardware_v2.stl")
    step_path = os.path.join(out_dir, "handle_hardware_v2.step")
    svg_path  = os.path.join(out_dir, "handle_hardware_v2.svg")

    cq.exporters.export(plate, stl_path)
    cq.exporters.export(plate, step_path)
    cq.exporters.export(
        plate, svg_path,
        opt={
            "width": 700, "height": 600,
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
    main()
