# -*- coding: utf-8 -*-
"""生成 MuAi 库链三枚插件图标（v4：按 48px 列表辨识度设计，多色区分）。

设计语言：
  - 512x512，深蓝紫双色竖向渐变底，不用光晕、不用细碎纹理
  - 统一线宽 30（512 坐标），图形撑满，四周留白 16~24px
  - 配色分工：同步=白人物+青环+琥珀箭头 / 交易=琥珀金币+青弧 / 分组=青环+四色节点
  - 注意：ImageDraw 不做 alpha 混合，避免使用半透明填充
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageOps

S = 512
K = 4
W = S * K

BG_TOP = (34, 48, 92)
BG_BOT = (19, 23, 46)
BORDER = (78, 100, 156, 255)

WHITE = (239, 253, 255, 255)
CY = (79, 211, 245, 255)
AM = (255, 194, 74, 255)
AM_D = (176, 116, 30, 255)
PUR = (180, 140, 255, 255)
GRN = (111, 227, 166, 255)
LW = 30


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


def arc_arrow(d, c, r, start, end, color=CY, lw=LW, size=44, head_color=None):
    d.arc(box(c, r), start, end, fill=color, width=L(lw))
    rc = r - lw / 2
    d.ellipse(box(pt(c, rc, start), lw / 2), fill=color)
    a = math.radians(end)
    tip = (c[0] + rc * math.cos(a), c[1] + rc * math.sin(a))
    ang = math.degrees(math.atan2(math.cos(a), -math.sin(a)))
    head(d, tip, ang, size, head_color or color)


def base():
    g = Image.linear_gradient("L").resize((W, W), Image.BICUBIC)
    img = ImageOps.colorize(g, black=BG_TOP, white=BG_BOT).convert("RGBA")
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([L(2), L(2), L(S - 2), L(S - 2)], outline=BORDER, width=L(4))
    return img


def person(d, cx, head_cy, r, bottom, color):
    hw = r * 2.0
    top = head_cy + r * 0.5
    d.ellipse(box((cx, head_cy), r), fill=color)
    d.ellipse([L(cx - hw), L(top), L(cx + hw), L(top + hw * 1.25)], fill=color)
    d.rectangle([L(cx - hw), L(top + hw * 0.62), L(cx + hw), L(bottom)], fill=color)


def icon_sync():
    img = base()
    d = ImageDraw.Draw(img, "RGBA")
    person(d, 256, 168, 64, 380, WHITE)
    arc_arrow(d, (256, 240), 224, 316, 290, color=CY, size=44, head_color=AM)
    return img


def icon_trade():
    img = base()
    d = ImageDraw.Draw(img, "RGBA")
    c = (256, 244)
    d.ellipse(box(c, 118), fill=AM)
    d.ellipse(box(c, 74), outline=AM_D, width=L(24))
    r = 200
    arc_arrow(d, c, r, 200, 340, size=42)
    arc_arrow(d, c, r, 20, 160, size=42)
    return img


def icon_group():
    img = base()
    d = ImageDraw.Draw(img, "RGBA")
    c = (256, 256)
    R = 208
    nr = 34
    d.ellipse(box(c, R), outline=CY, width=L(LW))
    colors = {270: AM, 0: PUR, 90: GRN, 180: WHITE}
    for a, col in colors.items():
        d.ellipse(box(pt(c, R, a), nr), fill=col)
    d.ellipse(box(c, 26), fill=WHITE)
    return img


ICONS = [("DataAysnc", icon_sync), ("AutoTrade", icon_trade), ("WorldGrouping", icon_group)]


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
        print(dst, os.path.getsize(dst), "bytes")
    strip = Image.new("RGB", (48 * 3 + 60, 96), (43, 43, 43))
    for i, s in enumerate(smalls):
        strip.paste(s, (15 + i * 63, 24))
    prev = os.path.join(os.environ.get("TEMP", "."), "muai-icon-preview.png")
    strip.save(prev)
    print("preview:", prev)


if __name__ == "__main__":
    main()