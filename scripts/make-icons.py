# -*- coding: utf-8 -*-
"""生成 MuAi 库链三枚插件图标（统一视觉语言）。

设计语言：
  - 512x512，径向渐变深色底（中心 #142230 -> 边缘 #04070B），中心一层很淡的青色光晕
  - 主色 亮青 #57D7E8，面块 深青 #1E4453，点缀 琥珀 #F0C45A
  - 线宽统一 15（512 坐标），弧端圆头，无外发光、无写实材质、无文字
  - 注意：本文件的 ImageDraw 不做 alpha 混合，所有半透明一律走独立图层 alpha_composite
用法： python make-icons.py [输出根目录]
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageOps

S = 512           # 输出尺寸
K = 4             # 超采样倍率
W = S * K

CY = (110, 230, 245, 255)     # 主青
DARK = (46, 104, 126, 255)    # 深青面块
AM = (255, 200, 72, 255)      # 琥珀
LW = 20                       # 统一线宽（512 坐标）


def P(x, y):
    return (x * K, y * K)


def L(v):
    return max(1, int(round(v * K)))


def box(c, r):
    return [L(c[0] - r), L(c[1] - r), L(c[0] + r), L(c[1] + r)]


def pt(c, r, deg):
    a = math.radians(deg)
    return (c[0] + r * math.cos(a), c[1] + r * math.sin(a))


def head(d, tip, ang, size, color):
    """在 tip 处画一个指向 ang 度（图像坐标）的三角箭头。"""
    a = math.radians(ang)
    dx, dy = math.cos(a), math.sin(a)
    px, py = -dy, dx
    b = (tip[0] - dx * size, tip[1] - dy * size)
    p1 = (b[0] + px * size * 0.72, b[1] + py * size * 0.72)
    p2 = (b[0] - px * size * 0.72, b[1] - py * size * 0.72)
    d.polygon([P(*tip), P(*p1), P(*p2)], fill=color)


def arc_arrow(d, c, r, start, end, color=CY, lw=LW, size=30, round_start=True):
    """顺时针画弧（弧带中心在 r-lw/2），起点圆头，end 端加箭头。"""
    d.arc(box(c, r), start, end, fill=color, width=L(lw))
    rc = r - lw / 2
    if round_start:
        d.ellipse(box(pt(c, rc, start), lw / 2), fill=color)
    a = math.radians(end)
    tip = (c[0] + rc * math.cos(a), c[1] + rc * math.sin(a))
    ang = math.degrees(math.atan2(math.cos(a), -math.sin(a)))
    head(d, tip, ang, size, color)


def base():
    # 底色整体上提一档，避免小尺寸下糊成一块黑
    grad = Image.radial_gradient("L").resize((W, W), Image.BICUBIC)
    grad = grad.point(lambda v: min(255, int(255 * (v / 255) ** 0.55)))
    img = ImageOps.colorize(grad, black=(36, 74, 96), white=(12, 26, 38)).convert("RGBA")

    glow = Image.radial_gradient("L").resize((W, W), Image.BICUBIC)
    glow = glow.point(lambda v: max(0, int(52 * (1 - min(1.0, v / 150.0)) ** 2)))
    tint = Image.new("RGBA", (W, W), (110, 230, 245, 255))
    tint.putalpha(glow)
    return Image.alpha_composite(img, tint)


def person(d, cx, head_cy, r, bottom, color):
    """圆头 + 圆顶直边肩部，底部平切的半身剪影。"""
    hw = r * 2.1
    top = head_cy + r * 0.55
    d.ellipse(box((cx, head_cy), r), fill=color)
    d.ellipse([L(cx - hw), L(top), L(cx + hw), L(top + hw * 1.35)], fill=color)
    d.rectangle([L(cx - hw), L(top + hw * 0.675), L(cx + hw), L(bottom)], fill=color)


def icon_sync():
    """角色配置同步：两个人物剪影 + 环形循环箭头。"""
    img = base()
    d = ImageDraw.Draw(img, "RGBA")

    person(d, 300, 196, 34, 306, (66, 140, 165, 255))   # 后
    person(d, 200, 228, 38, 352, CY)                      # 前

    arc_arrow(d, (256, 248), 202, 312, 298, size=34)
    return img


def icon_trade():
    """自动交易：金币 + 两条对流弧箭头。"""
    img = base()
    d = ImageDraw.Draw(img, "RGBA")
    c = (256, 248)

    d.ellipse(box(c, 100), fill=AM)
    d.ellipse(box(c, 74), outline=(26, 62, 80, 255), width=L(9))

    r = 182
    arc_arrow(d, c, r, 200, 340, size=34)
    arc_arrow(d, c, r, 20, 160, size=34)
    return img


def icon_group():
    """世界分组：四个大区节点围绕中心，连成一体。"""
    img = base()
    d = ImageDraw.Draw(img, "RGBA")
    c = (256, 256)
    R = 180

    # 四根辐条（细，暗青）
    spokes = (86, 176, 198, 255)
    for a in (0, 90, 180, 270):
        d.line([P(*c), P(*pt(c, R, a))], fill=spokes, width=L(12))

    # 外环
    d.ellipse(box(c, R), outline=CY, width=L(LW))

    # 四个节点
    for a in (0, 90, 180, 270):
        p = pt(c, R, a)
        d.ellipse(box(p, 38), fill=DARK)
        d.ellipse(box(p, 38), outline=CY, width=L(LW))

    # 中心
    d.ellipse(box(c, 24), fill=AM)
    return img


ICONS = [
    ("DataAysnc", icon_sync),
    ("AutoTrade", icon_trade),
    ("WorldGrouping", icon_group),
]


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    assets = os.path.join(root, "assets")
    smalls = []
    for name, fn in ICONS:
        big = fn()
        out = big.convert("RGB").resize((S, S), Image.LANCZOS)
        dst = os.path.join(assets, name, "icon.png")
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        out.save(dst, "PNG", optimize=True)
        smalls.append(out.resize((64, 64), Image.LANCZOS))
        print(f"{dst}  {os.path.getsize(dst)} bytes")

    strip = Image.new("RGB", (64 * 3 + 40, 104), (10, 16, 24))
    for i, s in enumerate(smalls):
        strip.paste(s, (10 + i * 68, 20))
    prev = os.path.join(os.environ.get("TEMP", "."), "muai-icon-preview.png")
    strip.save(prev)
    print("preview:", prev)


if __name__ == "__main__":
    main()