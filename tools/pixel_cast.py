#!/usr/bin/env python3
"""產生 11 位角色的像素圖。用法：python3 tools/pixel_cast.py

輸出：
  images/pixel/<id>.png       128x128，每格 32x32；列＝下、左、右、上，欄＝走路 4 格
  images/pixel/face/<id>.png  64x64 對話頭像
皆為透明背景。
  draft-pixel-cast.html       預覽頁（圖片已內嵌，可單檔開啟）
"""
import base64
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent.parent / "images" / "pixel"
INK = "#1b1626"
SKIN = ("#f7d3b5", "#dfa283", "#fff0dc")  # 基本、陰影、亮部
WHITE, GOLD = "#f4f3f7", "#efc35a"

# 頭髮三色：H 基本、D 陰影、L 亮部
CAST = {
    "kucha": dict(name="茶哥", hair=("#3b2c2b", "#241a1d", "#5f463f"), eye="#3a2a26", skin=("#efc19c", "#cf9270", "#fbdcc0"),
                  top=("#39423f", "#272d2d", "#505c57"), pants="#2c2f3a", shoe="#6a4a38", sleeve="short", round=True),
    "mama": dict(name="馬馬", hair=("#2a2836", "#16141f", "#565470"), eye="#4a5266",
                 top=("#2a63c9", "#1b4391", "#4f8cea"), pants="#1f4a9e", shoe="#20202c", hand=WHITE, coat=True),
    "gage": dict(name="嘎哥", hair=("#3f6fc4", "#294a8f", "#7fb0ee"), eye="#2f5fae",
                 top=("#f0f0f6", "#c3c6da", "#ffffff"), pants="#f7d3b5", shoe="#e6e2e4", coat=True, long=25),
    "alu": dict(name="阿嚕", hair=("#2b2028", "#17111a", "#6a3f4b"), eye="#7a3b34",
                top=("#33303d", "#201e29", "#4b4759"), pants="#262430", shoe="#15131b", hand="#8f2a33", long=27),
    "zirou": dict(name="紫柔", hair=("#efd277", "#c99d47", "#fff0b0"), eye="#4b9cc4",
                  top=("#2a63c9", "#1b4391", "#4f8cea"), pants="#1f4a9e", shoe="#20202c", coat=True, long=22),
    "ange": dict(name="安哥", hair=("#e2673a", "#b0432a", "#ff9a63"), eye="#3f86c8",
                 top=("#d02b36", "#961c2c", "#ee5355"), pants="#f0dfe4", shoe="#2a2833"),
    "huajiang": dict(name="花醬", hair=("#d9d5ee", "#a9a3cc", "#ffffff"), eye="#3fa58f",
                     top=("#f2f1f8", "#c8c6df", "#ffffff"), pants="#8b87ae", shoe="#6d4b3c", coat=True, skirt="#8f8bb8"),
    # 原型：紫色兜帽、金邊大立領、黑短髮
    "lulu": dict(name="LuLu", hair=("#2a2735", "#15131d", "#524d66"), eye="#5d5a73", hand="#6a429f",
                 top=("#3d365c", "#28233f", "#5a5082"), pants="#2b2642", shoe="#17141f", coat=True),
    "guagua": dict(name="呱呱", hair=("#6b4a35", "#4a3126", "#946a4a"), eye="#4a3a30",
                   top=("#63b35c", "#3f8549", "#93d67f"), pants="#4b587c", shoe="#e8e4dc"),
    "jincheng": dict(name="晉丞", hair=("#d62b30", "#971a2a", "#ff6457"), eye="#8a3a2c",
                     top=("#25324f", "#172038", "#3a4c73"), pants="#1d2740", shoe="#14131b"),
    "afu": dict(name="阿甫", hair=("#33363f", "#1f2129", "#5b616f"), eye="#33506b",
                top=("#7d8798", "#596274", "#a6b0bf"), pants="#2e3442", shoe="#e4e8ee"),
}

# ───────────────────────── 32x32 走路圖 ─────────────────────────
TOP = ["......HHHHHH......", "....HHHHHHHHHH....", "..HHHLLLLHHHHHHH..", ".HHLLLHHHLLHHHHHD.", ".HHHHHHHHHHHHHHHD."]
# 正面瀏海，從 y=8 開始，x=7..24
FRONT = {
    "kucha": [".HHHHHHHHHHHHHHDD.", ".HHDHHDHHDHHDHHDD.", ".HD.HD.HD.HD..HDD.", ".H.............D..", ],
    "mama": [".HHHHHHHHHHHHHHHD.", ".HHHHDHHHHHDHHHDD.", ".HHHD.HHHD.HHHDHD.", ".HHD..HHD...HD.HD.", ".HD....HD......HD.", ".HD............DD.", "..D............D.."],
    "gage": [".HHHHHHHHHHHHHHHD.", ".HHHHHHHHHHHHHHDD.", ".HHDHHDHHDHHDHHDD.", ".HHD..........HDD."] + [".HD............HD."] * 8,
    "alu": [".HHHHHHHHDHHHHHHD.", ".HHHHHHHD.DHHHHDD.", ".HHHHHD....DHHHDD.", ".HHHD........HHDD.", ".HHD..........HDD."] + [".HD............HD."] * 7,
    "zirou": [".HHHHHHLHHHHHHHHD.", ".HHHHHD..DHHHHHDD.", ".HHHD......DHHHDD.", ".HHD........DHHDD.", ".HD..........HHDD."] + [".HD............HD."] * 8,
    "ange": [".HHHHHHHHHHHHHHHD.", ".HHHHHHHHHHHHHHDD.", ".HHDHHHDHHDHHHHDD.", ".HHD.HD..D.DHHDDD.", ".HD..........HHDD."] + [".HD............HD."] * 4,
    "huajiang": [".HHHHHHHDHHHHHHHD.", ".HHHHHHD.DHHHHHDD.", ".HHHHD.....DHHHDD.", ".HHD........DHHDD.", ".HD............HD.", ".HD............HD.", "..D............D.."],
    "lulu": [".HHHHHHHHHHHHHHHD.", ".HHHHDHHHHDHHHHDD.", ".HHHD.HHHD.HHDHDD.", ".HHD..HHD...HDHDD.", ".HD....HD....DHD.", ".HD....D......HD.", "..D............D.."],
    "guagua": [".HHHHHHHHHHHHHHHD.", ".HHHHHDHHHHHDHHDD.", ".HHD.HD..HHD..HDD.", ".HD............DD."],
    "jincheng": [".HHHHHHHHHHHHHHHD.", ".HHHHHHHHHDHHHHDD.", ".HHDHHHHD.HHDHHDD.", ".HD..HHD...HD.HDD.", "..D..HD........D.."],
    "afu": [".HHHHHHHHHHHHHHHD.", ".HHHHHHHHHHHHHDDD.", ".HD..HHHHHHD..HDD.", ".H.............D.."],
}
# 側面（朝右）瀏海，從 y=8 開始
SIDE = {
    "short": [".HHHHHHHHHHHHHHH..", ".HHHHHHHHHDHHHDH..", ".HHHHHHHHD.HHD.D..", ".HHHHHHHD...D.....", ".HHHHHHD..........", ".DHHHHD...........", "..DHHD............", "...DD............."],
    "buzz": [".HHHHHHHHHHHHHHD..", ".HHHHHHHHDHDHDD...", ".HHHHHHD..........", ".DHHHHD...........", "..DHHD............", "...DD............."],
    "straight": [".HHHHHHHHHHHHHHH..", ".HHHHHHHHHHHHHHH..", ".HHHHHHHHDHHDHHD..", ".HHHHHHHHD........", ".HHHHHHHHD........", ".HHHHHHHD.........", ".HHHHHHHD.........", ".HHHHHHHD.........", ".DHHHHHHD.........", ".DHHHHHD.........."],
}


