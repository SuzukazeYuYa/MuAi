# -*- coding: utf-8 -*-
"""生成 MuAi 库链三枚插件图标（v3：按插件列表 48px 辨识度设计）。

设计语言：
  - 512x512，纯色深青底 #1E4C61，不用渐变、不用光晕（渐变缩到 48px 会糊成一片）
  - 三色：白青 #E9FCFF（面）、亮青 #6FE0F5（线）、琥珀 #FFC24A（点缀）
  - 线宽统一 30（512 坐标），图形撑满，四周留白 16~24px
  - 每枚只保留 2~3 个视觉元素，避免细碎细节
  - 注意：本文件的 ImageDraw 不做 alpha 混合，避免使用半透明填充
用法： python make-icons.py [输出根目录]
"""
import math
import os
import sys

from PIL import Image, ImageDraw

S = 512           # 输出尺寸
K = 4             # 超采样倍率
W = S * K

BG = (30, 76, 97, 255)        # 深青底
WHITE = (233, 252, 255, 255)  # 白青面
CY = (111, 224, 245, 255)     # 亮青线
AM = (255, 194, 74, 255)      # 琥珀
LW = 30                       # 统一线宽（512 坐标）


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
    a = math.radians(ang)
    dx, dy = math.cos(a), math.sin(a)
    px, py = -dy, dx
    b = (tip[0] - dx * size, tip[1] - dy * size)
    p1 = (b[0] + px * size * 0.78, b[1] + py * size * 0.78)
    p2 = (b[0] - px * size * 0.78, b[1] - py * size * 0.78)
    d.polygon([P(*tip), P(*p1), P(*p2)], fill=color)


def arc_arrow(d, c, r, start, end, color=CY, lw=LW, size=48):
    """顺时针画弧（弧带中心在 r-lw/2），起点圆头，end 端加箭头。"""
    d.arc(box(c, r), start, end, fill=color, width=L(lw))
    rc = r - lw / 2
    d.ellipse(box(pt(c, rc, start), lw / 2), fill=color)
    a = math.radians(end)
    tip = (c[0] + rc * math.cos(a), c[1] + rc * math.sin(a))
    ang = math.degrees(math.atan2(math.cos(a), -math.sin(a)))
    head(d, tip, ang, size, color)


def base():
    img = Image.new("RGBA", (W, W), BG)
    # 一圈很窄的亮边，让图标在深色列表里有清晰边界
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([L(2), L(2), L(S - 2), L(S - 2)], outline=(52, 116, 142, 255), width=L(4))
    return img


def person(d, cx, head_cy, r, bottom, color):
    """圆头 + 圆顶直边肩部，底部平切的半身剪影。"""
    hw = r * 2.0
    top = head_cy + r * 0.5
    d.ellipse(box((cx, head_cy), r), fill=color)
    d.ellipse([L(cx - hw), L(top), L(cx + hw), L(top + hw * 1.25)], fill=color)
    d.rectangle([L(cx - hw), L(top + hw * 0.62), L(cx + hw), L(bottom)], fill=color)


def icon_sync():
    """角色配置同步：一个人物剪影 + 环形循环箭头。"""
    img = base()
    d = ImageDraw.Draw(img, "RGBA")

    person(d, 256, 168, 64, 380, WHITE)

    arc_arrow(d, (256, 240), 224, 316, 290, size=44)
    return img


def icon_trade():
    """自动交易：金币 + 两条对流弧箭头。"""
    img = base()
    d = ImageDraw.Draw(img, "RGBA")
    c = (256, 244)

    d.ellipse(box(c, 118), fill=AM)
    d.ellipse(box(c, 74), outline=(203, 144, 44, 255), width=L(24))

    r = 200
    arc_arrow(d, c, r, 200, 340, size=46)
    arc_arrow(d, c, r, 20, 160, size=46)
    return img


def icon_group():
    """世界分组：四个大区节点连成环，中心一个聚焦点。"""
    img = base()
    d = ImageDraw.Draw(img, "RGBA")
    c = (256, 256)
    R = 208
    nr = 34

    d.ellipse(box(c, R), outline=CY, width=L(LW))

    for a in (0, 90, 180, 270):
        p = pt(c, R, a)
        d.ellipse(box(p, nr), fill=WHITE)

    d.ellipse(box(c, 26), fill=AM)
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
        smalls.append(out.resize((48, 48), Image.LANCZOS))
        print(f"{dst}  {os.path.getsize(dst)} bytes")

    # 模拟插件列表：深灰背景上的 48px
    strip = Image.new("RGB", (48 * 3 + 60, 96), (43, 43, 43))
    for i, s in enumerate(smalls):
        strip.paste(s, (15 + i * 63, 24))
    prev = os.path.join(os.environ.get("TEMP", "."), "muai-icon-preview.png")
    strip.save(prev)
    print("preview:", prev)


if __name__ == "__main__":
    main()