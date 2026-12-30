import math, os, urllib.request
from PIL import Image, ImageDraw, ImageFilter

S = 512
SHEET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons-source-sheet.png")
BASE = r"D:\Projects\Dalamud\MuAi\assets"
NAMES = ["DataAysnc", "AutoTrade", "WorldGrouping", "PluginManager"]

sheet = Image.open(SHEET).convert("RGB")
W, H = sheet.size
# 母版结构：前三格为原三联母版区域（宽 2660），第四格为 PluginManager 扩展面板
cut = 2660
step = cut / 3.0
tiles = []
for i in range(3):
    box = (int(round(i * step)) + 3, 3, int(round((i + 1) * step)) - 3, H - 3)
    tiles.append(sheet.crop(box).resize((S, S), Image.LANCZOS))
tiles.append(sheet.crop((cut + 3, 3, W - 3, H - 3)).resize((S, S), Image.LANCZOS))

def fix_sync_arrow(im):
    """把左格悬空的琥珀三角替换为贴合圆环、沿切线方向的箭头"""
    cx, cy, Rmid = 254.5, 255.5, 158.5
    px = im.load()
    mask = Image.new("L", (S, S), 0)
    mp = mask.load()
    for y in range(S):
        for x in range(S):
            r, g, b = px[x, y][:3]
            if r > 170 and 90 < g < 220 and b < 140:
                mp[x, y] = 255
    mask = mask.filter(ImageFilter.MaxFilter(19))
    cur = im
    for _ in range(45):
        cur = Image.composite(cur.filter(ImageFilter.GaussianBlur(9)), cur, mask)

    a = math.radians(328.0)
    bx, by = cx + Rmid * math.cos(a), cy + Rmid * math.sin(a)
    tx, ty = -math.sin(a), math.cos(a)
    nx, ny = math.cos(a), math.sin(a)
    L, Wd, back = 50.0, 26.0, 16.0
    bx -= tx * back
    by -= ty * back
    tip = (bx + tx * L, by + ty * L)
    p1 = (bx + nx * Wd, by + ny * Wd)
    p2 = (bx - nx * Wd, by - ny * Wd)

    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(glow).polygon([tip, p1, p2], fill=(255, 150, 40, 210))
    cur = Image.alpha_composite(cur, glow.filter(ImageFilter.GaussianBlur(10)))
    head = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(head).polygon([tip, p1, p2], fill=(248, 168, 62, 255), outline=(255, 205, 120, 255), width=3)
    return Image.alpha_composite(cur, head)

out = [fix_sync_arrow(tiles[0].convert("RGBA")).convert("RGB"), tiles[1], tiles[2], tiles[3]]
for n, im in zip(NAMES, out):
    d = os.path.join(BASE, n)
    os.makedirs(d, exist_ok=True)
    im.save(os.path.join(d, "icon.png"))
    print(n, os.path.getsize(os.path.join(d, "icon.png")))

tmp = os.environ["TEMP"]
pre = Image.new("RGB", (S * 4 + 40, S), (36, 36, 36))
for i, im in enumerate(out):
    pre.paste(im, (8 + i * 520, 0))
pre.save(os.path.join(tmp, "muai-icons-512.png"))
sheet2 = Image.new("RGB", (4 * 56 + 8, 56), (43, 43, 43))
for i, im in enumerate(out):
    sheet2.paste(im.resize((48, 48), Image.LANCZOS), (4 + i * 56, 4))
sheet2.resize((sheet2.width * 4, sheet2.height * 4), Image.NEAREST).save(os.path.join(tmp, "muai-icon-preview.png"))
print("done")