class Px:
    def __init__(s, w, h):
        s.im = Image.new("RGBA", (w, h)); s.d = ImageDraw.Draw(s.im); s.dy = 0; s.dx = 0

    def r(s, x0, y0, x1, y1, c):
        s.d.rectangle((x0 + s.dx, y0 + s.dy, x1 + s.dx, y1 + s.dy), fill=c)

    def p(s, c, *pts):
        for x, y in pts: s.r(x, y, x, y, c)

    def rows(s, rows, x, y, pal):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in pal: s.r(x + i, y + j, x + i, y + j, pal[ch])

    def outline(s):
        a = s.im.getchannel("A").load(); w, h = s.im.size; todo = []
        for y in range(h):
            for x in range(w):
                if not a[x, y] and any(0 <= x + i < w and 0 <= y + j < h and a[x + i, y + j] for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    todo.append((x, y))
        for q in todo: s.im.putpixel(q, (0x1B, 0x16, 0x26, 255))


def sprite(k, view, f):
    """view: down / right / up"""
    s = CAST[k]; g = Px(32, 32); sk, skd, skl = s.get("skin", SKIN); H, D, L = s["hair"]; pal = dict(H=H, D=D, L=L)
    T, TD, TL = s["top"]; hand = s.get("hand", sk); step = {0: 0, 1: 1, 2: 0, 3: -1}[f]
    side, back, front = view == "right", view == "up", view == "down"
    up = 1 if step else 0; long = s.get("long", 0)

    # 長髮與背後配件（在身體後面）
    g.dy = up
    if long and not back:
        if side:
            g.r(8, 12, 13, long, H); g.r(8, 12, 8, long, D); g.r(10, 14, 10, long - 2, L); g.p((0, 0, 0, 0), (8, long), (13, long))
        else:
            g.r(7, 11, 24, long, D); g.r(8, 11, 9, long, H); g.r(22, 11, 23, long - 1, H); g.p((0, 0, 0, 0), (7, long), (24, long))
    if k == "huajiang" and not back:  # 雙馬尾
        if side: g.r(4, 8, 8, 22, H); g.r(4, 10, 4, 21, D); g.r(6, 10, 6, 18, L); g.r(5, 23, 7, 24, D)
        else:
            for a, b, c in ((4, 7, 5), (24, 27, 26)):
                g.r(a, 8, b, 21, H); g.r(a, 18, a, 21, D); g.r(c, 10, c, 17, L); g.r(a + 1, 22, b - 1, 24, D)
    if k == "gage":  # 腰間長刀
        if side:
            g.r(6, 24, 12, 24, "#2a2834"); g.r(4, 25, 8, 25, "#2a2834"); g.r(19, 22, 22, 22, "#2a2834"); g.p(GOLD, (18, 22))

    # 腿
    g.dy = 0; P, S = s["pants"], s["shoe"]
    if side:
        if step:
            a, b = (16, 12) if step > 0 else (15, 13)
            g.r(b, 25, b + 2, 27, P); g.r(b - 1, 28, b + 1, 29, S)
            g.r(a, 25, a + 2, 28, P); g.r(a, 29, a + 3, 29, S)
        else: g.r(13, 25, 17, 28, P); g.r(13, 29, 18, 29, S)
    else:
        for x, lift in ((12, step > 0), (17, step < 0)):
            e = 27 if lift else 28
            g.r(x, 25, x + 2, e, P); g.r(x, e + 1, x + 2, e + 1, S)
            if k == "gage": g.r(x, 27, x + 2, e, S)

    # 身體
    g.dy = up; short = s.get("sleeve") == "short"; bottom = 26 if s.get("coat") else 25
    def arm(x, sw):
        g.r(x, 19, x + 1, 20 if short else 23 + sw, T if x < 16 else TD)
        if short: g.r(x, 21, x + 1, 23 + sw, sk)
        g.r(x, 24 + sw, x + 1, 24 + sw, hand)
    if side:
        g.r(12, 18, 19, bottom, T); g.r(12, 19, 13, bottom, TD)
    else:
        arm(9, step * -1 if step else 0); arm(21, step)
        g.r(11, 18, 20, bottom, T); g.r(19, 19, 20, bottom, TD); g.p(TL, (11, 19), (12, 18))
    if s.get("skirt"): g.r(12 if side else 11, 24, 19 if side else 20, 26, s["skirt"])
    outfit(g, k, view, s)
    if side:
        dx = 2 * step
        g.r(14, 19, 16, 20, T); g.r(14 + dx // 2, 21, 16 + dx // 2, 22, sk if short else T); g.r(14 + dx, 23, 16 + dx, 23, sk if short else TD); g.r(14 + dx, 24, 16 + dx, 24, hand)
        g.p(TD, (14, 19), (14, 20))

    # 頭
    if back:
        g.rows(TOP, 7, 3, pal); g.r(8, 8, 23, 15, H); g.r(22, 8, 23, 15, D); g.r(9, 16, 22, 16, D)
        for x in (11, 15, 19): g.r(x, 11, x, 16, D)
        if long:
            g.r(8, 14, 23, long, H); g.r(22, 14, 23, long, D)
            for x in (11, 15, 19): g.r(x, 12, x, long, D)
            g.r(12, 13, 13, long - 4, L); g.p((0, 0, 0, 0), (8, long), (23, long))
        if k == "huajiang":
            for a, b, c in ((4, 7, 5), (24, 27, 26)):
                g.r(a, 8, b, 21, H); g.r(c, 10, c, 17, L); g.r(a + 1, 22, b - 1, 24, D)
    elif side:
        g.r(12, 9, 21, 16, sk); g.r(13, 17, 20, 17, skd); g.p(sk, (22, 14)); rd = s.get("round")
        if rd: g.r(12, 13, 22, 16, sk); g.p(sk, (23, 14)); g.r(12, 17, 21, 17, skd)
        else: g.p((0, 0, 0, 0), (21, 17))
        g.r(18, 12, 19, 14, s["eye"]); g.r(18, 11, 20, 11, INK); g.p(WHITE, (18, 12)); g.p("#ee9d8c", (17, 15)); g.p("#a8504e", (20, 16))
        g.rows(TOP, 7, 3, pal)
        g.rows(SIDE["straight" if long or k in ("ange", "huajiang") else "buzz" if k in ("kucha", "afu") else "short"], 7, 8, pal)
        if long: g.r(8, 15, 12, 20, H); g.r(12, 15, 12, 20, D)
        else: g.p(skd, (14, 13)); g.p(sk, (14, 12), (15, 13)) 
    else:
        g.r(10, 8, 21, 16, sk)
        if s.get("round"): g.r(9, 11, 22, 16, sk); g.r(10, 17, 21, 17, skd); g.r(8, 12, 8, 14, sk); g.r(23, 12, 23, 14, sk); g.p(skd, (22, 16))
        else: g.r(11, 17, 20, 17, skd); g.p(skd, (10, 16), (21, 16)); g.p(sk, (9, 13), (22, 13), (9, 12), (22, 12))
        for x in (12, 18):
            g.r(x, 12, x + 1, 14, s["eye"]); g.r(x, 11, x + 1, 11, INK); g.p(WHITE, (x, 12))
        g.p(INK, (11, 12), (20, 12)); g.p("#ee9d8c", (11, 15), (12, 15), (19, 15), (20, 15)); g.r(15, 16, 16, 16, "#a8504e")
        g.rows(TOP, 7, 3, pal); g.rows(FRONT[k], 7, 8, pal)
    head_extra(g, k, view, s, f)
    g.outline(); post(g, k, view, f)
    return g.im


def outfit(g, k, v, s):
    T, TD, TL = s["top"]; f, sd, b = v == "down", v == "right", v == "up"
    if k in ("mama", "zirou"):
        if f:
            g.r(11, 18, 20, 18, TL); g.r(15, 19, 15, 26, WHITE); g.p(GOLD, (9, 19), (10, 19), (21, 19), (22, 19)); g.r(11, 23, 20, 23, "#16356f"); g.p(GOLD, (15, 23))
            if k == "mama": g.p(GOLD, (11, 20), (12, 21), (13, 21)); g.p("#e0574f", (18, 20)); g.p(GOLD, (19, 20))
            else: g.p("#e0574f", (12, 20), (13, 20)); g.p(GOLD, (12, 21), (13, 21), (18, 20), (19, 21))
        else: g.r(12 if sd else 11, 23, 19 if sd else 20, 23, "#16356f"); g.p(GOLD, *( [(15, 18), (16, 18)] if sd else [(9, 19), (22, 19)]))
    elif k == "gage":
        x0, x1 = (12, 19) if sd else (11, 20)
        g.r(x0, 23, x1, 23, "#2a2834"); g.r(x0, 26, x1, 26, GOLD)
        if f: g.r(14, 18, 17, 21, "#ffffff"); g.p(TD, (14, 20), (16, 21), (15, 19)); g.p(GOLD, (12, 19), (19, 19), (19, 21))
        if f:
            for i in range(9): g.p("#2a2834", (13 + i, 25 - i // 3))
            g.p(GOLD, (16, 24))
    elif k == "alu":
        if f: g.r(14, 18, 17, 20, WHITE); g.r(15, 21, 16, 22, WHITE); g.r(15, 19, 15, 22, "#a5283a"); g.p(GOLD, (19, 20))
    elif k == "ange":
        x0, x1 = (12, 19) if sd else (11, 20)
        g.r(x0, 24, x1, 24, GOLD); g.p("#c08a2c", (x1, 24))
        if f: g.r(15, 18, 16, 18, GOLD); g.r(14, 20, 17, 20, "#ffe3dc"); g.r(14, 22, 17, 22, "#ffe3dc"); g.p(WHITE, (9, 23), (10, 23), (21, 23), (22, 23))
    elif k == "huajiang":
        if f: g.p("#d9566b", (15, 18), (16, 18)); g.r(15, 19, 16, 22, "#77739f"); g.p(GOLD, (13, 20), (18, 20))
    elif k == "lulu":
        x0, x1 = (12, 19) if sd else (11, 20)
        if f:
            g.r(13, 19, 13, 26, "#6a429f"); g.r(18, 19, 18, 26, "#6a429f"); g.r(14, 19, 17, 26, "#2f2a49"); g.r(14, 18, 17, 18, "#211d33")
            g.p("#b98bff", (15, 20), (16, 20)); g.p(GOLD, (15, 19), (16, 19), (15, 21), (16, 21))
            g.p(GOLD, (14, 25), (15, 26), (17, 25), (16, 26))
        g.r(x0, 23, x1, 23, GOLD)
        if not sd: g.p(GOLD, (9, 22), (10, 22), (21, 22), (22, 22))
        if b: g.r(15, 24, 15, 26, "#28233f")
    elif k == "guagua":
        if f: g.r(13, 21, 18, 24, s["top"][2]); g.p(WHITE, (14, 19), (17, 19), (14, 20), (17, 20))
    elif k == "jincheng":
        if f: g.r(13, 18, 18, 20, WHITE); g.r(14, 21, 17, 22, WHITE); g.r(15, 18, 16, 23, "#17151f")
        if sd: g.r(18, 18, 19, 20, WHITE)
    elif k == "afu":
        if f: g.r(15, 18, 15, 25, "#dfe5ec"); g.p("#4fd3e6", (18, 20), (19, 20)); g.r(12, 18, 13, 19, "#a6b0bf"); g.r(18, 18, 19, 19, "#a6b0bf")
        if b: g.r(12, 19, 19, 24, "#3b4252"); g.r(13, 20, 18, 20, "#4fd3e6")
        if sd: g.r(10, 19, 12, 24, "#3b4252"); g.p("#4fd3e6", (10, 21))
    elif k == "kucha":
        if b: g.r(18, 18, 19, 21, "#6b4a86")
        if f: g.p("#d8d8dc", (12, 18), (13, 19), (18, 19), (19, 18)); g.r(13, 20, 18, 23, "#1c1c24"); g.r(14, 19, 15, 19, "#1c1c24"); g.r(15, 21, 16, 22, "#5c8fb5"); g.p("#cfe8f5", (15, 21)); g.p("#d23c3c", (18, 20))
        if sd: g.r(18, 20, 21, 22, "#1c1c24"); g.r(22, 20, 22, 22, "#5c8fb5")


def head_extra(g, k, v, s, f):
    fr, sd, b = v == "down", v == "right", v == "up"; H, D, L = s["hair"]; sk = s.get("skin", SKIN)[0]
    if k in ("kucha",):
        if fr:
            for x in (11, 17): g.r(x, 11, x + 3, 11, "#8a8f9c"); g.p("#8a8f9c", (x, 12), (x, 13), (x, 14), (x + 3, 12), (x + 3, 13), (x + 3, 14)); g.r(x, 15, x + 3, 15, "#8a8f9c")
            g.r(15, 12, 16, 12, "#8a8f9c")
        if sd: g.r(17, 11, 20, 11, "#8a8f9c"); g.r(17, 15, 20, 15, "#8a8f9c"); g.r(17, 12, 17, 14, "#8a8f9c"); g.r(20, 12, 20, 14, "#8a8f9c"); g.r(14, 12, 16, 12, "#8a8f9c")
    if k == "ange":  # 包頭髮飾
        for x in ((7, 21) if not sd else (10,)):
            g.r(x, 5, x + 3, 9, "#2a2630"); g.p(GOLD, (x + 1, 6), (x + 2, 6), (x + 1, 8), (x + 2, 8), (x + 1, 7)); g.p((0, 0, 0, 0), *([(x, 5)] if x < 16 and not sd else [(x + 3, 5)] if not sd else []))
            if not b: g.p("#b77fd0", (x + 1, 10), (x + 1, 11))
    if k == "huajiang":
        if not b:
            if fr:
                g.r(5, 12, 9, 13, sk); g.p(sk, (4, 11), (5, 11), (26, 11), (27, 11)); g.r(22, 12, 26, 13, sk); g.p("#dfa283", (7, 13), (24, 13)); g.p("#d9566b", (8, 15), (23, 15))
            else: g.r(10, 12, 14, 13, sk); g.r(9, 11, 11, 11, sk); g.p("#dfa283", (12, 13)); g.p("#d9566b", (13, 15))
        if not sd: g.p("#d9566b", (7, 8), (24, 8), (7, 9), (24, 9))
        else: g.p("#d9566b", (8, 8), (8, 9))
    if k == "lulu":  # 兜帽（紫色內裡）、金邊大立領
        c, d, l = s["top"]; U = "#6a429f"
        if b:
            g.r(8, 5, 23, 16, c); g.r(10, 3, 21, 4, c); g.r(14, 2, 17, 2, c); g.r(21, 6, 23, 16, d); g.r(15, 5, 15, 16, d); g.r(11, 4, 18, 4, l)
            g.r(5, 16, 26, 16, d); g.r(6, 17, 25, 18, d); g.r(8, 19, 23, 19, d); g.p(GOLD, (5, 17), (6, 18), (7, 18), (8, 19), (9, 19), (22, 19), (23, 19), (24, 18), (25, 18), (26, 17)); g.r(10, 20, 21, 20, GOLD)
        elif fr:
            g.r(10, 3, 21, 5, c); g.r(13, 2, 18, 2, c); g.r(8, 5, 9, 15, c); g.r(22, 5, 23, 15, d); g.r(7, 7, 7, 15, c); g.r(24, 7, 24, 15, d); g.r(12, 3, 17, 3, l)
            g.r(11, 6, 20, 6, U); g.p(U, (10, 7), (21, 7), (9, 8), (22, 8)); g.r(9, 9, 9, 15, U); g.r(22, 9, 22, 15, U)
            for m in (0, 1):  # 立領左右對稱
                q = lambda x, y, w, col: [g.p(col, ((31 - x - i) if m else x + i, y)) for i in range(w)]
                q(4, 15, 3, d); q(5, 16, 5, U); q(7, 17, 4, U); q(9, 18, 3, U); q(4, 16, 1, GOLD); q(5, 17, 2, GOLD); q(7, 18, 2, GOLD); q(9, 19, 2, GOLD); q(11, 20, 2, GOLD); q(11, 19, 2, U)
        else:
            g.r(9, 3, 19, 5, c); g.r(12, 2, 17, 2, c); g.r(7, 5, 13, 16, c); g.r(7, 9, 8, 16, d); g.r(11, 3, 17, 3, l); g.r(15, 6, 20, 6, U); g.r(14, 6, 14, 16, U)
            g.r(5, 16, 13, 16, d); g.r(6, 17, 14, 17, U); g.r(8, 18, 16, 18, U); g.p(GOLD, (5, 17), (6, 18), (7, 18), (8, 19), (9, 19), (10, 19)); g.r(11, 19, 18, 19, GOLD); g.r(17, 18, 20, 18, U)
    if k == "guagua":  # 青蛙帽、OK 繃
        c, d, l = s["top"]
        g.r(9, 4, 22, 6, c); g.r(8, 6, 23, 8, c); g.r(22, 6, 23, 8, d); g.r(10, 3, 21, 3, c); g.r(8, 8, 23, 8, d)
        if b: g.r(8, 7, 23, 12, c); g.r(22, 7, 23, 12, d)
        if sd: g.r(8, 8, 12, 12, c); g.r(16, 1, 19, 4, c); g.r(17, 2, 18, 3, WHITE); g.p(INK, (18, 3))
        else:
            for x in (9, 18):
                g.r(x, 1, x + 4, 4, c)
                if fr: g.r(x + 1, 2, x + 3, 3, WHITE); g.r(x + 2, 3, x + 2, 3, INK)
        if fr: g.r(19, 15, 21, 15, "#f3e3c0"); g.p("#cfae78", (20, 15))
    if k == "jincheng":  # 刺蝟頭、耳環
        for x, y in ((9, 3), (12, 2), (16, 1), (20, 2), (22, 4)): g.r(x, y, x + 1, y + 2, H); g.p(L if x < 17 else D, (x, y + 1))
        if fr: g.p("#ffffff", (22, 14)); g.r(18, 12, 19, 14, sk); g.r(18, 13, 19, 13, INK); g.p(INK, (17, 12), (20, 12)); g.r(15, 16, 17, 16, WHITE)
        if sd: g.p("#ffffff", (14, 15))
    if k == "afu":  # 耳機、方框眼鏡
        g.r(10, 2, 21, 2, "#cfd6df"); g.p("#cfd6df", (9, 3), (22, 3), (8, 4), (23, 4))
        if sd: g.r(10, 10, 13, 14, "#cfd6df"); g.r(11, 11, 12, 13, "#4fd3e6"); g.r(11, 3, 11, 9, "#cfd6df"); g.r(17, 11, 20, 11, INK); g.r(17, 14, 20, 14, INK); g.r(14, 12, 17, 12, INK)
        else: g.r(6, 10, 7, 14, "#cfd6df"); g.r(24, 10, 25, 14, "#8e98a8"); g.p("#4fd3e6", (6, 12), (25, 12)); g.r(7, 5, 7, 9, "#cfd6df"); g.r(24, 5, 24, 9, "#8e98a8")
        if fr: g.r(11, 11, 14, 11, INK); g.r(17, 11, 20, 11, INK); g.r(15, 12, 16, 12, INK); g.p(INK, (11, 12), (11, 13), (14, 12), (14, 13), (17, 12), (17, 13), (20, 12), (20, 13)); g.r(11, 14, 14, 14, INK); g.r(17, 14, 20, 14, INK)


def post(g, k, v, f):
    """描邊後再加的小道具"""
    if k == "afu" and v == "down": g.r(21, 21, 23, 25, INK); g.r(22, 21, 23, 24, "#e3e8ee"); g.p("#4fd3e6", (22, 22))


def sheet(k):
    im = Image.new("RGBA", (128, 128))
    for f in range(4):
        r = sprite(k, "right", f)
        for row, fr in enumerate((sprite(k, "down", f), r.transpose(Image.Transpose.FLIP_LEFT_RIGHT), r, sprite(k, "up", f))):
            im.paste(fr, (f * 32, row * 32))
    return im


# ───────────────────────── 64x64 對話頭像 ─────────────────────────
def mir(pts): return [(63 - x, y) for x, y in pts]


class Face(Px):
    def poly(s, c, *pts, m=False):
        s.d.polygon(pts, fill=c)
        if m: s.d.polygon(mir(pts), fill=c)

    def line(s, c, *pts, m=False):
        s.d.line(pts, fill=c)
        if m: s.d.line(mir(pts), fill=c)

    def bangs(s, hair, tips, top=5, w=0):
        """tips：由左到右的 (谷x, 谷y, 尖x, 尖y)，畫出一束束瀏海"""
        H, D, L = hair
        s.poly(H, (13 - w, 30), (13 - w, 20), (16, 12), (22, 7), (28, top), (36, top), (42, 7), (47, 12), (50 + w, 20), (50 + w, 30), (46, 24), (17, 24))
        for x0, x1, tx, ty in tips:
            s.poly(H, (x0, 18), (x1, 18), (x1, 23), (tx, ty), (x0, 23))
        for x0, x1, tx, ty in tips: s.line(D, (x1 - 1, 20), (x1 - 1, 23), (tx, ty))
        s.line(L, (18, 16), (22, 12), (27, 10)); s.line(L, (18, 17), (23, 13), (28, 11)); s.line(L, (31, 10), (36, 10)); s.line(L, (40, 12), (43, 14))
        s.line(D, (47, 14), (49, 20), (49, 29)); s.line(D, (48, 14), (50, 20), (50, 29))


def strands(g, hair, x0, x1, y0, y1, n=3):
    """長髮髮束"""
    H, D, L = hair
    inner = 14 if x0 < 32 else 49  # 髮束由頭頂輪廓順接下來
    g.poly(H, (inner, y0 - 8), (x1 if x0 < 32 else x0, y0 - 6), (x1, y0 + 6), (x1, y1 - 3), ((x0 + x1) // 2, y1), (x0, y1 - 2), (x0, y0 + 8))
    for i in range(1, n): x = x0 + (x1 - x0) * i // n; g.line(D, (x, y0 + 9), (x, y1 - 3))
    g.line(L, (x0 + 1, y0 + 11), (x0 + 1, y0 + 22))


TIPS = {
    "kucha": [(14, 19, 15, 27), (19, 24, 20, 25), (24, 30, 26, 26), (30, 36, 32, 25), (36, 42, 39, 26), (42, 48, 46, 26)],
    "mama": [(14, 20, 15, 35), (19, 26, 22, 31), (24, 32, 29, 36), (31, 37, 33, 28), (36, 44, 42, 32), (43, 49, 47, 36)],
    "gage": [(14, 20, 16, 29), (19, 25, 21, 27), (24, 30, 27, 28), (29, 35, 32, 27), (34, 40, 37, 28), (39, 45, 42, 27), (44, 49, 47, 29)],
    "alu": [(14, 20, 16, 34), (18, 24, 19, 29), (23, 29, 23, 26), (34, 40, 40, 26), (39, 45, 44, 29), (44, 49, 47, 34)],
    "zirou": [(14, 21, 15, 34), (20, 28, 20, 27), (30, 38, 40, 26), (37, 45, 44, 30), (44, 49, 47, 35)],
    "ange": [(14, 20, 15, 33), (19, 25, 20, 28), (24, 31, 25, 30), (30, 35, 34, 26), (35, 42, 40, 30), (41, 49, 47, 33)],
    "huajiang": [(14, 20, 15, 36), (19, 26, 20, 29), (25, 30, 25, 25), (33, 38, 38, 25), (37, 44, 43, 29), (43, 49, 48, 36)],
    "lulu": [(14, 20, 16, 37), (19, 25, 21, 29), (24, 32, 31, 37), (31, 36, 34, 29), (35, 43, 40, 31), (42, 49, 47, 38)],
    "guagua": [(14, 20, 16, 30), (19, 26, 22, 28), (25, 32, 27, 30), (31, 38, 36, 27), (37, 44, 41, 30), (43, 49, 47, 30)],
    "jincheng": [(14, 20, 14, 34), (18, 25, 23, 31), (24, 31, 29, 35), (30, 36, 34, 28), (35, 43, 42, 31), (42, 49, 48, 33)],
    "afu": [(14, 19, 15, 28), (18, 28, 27, 26), (26, 36, 36, 27), (35, 43, 43, 26), (42, 49, 47, 28)],
}


def face(k):
    s = CAST[k]; g = Face(64, 64); hair = s["hair"]; H, D, L = hair; sk, skd, skl = s.get("skin", SKIN); T, TD, TL = s["top"]
    # 後髮
    if k == "huajiang":
        g.poly(H, (12, 12), (5, 17), (1, 30), (2, 48), (6, 63), (11, 60), (12, 40), (14, 22), m=True)
        g.poly(D, (3, 40), (3, 50), (6, 62), (7, 50), m=True); g.line(L, (6, 20), (4, 30), (5, 42), m=True); g.line(D, (11, 24), (9, 38), (9, 56), m=True)
        g.r(10, 14, 13, 18, "#d9566b"); g.r(50, 14, 53, 18, "#d9566b")
    if k == "lulu":
        g.poly("#28233f", (32, 0), (20, 2), (10, 10), (6, 24), (7, 40), (13, 49), (50, 49), (56, 40), (57, 24), (53, 10), (43, 2))
    elif s.get("long"): g.poly(D, (13, 18), (9, 32), (8, 60), (55, 60), (54, 32), (50, 18), (32, 6))
    elif s.get("round"): g.poly(D, (13, 16), (12, 28), (14, 36), (49, 36), (51, 28), (50, 16), (32, 6))  # 後髮剪短，露出圓臉
    else: g.poly(D, (13, 18), (12, 32), (16, 43), (47, 43), (51, 32), (50, 18), (32, 6))
    if k == "ange": g.poly(D, (12, 20), (12, 44), (17, 49), (46, 49), (51, 44), (51, 20))
    # 脖子、肩膀
    g.r(26, 42, 37, 53, skd)
    g.poly(T, (4, 63), (7, 56), (14, 52), (25, 49), (38, 49), (49, 52), (56, 56), (59, 63)); g.poly(TD, (44, 63), (46, 56), (50, 53), (56, 56), (59, 63)); g.line(TL, (8, 56), (15, 52), (22, 51)); g.line(TD, (14, 58), (14, 63))
    bust(g, k, s)
    # 臉、耳朵
    if k == "huajiang": g.poly(sk, (18, 31), (4, 27), (9, 34), (18, 38), m=True); g.line(skd, (8, 30), (17, 35), m=True); g.r(11, 37, 12, 41, "#d9566b"); g.r(51, 37, 52, 41, "#d9566b")
    elif s.get("round"): g.r(11, 30, 15, 36, sk); g.r(48, 30, 52, 36, sk); g.r(12, 32, 13, 35, skd); g.r(50, 32, 51, 35, skd)
    elif k not in ("gage", "alu", "zirou", "ange", "lulu"): g.r(14, 30, 17, 36, sk); g.r(46, 30, 49, 36, sk); g.r(15, 32, 16, 35, skd); g.r(47, 32, 48, 35, skd)
    if s.get("round"):
        g.poly(skd, (16, 18), (47, 18), (49, 30), (49, 37), (47, 42), (43, 46), (37, 48), (26, 48), (20, 46), (16, 42), (14, 37), (14, 30))
        g.poly(sk, (16, 18), (47, 18), (48, 30), (47, 37), (45, 41), (41, 44), (35, 46), (26, 47), (20, 45), (16, 41), (14, 37), (14, 30))
    else:
        g.poly(sk, (17, 18), (46, 18), (46, 34), (43, 41), (36, 46), (27, 46), (20, 41), (17, 34)); g.line(skd, (46, 30), (46, 34), (43, 41), (36, 46), (30, 46)); g.line(skd, (45, 34), (42, 41), (36, 45))
    g.r(18, 22, 45, 31 if k == "lulu" else 26, skd)  # 瀏海（兜帽）的影子
    # 五官
    eyes(g, k, s, sk)
    g.p(skd, (32, 37), (32, 38), (31, 38))
    if k != "lulu": g.r(20, 38, 23, 39, "#f2a894"); g.r(40, 38, 43, 39, "#f2a894")
    M = "#a24648"
    if k in ("jincheng",): g.r(28, 41, 36, 41, M); g.r(29, 42, 35, 43, WHITE); g.r(30, 44, 34, 44, M); g.p(M, (28, 42), (36, 42))
    elif k == "ange": g.r(29, 41, 34, 41, M); g.r(29, 42, 34, 43, "#d9666a"); g.r(30, 44, 33, 44, M)
    elif k == "guagua": g.p(M, (28, 43), (29, 42), (30, 42), (31, 43), (32, 43), (33, 42), (34, 42), (35, 43))
    elif k in ("mama", "afu", "lulu"): g.r(29, 42, 34, 42, M); g.p(M, (35, 41), (36, 40))
    elif k in ("gage", "huajiang"): g.p(M, (29, 41), (34, 41)); g.r(30, 42, 33, 42, M)
    elif k == "alu": g.r(29, 42, 34, 42, M); g.r(30, 43, 33, 43, "#cf7a74")
    else: g.r(29, 42, 34, 42, M)
    # 前髮
    g.bangs(hair, TIPS[k])
    if s.get("long"):
        e = {"zirou": 58}.get(k, 63)
        strands(g, hair, 9, 17, 24, e); strands(g, (H, D, H), 47, 54, 24, e); g.line(D, (54, 33), (54, e - 4)); g.line(D, (17, 34), (17, e - 4))
    if k == "ange": strands(g, hair, 12, 18, 24, 49, 2); strands(g, (H, D, H), 46, 51, 24, 49, 2)
    if k == "huajiang": strands(g, hair, 14, 17, 26, 46, 1); strands(g, hair, 46, 49, 26, 46, 1)
    face_extra(g, k, s, sk)
    g.outline()
    return g.im


def eyes(g, k, s, sk):
    c = s["eye"]
    for i, x in enumerate((21, 36)):
        if k == "jincheng" and i == 1:  # 眨眼
            g.line(INK, (36, 34), (38, 32), (40, 32), (43, 34)); g.line(INK, (36, 33), (38, 31), (40, 31), (43, 33)); continue
        out = x if i == 0 else x + 6
        g.r(x, 30, x + 6, 36, WHITE); g.r(x + 1, 30, x + 5, 36, c); g.r(x + 2, 32, x + 4, 34, INK); g.r(x + 2, 35, x + 4, 36, shade(c, 1.45))
        g.r(x, 29, x + 6, 30, INK); g.p(INK, (out, 31), (out - 1 if i == 0 else out + 1, 29)); g.r(x + 1, 31, x + 2, 32, "#ffffff"); g.p("#ffffff", (x + 5, 35)); g.r(x + 1, 37, x + 5, 37, "#c98a75")
        if k == "lulu": g.r(*((24, 31, 27, 31) if i == 0 else (36, 31, 39, 31)), INK); g.r(*((26, 32, 27, 32) if i == 0 else (36, 32, 37, 32)), INK)  # 銳利眼神
        if k in ("gage", "alu", "zirou"): g.r(x, 31, x + 6, 31, INK) if k == "alu" else g.p(INK, (out - 1 if i == 0 else out + 1, 28))
    if k == "jincheng": return
    b = s["hair"][1]
    y = {"guagua": (27, 25), "mama": (25, 27), "alu": (26, 27), "zirou": (25, 27), "lulu": (26, 28)}.get(k, (26, 26))
    g.line(b, (20, y[0]), (27, y[1])); g.line(b, (43, y[0]), (36, y[1]))


def shade(c, f):
    return "#" + "".join(f"{min(255, int(int(c[i:i + 2], 16) * f)):02x}" for i in (1, 3, 5))


def bust(g, k, s):
    T, TD, TL = s["top"]; sk, skd, _ = s.get("skin", SKIN)
    if k in ("mama", "zirou"):
        g.poly(TL, (24, 47), (31, 53), (31, 57), (21, 51)); g.poly(T, (39, 47), (32, 53), (32, 57), (42, 51)); g.line(WHITE, (21, 51), (31, 57), (42, 51)); g.r(31, 57, 32, 63, WHITE)
        g.r(24, 52, 25, 53, WHITE); g.r(38, 52, 39, 53, WHITE)
        g.line(GOLD, (6, 57), (13, 53), m=True); g.line(GOLD, (6, 58), (14, 54), m=True)
        if k == "mama": g.line(GOLD, (14, 55), (17, 60), (16, 63)); g.r(40, 59, 42, 60, "#d9574f"); g.r(43, 59, 45, 60, GOLD); g.r(46, 59, 48, 60, "#3fa58f")
        else: g.r(20, 58, 21, 61, "#4fa35c"); g.r(22, 58, 23, 61, GOLD); g.r(24, 58, 25, 61, "#d9574f"); g.p(GOLD, (22, 62), (23, 62), (22, 63), (23, 63)); g.line(GOLD, (49, 55), (45, 60), (46, 63))
    elif k == "gage":
        g.poly("#ffffff", (24, 48), (39, 48), (37, 57), (40, 63), (23, 63), (26, 57)); g.line(TD, (28, 52), (27, 63)); g.line(TD, (32, 51), (32, 63)); g.line(TD, (36, 52), (37, 63)); g.r(26, 50, 37, 51, TD)
        g.p(GOLD, (20, 54), (20, 55), (21, 54), (21, 55), (42, 54), (42, 55), (43, 54), (43, 55)); g.line(GOLD, (22, 57), (21, 63), m=True)
    elif k in ("alu", "jincheng"):
        g.poly(WHITE, (24, 48), (39, 48), (35, 63), (28, 63)); g.poly("#cfcfdb", (24, 48), (31, 53), (27, 56), m=True); g.poly(WHITE, (25, 48), (31, 53), (27, 54), m=True)
        c = "#a5283a" if k == "alu" else "#17151f"
        g.poly(c, (30, 53), (33, 53), (34, 63), (29, 63)); g.line(TL, (23, 49), (27, 63)); g.line(TD, (40, 49), (36, 63))
        if k == "alu": g.r(44, 57, 45, 58, GOLD); g.r(47, 57, 47, 59, "#c9c9d4")
    elif k == "ange":
        g.poly(T, (24, 47), (39, 47), (40, 52), (23, 52)); g.line(GOLD, (23, 48), (31, 52), (40, 48)); 
        for y in (55, 60): g.r(26, y, 37, y, "#ffe3dc"); g.r(25, y - 1, 26, y + 1, "#ffe3dc"); g.r(37, y - 1, 38, y + 1, "#ffe3dc"); g.r(31, y - 1, 32, y + 1, "#ffe3dc")
    elif k == "huajiang":
        g.poly("#ffffff", (24, 48), (31, 54), (24, 58), (20, 51), m=True); g.line(TD, (20, 51), (24, 58), (31, 54), m=True); g.poly("#77739f", (30, 54), (33, 54), (34, 63), (29, 63)); g.line("#c6b26a", (30, 57), (33, 60)); g.r(30, 52, 33, 54, "#d9566b")
    elif k == "lulu":
        U, UL = "#5b3a8c", "#7d55b5"
        g.poly("#2f2a49", (24, 50), (39, 50), (38, 63), (25, 63)); g.r(24, 48, 39, 52, "#211d33"); g.line(TL, (24, 53), (31, 57), (39, 53))
        g.poly(U, (20, 52), (25, 55), (27, 63), (19, 63), m=True)
        g.poly(GOLD, (31, 54), (32, 54), (35, 58), (32, 62), (31, 62), (28, 58)); g.poly("#7a3fe0", (31, 56), (32, 56), (33, 58), (32, 60), (31, 60), (30, 58)); g.p("#d9c2ff", (31, 57))
        g.poly("#17141f", (1, 40), (20, 43), (28, 54), (24, 60), (10, 52), m=True)  # 大立領
        g.poly(GOLD, (4, 42), (20, 44), (26, 54), (23, 58), (11, 51), m=True); g.poly(U, (9, 43), (21, 44), (25, 53), (23, 56), (13, 50), m=True); g.line(UL, (12, 45), (18, 50), (23, 54), m=True)
        g.line(GOLD, (12, 58), (12, 63), m=True)
    elif k == "guagua":
        g.poly(TL, (22, 50), (41, 50), (37, 55), (26, 55)); g.r(27, 54, 27, 61, WHITE); g.r(36, 54, 36, 59, WHITE); g.r(26, 61, 28, 62, WHITE); g.r(35, 59, 37, 60, WHITE)
    elif k == "afu":
        g.poly("#a6b0bf", (22, 48), (31, 54), (30, 58), (19, 52), m=True); g.r(31, 54, 32, 63, "#dfe5ec"); g.r(42, 58, 47, 59, "#4fd3e6"); g.r(15, 58, 15, 63, "#596274")
    elif k == "kucha":
        g.poly("#505c57", (25, 48), (31, 54), (27, 57), (21, 51), m=True); g.line("#d8d8dc", (18, 52), (24, 63)); g.line("#d8d8dc", (45, 52), (40, 63)); g.r(23, 58, 40, 63, "#1c1c24"); g.r(28, 56, 35, 58, "#1c1c24"); g.r(28, 59, 35, 63, "#3b5f80"); g.r(29, 60, 31, 61, "#cfe8f5"); g.r(38, 59, 39, 60, "#d23c3c")


def face_extra(g, k, s, sk):
    H, D, L = s["hair"]; T, TD, TL = s["top"]
    if k in ("kucha", "afu"):
        c = "#8a8f9c" if k == "kucha" else INK
        for x in (19, 34): g.d.rectangle((x, 28, x + 10, 38), outline=c)
        g.r(30, 31, 33, 31, c); g.r(16, 31, 18, 31, c); g.r(45, 31, 47, 31, c)
        for x in (19, 29, 34, 44): 
            if k == "kucha": g.p(sk, (x, 38))
    if k == "mama":  # 遮臉的白手套
        g.poly(WHITE, (42, 63), (41, 54), (44, 48), (52, 47), (57, 52), (57, 63)); 
        for x, y in ((43, 40), (47, 37), (51, 38), (55, 42)): g.r(x, y, x + 2, 52, WHITE); g.line("#c3c6da", (x + 3, y + 2), (x + 3, 50))
        g.poly(WHITE, (42, 58), (37, 53), (37, 50), (39, 49), (43, 52)); g.d.ellipse((45, 52, 53, 60), outline="#c43a48"); g.line("#c43a48", (49, 52), (46, 58), (52, 58), (49, 52)); g.line(INK, (42, 48), (42, 50), (39, 48), (37, 49), (36, 50), (36, 53), (41, 58), (41, 61)); g.line(INK, (42, 48), (42, 40))
        g.r(42, 62, 57, 63, "#1b4391")
    if k == "ange":
        for x in (8, 45):
            g.poly("#2a2630", (x, 9), (x + 3, 6), (x + 8, 6), (x + 11, 9), (x + 11, 17), (x + 8, 20), (x + 3, 20), (x, 17)); g.d.rectangle((x + 3, 9, x + 8, 16), outline=GOLD); g.r(x + 5, 12, x + 6, 13, GOLD)
            g.r(x + 5, 21, x + 5, 27, "#b77fd0"); g.r(x + 4, 27, x + 6, 29, "#b77fd0")
    if k == "lulu":  # 兜帽外緣、紫色內裡
        U = "#5b3a8c"
        g.poly(U, (32, 2), (20, 5), (11, 14), (9, 28), (11, 44), (18, 50), (18, 42), (15, 34), (15, 24), (19, 14), (26, 9), (37, 9), (44, 14), (48, 24), (48, 34), (45, 42), (45, 50), (52, 44), (54, 28), (52, 14), (43, 5))
        g.poly(T, (32, 0), (20, 2), (10, 10), (6, 24), (7, 40), (13, 49), (15, 47), (12, 38), (12, 24), (17, 12), (25, 7), (38, 7), (46, 12), (51, 24), (51, 38), (48, 47), (50, 49), (56, 40), (57, 24), (53, 10), (43, 2))
        g.poly(TD, (43, 2), (53, 10), (57, 24), (56, 40), (50, 49), (48, 47), (51, 38), (51, 24), (46, 12), (40, 7)); g.line(TL, (12, 11), (20, 4), (32, 2)); g.line(TL, (8, 24), (11, 13)); g.line(TD, (32, 1), (33, 7))
    if k == "guagua":
        g.poly(T, (11, 22), (11, 15), (17, 8), (24, 5), (39, 5), (46, 8), (52, 15), (52, 22), (44, 19), (32, 18), (19, 19)); g.line(TD, (11, 22), (19, 19), (32, 18), (44, 19), (52, 22)); g.line(TD, (47, 10), (51, 16), (51, 21)); g.line(TL, (16, 12), (24, 8))
        for x in (14, 38): g.d.ellipse((x, 1, x + 11, 12), fill=T); g.d.ellipse((x + 2, 3, x + 9, 10), fill=WHITE); g.r(x + 5, 6, x + 7, 9, INK); g.p(WHITE, (x + 5, 6))
        g.p(TD, (29, 14), (34, 14)); g.d.rectangle((38, 38, 46, 42), fill="#fbf0d2", outline="#a87c4f"); g.r(41, 39, 43, 41, "#e0bf8c")
    if k == "jincheng":
        for p in (((13, 20), (8, 12), (17, 13)), ((16, 13), (15, 4), (24, 8)), ((23, 9), (25, 1), (33, 7)), ((31, 7), (37, 1), (41, 9)), ((40, 9), (48, 5), (47, 14)), ((46, 13), (55, 14), (50, 22))): g.poly(H, *p)
        g.line(D, (25, 4), (27, 10)); g.line(D, (40, 5), (38, 11)); g.line(D, (47, 7), (44, 13)); g.line(L, (15, 7), (19, 13)); g.p("#ffffff", (48, 37), (48, 36), (48, 38), (47, 37), (49, 37), (48, 35), (48, 39), (46, 37), (50, 37))
    if k == "afu":
        g.d.arc((8, 1, 55, 54), 188, 352, fill="#cfd6df", width=3); g.d.arc((8, 1, 55, 54), 300, 352, fill="#8e98a8", width=3)
        g.r(8, 26, 13, 39, "#cfd6df"); g.r(50, 26, 55, 39, "#8e98a8"); g.r(9, 30, 10, 35, "#4fd3e6"); g.r(53, 30, 54, 35, "#4fd3e6"); g.line("#8e98a8", (11, 39), (14, 45), (22, 45)); g.r(21, 44, 24, 46, INK)


PAGE = """<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>人物像素圖預覽</title><style>
*{box-sizing:border-box}body{margin:0;background:#101c2b;color:#e9edf4;font:16px/1.6 system-ui,"PingFang TC","Noto Sans TC",sans-serif}
main{max-width:1080px;margin:auto;padding:28px 16px 48px}h1{margin:0 0 16px;font-size:1.6rem;color:#f0c96d}
.bar{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:20px}button{min-height:44px;padding:0 16px;border:1px solid #3a4c66;border-radius:8px;background:#18283c;color:inherit;font:inherit;cursor:pointer}button[aria-pressed=true]{background:#f0c96d;border-color:#f0c96d;color:#17202c}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(228px,1fr));gap:12px}
figure{margin:0;padding:12px;border-radius:10px;background:#1b2c42}.art{display:flex;align-items:end;justify-content:space-between;background:#33435a;border-radius:6px;overflow:hidden}
img,i{image-rendering:pixelated;display:block}img{width:128px;height:128px}i{width:96px;height:96px;margin-bottom:6px;flex:none;background-size:384px 384px;background-position:0 var(--y)}
.walk i{animation:w .64s steps(4) infinite}@keyframes w{from{background-position:0 var(--y)}to{background-position:-384px var(--y)}}
figcaption{margin-top:8px;font-weight:700}small{font-weight:400;color:#b3c0d2;margin-left:8px}
</style></head><body><main><h1>人物像素圖預覽</h1>
<div class="bar"><button data-y="0">朝下</button><button data-y="-96">朝左</button><button data-y="-192">朝右</button><button data-y="-288">朝上</button><button id="walk">走路</button></div>
<div class="grid walk" id="g" style="--y:0px">@@</div></main><script>
const g=document.getElementById('g'),w=document.getElementById('walk'),d=[...document.querySelectorAll('[data-y]')];
const set=y=>{g.style.setProperty('--y',y+'px');d.forEach(b=>b.setAttribute('aria-pressed',b.dataset.y==y))};d.forEach(b=>b.onclick=()=>set(b.dataset.y));set(0);
w.setAttribute('aria-pressed',true);w.onclick=()=>w.setAttribute('aria-pressed',g.classList.toggle('walk'));
</script></body></html>
"""


def preview():
    uri = lambda p: "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode()
    cards = "".join(
        f'<figure><div class="art"><img src="{uri(OUT / "face" / (k + ".png"))}" alt="{s["name"]}的像素頭像"><i style="background-image:url({uri(OUT / (k + ".png"))})"></i></div>'
        f'<figcaption>{s["name"]}{"<small>暫定造型</small>" if k in ("guagua", "afu") else ""}</figcaption></figure>' for k, s in CAST.items())
    (OUT.parent.parent / "draft-pixel-cast.html").write_text(PAGE.replace("@@", cards), encoding="utf-8")


if __name__ == "__main__":
    (OUT / "face").mkdir(parents=True, exist_ok=True)
    for k in CAST:
        sheet(k).save(OUT / f"{k}.png", optimize=True)
        face(k).save(OUT / "face" / f"{k}.png", optimize=True)
    preview()
