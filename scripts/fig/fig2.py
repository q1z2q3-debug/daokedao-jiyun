# -*- coding: utf-8 -*-
"""图二：义理 SVG 760×400（集韵版）。用法 python3 scripts/fig/fig2.py [n...]"""
import os, sys

PAPER = '#F7F4EE'
INK = '#25211D'
FADE = '#7C6D5C'
ZHE = '#994433'
LINE = '#D9CFBF'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'assets', 'fig2')
FONT = 'RunzeSerif,Noto Serif SC,Songti SC,serif'


def svg_open():
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="760" height="400" viewBox="0 0 760 400">'
            '<rect width="760" height="400" fill="%s"/>' % PAPER)


def T(x, y, s, size=15, col=INK, anchor='middle', bold=False):
    w = ' font-weight="700"' if bold else ''
    return ('<text x="%s" y="%s" font-family="%s" font-size="%s" fill="%s" text-anchor="%s"%s>%s</text>'
            % (x, y, FONT, size, col, anchor, w, s))


def L(x1, y1, x2, y2, sw=1, col=INK):
    return ('<path d="M%s,%s L%s,%s" stroke="%s" stroke-width="%s" fill="none"/>'
            % (x1, y1, x2, y2, col, sw))


def C(cx, cy, r, col=INK, sw=1, fill='none'):
    return ('<circle cx="%s" cy="%s" r="%s" stroke="%s" stroke-width="%s" fill="%s"/>'
            % (cx, cy, r, col, sw, fill))


def R(x, y, w, h, col=INK, sw=1):
    return ('<rect x="%s" y="%s" width="%s" height="%s" stroke="%s" stroke-width="%s" fill="none"/>'
            % (x, y, w, h, col, sw))


def seal(x=690, y=330, s=26):
    return ('<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>'
            '<text x="%s" y="%s" font-family="%s" font-size="%s" fill="%s" text-anchor="middle">潤</text>'
            '<text x="%s" y="%s" font-family="%s" font-size="%s" fill="%s" text-anchor="middle">澤</text>'
            % (x, y, s, s, ZHE, x + s / 2, y + s * 0.42, FONT, s * 0.55, PAPER,
               x + s / 2, y + s * 0.92, FONT, s * 0.55, PAPER))


def f001():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　韻例　十二凡', 13, FADE))
    # 左：诸家小圈
    names = ['說文', '爾雅', '釋名', '切韻', '唐韻', '廣韻', '玉篇', '字林']
    for i, n in enumerate(names):
        cx = 90 + (i % 2) * 78
        cy = 90 + (i // 2) * 70
        s.append(C(cx, cy, 26, FADE))
        s.append(T(cx, cy + 5, n, 11, FADE))
    s.append(T(90, 342, '許慎而下數十家', 10, FADE))
    # 汇流
    for i, cy in enumerate((90, 160, 230, 300)):
        s.append(L(122, cy, 266, 150 + i * 30, 0.7, LINE))
    # 右：一编
    s.append(R(268, 96, 150, 208, INK, 1.4))
    s.append(T(343, 128, '集', 30, ZHE, bold=True))
    s.append(T(343, 178, '韻', 30, ZHE, bold=True))
    s.append(T(343, 216, '十卷', 10, INK))
    s.append(T(343, 240, '五萬三千五百二十五字', 9, FADE))
    s.append(T(343, 262, '新增二萬七千三百三十一', 9, FADE))
    s.append(T(343, 284, '二百六韻', 10, INK))
    # 右栏注
    s.append(T(470, 110, '字訓悉本說文', 11, ZHE, anchor='start'))
    s.append(T(470, 140, '慎所不載則引它書', 9, FADE, anchor='start'))
    s.append(T(470, 172, '同音再出止見一音', 9, FADE, anchor='start'))
    s.append(T(470, 204, '別體入子注', 9, FADE, anchor='start'))
    s.append(T(470, 236, '翻切用本字', 9, FADE, anchor='start'))
    s.append(T(470, 268, '舊以武代某者', 9, INK, anchor='start'))
    s.append(T(470, 290, '今皆還其本', 9, INK, anchor='start'))
    # 断语
    s.append(T(380, 356, '集者，非增其字之謂，乃總其說之謂也', 13, INK))
    s.append(T(380, 380, '韻例十二凡　著於篇端', 9, FADE))
    s.append(seal())
    s.append('</svg>')
    return ''.join(s)


FIGS = {1: f001}


def build(n):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, '%03d.svg' % n)
    open(p, 'w', encoding='utf-8').write(FIGS[n]())
    print('fig2', n, '->', p)


if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or sorted(FIGS)
    for n in ns:
        build(n)
