# -*- coding: utf-8 -*-
"""图一：纸本（1328×699），Pillow 分层手绘。（集韵版）"""
"""（广韵版）
画布 760×400，三倍超采（SS=3），落盘 resize 1328×699。
五色：纸(245,238,222) 墨(52,48,44) 淡(118,112,102) 赭(164,92,48) 白(250,247,240)
用法：python3 scripts/fig/scene.py [n...]
"""
import os, sys, random, math
from PIL import Image, ImageDraw, ImageFont

SERIF = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
SERIF_B = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
W, H, SS = 760, 400, 3
KW = 0.95
PAPER = (245, 238, 222)
INK = (52, 48, 44)
FADE = (118, 112, 102)
ZHE = (164, 92, 48)
WHITE = (250, 247, 240)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'assets', 'fig1')


def canvas():
    img = Image.new('RGB', (int(W * SS), int(H * SS)), PAPER)
    d = ImageDraw.Draw(img)
    rnd = random.Random(20261208)
    for _ in range(int(9000 * KW)):
        x, y = rnd.randrange(img.width), rnd.randrange(img.height)
        c = rnd.randrange(18)
        d.point((x, y), fill=(236 - c, 229 - c, 212 - c))
    for _ in range(240):
        x, y = rnd.randrange(img.width), rnd.randrange(img.height)
        r = rnd.randrange(30, 130) * SS // 3
        d.ellipse([x - r, y - r, x + r, y + r], outline=(238, 231, 214))
    return img, d


def P(x, y):
    return (int(x * SS), int(y * SS))


def ink(d, pts, w=2.2, col=INK, jit=0.7):
    rnd = random.Random(hash(tuple(pts[:3])) % 99991)
    for k in range(2):
        pp = []
        for (x, y) in pts:
            pp.append(P(x + rnd.uniform(-jit, jit), y + rnd.uniform(-jit, jit)))
        d.line(pp, fill=col, width=max(1, int(w * SS * 0.7)))


def arc(d, cx, cy, r, a0, a1, w=2.0, col=INK):
    d.arc([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS],
          a0, a1, fill=col, width=max(1, int(w * SS * 0.7)))


def line(d, x0, y0, x1, y1, w=1.8, col=INK):
    d.line([P(x0, y0), P(x1, y1)], fill=col, width=max(1, int(w * SS * 0.7)))


def box(d, x0, y0, x1, y1, w=1.8, col=INK):
    ink(d, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], w=w, col=col)


def dot(d, x, y, r=3, col=ZHE):
    d.ellipse([x * SS - r * SS, y * SS - r * SS, x * SS + r * SS, y * SS + r * SS], fill=col)


def txt(d, x, y, s, size=22, col=INK, bold=False, anchor='mm'):
    f = ImageFont.truetype(SERIF_B if bold else SERIF, int(size * SS))
    d.text((x * SS, y * SS), s, font=f, fill=col, anchor=anchor)


def caption(d, x, y, s, size=15, col=FADE):
    f = ImageFont.truetype(SERIF, int(size * SS))
    for i, ch in enumerate(s):
        d.text((x * SS, (y + i * size * 1.12) * SS), ch, font=f, fill=col, anchor='mt')


def seal(d, x, y, s=26):
    d.rectangle([x * SS, y * SS, (x + s) * SS, (y + s) * SS], fill=ZHE)
    f = ImageFont.truetype(SERIF, int(s * 0.62 * SS))
    d.text(((x + s / 2) * SS, ((y + s * 0.28) * SS)), '潤', font=f, fill=PAPER, anchor='mm')
    d.text(((x + s / 2) * SS, ((y + s * 0.74) * SS)), '澤', font=f, fill=PAPER, anchor='mm')




def sc_001(d):
    """001 韻例：十二凡十二簡，右記總字。"""
    txt(d, 300, 24, '集韻卷一　韻例　十二凡　總字五萬三千五百二十五', 12, FADE)
    box(d, 96, 62, 452, 292, w=1.4)
    fans = [('一', '字訓本說文'), ('二', '古文可辨者取'), ('三', '數讀並著'), ('四', '同音止一音'),
            ('五', '假借言通作'), ('六', '別體入子注'), ('七', '異寫注或作'), ('八', '舊切不煩載'),
            ('九', '姓望但曰某'), ('十', '成文相因闕'), ('十一', '俗字直釋非'), ('十二', '翻切用本字')]
    for i, (n, k) in enumerate(fans):
        x = 118 + i * 27
        line(d, x, 78, x, 260, w=0.8, col=FADE)
        txt(d, x + 13, 96, n, 8, ZHE)
        # 简上竖排四字，压缩成两行
        txt(d, x + 13, 124, k[0:3], 7, INK)
        if len(k) > 3:
            txt(d, x + 13, 142, k[3:6], 7, INK)
        if len(k) > 6:
            txt(d, x + 13, 160, k[6:], 7, INK)
    line(d, 110, 266, 440, 266, w=1.2, col=FADE)
    txt(d, 275, 280, '十二凡著於篇端　凡字五萬三千五百二十五（新增二萬七千三百三十一）', 8, FADE)
    txt(d, 572, 108, '許慎而下', 10, ZHE, anchor='lm')
    txt(d, 572, 134, '數十家總為', 9, FADE, anchor='lm')
    txt(d, 572, 156, '一編', 9, FADE, anchor='lm')
    txt(d, 572, 190, '視廣韻增', 9, INK, anchor='lm')
    txt(d, 572, 212, '二萬七千', 9, INK, anchor='lm')
    txt(d, 572, 234, '三百三十一字', 9, INK, anchor='lm')
    txt(d, 300, 320, '平聲四卷、上聲二卷、去聲二卷、入聲二卷，凡十卷', 9, FADE)
    txt(d, 300, 348, '集者，非增其字之謂，乃總其說之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷一　韻例')
    seal(d, 688, 322)


SCENES = {1: sc_001}


def build(n):
    img, d = canvas()
    SCENES[n](d)
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, '%03da-tu1.jpg' % n)
    img.resize((1328, 699), Image.LANCZOS).save(p, quality=92)
    print('fig1', n, '->', p)


if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or sorted(SCENES)
    for n in ns:
        build(n)
