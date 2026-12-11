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


def f002():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　十卷　聲—卷—韻', 13, FADE))
    # 上：四声
    for i, (n, c) in enumerate((('平', '四卷'), ('上', '二卷'), ('去', '二卷'), ('入', '二卷'))):
        x = 150 + i * 150
        s.append(R(x, 56, 96, 44, ZHE, 1.2))
        s.append(T(x + 48, 84, n, 20, ZHE, bold=True))
        s.append(T(x + 48, 116, c, 10, FADE))
        s.append(L(x + 48, 122, x + 48, 158, 0.8, LINE))
    # 中：十卷
    for i in range(10):
        x = 118 + i * 52
        s.append(R(x, 168, 40, 56, INK, 1))
        s.append(T(x + 20, 202, '卷' + '一二三四五六七八九十'[i], 10, INK))
    # 下：韵数
    for i, (n, c) in enumerate((('平', '五十七'), ('上', '五十五'), ('去', '六十'), ('入', '三十四'))):
        x = 170 + i * 140
        s.append(T(x, 258, n + ' ' + c, 11, INK))
        s.append(L(x, 240, x, 232, 0.6, LINE))
    s.append(T(380, 300, '卷在聲與韻之間：因字立卷，不為韻立', 10, FADE))
    s.append(T(380, 356, '十卷者，非卷帙之十，乃四聲各分其卷之十也', 13, INK))
    s.append(seal())
    s.append('</svg>')
    return ''.join(s)


def f003():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲五十七', 13, FADE))
    # 一柱：平，旁注不上去入
    s.append(R(340, 70, 80, 190, INK, 1.4))
    s.append(T(380, 130, '平', 40, ZHE, bold=True))
    s.append(T(380, 176, '五十七韻', 10, INK))
    s.append(T(380, 200, '卷一至卷四', 10, FADE))
    s.append(T(380, 226, '字最多　韻最衆', 9, FADE))
    # 左：三声排除
    for i, n in enumerate(('上', '去', '入')):
        y = 96 + i * 60
        s.append(T(250, y, n, 16, FADE, bold=True))
        s.append(L(272, y - 5, 334, 120 + i * 40, 0.8, LINE))
    s.append(T(250, 300, '不屬三者，盡歸於平', 9, FADE))
    s.append(T(560, 110, '平聲無升降', 10, INK, anchor='start'))
    s.append(T(560, 136, '無塞尾', 10, INK, anchor='start'))
    s.append(T(560, 168, '故名「平」', 9, FADE, anchor='start'))
    s.append(T(560, 204, '其實是不上去入', 9, ZHE, anchor='start'))
    s.append(T(380, 340, '平聲者，非平之謂，乃不上去入之謂也', 13, INK))
    s.append(seal())
    s.append('</svg>')
    return ''.join(s)


def f004():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　上聲五十五', 13, FADE))
    # 由平而上而止
    s.append(L(180, 300, 300, 120, 1.4, INK))
    s.append(L(300, 120, 380, 132, 1.0, ZHE))
    s.append(C(180, 300, 4, INK, 1, INK))
    s.append(C(300, 120, 4, ZHE, 1, INK))
    s.append(T(160, 322, '平', 14, FADE))
    s.append(T(300, 96, '上', 14, ZHE, bold=True))
    s.append(T(400, 132, '轉而不落', 9, FADE, anchor='start'))
    s.append(T(560, 110, '五十五韻', 11, INK, anchor='start'))
    s.append(T(560, 136, '卷五 二十六', 9, FADE, anchor='start'))
    s.append(T(560, 158, '卷六 二十九', 9, FADE, anchor='start'))
    s.append(T(560, 190, '古寫：蕫 㫖 噳 潜 晧', 9, ZHE, anchor='start'))
    s.append(T(380, 356, '上聲者，非升之謂，乃由平而轉之謂也', 13, INK))
    s.append(seal())
    s.append('</svg>')
    return ''.join(s)


def f005():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　去聲六十', 13, FADE))
    s.append(L(180, 100, 320, 260, 1.4, INK))
    s.append(L(320, 260, 344, 262, 1.0, ZHE))
    s.append(C(180, 100, 4, INK, 1, INK))
    s.append(C(320, 260, 4, ZHE, 1, INK))
    s.append(T(160, 88, '上', 14, FADE))
    s.append(T(330, 288, '去', 14, ZHE, bold=True))
    s.append(T(560, 110, '六十韻　四聲之最', 11, INK, anchor='start'))
    s.append(T(560, 136, '卷七 三十一', 9, FADE, anchor='start'))
    s.append(T(560, 158, '卷八 二十九', 9, FADE, anchor='start'))
    s.append(T(560, 190, '去者，送之至底', 9, ZHE, anchor='start'))
    s.append(T(380, 356, '去聲者，非去之謂，乃送之謂也', 13, INK))
    s.append(seal())
    s.append('</svg>')
    return ''.join(s)


def f006():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　入聲三十四　三尾', 13, FADE))
    for i, (n, c) in enumerate((('-k', '十二'), ('-t', '十三'), ('-p', '九'))):
        x = 200 + i * 130
        s.append(L(x, 110, x, 240, 3, INK))
        s.append(L(x - 12, 240, x + 12, 240, 1.4, ZHE))
        s.append(T(x, 96, n, 14, ZHE, bold=True))
        s.append(T(x, 268, c + '韻', 10, INK))
    s.append(T(380, 300, '閉在喉、在舌、在唇：一讀即斷', 10, FADE))
    s.append(T(380, 348, '入聲者，非入之謂，乃塞之謂也', 13, INK))
    s.append(seal())
    s.append('</svg>')
    return ''.join(s)


def f007():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　同用獨用', 13, FADE))
    s.append(C(300, 170, 46, INK))
    s.append(T(300, 176, '冬', 18, INK))
    s.append(C(430, 170, 46, FADE))
    s.append(T(430, 176, '鍾', 18, FADE))
    for i in range(4):
        s.append(L(346, 160 + i * 6, 384, 160 + i * 6, 0.6, ZHE))
    s.append(T(365, 140, '通', 10, ZHE))
    s.append(T(365, 210, '可通押　非同音', 9, FADE))
    s.append(T(380, 268, '音同則並　音近則通', 11, INK))
    s.append(T(380, 348, '同用者，非音同之謂，乃可通押之謂也', 13, INK))
    s.append(seal())
    s.append('</svg>')
    return ''.join(s)


def f008():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲一　東第一　都籠切·獨用', 13, FADE))
    # 木
    s.append(L(226, 302, 226, 78, 3))
    s.append(L(232, 300, 232, 82, 1, FADE))
    for (y0, dx, dy) in ((150, -34, -32), (150, 34, -32), (108, -24, -24), (108, 24, -24), (246, -18, -20)):
        s.append(L(229, y0, 229 + dx, y0 + dy, 2))
        s.append(L(229, y0, 229 + dx, y0 + dy, 1, FADE))
    # 日居木中
    s.append(C(229, 186, 34, ZHE, 1.6))
    s.append(T(229, 194, '日', 20, ZHE))
    for a in range(8):
        import math
        ang = a * 45
        x0 = 229 + math.cos(ang * math.pi / 180) * 40
        y0 = 186 + math.sin(ang * math.pi / 180) * 40
        x1 = 229 + math.cos(ang * math.pi / 180) * 50
        y1 = 186 + math.sin(ang * math.pi / 180) * 50
        s.append(L(round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1), 0.7, FADE))
    s.append(T(229, 336, '日在木中', 10, FADE))
    # 右说
    s.append(T(470, 96, '說文：東，動也', 13, INK, 'start'))
    s.append(T(470, 122, '从木。官溥說：从日在木中', 11, INK, 'start'))
    s.append(T(470, 168, '从木者，木之形；', 10, FADE, 'start'))
    s.append(T(470, 190, '日在木中者，光之藏。', 10, FADE, 'start'))
    s.append(T(470, 232, '光不出木而動已生，', 10, INK, 'start'))
    s.append(T(470, 254, '故曰春方，故曰東方。', 10, INK, 'start'))
    s.append(T(470, 292, '方位者後起，動者本義', 9, FADE, 'start'))
    s.append(T(380, 372, '東者，非方位之謂，乃動之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f009():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲一　冬第二　都宗切·與鍾通', 13, FADE))
    # 四时一线
    s.append(L(96, 112, 412, 112, 1.6, INK))
    for i, ch in enumerate(['春', '夏', '秋', '冬']):
        x = 96 + i * 105
        s.append(L(x, 104, x, 120, 1.2, INK if i < 3 else ZHE))
        s.append(T(x, 92, ch, 12, FADE if i < 3 else ZHE))
    s.append(T(96, 138, '四時', 8, FADE))
    s.append(T(412, 138, '冬居其末', 9, ZHE))
    # 終 → 藏
    s.append(C(186, 220, 40, INK, 1.4))
    s.append(T(186, 228, '終', 20, INK))
    s.append(C(330, 220, 40, ZHE, 1.4))
    s.append(T(330, 228, '藏', 20, ZHE))
    s.append(L(228, 220, 288, 220, 1, FADE))
    s.append(T(258, 208, '非盡', 9, FADE))
    s.append(T(258, 244, '故曰藏', 9, FADE))
    s.append(T(258, 300, '萬物不收於外而收於內', 10, INK))
    # 右说
    s.append(T(470, 96, '說文：冬，四時盡也', 12, INK, 'start'))
    s.append(T(470, 120, '釋名：冬，終也', 11, FADE, 'start'))
    s.append(T(470, 160, '終者，一年之事至此而訖；', 10, INK, 'start'))
    s.append(T(470, 182, '藏者，一歲之生至此而伏。', 10, INK, 'start'))
    s.append(T(470, 224, '訖於外者，藏於內，', 10, FADE, 'start'))
    s.append(T(470, 246, '故冬非死，乃待春。', 10, FADE, 'start'))
    s.append(T(470, 288, '與鍾通者，窄韵借鄰，非法外之寬', 9, FADE, 'start'))
    s.append(T(380, 372, '冬者，非寒之謂，乃終之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f010():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲一　鍾第三　諸容切', 13, FADE))
    # 一音三义
    s.append(C(196, 214, 52, INK, 1.6))
    s.append(T(196, 224, '鍾', 26, INK))
    s.append(T(196, 292, '諸容切　一户三十三字', 9, FADE))
    import math
    items = [('酒器', 78, 108), ('量名', 330, 132), ('姓', 330, 300)]
    for (w, x, y) in items:
        s.append(C(x, y, 34, ZHE, 1.2))
        s.append(T(x, y + 5, w, 10, ZHE))
        dx, dy = x - 196, y - 214
        d = math.hypot(dx, dy)
        s.append(L(round(196 + dx / d * 56, 1), round(214 + dy / d * 56, 1),
                   round(x - dx / d * 38, 1), round(y - dy / d * 38, 1), 0.8, LINE))
    s.append(T(196, 150, '說文所訓', 8, FADE))
    s.append(T(470, 96, '說文：鍾，酒器也', 12, INK, 'start'))
    s.append(T(470, 122, '一曰聚也　一曰當也　又姓', 10, FADE, 'start'))
    s.append(T(470, 168, '音一而義三，集韻並著之，', 10, INK, 'start'))
    s.append(T(470, 190, '不以一義廢其二。', 10, INK, 'start'))
    s.append(T(470, 232, '戶以音別，字以形別；', 10, FADE, 'start'))
    s.append(T(470, 254, '一戶三十三字，同音而異形。', 10, FADE, 'start'))
    s.append(T(470, 296, '聚者，音之聚；散者，義之散', 9, FADE, 'start'))
    s.append(T(380, 372, '鍾者，非酒器之謂，乃聚之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f011():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲一　江第四　古雙切·獨用', 13, FADE))
    # 三宽韵在左
    for i, (ch, n) in enumerate([('東', '六百八十九'), ('冬', '一百三'), ('鍾', '三百八十')]):
        y = 96 + i * 76
        s.append(C(150, y, 30, INK, 1.1))
        s.append(T(150, y + 6, ch, 15, INK))
        s.append(T(200, y + 4, n + '字', 9, FADE, 'start'))
    s.append(T(150, 330, '相連而通其二', 9, FADE))
    # 墙
    for i in range(9):
        s.append(L(330, 86 + i * 30, 330, 100 + i * 30, 2, ZHE))
    s.append(T(330, 76, '獨用之界', 9, ZHE))
    # 江在右
    s.append(C(430, 200, 34, ZHE, 1.6))
    s.append(T(430, 208, '江', 18, ZHE))
    s.append(T(430, 258, '一百七十五字　十八户', 9, FADE))
    s.append(T(430, 300, '不與鄰通', 9, ZHE))
    s.append(T(560, 100, '界有二因', 11, INK, 'start'))
    s.append(T(560, 126, '一由音之孤：江自成一格，', 9, FADE, 'start'))
    s.append(T(560, 146, '不與東冬鍾合；', 9, FADE, 'start'))
    s.append(T(560, 172, '二由功令之定：押韵不許通，', 9, FADE, 'start'))
    s.append(T(560, 192, '遂以獨用標之。', 9, FADE, 'start'))
    s.append(T(560, 226, '戶同而字增者，增在異體；', 9, INK, 'start'))
    s.append(T(560, 246, '界不移而字可長。', 9, INK, 'start'))
    s.append(T(380, 372, '江者，非水名之謂，乃眾流之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f012():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲一　支第五　章移切', 13, FADE))
    # 竹竿断为两半
    for (x0, x1) in ((96, 226), (300, 430)):
        s.append(R(x0, 158, x1 - x0, 20, INK, 1.2))
        for x in (x0 + 34, x0 + 78, x0 + 122):
            if x < x1 - 6:
                s.append(L(x, 158, x, 178, 1, FADE))
    s.append(T(263, 168, '分', 15, ZHE))
    s.append(T(263, 194, '手持半竹', 8, FADE))
    s.append(T(96, 136, '去竹之枝', 9, FADE))
    s.append(T(96, 208, '一竿斷為二　枝去而干在', 9, INK))
    s.append(T(96, 246, '六十七户分之，支韵一干未折', 9, FADE))
    # 右说
    s.append(T(480, 100, '說文：支，去竹之枝也', 11, INK, 'start'))
    s.append(T(480, 124, '从手持半竹　一曰分也', 10, FADE, 'start'))
    s.append(T(480, 168, '韵以支名，义归于分；', 10, INK, 'start'))
    s.append(T(480, 190, '名与义合，非偶然也。', 10, INK, 'start'))
    s.append(T(480, 232, '分者，户之分；合者，韵之合。', 10, FADE, 'start'))
    s.append(T(480, 254, '支与脂之通，三韵一束而境拓。', 9, FADE, 'start'))
    s.append(T(380, 372, '支者，非竹枝之謂，乃分之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f013():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲一　脂第六　蒸夷切', 13, FADE))
    # 脂：戴角，凝
    s.append(C(170, 190, 58, INK, 1.4))
    s.append(T(170, 122, '戴角者脂', 9, FADE))
    for (x, y) in ((150, 160), (178, 168), (154, 196), (182, 202), (168, 224)):
        s.append(R(x, y, 14, 14, ZHE, 0.8))
    s.append(T(170, 268, '凝而不流', 9, ZHE))
    # 膏：無角，流
    s.append(C(330, 190, 58, FADE, 1.0))
    s.append(T(330, 122, '無角者膏', 9, FADE))
    for i in range(4):
        y = 160 + i * 16
        for k in range(3):
            x0 = 298 + k * 22
            s.append(L(x0, y, x0 + 9, y - 5, 0.8, LINE))
            s.append(L(x0 + 9, y - 5, x0 + 18, y, 0.8, LINE))
    s.append(T(330, 268, '流而不凝', 9, FADE))
    # 一判
    s.append(T(250, 190, '一', 10, FADE))
    s.append(T(250, 210, '判', 10, FADE))
    s.append(T(480, 100, '說文：戴角者脂，無角者膏', 11, INK, 'start'))
    s.append(T(480, 126, '角之有无，即凝流之别', 9, FADE, 'start'))
    s.append(T(480, 168, '脂凝而蓄，膏流而用；', 10, INK, 'start'))
    s.append(T(480, 190, '蓄者待時，用者即事。', 10, INK, 'start'))
    s.append(T(480, 232, '四十六户、七百二十字，', 10, FADE, 'start'))
    s.append(T(480, 254, '皆蓄於一韵之内而不散。', 10, FADE, 'start'))
    s.append(T(480, 296, '支脂之分，系於一音之細', 9, FADE, 'start'))
    s.append(T(380, 372, '脂者，非膏之謂，乃凝之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f014():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲一　之第七　真而切', 13, FADE))
    # 地一線
    s.append(L(96, 262, 430, 262, 2, INK))
    s.append(T(112, 280, '一者，地也', 9, FADE, 'start'))
    # 艸出地：茎与大枝
    s.append(L(250, 260, 256, 150, 3, INK))
    s.append(L(256, 210, 218, 176, 2.2, INK))
    s.append(L(256, 190, 292, 152, 2.2, INK))
    s.append(L(256, 172, 232, 142, 1.6, INK))
    s.append(L(256, 150, 262, 118, 1.4, INK))
    # 出
    s.append(T(330, 120, '出', 22, ZHE))
    s.append(L(330, 134, 330, 196, 1, ZHE))
    s.append(L(324, 186, 330, 196, 0.8, ZHE))
    s.append(L(336, 186, 330, 196, 0.8, ZHE))
    # 右说
    s.append(T(470, 96, '說文：之，出也', 12, INK, 'start'))
    s.append(T(470, 120, '象艸過屮，枝莖益大，有所之', 9.5, FADE, 'start'))
    s.append(T(470, 162, '一横为地，艸自地出；', 10, INK, 'start'))
    s.append(T(470, 184, '枝茎渐大，故曰有所之。', 10, INK, 'start'))
    s.append(T(470, 226, '之之為字，本是一株草', 10, FADE, 'start'))
    s.append(T(470, 248, '从地里长出来的样子。', 10, FADE, 'start'))
    s.append(T(470, 290, '虚字之用，在语法不在名物', 9, FADE, 'start'))
    s.append(T(380, 372, '之者，非往之謂，乃出之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f015():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲一　微第八　無非切·獨用', 13, FADE))
    # 路：实线渐化为虚线，入于草
    s.append(L(96, 250, 260, 250, 2, INK))
    for i in range(9):
        x0 = 264 + i * 18
        s.append(L(x0, 250, x0 + 9, 250, 1.2, LINE))
    # 草
    for (x1, y1) in ((394, 208), (404, 198), (414, 194), (424, 198), (434, 208)):
        s.append(L(414, 252, x1, y1, 1.3, INK))
    s.append(T(140, 268, '行', 10, ZHE, 'start'))
    s.append(T(300, 232, '漸隱', 8, FADE))
    s.append(T(446, 214, '入草而不見', 8, FADE, 'start'))
    # 右说
    s.append(T(470, 96, '說文：微，隱行也', 12, INK, 'start'))
    s.append(T(470, 120, '引春秋傳：白公其徒微之', 9.5, FADE, 'start'))
    s.append(T(470, 162, '行者，行也；隱者，不使人見也。', 9.5, INK, 'start'))
    s.append(T(470, 184, '行而不見，故曰微。', 10, INK, 'start'))
    s.append(T(470, 226, '今讀微為小，古義為隱行；', 9.5, FADE, 'start'))
    s.append(T(470, 248, '本義既明，引申自見。', 9.5, FADE, 'start'))
    s.append(T(470, 290, '獨用者，不與支脂之通，雖字多亦獨', 8.5, FADE, 'start'))
    s.append(T(380, 372, '微者，非小之謂，乃隱之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f016():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲一　魚第九　牛居切·獨用', 13, FADE))
    # 鱼身
    s.append('<path d="M150,200 L210,168 L272,178 L312,200 L272,222 L210,232 Z" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    # 燕尾
    s.append(L(150, 200, 108, 172, 1.6, INK))
    s.append(L(150, 200, 108, 228, 1.6, INK))
    s.append(L(150, 200, 148, 200, 1.2, FADE))
    s.append(T(96, 152, '燕尾', 9, ZHE, 'start'))
    # 目
    s.append(C(282, 192, 3, INK, 1, INK))
    # 鳞
    for i in range(4):
        x = 176 + i * 26
        s.append(L(x, 184, x + 10, 200, 0.7, LINE))
        s.append(L(x + 10, 200, x, 216, 0.7, LINE))
    s.append(T(220, 268, '象形　肖其形则通其名', 9, FADE))
    # 右说
    s.append(T(470, 96, '說文：魚，水蟲也，象形', 12, INK, 'start'))
    s.append(T(470, 120, '魚尾與燕尾相似', 10, FADE, 'start'))
    s.append(T(470, 162, '此訓不言魚之性，只言魚之形；', 9.5, INK, 'start'))
    s.append(T(470, 184, '象形之字，说解当如此。', 9.5, INK, 'start'))
    s.append(T(470, 226, '许慎以燕尾说鱼尾，', 10, FADE, 'start'))
    s.append(T(470, 248, '是教人看字，不是教人识鱼。', 10, FADE, 'start'))
    s.append(T(470, 290, '四百五十八字，多日用之名', 9, FADE, 'start'))
    s.append(T(380, 372, '魚者，非水蟲之謂，乃象之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f017():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　虞第十　元俱切·與模通', 13, FADE))
    # 左：騶虞
    s.append('<path d="M118,188 C142,178 186,178 208,188 C214,196 214,206 208,212 C186,222 142,222 118,212 C112,204 112,196 118,188 Z" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    s.append(C(110, 191, 5.5, INK, 1.2, INK))          # 首
    s.append(L(105, 186, 96, 178, 1.0, INK))          # 耳
    s.append(C(108, 188, 1.5, INK, 1, INK))          # 目
    for lx in (130, 158, 186, 204):
        s.append(L(lx, 220, lx, 240, 1.2, INK))      # 足
    s.append('<path d="M208,190 C236,178 232,152 244,142" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    for i2 in range(3):
        x = 140 + i2 * 22
        s.append(L(x, 184, x + 10, 208, 0.7, LINE))
    s.append(T(168, 258, '騶虞　白虎黑文　仁獸', 9, FADE))
    s.append(T(168, 278, '尾長於身　食自死之肉', 8.5, FADE))
    # 中：借
    s.append(L(268, 196, 470, 196, 0.9, LINE))
    s.append(C(268, 196, 2.2, FADE, 1, FADE))
    s.append(T(369, 182, '借', 10, ZHE))
    s.append(T(369, 218, '由物名而事理', 8.5, FADE))
    # 右：關
    s.append('<path d="M520,232 L520,156 L576,140 L576,232" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    s.append(L(520, 156, 576, 140, 1.0, FADE))
    for k in range(1, 4):
        s.append(L(520, 232 - k * 24, 576, 232 - k * 24 - 0.0, 0.8, LINE))
    s.append(T(548, 124, '備', 12, ZHE))
    s.append(T(548, 258, '戒不虞', 9.5, FADE))
    s.append(T(548, 280, '易·萃', 8, FADE))
    # 说
    s.append(T(300, 316, '安也、度也、助也、樂也——皆由「備」出', 9, FADE))
    s.append(T(380, 372, '虞者，非騶虞之謂，乃備之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f018():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　模第十一　蒙晡切·與虞通', 13, FADE))
    # 左半范
    s.append('<path d="M96,150 L196,150 L196,290 L96,290 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append('<path d="M196,150 L196,290" stroke="%s" stroke-width="0" fill="none"/>' % INK)
    s.append('<path d="M196,166 C170,176 166,262 196,274" stroke="%s" stroke-width="1.2" fill="none"/>' % FADE)
    # 右半范
    s.append('<path d="M330,150 L430,150 L430,290 L330,290 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append('<path d="M330,166 C356,176 360,262 330,274" stroke="%s" stroke-width="1.2" fill="none"/>' % FADE)
    s.append(T(146, 322, '范', 11, FADE))
    s.append(T(380, 322, '范', 11, FADE))
    # 合
    s.append(L(212, 220, 314, 220, 0.9, LINE))
    s.append(C(263, 220, 2.2, FADE, 1, FADE))
    s.append(T(263, 206, '合', 10, ZHE))
    s.append(T(263, 240, '兩范相合', 8, FADE))
    s.append(T(263, 336, '器從型出', 8.5, FADE))
    # 说
    s.append(T(96, 96, '說文：模，法也', 12, INK, 'start'))
    s.append(T(96, 122, '从木，或从大，亦作橅', 9.5, FADE, 'start'))
    s.append(T(470, 160, '型立而後器從', 10, INK, 'start'))
    s.append(T(470, 186, '器成而後法名', 10, INK, 'start'))
    s.append(T(470, 226, '文之有法，猶器之有模', 9.5, FADE, 'start'))
    s.append(T(380, 372, '模者，非法之謂，乃型之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f019():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　齊第十二　前西切·獨用', 13, FADE))
    # 田
    s.append(L(150, 262, 420, 262, 1.6, INK))
    s.append(L(150, 262, 160, 286, 1.0, FADE))
    s.append(L(420, 262, 410, 286, 1.0, FADE))
    xs = [205, 285, 365]
    for i, x in enumerate(xs):
        s.append(L(x, 262, x, 156, 1.4, INK))
        s.append('<path d="M%d,178 C%d,166 %d,158 %d,148 C%d,158 %d,166 %d,178 Z" stroke="%s" stroke-width="1.2" fill="none"/>'
                 % (x - 6, x - 7, x - 3, x, x + 3, x + 7, x + 6, INK))
        for k in range(1, 4):
            s.append(L(x - 4, 178 + k * 8, x + 4, 172 + k * 8, 0.6, LINE))
    s.append(L(190, 148, 380, 148, 1.6, ZHE))
    s.append(T(392, 150, '上平', 9, ZHE, 'start'))
    s.append(T(285, 306, '禾麥吐穗　穗端齊平', 9, FADE))
    # 说
    s.append(T(96, 96, '說文：禾麥吐穗上平也，象形', 11.5, INK, 'start'))
    s.append(T(470, 176, '三穗並出，其端自平', 9.5, INK, 'start'))
    s.append(T(470, 200, '非人齊之，天齊之也', 9.5, INK, 'start'))
    s.append(T(470, 240, '齊不在同，在均', 10, FADE, 'start'))
    s.append(T(380, 372, '齊者，非齊一之謂，乃平之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f020():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　佳第十三　居膎切·與皆通', 13, FADE))
    # 三阶
    for k in range(3):
        x0 = 210 + k * 46
        s.append(L(x0, 268 - k * 38, x0 + 132, 268 - k * 38, 1.5, INK))
        s.append(L(x0 + 132, 268 - k * 38, x0 + 132, 306 - k * 38, 1.0, FADE))
    s.append(L(210, 268, 210, 344, 1.0, FADE))
    # 立于顶
    s.append(L(348, 118, 348, 156, 1.6, INK))   # 身
    s.append(C(348, 106, 6, INK, 1.2, INK))
    s.append(L(348, 156, 334, 192, 1.0, INK))
    s.append(L(348, 156, 362, 192, 1.0, INK))
    s.append(L(330, 132, 366, 132, 1.2, INK))
    s.append(L(298, 94, 398, 94, 1.6, ZHE))
    s.append(T(406, 96, '不傾', 9, ZHE, 'start'))
    s.append(T(348, 306, '立而不斜　是謂宜', 9, FADE))
    # 说
    s.append(T(96, 96, '說文：佳，善也', 12, INK, 'start'))
    s.append(T(96, 122, '首户只佳、街二字', 9.5, FADE, 'start'))
    s.append(T(470, 176, '美在外，善在宜', 9.5, INK, 'start'))
    s.append(T(470, 200, '佳之可佳，在其合宜', 9.5, INK, 'start'))
    s.append(T(470, 240, '不在其悦目', 10, FADE, 'start'))
    s.append(T(380, 372, '佳者，非美之謂，乃善之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f021():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　皆第十四　居諧切·與佳通', 13, FADE))
    # 数物
    for i, x in enumerate([262, 330, 398, 456]):
        s.append(L(x, 232, x, 190, 1.2, FADE))
        s.append(C(x, 182, 7 if i % 2 == 0 else 4, INK, 1.0, INK))
    # 括
    s.append('<path d="M244,246 C244,262 250,268 262,268 L470,268 C482,268 488,262 488,246" stroke="%s" stroke-width="1.6" fill="none"/>' % ZHE)
    s.append(T(366, 292, '一括總之　不數而盡', 9, FADE))
    s.append(T(366, 158, '一·二·三·四　不計其數', 8.5, FADE))
    # 说
    s.append(T(96, 96, '說文：皆，俱詞也', 12, INK, 'start'))
    s.append(T(96, 122, '或作皆　文二十八', 9.5, FADE, 'start'))
    s.append(T(520, 200, '皆字不含數', 9.5, INK, 'start'))
    s.append(T(520, 224, '所含者已盡', 9.5, INK, 'start'))
    s.append(T(520, 262, '虚字之實　在其位', 9.5, FADE, 'start'))
    s.append(T(380, 372, '皆者，非盡數之謂，乃同之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f022():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　灰第十五　呼回切·與咍通', 13, FADE))
    # 左：盛火
    for i, x in enumerate([236, 262, 288]):
        h = 70 - abs(262 - x) * 0.5
        s.append('<path d="M%d,%d C%d,%d %d,%d %d,%d C%d,%d %d,%d %d,%d Z" stroke="%s" stroke-width="1.2" fill="none"/>'
                 % (x - 8, 246, x - 10, 246 - h * 0.6, x - 4, 246 - h, x, 246 - h - 6,
                    x + 4, 246 - h, x + 10, 246 - h * 0.6, x + 8, 246, INK))
    s.append(L(212, 246, 312, 246, 1.6, INK))
    s.append(T(262, 272, '盛火　不可執', 9, FADE))
    # 灭
    s.append(L(330, 214, 396, 214, 0.9, LINE))
    s.append(T(363, 200, '滅', 10, ZHE))
    # 右：余烬
    s.append(L(420, 246, 520, 246, 1.6, INK))
    for i in range(7):
        dx = 424 + i * 14
        dy = 238 - (i % 3) * 4
        s.append(C(dx, dy, 3 + (i % 2), FADE, 0.8, FADE))
    s.append(T(470, 272, '餘㶳　可以執持', 9, FADE))
    s.append(T(470, 208, '又　手也', 8.5, FADE))
    # 说
    s.append(T(96, 96, '說文：灰，死火餘㶳，从火又', 11, INK, 'start'))
    s.append(T(96, 122, '[又] 手也，火既滅可以執持', 9.5, FADE, 'start'))
    s.append(T(560, 176, '火盛不可执', 9.5, INK, 'start'))
    s.append(T(560, 200, '火灭乃可掬', 9.5, INK, 'start'))
    s.append(T(560, 240, '物之有用　在其已定', 9.5, FADE, 'start'))
    s.append(T(380, 372, '灰者，非燼之謂，乃可執之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f023():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　咍第十六　呼來切·與灰通', 13, FADE))
    # 口
    s.append('<path d="M236,236 C266,214 320,214 350,236 C320,258 266,258 236,236 Z" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    s.append(L(244, 236, 342, 236, 0.7, LINE))
    # 声
    for k in range(3):
        y0 = 206 + k * 24
        s.append('<path d="M368,%d Q392,%d 416,%d" stroke="%s" stroke-width="1.1" fill="none"/>'
                 % (y0, y0 - 16, y0 - 4, FADE))
    s.append(T(240, 282, '口微启　聲出而不揚', 9, FADE))
    # 说
    s.append(T(96, 96, '說文：咍，蚩笑也', 12, INK, 'start'))
    s.append(T(96, 122, '文八　呼來切', 9.5, FADE, 'start'))
    s.append(T(470, 150, '喜笑在面', 9.5, INK, 'start'))
    s.append(T(470, 174, '嗤笑在聲', 9.5, INK, 'start'))
    s.append(T(470, 214, '笑之輕者，其聲最古', 9.5, FADE, 'start'))
    s.append(T(380, 372, '咍者，非笑之謂，乃嗤之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f024():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　眞第十七　之人切·與諄臻通', 13, FADE))
    # 人形（实）
    s.append(C(240, 176, 7, INK, 1.3, INK))
    s.append(L(240, 183, 240, 240, 1.6, INK))
    s.append(L(240, 202, 216, 226, 1.2, INK))
    s.append(L(240, 202, 264, 226, 1.2, INK))
    s.append(L(240, 240, 226, 274, 1.2, INK))
    s.append(L(240, 240, 254, 274, 1.2, INK))
    # 变形（虚）
    s.append(C(330, 166, 7, FADE, 1.0, FADE))
    s.append(L(330, 173, 330, 236, 1.0, FADE))
    s.append(L(330, 194, 308, 214, 0.8, FADE))
    s.append(L(330, 194, 352, 214, 0.8, FADE))
    s.append(L(330, 236, 316, 268, 0.8, FADE))
    s.append(L(330, 236, 344, 268, 0.8, FADE))
    # 云气
    for i in range(3):
        s.append('<path d="M%d,120 Q%d,%d %d,120" stroke="%s" stroke-width="1.0" fill="none"/>'
                 % (206 + i * 44, 228 + i * 44, 104 + (i % 2) * 6, 250 + i * 44, ZHE))
    s.append(T(285, 298, '形漸變而未盡　此之謂化', 9, FADE))
    # 说
    s.append(T(96, 96, '說文：眞，僊人變形而登天也', 10.5, INK, 'start'))
    s.append(T(96, 122, '一曰實也　又姓', 9.5, FADE, 'start'))
    s.append(T(470, 176, '本義是化', 9.5, INK, 'start'))
    s.append(T(470, 200, '借義是實', 9.5, INK, 'start'))
    s.append(T(470, 240, '真者，能變之謂', 9.5, FADE, 'start'))
    s.append(T(380, 372, '眞者，非虛實之謂，乃化之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f025():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　諄第十八　朱倫切', 13, FADE))
    # 口
    s.append('<path d="M244,214 C258,204 288,204 302,214 C288,224 258,224 244,214 Z" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    # 声入
    for k in range(3):
        y0 = 200 + k * 14
        s.append('<path d="M318,%d Q342,%d 366,%d" stroke="%s" stroke-width="1.0" fill="none"/>'
                 % (y0, y0 - 6, y0 + 2, FADE))
    # 耳
    s.append('<path d="M400,190 C440,196 440,250 404,254 C420,242 420,204 400,190 Z" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append('<path d="M404,210 C414,214 414,228 406,232" stroke="%s" stroke-width="1.0" fill="none"/>' % FADE)
    s.append(T(262, 250, '告', 9, FADE))
    s.append(T(418, 276, '曉', 9, FADE))
    s.append(T(340, 300, '告而入　入而熟　是謂諄', 9, FADE))
    # 说
    s.append(T(96, 96, '說文：諄，告曉之孰也', 11.5, INK, 'start'))
    s.append(T(96, 122, '一曰懇誠皃　通作訰', 9.5, FADE, 'start'))
    s.append(T(470, 140, '告在事', 9.5, INK, 'start'))
    s.append(T(470, 164, '恳在情', 9.5, INK, 'start'))
    s.append(T(470, 204, '告而至于熟　然后为谆', 9.5, FADE, 'start'))
    s.append(T(380, 372, '諄者，非懇之謂，乃告曉之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f026():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　臻第十九　緇詵切', 13, FADE))
    # 界
    s.append(L(420, 150, 420, 264, 1.6, INK))
    s.append(T(420, 292, '界', 9, FADE))
    # 来路
    x = 200
    while x < 410:
        s.append(L(x, 206, x + 14, 206, 0.8, LINE))
        x += 26
    s.append('<path d="M404,206 C410,200 414,200 418,204" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(C(418, 206, 3.2, ZHE, 1, ZHE))
    s.append(T(340, 182, '至', 10, ZHE))
    s.append(T(310, 240, '自遠而來　到此而止', 9, FADE))
    # 说
    s.append(T(96, 96, '說文：臻，至也', 12, INK, 'start'))
    s.append(T(96, 122, '通作轃溱　文十七', 9.5, FADE, 'start'))
    s.append(T(470, 150, '至者一往', 9.5, INK, 'start'))
    s.append(T(470, 174, '臻者毕至', 9.5, INK, 'start'))
    s.append(T(470, 214, '音域虽窄　其位不改', 9.5, FADE, 'start'))
    s.append(T(380, 372, '臻者，非至之謂，乃盡至之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f027():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　文第二十　無分切·與欣通', 13, FADE))
    # 交画
    for k in range(4):
        x0 = 210 + k * 34
        s.append(L(x0, 150, x0 + 110, 262, 1.3, INK))
        s.append(L(x0 + 110, 150, x0, 262, 1.3, INK))
    s.append(C(265, 206, 3, ZHE, 1, ZHE))
    s.append(T(265, 290, '交处成文', 9, FADE))
    # 说
    s.append(T(96, 96, '說文：文，錯畫也，象交文', 11.5, INK, 'start'))
    s.append(T(96, 122, '亦姓　又州名　文三十一', 9.5, FADE, 'start'))
    s.append(T(470, 160, '文者，纹也', 9.5, INK, 'start'))
    s.append(T(470, 184, '積文成字　積字成章', 9.5, INK, 'start'))
    s.append(T(470, 224, '文之始，一笔之交', 9.5, FADE, 'start'))
    s.append(T(380, 372, '文者，非文章之謂，乃錯畫之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f028():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　欣第二十一　許斤切·與文通', 13, FADE))
    # 面
    s.append('<path d="M198,150 C198,126 250,120 250,160 C250,204 224,222 206,214" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append(C(228, 168, 2.2, INK, 1, INK))
    s.append('<path d="M216,204 C226,198 238,198 246,202" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    # 声
    for k in range(3):
        y0 = 176 + k * 16
        s.append('<path d="M282,%d Q306,%d 330,%d" stroke="%s" stroke-width="1.1" fill="none"/>' % (y0, y0 - 8, y0 - 2, FADE))
    s.append(T(196, 262, '笑見于色', 9, FADE))
    s.append(T(340, 246, '喜出于聲', 9, FADE))
    # 说
    s.append(T(96, 96, '說文：欣，笑喜也', 12, INK, 'start'))
    s.append(T(96, 122, '或作俽惞　文十五', 9.5, FADE, 'start'))
    s.append(T(470, 150, '喜在心', 9.5, INK, 'start'))
    s.append(T(470, 174, '笑在聲', 9.5, INK, 'start'))
    s.append(T(470, 214, '喜之至，不能不笑', 9.5, FADE, 'start'))
    s.append(T(380, 372, '欣者，非喜之謂，乃笑喜之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f029():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　元第二十二　愚袁切·與魂痕通', 13, FADE))
    # 起点
    s.append(C(214, 214, 4, ZHE, 1, ZHE))
    s.append('<path d="M222,214 C280,214 330,206 372,196 L460,180" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append(T(214, 240, '无', 9, FADE))
    s.append(T(392, 172, '始', 9, ZHE))
    s.append(T(340, 246, '一线起于无　其端曰元', 9, FADE))
    # 说
    s.append(T(96, 96, '說文：元，始也，首也', 12, INK, 'start'))
    s.append(T(96, 122, '又姓　文三十九', 9.5, FADE, 'start'))
    s.append(T(470, 150, '首者位之先', 9.5, INK, 'start'))
    s.append(T(470, 174, '始者時之初', 9.5, INK, 'start'))
    s.append(T(470, 214, '万物之始　不与人争位', 9.5, FADE, 'start'))
    s.append(T(380, 372, '元者，非首之謂，乃始之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f030():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　魂第二十三　胡昆切·與元痕通', 13, FADE))
    # 气上
    for k in range(3):
        x0 = 236 + k * 30
        s.append('<path d="M%d,268 Q%d,248 %d,228 Q%d,208 %d,186 Q%d,168 %d,152" stroke="%s" stroke-width="1.0" fill="none"/>'
                 % (x0, x0 - 10, x0 + 8, x0 - 8, x0 + 10, x0 - 10, x0 + 4, INK))
    s.append(L(214, 268, 320, 268, 1.4, FADE))
    s.append(T(266, 296, '自下而上　漸薄將散', 9, FADE))
    s.append(T(346, 148, '陽氣', 9, ZHE))
    # 说
    s.append(T(96, 96, '說文：魂，陽氣也', 12, INK, 'start'))
    s.append(T(96, 122, '从云从鬼　亦書作魂', 9.5, FADE, 'start'))
    s.append(T(470, 150, '气聚为魂', 9.5, INK, 'start'))
    s.append(T(470, 174, '气散为魄', 9.5, INK, 'start'))
    s.append(T(470, 214, '魂之动，是阳之动', 9.5, FADE, 'start'))
    s.append(T(380, 372, '魂者，非鬼神之謂，乃陽氣之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f031():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　痕第二十四　胡恩切·與元魂通', 13, FADE))
    # 器
    s.append('<path d="M226,170 C226,146 300,146 300,170 L294,258 C294,268 232,268 232,258 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    # 补线（痕）
    s.append('<path d="M236,214 C252,206 276,222 290,214" stroke="%s" stroke-width="1.6" fill="none"/>' % ZHE)
    s.append('<path d="M236,214 L266,206 L290,214" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE)
    s.append(T(266, 296, '補处留线　伤去迹存', 9, FADE))
    # 说
    s.append(T(96, 96, '說文：痕，胝瘢也', 12, INK, 'start'))
    s.append(T(96, 122, '文九　胡恩切', 9.5, FADE, 'start'))
    s.append(T(430, 160, '伤在当下', 9.5, INK, 'start'))
    s.append(T(430, 184, '痕在过去', 9.5, INK, 'start'))
    s.append(T(430, 224, '字之训，有时训一段时间', 9.2, FADE, 'start'))
    s.append(T(380, 372, '痕者，非傷之謂，乃留之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f032():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　寒第二十五　河干切·與桓通', 13, FADE))
    # 宀 屋顶
    s.append('<path d="M186,190 L263,132 L340,190" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append('<path d="M200,196 L263,148 L326,196" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE)
    # 人 蜷坐
    s.append('<circle cx="263" cy="208" r="7.5" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M263,216 C254,224 252,236 259,244 M263,216 C272,224 274,236 267,244" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 艸薦 覆
    s.append('<path d="M206,252 C238,242 288,242 320,252" stroke="%s" stroke-width="1.5" fill="none"/>' % ZHE)
    for x0 in (222, 244, 266, 288, 304):
        s.append('<path d="M%d,250 L%d,262" stroke="%s" stroke-width="0.8" fill="none"/>' % (x0, x0 - 6, ZHE))
    s.append(T(263, 286, '艸薦覆之', 8.8, ZHE))
    s.append(T(96, 96, '說文：寒，凍也', 12, INK, 'start'))
    s.append(T(96, 122, '从人在宀下，从艸薦之', 9.5, FADE, 'start'))
    s.append(T(430, 160, '人在屋下', 9.5, INK, 'start'))
    s.append(T(430, 184, '草荐覆之', 9.5, INK, 'start'))
    s.append(T(430, 224, '寒字是一幅过冬图', 9.2, FADE, 'start'))
    s.append(T(380, 372, '寒者，非冷之謂，乃人之避冷之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f033():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　桓第二十六　胡官切·與寒通', 13, FADE))
    # 路
    s.append('<path d="M300,208 L238,350" stroke="%s" stroke-width="1.1" fill="none"/>' % FADE)
    s.append('<path d="M300,208 L362,350" stroke="%s" stroke-width="1.1" fill="none"/>' % FADE)
    # 木表
    s.append('<path d="M300,196 L300,96" stroke="%s" stroke-width="2" fill="none"/>' % INK)
    s.append('<path d="M270,104 L330,104" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    s.append('<path d="M300,96 L286,84 M300,96 L314,84" stroke="%s" stroke-width="0.8" fill="none"/>' % INK)
    s.append(T(248, 132, '此', 10, INK))
    s.append(T(352, 132, '彼', 10, INK))
    # 说
    s.append(T(96, 96, '說文：桓，亭郵表也', 12, INK, 'start'))
    s.append(T(96, 122, '一說漢法亭部', 9.5, FADE, 'start'))
    s.append(T(430, 160, '一木立处', 9.5, INK, 'start'))
    s.append(T(430, 184, '两境自分', 9.5, INK, 'start'))
    s.append(T(430, 224, '桓之为桓，在分不在立', 9.2, FADE, 'start'))
    s.append(T(380, 396, '桓者，非柱之謂，乃表之謂也', 13, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f034():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　刪第二十七　師姦切·與山通', 13, FADE))
    # 竹简
    for i in range(7):
        x = 208 + i * 16
        s.append('<path d="M%d,140 L%d,320" stroke="%s" stroke-width="1.2" fill="none"/>' % (x, x, INK))
    s.append('<path d="M202,164 L310,164 M202,296 L310,296" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE)
    # 削去右侧三简（虚线）
    for i in (5, 6):
        x = 208 + i * 16
        s.append('<path d="M%d,140 L%d,320" stroke="%s" stroke-width="0.9" stroke-dasharray="4 5" fill="none"/>' % (x, x, FADE))
    # 刀
    s.append('<path d="M352,150 L392,124" stroke="%s" stroke-width="1.8" fill="none"/>' % ZHE)
    s.append('<path d="M352,150 L338,166" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    s.append(T(384, 200, '剟而去之', 8.8, ZHE))
    s.append(T(96, 96, '說文：刪，剟也', 12, INK, 'start'))
    s.append(T(96, 122, '師姦切　文八', 9.5, FADE, 'start'))
    s.append(T(96, 200, '削者去其多余', 9.2, INK, 'start'))
    s.append(T(96, 224, '定者存其当存', 9.2, INK, 'start'))
    s.append(T(96, 262, '刪詩三百　去多存少', 9.0, FADE, 'start'))
    s.append(T(96, 286, '而詩之道反明', 9.0, FADE, 'start'))
    s.append(T(380, 386, '刪者，非削之謂，乃定之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f035():
    s = [svg_open()]
    s.append(T(380, 26, '集韻　平聲二　山第二十八　師間切·與刪通', 13, FADE))
    # 山
    s.append('<path d="M150,330 L236,222 L262,254 L300,196 L364,330" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    # 气
    for i, x in enumerate((252, 276, 300, 324, 348)):
        s.append('<path d="M%d,196 C%d,168 %d,148 %d,126" stroke="%s" stroke-width="1.2" fill="none"/>' % (x, x - 6, x + 6, x, ZHE if i == 2 else FADE))
    # 芽
    for x, y in ((252, 126), (300, 118), (348, 126)):
        s.append('<path d="M%d,126 L%d,112" stroke="%s" stroke-width="1" fill="none"/>' % (x, x, FADE))
        s.append('<circle cx="%d" cy="108" r="2.6" stroke="%s" stroke-width="0.9" fill="none"/>' % (x, FADE))
    s.append(T(300, 250, '宣', 13, ZHE))
    s.append(T(96, 96, '說文：山，宣也', 12, INK, 'start'))
    s.append(T(96, 122, '宣氣散生萬物　又姓', 9.5, FADE, 'start'))
    s.append(T(430, 160, '高者其形', 9.5, INK, 'start'))
    s.append(T(430, 184, '宣者其功', 9.5, INK, 'start'))
    s.append(T(430, 224, '氣自山出　物由之生', 9.2, FADE, 'start'))
    s.append(T(380, 384, '山者，非高之謂，乃宣之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f036():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷三　平聲三　先第一　蕭前切·與僊通', 13, FADE))
    # 路
    s.append('<path d="M120,330 L360,330" stroke="%s" stroke-width="1" fill="none"/>' % FADE)
    # 人 前行
    s.append('<circle cx="300" cy="212" r="8" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M300,220 L300,258" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M300,258 L292,292 M300,258 L310,292" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M300,232 L326,244 M300,236 L276,250" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 影（后）
    s.append('<path d="M292,292 L258,326" stroke="%s" stroke-width="0.8" stroke-dasharray="4 5" fill="none"/>' % FADE)
    s.append('<path d="M310,292 L282,326" stroke="%s" stroke-width="0.8" stroke-dasharray="4 5" fill="none"/>' % FADE)
    s.append('<path d="M338,270 L374,270" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    s.append('<path d="M374,270 L364,264 M374,270 L364,276" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    s.append(T(356, 256, '前', 9.5, ZHE))
    s.append(T(252, 300, '影在后', 8.4, FADE))
    s.append(T(96, 96, '說文：先，前進也', 12, INK, 'start'))
    s.append(T(96, 122, '一曰始也　又姓', 9.5, FADE, 'start'))
    s.append(T(430, 160, '前者对其后', 9.5, INK, 'start'))
    s.append(T(430, 184, '始者对其后之无', 9.5, INK, 'start'))
    s.append(T(430, 224, '足在前为前　时为始', 9.2, FADE, 'start'))
    s.append(T(380, 384, '先者，非前之謂，乃始之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f037():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷三　平聲三　僊第二　相然切·與先通', 13, FADE))
    # 断地线
    s.append('<path d="M120,322 L470,322" stroke="%s" stroke-width="0.9" fill="none"/>' % INK)
    # 人已离地
    s.append('<circle cx="318" cy="186" r="8" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M318,194 L318,246" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M318,246 L306,286 M318,246 L330,284" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M318,212 L296,232 M318,214 L342,228" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 故居
    s.append('<path d="M196,300 L226,272 L256,300" stroke="%s" stroke-width="1" fill="none"/>' % FADE)
    s.append('<path d="M206,300 L206,322 M246,300 L246,322" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE)
    s.append(T(226, 342, '故居', 8.4, FADE))
    s.append(T(318, 306, '去地半寸', 8.4, ZHE))
    s.append(T(96, 96, '說文：僊，長生㒨去', 12, INK, 'start'))
    s.append(T(96, 122, '隸作僊　通作仙', 9.5, FADE, 'start'))
    s.append(T(430, 160, '去此而他', 9.5, INK, 'start'))
    s.append(T(430, 184, '人不见其死', 9.5, INK, 'start'))
    s.append(T(430, 208, '遂谓之长生', 9.5, INK, 'start'))
    s.append(T(430, 244, '长生是果　迁是因', 9.0, FADE, 'start'))
    s.append(T(380, 386, '僊者，非不死之謂，乃遷之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f038():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷三　平聲三　蕭第三　先彫切·與宵通', 13, FADE))
    # 艾蒿
    s.append('<path d="M300,330 L300,150" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    for y, w in ((196, 34), (222, 30), (248, 26), (274, 22)):
        s.append('<path d="M300,%d C%d,%d %d,%d 300,%d" stroke="%s" stroke-width="1" fill="none"/>' % (y, 300 - w, y - 6, 300 - w // 2, y - 2, y + 8, INK))
        s.append('<path d="M300,%d C%d,%d %d,%d 300,%d" stroke="%s" stroke-width="1" fill="none"/>' % (y, 300 + w, y - 6, 300 + w // 2, y - 2, y + 8, INK))
    s.append('<path d="M300,150 L292,138 M300,150 L308,138" stroke="%s" stroke-width="0.9" fill="none"/>' % INK)
    # 气
    for x in (286, 300, 314):
        s.append('<path d="M%d,120 C%d,106 %d,96 %d,84" stroke="%s" stroke-width="0.8" fill="none"/>' % (x, x - 4, x + 4, x, FADE))
    s.append(T(96, 96, '說文：蕭，艾蒿也', 12, INK, 'start'))
    s.append(T(96, 122, '一曰肅也　亦國名　又姓', 9.5, FADE, 'start'))
    s.append(T(430, 160, '草之气清', 9.5, INK, 'start'))
    s.append(T(430, 184, '故名蕭', 9.5, INK, 'start'))
    s.append(T(430, 224, '人以草之气状人之容', 9.0, FADE, 'start'))
    s.append(T(380, 386, '蕭者，非艾之謂，乃肅之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f039():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷三　平聲三　宵第四　思邀切·與蕭通', 13, FADE))
    # 屋
    s.append('<path d="M182,206 L286,146 L390,206" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    s.append('<path d="M196,204 L196,318 M376,204 L376,318" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M182,318 L390,318" stroke="%s" stroke-width="1" fill="none"/>' % INK)
    # 窗（星点）
    for x, y in ((224, 232), (244, 250), (222, 268), (250, 286), (232, 300)):
        s.append('<circle cx="%d" cy="%d" r="1.6" stroke="%s" stroke-width="0.8" fill="none"/>' % (x, y, FADE))
    # 灯
    s.append('<path d="M330,286 L330,300" stroke="%s" stroke-width="1" fill="none"/>' % INK)
    s.append('<path d="M320,286 C320,268 340,268 340,286 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    s.append('<path d="M330,268 C324,258 336,252 330,242" stroke="%s" stroke-width="0.8" fill="none"/>' % ZHE)
    s.append(T(330, 336, '一灯微明', 8.4, ZHE))
    s.append(T(96, 96, '說文：宵，夜也', 12, INK, 'start'))
    s.append(T(96, 122, '从宀，宀下㝠也', 9.5, FADE, 'start'))
    s.append(T(430, 160, '夜在天上', 9.5, INK, 'start'))
    s.append(T(430, 184, '宵在檐下', 9.5, INK, 'start'))
    s.append(T(430, 224, '夜者天之暗', 9.0, FADE, 'start'))
    s.append(T(430, 244, '宵者人之暗', 9.0, FADE, 'start'))
    s.append(T(380, 384, '宵者，非夜之謂，乃屋下之暗之謂也', 12, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f040():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷三　平聲三　爻第五　何交切·與宵通', 13, FADE))
    # 爻：两× 相叠
    for y0 in (176, 246):
        s.append('<path d="M252,%d L348,%d" stroke="%s" stroke-width="1.6" fill="none"/>' % (y0, y0 + 44, ZHE))
        s.append('<path d="M348,%d L252,%d" stroke="%s" stroke-width="1.6" fill="none"/>' % (y0, y0 + 44, ZHE))
    s.append('<path d="M300,152 L300,326" stroke="%s" stroke-width="0.6" stroke-dasharray="6 6" fill="none"/>' % FADE)
    s.append(T(300, 348, '交而后成卦', 8.8, FADE))
    s.append(T(96, 96, '說文：爻，交也', 12, INK, 'start'))
    s.append(T(96, 122, '象易六爻頭交也', 9.5, FADE, 'start'))
    s.append(T(430, 160, '两画相交', 9.5, INK, 'start'))
    s.append(T(430, 184, '卦乃可起', 9.5, INK, 'start'))
    s.append(T(430, 224, '交而不乱', 9.0, FADE, 'start'))
    s.append(T(430, 244, '乃成卦', 9.0, FADE, 'start'))
    s.append(T(380, 386, '爻者，非畫之謂，乃交之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f041():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷三　平聲三　豪第六　乎刀切·與肴通', 13, FADE))
    # 豕背
    s.append('<path d="M200,282 C210,238 260,222 320,232 C364,240 386,266 388,290" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append('<path d="M200,282 L386,290" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M388,290 L396,308 M388,290 L394,310" stroke="%s" stroke-width="1" fill="none"/>' % INK)
    s.append('<circle cx="200" cy="272" r="4" stroke="%s" stroke-width="1" fill="none"/>' % INK)
    # 鬣
    for i in range(9):
        x = 230 + i * 16
        h = 44 if i != 5 else 62
        s.append('<path d="M%d,238 L%d,%d" stroke="%s" stroke-width="1.2" fill="none"/>' % (x, x - 2, 238 - h, ZHE if i == 5 else INK))
    s.append(T(310, 148, '一毛粗如筆管', 8.6, ZHE))
    s.append(T(96, 96, '說文：豪，豕鬛如筆管者', 11.6, INK, 'start'))
    s.append(T(96, 122, '籕从豕　或省', 9.5, FADE, 'start'))
    s.append(T(430, 200, '毛之硬者曰豪', 9.2, INK, 'start'))
    s.append(T(430, 224, '人之强者曰豪杰', 9.2, INK, 'start'))
    s.append(T(430, 256, '豪之名，自毛始', 9.0, FADE, 'start'))
    s.append(T(380, 380, '豪者，非大之謂，乃毛之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f042():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷三　平聲三　歌第七　居何切·與戈通', 13, FADE))
    # 人
    s.append('<circle cx="272" cy="214" r="11" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M272,225 L272,272" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M272,272 L262,306 M272,272 L284,304" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M272,240 L248,256 M272,242 L288,228" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 声三缕
    for i, dy in enumerate((0, 14, 28)):
        s.append('<path d="M283,%d C%d,%d %d,%d %d,%d" stroke="%s" stroke-width="1" fill="none"/>' % (220 + i * 6, 306 + i * 8, 208 + dy, 336, 214 + dy, 358, 200 + dy, ZHE if i == 1 else FADE))
    # 简（词）
    s.append('<path d="M420,180 L436,174 L436,286 L420,292 Z" stroke="%s" stroke-width="1" fill="none"/>' % INK)
    for y in (194, 210, 226, 242, 258):
        s.append('<path d="M423,%d L433,%d" stroke="%s" stroke-width="0.7" fill="none"/>' % (y, y - 4, FADE))
    s.append(T(428, 312, '詞在其上', 8.4, FADE))
    s.append(T(96, 96, '說文：歌，詠也', 12, INK, 'start'))
    s.append(T(96, 122, '或从言　古作可', 9.5, FADE, 'start'))
    s.append(T(96, 200, '声者气', 9.2, INK, 'start'))
    s.append(T(96, 222, '詠者言', 9.2, INK, 'start'))
    s.append(T(96, 250, '气出而有節', 9.0, FADE, 'start'))
    s.append(T(96, 270, '歌乃成', 9.0, FADE, 'start'))
    s.append(T(380, 380, '歌者，非聲之謂，乃詠之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f043():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷三　平聲三　戈第八　古禾切·與歌通', 13, FADE))
    # 柲（柄）
    s.append('<path d="M286,326 L300,206" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    # 横刃
    s.append('<path d="M300,206 L352,196" stroke="%s" stroke-width="2" fill="none"/>' % ZHE)
    s.append('<path d="M300,206 C300,220 316,226 324,218" stroke="%s" stroke-width="1" fill="none"/>' % ZHE)
    s.append(T(354, 214, '平頭', 9, ZHE))
    s.append(T(340, 186, '横刃', 8.4, FADE))
    # 柄尾镦
    s.append('<path d="M286,326 L280,340 L292,340 Z" stroke="%s" stroke-width="0.9" fill="none"/>' % INK)
    s.append(T(96, 96, '說文：戈，平頭也', 12, INK, 'start'))
    s.append(T(96, 122, '古禾切　文二十六', 9.5, FADE, 'start'))
    s.append(T(96, 200, '兵者其类', 9.2, INK, 'start'))
    s.append(T(96, 222, '平頭者其形', 9.2, INK, 'start'))
    s.append(T(96, 250, '横刃而不刺', 9.0, FADE, 'start'))
    s.append(T(96, 270, '故曰平頭', 9.0, FADE, 'start'))
    s.append(T(380, 380, '戈者，非兵之謂，乃平頭之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f044():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷三　平聲三　麻第九　謨加切·與歌戈通', 13, FADE))
    # 屋
    s.append('<path d="M160,196 L246,142 L332,196" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append('<path d="M172,196 L172,300 M320,196 L320,300" stroke="%s" stroke-width="1" fill="none"/>' % INK)
    s.append('<path d="M160,300 L332,300" stroke="%s" stroke-width="0.9" fill="none"/>' % INK)
    # 麻束
    for i in range(5):
        x = 190 + i * 10
        s.append('<path d="M%d,242 L%d,296" stroke="%s" stroke-width="1.1" fill="none"/>' % (x, x - 2, INK))
    s.append('<path d="M186,254 L232,254" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE)
    s.append('<path d="M188,240 L192,228 M200,240 L204,226 M212,240 L216,228" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE)
    # 沤麻池
    s.append('<path d="M262,270 L306,270" stroke="%s" stroke-width="1" fill="none"/>' % FADE)
    s.append('<path d="M266,278 L302,278" stroke="%s" stroke-width="1" fill="none"/>' % FADE)
    for x in (272, 288):
        s.append('<path d="M%d,262 L%d,274" stroke="%s" stroke-width="1" fill="none"/>' % (x, x, INK))
    s.append(T(284, 292, '漚麻', 7.8, FADE))
    s.append(T(210, 322, '一束麻　在檐下', 8.4, ZHE))
    s.append(T(96, 96, '說文：麻，與林同', 12, INK, 'start'))
    s.append(T(96, 122, '人所治，在屋下　亦姓', 9.5, FADE, 'start'))
    s.append(T(430, 160, '草生于野', 9.5, INK, 'start'))
    s.append(T(430, 184, '麻成于屋', 9.5, INK, 'start'))
    s.append(T(430, 224, '治之而后可用', 9.0, FADE, 'start'))
    s.append(T(380, 380, '麻者，非草之謂，乃治之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f045():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷三　平聲三　陽第十　余章切·與唐通', 13, FADE))
    # 山
    s.append('<path d="M140,318 L300,150 L470,318" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    # 南坡受光（斜线）
    for i in range(7):
        a = 0.18 + i * 0.09
        x1 = 300 - (300 - 140) * a
        y1 = 150 + (318 - 150) * a
        s.append('<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.9" fill="none"/>' % (x1, y1, x1 + 16, y1 + 8, ZHE))
    s.append(T(196, 300, '南坡受光', 8.4, ZHE))
    s.append(T(404, 300, '北坡在影', 8.4, FADE))
    # 日
    s.append('<circle cx="112" cy="180" r="13" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    for dx, dy in ((0, -22), (0, 22), (-22, 0), (22, 0)):
        s.append('<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.8" fill="none"/>' % (112 + dx, 180 + dy, 112 + dx * 1.5, 180 + dy * 1.5, ZHE))
    s.append(T(96, 96, '說文：陽，高明也', 12, INK, 'start'))
    s.append(T(96, 122, '又姓　古作昜', 9.5, FADE, 'start'))
    s.append(T(430, 190, '日者其源', 9.5, INK, 'start'))
    s.append(T(430, 214, '向者其位', 9.5, INK, 'start'))
    s.append(T(430, 246, '向之则明', 9.0, FADE, 'start'))
    s.append(T(430, 264, '背之则暗', 9.0, FADE, 'start'))
    s.append(T(380, 380, '陽者，非日之謂，乃向明之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f046():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷三　平聲三　唐第十一　徒郎切·與陽通', 13, FADE))
    # 人
    s.append('<circle cx="270" cy="212" r="10" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M270,222 L270,268" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M270,268 L260,302 M270,268 L282,300" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M270,238 L250,252 M270,240 L288,228" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 大言（涡）
    for i, (x2, y0, y1) in enumerate(((316, 196, 250), (340, 188, 258), (364, 180, 266))):
        s.append('<path d="M286,222 C310,%d %d,%d %d,%d" stroke="%s" stroke-width="1" fill="none"/>' % (y0 - 4, x2 - 8, y0, x2, (y0 + y1) / 2, ZHE if i == 1 else FADE))
        s.append('<path d="M286,224 C310,%d %d,%d %d,%d" stroke="%s" stroke-width="1" fill="none"/>' % (y1 + 4, x2 - 8, y1, x2, (y0 + y1) / 2, ZHE if i == 1 else FADE))
    s.append(T(352, 176, '大言', 9, ZHE))
    # 简
    s.append('<path d="M420,206 L438,198 L438,286 L420,294 Z" stroke="%s" stroke-width="1" fill="none"/>' % INK)
    for y in (216, 232, 248, 264):
        s.append('<path d="M423,%d L435,%d" stroke="%s" stroke-width="0.7" fill="none"/>' % (y, y - 4, FADE))
    s.append(T(96, 96, '說文：唐，大言也', 12, INK, 'start'))
    s.append(T(96, 122, '又國名　亦姓', 9.5, FADE, 'start'))
    s.append(T(96, 200, '国名朝代之名', 9.2, INK, 'start'))
    s.append(T(96, 222, '皆后起之借', 9.2, INK, 'start'))
    s.append(T(96, 250, '其字之本', 9.0, FADE, 'start'))
    s.append(T(96, 270, '只一句大话', 9.0, FADE, 'start'))
    s.append(T(380, 380, '唐者，非國之謂，乃大言之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f047():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　庚第十二　居行切·與耕清通', 13, FADE))
    # 田
    s.append('<path d="M176,342 L420,342" stroke="%s" stroke-width="1" fill="none"/>' % INK)
    # 禾穗
    for i in range(4):
        x = 224 + i * 48
        s.append('<path d="M%d,340 L%d,214" stroke="%s" stroke-width="1.2" fill="none"/>' % (x, x + 4, INK))
        for k in range(5):
            y = 226 + k * 12
            s.append('<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.9" fill="none"/>' % (x + 4, y, x - 6, y - 10, ZHE))
            s.append('<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.9" fill="none"/>' % (x + 4, y, x + 14, y - 10, ZHE))
    s.append(T(300, 190, '穗已實而垂', 8.4, ZHE))
    s.append(T(96, 96, '說文：庚，位西方', 11.6, INK, 'start'))
    s.append(T(96, 122, '象秋時萬物庚庚有實', 9.5, FADE, 'start'))
    s.append(T(430, 160, '天干紀时', 9.5, INK, 'start'))
    s.append(T(430, 184, '时以物候为验', 9.5, INK, 'start'))
    s.append(T(430, 216, '万物成实', 9.2, FADE, 'start'))
    s.append(T(430, 236, '乃谓之庚', 9.2, FADE, 'start'))
    s.append(T(380, 380, '庚者，非干名之謂，乃成實之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f048():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　耕第十三　古莖切·與庚清通', 13, FADE))
    # 井字田
    for y in (200, 250, 300):
        s.append('<path d="M200,%d L400,%d" stroke="%s" stroke-width="1" fill="none"/>' % (y, y, INK))
    for x in (200, 266, 334, 400):
        s.append('<path d="M%d,190 L%d,310" stroke="%s" stroke-width="1" fill="none"/>' % (x, x, INK))
    # 公田（中）
    s.append('<path d="M272,206 L328,244 M328,206 L272,244" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE)
    s.append(T(300, 232, '公', 8.4, ZHE))
    s.append(T(300, 326, '一井八家　中为公田', 8.6, FADE))
    s.append(T(96, 96, '說文：耕，犂也', 12, INK, 'start'))
    s.append(T(96, 122, '一曰古者井田　故从井', 9.5, FADE, 'start'))
    s.append(T(430, 160, '犂者其器', 9.5, INK, 'start'))
    s.append(T(430, 184, '井者其制', 9.5, INK, 'start'))
    s.append(T(430, 216, '力出于众', 9.2, FADE, 'start'))
    s.append(T(430, 236, '耕乃成耕', 9.2, FADE, 'start'))
    s.append(T(380, 380, '耕者，非犂之謂，乃井之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f049():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　清第十四　親盈切·與庚耕通', 13, FADE))
    # 池
    s.append('<path d="M186,196 C220,186 240,214 300,208 C360,202 380,190 414,198" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M186,196 L186,300 M414,198 L414,300" stroke="%s" stroke-width="0.9" fill="none"/>' % INK)
    s.append('<path d="M186,300 L414,300" stroke="%s" stroke-width="1" fill="none"/>' % INK)
    # 底石（可见）
    for x, y in ((222, 288), (252, 292), (286, 286), (320, 292), (356, 288), (388, 292)):
        s.append('<ellipse cx="%d" cy="%d" rx="9" ry="4" stroke="%s" stroke-width="0.8" fill="none"/>' % (x, y, FADE))
    s.append(T(300, 316, '底石可数　水澄见底', 8.6, ZHE))
    # 水纹
    for y in (228, 252, 276):
        s.append('<path d="M216,%d C244,%d 276,%d 304,%d" stroke="%s" stroke-width="0.6" fill="none"/>' % (y, y - 5, y + 5, y, FADE))
    s.append(T(96, 96, '說文：清，朖也', 12, INK, 'start'))
    s.append(T(96, 122, '澂水之貌', 9.5, FADE, 'start'))
    s.append(T(430, 160, '潔者去其污', 9.5, INK, 'start'))
    s.append(T(430, 184, '澄者见其底', 9.5, INK, 'start'))
    s.append(T(430, 216, '水澄则朗', 9.2, FADE, 'start'))
    s.append(T(430, 236, '朗则清', 9.2, FADE, 'start'))
    s.append(T(380, 380, '清者，非潔之謂，乃澄之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f050():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　青第十五　倉經切·與清通', 13, FADE))
    # 环：木→火→丹→青
    nodes = [('木', 300, 150, INK), ('火', 402, 226, ZHE), ('丹', 300, 316, ZHE), ('青', 198, 226, INK)]
    for i in range(4):
        x1, y1 = nodes[i][1], nodes[i][2]
        x2, y2 = nodes[(i + 1) % 4][1], nodes[(i + 1) % 4][2]
        s.append('<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="0.9" stroke-dasharray="5 5" fill="none"/>' % (x1, y1, x2, y2, FADE))
    for name, x, y, col in nodes:
        s.append('<circle cx="%d" cy="%d" r="22" stroke="%s" stroke-width="1.2" fill="none"/>' % (x, y, col))
        s.append(T(x, y + 3, name, 12, col))
    s.append(T(300, 250, '生', 10, ZHE))
    s.append(T(96, 96, '說文：青，東方色也', 11.8, INK, 'start'))
    s.append(T(96, 122, '木生火　从生丹', 9.5, FADE, 'start'))
    s.append(T(430, 340, '色者其见', 9.0, INK, 'start'))
    s.append(T(430, 358, '生者其所以见', 8.8, FADE, 'start'))
    s.append(T(380, 398, '青者，非色之謂，乃生之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f051():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　蒸第十六　諸仍切·與登通', 13, FADE))
    # 麻株（折断）
    s.append('<path d="M238,342 L238,236" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    s.append('<path d="M238,236 L214,196 M238,236 L262,200" stroke="%s" stroke-width="1" fill="none"/>' % FADE)
    s.append('<path d="M238,268 L208,258 M238,292 L212,296 M238,314 L216,322" stroke="%s" stroke-width="0.9" fill="none"/>' % FADE)
    # 抽出中榦
    s.append('<path d="M298,340 L298,180" stroke="%s" stroke-width="1.6" fill="none"/>' % ZHE)
    s.append('<path d="M298,180 L290,168 M298,180 L306,168" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE)
    s.append('<path d="M292,264 L304,258" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append('<path d="M286,340 L310,340" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE)
    s.append(T(240, 360, '折之', 8.2, FADE))
    s.append(T(330, 268, '中榦', 8.6, ZHE))
    s.append(T(96, 96, '說文：蒸，折麻中榦也', 11.6, INK, 'start'))
    s.append(T(96, 122, '或省　文十二', 9.5, FADE, 'start'))
    s.append(T(430, 160, '气之蒸为烝', 9.5, INK, 'start'))
    s.append(T(430, 184, '麻之榦为蒸', 9.5, INK, 'start'))
    s.append(T(430, 216, '二字形近', 9.0, FADE, 'start'))
    s.append(T(430, 236, '义则分', 9.0, FADE, 'start'))
    s.append(T(380, 384, '蒸者，非氣之謂，乃榦之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f052():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　登第十七　都騰切·與蒸通', 13, FADE))
    # 车
    s.append('<path d="M220,300 L400,300" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M252,300 L252,254 M368,300 L368,254" stroke="%s" stroke-width="1" fill="none"/>' % INK)
    s.append('<path d="M252,254 L368,254" stroke="%s" stroke-width="0.9" fill="none"/>' % INK)
    s.append('<circle cx="258" cy="312" r="14" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<circle cx="362" cy="312" r="14" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    # 人 据车
    s.append('<circle cx="418" cy="212" r="9" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    s.append('<path d="M418,221 C412,240 408,262 404,276" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    s.append('<path d="M404,276 L436,290 M404,276 L376,292" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    s.append('<path d="M414,236 L400,254 M414,238 L392,248" stroke="%s" stroke-width="1" fill="none"/>' % ZHE)
    s.append(T(276, 232, '两手据车　一足已上', 8.2, ZHE))
    s.append(T(96, 96, '說文：登，上車也', 12, INK, 'start'))
    s.append(T(96, 122, '从豆，象登車形', 9.5, FADE, 'start'))
    s.append(T(96, 200, '升者自下而上', 9.2, INK, 'start'))
    s.append(T(96, 222, '登者有所据而上', 9.0, INK, 'start'))
    s.append(T(96, 252, '据车则登', 8.8, FADE, 'start'))
    s.append(T(96, 272, '凭空则升', 8.8, FADE, 'start'))
    s.append(T(380, 380, '登者，非升之謂，乃上車之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f053():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　尤第十八　于求切·與侯幽通', 13, FADE))
    # 门閡
    s.append('<path d="M300,120 L300,330 M300,120 L392,120 L392,330" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append('<path d="M300,230 L392,230" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE)
    s.append(T(392, 344, '閡', 9.0, INK))
    # 乙 芽 抵閡
    s.append('<path d="M250,330 C250,300 262,278 278,262 C288,250 292,240 300,232" stroke="%s" stroke-width="1.3" fill="none"/>' % ZHE)
    s.append('<path d="M266,296 C280,290 290,282 298,272" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    s.append(T(246, 344, '乙　草木屈曲欲出', 8.2, ZHE, 'start'))
    s.append(T(96, 96, '說文：尤，異也', 12, INK, 'start'))
    s.append(T(96, 120, '乙欲出而見閡', 9.5, FADE, 'start'))
    s.append(T(96, 142, '見閡則顯其尤異者也', 9.0, FADE, 'start'))
    s.append(T(96, 200, '一曰甚也　過也', 8.8, INK, 'start'))
    s.append(T(96, 222, '同户有疣：說文贅也', 8.6, INK, 'start'))
    s.append(T(96, 246, '一肉附体　故为过为甚', 8.4, FADE, 'start'))
    s.append(T(380, 380, '尤者，非異之謂，乃顯之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f054():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　矦第十九　胡侯切·與尤幽通', 13, FADE))
    # 两柱
    s.append('<path d="M250,110 L250,330 M410,110 L410,330" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    # 张布
    s.append('<path d="M250,116 L410,116 L410,300 L250,300 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 布上熊 简笔
    s.append('<circle cx="330" cy="182" r="13" stroke="%s" stroke-width="1" fill="none"/>' % ZHE)
    s.append('<path d="M312,172 L306,164 M348,172 L354,164" stroke="%s" stroke-width="1" fill="none"/>' % ZHE)
    s.append('<path d="M330,195 L330,226 M330,226 L316,250 M330,226 L344,250" stroke="%s" stroke-width="1" fill="none"/>' % ZHE)
    # 矢
    s.append('<path d="M462,300 L352,192" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M352,192 L364,193 M352,192 L356,204" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append('<path d="M446,285 L438,270 M454,292 L446,277 M462,300 L454,285" stroke="%s" stroke-width="0.8" fill="none"/>' % INK)
    s.append(T(268, 340, '張布　矢在其下', 8.2, ZHE))
    s.append(T(96, 96, '說文：春饗所䠶矦也', 11.5, INK, 'start'))
    s.append(T(96, 120, '从人从厂，象張布', 9.0, FADE, 'start'))
    s.append(T(96, 142, '矢在其下', 9.0, FADE, 'start'))
    s.append(T(96, 196, '天子射熊虎豹', 8.6, INK, 'start'))
    s.append(T(96, 216, '諸侯射熊豕虎', 8.6, INK, 'start'))
    s.append(T(96, 236, '大夫射麋　士射鹿豕', 8.4, INK, 'start'))
    s.append(T(96, 262, '所射之布　即所守之份', 8.2, ZHE, 'start'))
    s.append(T(380, 380, '侯者，非爵之謂，乃射之的之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f055():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　幽第二十　於虬切·與尤侯通', 13, FADE))
    s.append('<path d="M180,330 L292,150 L372,262 L412,214 L540,330" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M292,150 L286,330 M372,262 L366,330" stroke="%s" stroke-width="0.5" fill="none"/>' % FADE)
    # 微光 in 山坳
    s.append('<path d="M344,286 C352,296 360,306 366,318" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE)
    s.append('<circle cx="344" cy="284" r="3" stroke="%s" stroke-width="0.8" fill="none"/>' % ZHE)
    # 鹿影
    s.append('<path d="M404,318 C412,300 424,296 432,302 M432,302 L440,318 M432,302 L430,290 M430,290 L426,282 M430,290 L436,283" stroke="%s" stroke-width="1" fill="none"/>' % FADE)
    s.append(T(392, 340, '鹿影', 8.0, FADE))
    s.append(T(96, 96, '說文：幽，隱也', 12, INK, 'start'))
    s.append(T(96, 130, '同户六義', 9.0, FADE, 'start'))
    s.append(T(96, 152, '微也　黑色　深也', 8.6, INK, 'start'))
    s.append(T(96, 172, '鹿鳴聲　牝鹿', 8.6, INK, 'start'))
    s.append(T(96, 196, '皆「不显」之屬', 8.4, ZHE, 'start'))
    s.append(T(96, 232, '从山，从幺幺', 8.6, INK, 'start'))
    s.append(T(96, 252, '山之微者', 8.4, FADE, 'start'))
    s.append(T(380, 380, '幽者，非隱之謂，乃微之謂也', 12.5, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f056():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　侵第二十一　千㝷切·與覃談鹽添咸銜嚴凡通', 13, FADE))
    # 地面与扫痕
    s.append('<path d="M160,300 L560,300" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    for i, x in enumerate(range(196, 545, 34)):
        s.append('<path d="M%d,300 C%d,294 %d,294 %d,300" stroke="%s" stroke-width="0.6" fill="none"/>' % (x, x+8, x+20, x+26, FADE))
    # 人持帚
    s.append('<circle cx="200" cy="196" r="9" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    s.append('<path d="M200,205 C196,228 196,252 200,274" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    s.append('<path d="M200,274 L182,300 M200,274 L216,300" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    s.append('<path d="M204,226 L246,262" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    s.append('<path d="M244,258 L262,290" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    s.append('<path d="M248,262 L272,286 M252,266 L278,284 M256,270 L282,282" stroke="%s" stroke-width="0.7" fill="none"/>' % ZHE)
    s.append(T(196, 344, '持帚而埽　一步一進', 8.2, ZHE))
    s.append(T(96, 96, '說文：侵，漸進也', 11.5, INK, 'start'))
    s.append(T(96, 120, '从人，又持帚', 9.0, FADE, 'start'))
    s.append(T(96, 142, '若埽之進', 9.0, FADE, 'start'))
    s.append(T(96, 196, '一曰五穀不升', 8.6, INK, 'start'))
    s.append(T(96, 216, '謂之大侵', 8.6, INK, 'start'))
    s.append(T(96, 240, '饑亦如帚之掃', 8.2, FADE, 'start'))
    s.append(T(380, 380, '侵者，非犯之謂，乃漸進之謂也', 12.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f057():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　覃第二十二　徒南切·與侵談鹽添咸銜嚴凡通', 13, FADE))
    # 案
    s.append('<path d="M300,318 L440,318" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    # 碗
    s.append('<path d="M330,318 C332,296 344,284 370,284 C396,284 408,296 410,318" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M330,318 L410,318" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 长气 一缕 绵延
    s.append('<path d="M370,284 C366,262 380,250 374,230 C368,210 384,198 378,176 C374,158 388,148 384,130" stroke="%s" stroke-width="1" fill="none"/>' % ZHE)
    s.append('<path d="M370,284 C376,258 362,244 370,222 C378,200 362,188 370,166" stroke="%s" stroke-width="0.55" fill="none"/>' % FADE)
    s.append(T(392, 336, '味之久者曰覃', 8.2, ZHE))
    s.append(T(96, 96, '說文：覃，長味也', 11.5, INK, 'start'))
    s.append(T(96, 120, '引詩：實覃實訏', 9.0, FADE, 'start'))
    s.append(T(96, 144, '穀實既長且大', 8.4, FADE, 'start'))
    s.append(T(96, 196, '同户：潭　楚人名深曰潭', 8.4, INK, 'start'))
    s.append(T(96, 216, '譚　大也', 8.4, INK, 'start'))
    s.append(T(96, 236, '含　嗛也', 8.4, INK, 'start'))
    s.append(T(96, 262, '皆「積而不盡」之屬', 8.2, ZHE, 'start'))
    s.append(T(380, 380, '覃者，非深之謂，乃長味之謂也', 12.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f058():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　談第二十三　徒甘切·與侵覃鹽添咸銜嚴凡通', 13, FADE))
    # 两席
    s.append('<path d="M210,320 L330,320 L318,340 L222,340 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M430,320 L550,320 L538,340 L442,340 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 两碗
    s.append('<path d="M252,320 C254,304 264,296 278,296 C292,296 302,304 304,320" stroke="%s" stroke-width="1" fill="none"/>' % INK)
    s.append('<path d="M478,320 C480,304 490,296 504,296 C518,296 528,304 530,320" stroke="%s" stroke-width="1" fill="none"/>' % INK)
    # 往来之线 two arrows
    s.append('<path d="M322,246 C360,238 400,238 434,246" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    s.append('<path d="M434,246 L420,240 M434,246 L424,252" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    s.append('<path d="M434,272 C400,280 360,280 322,272" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    s.append('<path d="M322,272 L336,266 M322,272 L332,279" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    s.append(T(380, 356, '有来有往', 8.4, ZHE))
    s.append(T(96, 96, '說文：談，語也', 11.5, INK, 'start'))
    s.append(T(96, 122, '言：一人之辭', 8.6, FADE, 'start'))
    s.append(T(96, 142, '談：二人相對', 8.6, ZHE, 'start'))
    s.append(T(96, 196, '同户：郯　東海縣', 8.4, INK, 'start'))
    s.append(T(96, 216, '惔　憂也　倓　安也', 8.4, INK, 'start'))
    s.append(T(96, 236, '淡　水貌　炎　大言炎炎', 8.2, INK, 'start'))
    s.append(T(96, 262, '一韻之中　四氣俱備', 8.2, FADE, 'start'))
    s.append(T(380, 380, '談者，非言之謂，乃相語之謂也', 12.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f059():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　鹽第二十四　余廉切·與侵覃談添咸銜嚴凡通', 13, FADE))
    # 海平线
    s.append('<path d="M150,304 L560,304" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    for x in range(166, 556, 40):
        s.append('<path d="M%d,304 C%d,298 %d,298 %d,304" stroke="%s" stroke-width="0.5" fill="none"/>' % (x, x+8, x+20, x+28, FADE))
    # 灶
    s.append('<path d="M300,304 L300,262 L400,262 L400,304" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M330,304 C334,290 342,286 350,286 C358,286 366,290 370,304" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE)
    # 釜
    s.append('<path d="M318,262 C318,246 330,238 350,238 C370,238 382,246 382,262" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 白气 成柱
    s.append('<path d="M350,238 C346,214 356,200 352,180 C348,160 360,148 356,128" stroke="%s" stroke-width="0.9" fill="none"/>' % FADE)
    s.append('<path d="M350,238 C354,216 344,202 350,182 C356,162 346,150 350,132" stroke="%s" stroke-width="0.6" fill="none"/>' % FADE)
    s.append(T(352, 344, '煮海為鹽　白氣成柱', 8.2, ZHE))
    s.append(T(96, 96, '說文：鹽，鹹也', 11.5, INK, 'start'))
    s.append(T(96, 120, '古者宿沙初作煮海鹽', 9.0, FADE, 'start'))
    s.append(T(96, 196, '同户：檐·閻·阽·爓', 8.4, INK, 'start'))
    s.append(T(96, 216, '皆「邊」之屬', 8.4, ZHE, 'start'))
    s.append(T(96, 240, '廉：仄也，一曰自檢也', 8.2, INK, 'start'))
    s.append(T(96, 260, '堂之側隅　有棱故為廉', 7.8, FADE, 'start'))
    s.append(T(380, 380, '鹽者，非鹹之謂，乃煮海之謂也', 12.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f060():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　沾第二十五　他兼切·與鹽添嚴咸銜凡通', 13, FADE))
    # 山口
    s.append('<path d="M150,300 L258,150 L300,240 L342,150 L450,300" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    # 水流
    s.append('<path d="M300,240 C292,268 308,282 300,300" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    s.append('<path d="M300,300 C282,318 316,330 300,346" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    # 两岸草 密/疏
    for x, h in [(268, 12), (280, 9), (320, 13), (334, 8), (300, 6)]:
        s.append('<path d="M%d,300 C%d,%d %d,%d %d,%d" stroke="%s" stroke-width="0.8" fill="none"/>' % (x, x-3, 300-h, x+3, 300-h-4, x+1, 300-h-10, ZHE))
    for x, h in [(256, 5), (272, 4), (326, 5), (342, 4)]:
        s.append('<path d="M%d,346 C%d,%d %d,%d %d,%d" stroke="%s" stroke-width="0.7" fill="none"/>' % (x, x-2, 346-h, x+2, 346-h-2, x+1, 346-h-6, FADE))
    s.append(T(300, 226, '水出壺關', 7.6, FADE))
    s.append(T(400, 336, '近水处草密　远则疏', 7.6, ZHE, 'start'))
    s.append(T(96, 96, '說文：沾，水名', 11.0, INK, 'start'))
    s.append(T(96, 118, '水出壺關　東入淇', 8.6, FADE, 'start'))
    s.append(T(96, 140, '一曰：沾，益也', 8.8, ZHE, 'start'))
    s.append(T(96, 196, '同户：添，益也', 8.6, INK, 'start'))
    s.append(T(96, 216, '通作沾', 8.4, FADE, 'start'))
    s.append(T(96, 240, '今人言「沾光」', 8.2, INK, 'start'))
    s.append(T(380, 380, '沾者，非濕之謂，乃益之謂也', 12.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f061():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　嚴第二十六　魚杴切·與鹽添咸銜凡通', 13, FADE))
    # 符节自上下
    s.append('<path d="M356,80 L404,80 L404,128 L356,128 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M380,88 L380,120" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    s.append('<path d="M380,130 L380,168" stroke="%s" stroke-width="0.6" stroke-dasharray="6 5" fill="none"/>' % FADE)
    # 吏 承之疾走
    s.append('<circle cx="380" cy="196" r="9" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    s.append('<path d="M380,205 C374,226 372,248 376,272" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    s.append('<path d="M376,272 L352,308 M376,272 L400,306" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    s.append('<path d="M378,222 L406,196 M378,222 L348,200" stroke="%s" stroke-width="1" fill="none"/>' % ZHE)
    # 疾走线
    for i, y in enumerate([286, 300, 314]):
        s.append('<path d="M430,%d L470,%d" stroke="%s" stroke-width="0.5" fill="none"/>' % (y, y, FADE))
    s.append(T(380, 344, '一令既下　承者不敢缓', 8.2, ZHE))
    s.append(T(96, 96, '說文：嚴，教命急也', 11.0, INK, 'start'))
    s.append(T(96, 120, '教者上所施', 8.6, FADE, 'start'))
    s.append(T(96, 140, '命者上所出', 8.6, FADE, 'start'))
    s.append(T(96, 164, '急則嚴', 8.6, ZHE, 'start'))
    s.append(T(96, 210, '同户：巖　嶔巖險也', 8.4, INK, 'start'))
    s.append(T(96, 230, '凝　寒也', 8.4, INK, 'start'))
    s.append(T(96, 250, '厂　隿射所蔽者也', 8.2, INK, 'start'))
    s.append(T(96, 274, '嚴之象　為山為冰', 8.0, FADE, 'start'))
    s.append(T(380, 380, '嚴者，非威之謂，乃教令之急之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f062():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　咸第二十七　胡䜛切·與鹽添嚴銜凡通', 13, FADE))
    # 口
    s.append('<path d="M340,170 C352,152 388,152 400,170 C388,188 352,188 340,170 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    # 三圈外扩
    for i, r in enumerate([44, 74, 104]):
        s.append('<circle cx="370" cy="170" r="%d" stroke="%s" stroke-width="%s" fill="none"/>' % (r, FADE, "0.8" if i == 0 else "0.6"))
    s.append('<path d="M370,170 L370,120 M370,170 L418,137 M370,170 L418,203 M370,170 L322,203 M370,170 L322,137" stroke="%s" stroke-width="0.5" stroke-dasharray="4 4" fill="none"/>' % FADE)
    s.append(T(370, 288, '从口　从戍　戍悉也', 8.4, ZHE))
    s.append(T(96, 96, '說文：咸，皆也，悉也', 11.0, INK, 'start'))
    s.append(T(96, 124, '咸：无一不及', 8.8, ZHE, 'start'))
    s.append(T(96, 148, '鹹：北方味也', 8.8, INK, 'start'))
    s.append(T(96, 170, '同音而兩義　集韻猶分', 7.8, FADE, 'start'))
    s.append(T(96, 212, '同户：讒　譖也', 8.4, INK, 'start'))
    s.append(T(96, 232, '嵒　山巖也', 8.4, INK, 'start'))
    s.append(T(96, 252, '攕　好手貌', 8.4, INK, 'start'))
    s.append(T(96, 276, '咸韻之字　多在口邊', 8.0, FADE, 'start'))
    s.append(T(380, 380, '咸者，非味之謂，乃皆之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f063():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　銜第二十八　行乎監切·與鹽添嚴咸凡通', 13, FADE))
    # 马首 侧
    s.append('<path d="M250,300 C256,262 276,238 306,230 C330,224 344,236 342,256 C340,272 324,282 300,286" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M306,230 L312,196 M320,232 L330,200 M332,236 L346,210" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append('<path d="M342,256 C360,262 376,268 392,272" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 勒 口中
    s.append('<circle cx="318" cy="250" r="3.5" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append('<path d="M298,270 L346,264" stroke="%s" stroke-width="1.6" fill="none"/>' % ZHE)
    # 缰
    s.append('<path d="M344,262 C400,250 470,246 520,262" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    s.append('<path d="M300,268 C264,282 246,300 240,318" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE)
    s.append(T(368, 246, '勒在口中', 7.8, ZHE))
    s.append(T(96, 96, '說文：馬勒口中', 11.0, INK, 'start'))
    s.append(T(96, 120, '从金　从行', 8.8, FADE, 'start'))
    s.append(T(96, 142, '銜行馬者也', 8.8, FADE, 'start'))
    s.append(T(96, 190, '含：容之', 8.6, INK, 'start'))
    s.append(T(96, 210, '銜：制之', 8.6, ZHE, 'start'))
    s.append(T(96, 236, '自如是容　受制是勒', 8.0, FADE, 'start'))
    s.append(T(96, 268, '衫·巉·巖·欃并在', 8.2, INK, 'start'))
    s.append(T(380, 380, '銜者，非含之謂，乃勒之謂也', 12.0, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f064():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷四　平聲四　凡第二十九　符咸切·與鹽添嚴咸銜通', 13, FADE))
    # 散物
    for cx, cy in [(300,200),(340,180),(390,196),(420,228),(370,250),(320,246)]:
        s.append('<circle cx="%d" cy="%d" r="7" stroke="%s" stroke-width="0.9" fill="none"/>' % (cx, cy, INK))
    # 一绳括之
    s.append('<path d="M256,300 C270,230 300,160 360,150 C420,142 460,190 466,250 C470,290 440,318 400,322 C356,326 290,306 262,282" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    s.append('<path d="M262,282 C252,292 246,300 244,310" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    s.append('<path d="M244,310 C240,318 238,324 236,330" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    s.append(T(372, 344, '一绳绕而括結於中', 8.2, ZHE))
    s.append(T(96, 96, '說文：凡，最栝也', 11.0, INK, 'start'))
    s.append(T(96, 120, '从二，二偶也', 8.6, FADE, 'start'))
    s.append(T(96, 140, '从了，了古及字', 8.6, FADE, 'start'))
    s.append(T(96, 190, '咸：盡及　在事', 8.6, INK, 'start'))
    s.append(T(96, 210, '凡：總括　在言', 8.6, ZHE, 'start'))
    s.append(T(96, 236, '書之發端用「凡」', 8.2, FADE, 'start'))
    s.append(T(96, 268, '平聲五十七韻　至此而盡', 7.8, INK, 'start'))
    s.append(T(380, 380, '凡者，非皆之謂，乃括之謂也', 12.0, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f065():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　蕫第一　覩動切·獨用', 13, FADE))
    # 鼎
    s.append('<path d="M300,214 L440,214 L440,252 C440,296 418,318 370,318 C322,318 300,296 300,252 Z" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M300,232 L440,232" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE)
    s.append('<path d="M330,318 L326,338 M370,318 L370,340 M410,318 L416,338" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M300,246 C286,254 282,262 280,274 M440,246 C454,254 458,262 460,274" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    # 草 生鼎足间 根出
    s.append('<path d="M370,340 C368,318 372,300 370,282" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    s.append('<path d="M370,300 C356,292 350,280 350,268 M370,312 C384,304 390,292 390,280" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE)
    s.append(T(376, 268, '', 8, ZHE))
    s.append(T(300, 356, '鼎蕫　杜林曰蕅根', 8.2, ZHE))
    s.append(T(96, 96, '說文：蕫，艸名', 11.0, INK, 'start'))
    s.append(T(96, 120, '鼎蕫也', 9.0, FADE, 'start'))
    s.append(T(96, 142, '杜林曰：蕅根', 9.0, FADE, 'start'))
    s.append(T(96, 192, '同户：董，正也、督也', 8.4, INK, 'start'))
    s.append(T(96, 212, '通作董', 8.4, FADE, 'start'))
    s.append(T(96, 236, '草为本　督为借', 8.2, ZHE, 'start'))
    s.append(T(96, 268, '上聲五十五韻　自蕫始', 7.8, INK, 'start'))
    s.append(T(380, 380, '蕫者，非督之謂，乃草之謂也', 12.0, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f066():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　腫第二　主勇切·獨用', 13, FADE))
    # 臂
    s.append('<path d="M270,300 C272,270 278,240 300,222 C322,204 350,200 376,206 C412,214 448,232 486,244" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M270,300 C270,314 286,322 306,318 C340,312 404,296 486,268" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 肿起块
    s.append('<path d="M366,208 C360,190 372,176 390,176 C408,176 418,190 414,208" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    s.append('<path d="M356,214 C358,232 374,242 390,242" stroke="%s" stroke-width="0.6" stroke-dasharray="3 3" fill="none"/>' % ZHE)
    s.append('<path d="M370,176 C372,166 388,166 390,176" stroke="%s" stroke-width="0.5" fill="none"/>' % FADE)
    s.append(T(392, 168, '癰', 8.6, ZHE))
    s.append(T(300, 348, '一處突起　成塊而痛', 8.2, ZHE))
    s.append(T(96, 96, '說文：腫，癰也', 11.5, INK, 'start'))
    s.append(T(96, 122, '大者其形', 8.6, FADE, 'start'))
    s.append(T(96, 142, '癰者其病', 8.6, ZHE, 'start'))
    s.append(T(96, 188, '同户：踵　追也', 8.4, INK, 'start'))
    s.append(T(96, 208, '宂　散也（反训）', 8.4, INK, 'start'))
    s.append(T(96, 232, '聚与散　一韵首尾', 8.0, FADE, 'start'))
    s.append(T(96, 262, '拱二十九　斂手也', 7.8, INK, 'start'))
    s.append(T(380, 380, '腫者，非大之謂，乃癰之謂也', 12.0, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f067():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　講第三　古項切·獨用', 13, FADE))
    # 两绳各有手
    s.append('<path d="M180,250 C230,248 290,258 344,254" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M540,250 C490,248 430,258 376,254" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 结
    s.append('<path d="M344,254 C356,238 368,238 368,254 C368,272 352,272 344,254" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    s.append('<path d="M368,254 C382,238 392,238 392,254 C392,272 376,272 368,254" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    s.append('<path d="M360,240 L376,268 M360,268 L374,240" stroke="%s" stroke-width="0.6" fill="none"/>' % FADE)
    # 解 一线松
    s.append('<path d="M392,254 C420,262 448,268 470,262" stroke="%s" stroke-width="0.8" stroke-dasharray="5 4" fill="none"/>' % FADE)
    s.append(T(380, 296, '两造相持　讲而解之', 8.2, ZHE))
    s.append(T(96, 96, '說文：講，和解也', 11.2, INK, 'start'))
    s.append(T(96, 122, '一曰：謀也　習也', 8.6, FADE, 'start'))
    s.append(T(96, 146, '解其結曰和', 8.4, INK, 'start'))
    s.append(T(96, 166, '商其事曰謀', 8.4, INK, 'start'))
    s.append(T(96, 186, '反復而熟曰習', 8.4, INK, 'start'))
    s.append(T(96, 220, '同户：港　耩　虹　棓', 8.2, INK, 'start'))
    s.append(T(96, 244, '傋·慃　佷戾不媚', 8.2, FADE, 'start'))
    s.append(T(380, 380, '講者，非說之謂，乃和解之謂也', 12.0, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f068():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　紙第四　掌氏切·與㫖止通', 13, FADE))
    # 浆池
    s.append('<path d="M180,300 L180,246 C180,232 214,224 250,224 C286,224 320,232 320,246 L320,300" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M186,262 C210,252 250,250 312,258" stroke="%s" stroke-width="0.5" fill="none"/>' % FADE)
    s.append('<path d="M186,278 C212,270 252,268 312,274" stroke="%s" stroke-width="0.5" fill="none"/>' % FADE)
    # 帘抄起
    s.append('<path d="M348,250 L512,250 L512,286 L348,286 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M356,258 L506,258" stroke="%s" stroke-width="0.6" fill="none"/>' % FADE)
    s.append('<path d="M360,270 L502,270" stroke="%s" stroke-width="0.4" fill="none"/>' % FADE)
    s.append('<path d="M348,286 L336,300 M512,286 L524,300" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE)
    s.append('<path d="M330,214 C360,206 470,206 520,214" stroke="%s" stroke-width="0.8" stroke-dasharray="5 4" fill="none"/>' % ZHE)
    s.append(T(430, 316, '一帘抄起　平滑如砥', 8.2, ZHE))
    s.append(T(96, 96, '說文：紙，絮一苫也', 11.2, INK, 'start'))
    s.append(T(96, 122, '釋名：紙，砥也', 8.8, FADE, 'start'))
    s.append(T(96, 142, '平滑如砥', 8.8, FADE, 'start'))
    s.append(T(96, 188, '古以擣絮', 8.4, INK, 'start'))
    s.append(T(96, 208, '蔡倫後以敝罔樹膚', 8.2, INK, 'start'))
    s.append(T(96, 234, '一字之訓　記一變革', 8.0, ZHE, 'start'))
    s.append(T(96, 266, '紙·旨·止　三韻通', 7.6, FADE, 'start'))
    s.append(T(380, 380, '紙者，非帛之謂，乃絮之謂也', 12.0, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f069():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　㫖第五　軫視切·與紙止通', 13, FADE))
    # 豆 食器
    s.append('<path d="M320,214 L440,214 L440,252 C440,296 418,316 380,316 C342,316 320,296 320,252 Z" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M320,232 L440,232" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE)
    s.append('<path d="M340,316 L336,338 M380,316 L380,340 M420,316 L424,338" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 羹面
    s.append('<path d="M330,244 C356,238 404,238 430,244" stroke="%s" stroke-width="0.6" fill="none"/>' % FADE)
    # 匕 匙
    s.append('<path d="M386,200 C394,190 410,190 416,200 C410,210 394,210 386,200 Z" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    s.append('<path d="M386,206 L352,246" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    s.append(T(400, 178, '匕', 8.6, ZHE))
    s.append(T(380, 356, '一豆一匕　甘旨在口', 8.2, ZHE))
    s.append(T(96, 96, '說文：旨，美也', 11.5, INK, 'start'))
    s.append(T(96, 122, '味之美者曰旨', 8.6, FADE, 'start'))
    s.append(T(96, 146, '甘旨　旨酒', 8.6, FADE, 'start'))
    s.append(T(96, 190, '同户：恉　意也', 8.6, INK, 'start'))
    s.append(T(96, 212, '通作旨', 8.4, INK, 'start'))
    s.append(T(96, 236, '本義在味　借義在心', 8.0, ZHE, 'start'))
    s.append(T(96, 268, '指·履·几·匕并在', 7.6, FADE, 'start'))
    s.append(T(380, 380, '旨者，非意之謂，乃美之謂也', 12.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f070():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　止第六　渚市切·與紙旨通', 13, FADE))
    # 地线
    s.append('<path d="M170,300 L560,300" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    for x in range(186, 556, 30):
        s.append('<path d="M%d,300 L%d,312" stroke="%s" stroke-width="0.4" fill="none"/>' % (x, x-6, FADE))
    # 草木 出土
    s.append('<path d="M368,300 C368,262 364,214 370,166" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M370,214 C344,196 330,176 326,150 M370,232 C398,214 414,192 418,164" stroke="%s" stroke-width="0.9" fill="none"/>' % INK)
    # 根
    s.append('<path d="M368,300 C356,318 340,330 326,340 M368,300 C380,320 396,332 412,342 M368,300 C366,322 366,340 362,356" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    s.append(T(342, 352, '址　下基', 8.4, ZHE, 'start'))
    s.append(T(96, 96, '說文：止，下基也', 11.2, INK, 'start'))
    s.append(T(96, 122, '象艸木出有址', 8.8, FADE, 'start'))
    s.append(T(96, 146, '故以為足', 8.8, FADE, 'start'))
    s.append(T(96, 190, '一曰：已也（借）', 8.6, ZHE, 'start'))
    s.append(T(96, 214, '足至則止', 8.4, INK, 'start'))
    s.append(T(96, 238, '基為本　停為借', 8.0, FADE, 'start'))
    s.append(T(96, 268, '趾·齒·耳·沚·畤并在', 7.6, INK, 'start'))
    s.append(T(380, 380, '止者，非停之謂，乃址之謂也', 12.0, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f071():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　尾第七　武斐切·獨用', 13, FADE))
    # 人侧立
    s.append(C(360, 128, 15, INK, 1.2))
    s.append('<path d="M360,144 C360,178 358,206 356,232" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append(L(356, 168, 384, 196, 1.0))
    s.append(L(356, 168, 330, 194, 1.0))
    s.append(L(356, 232, 344, 282, 1.1))
    s.append(L(356, 232, 372, 282, 1.1))
    # 身后垂毛（到毛）
    s.append('<path d="M342,150 C322,158 308,176 300,200 C294,218 296,236 306,248" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    s.append('<path d="M330,176 C316,186 310,200 314,214 M336,196 C322,208 318,222 324,234" stroke="%s" stroke-width="0.6" fill="none"/>' % ZHE)
    s.append(T(268, 258, '尾　毛在尸後', 8.6, ZHE, 'start'))
    s.append(L(268, 282, 560, 282, 1.0, FADE))
    s.append(T(96, 96, '說文：尾，微也', 11.2, INK, 'start'))
    s.append(T(96, 122, '从到毛在尸後', 8.8, FADE, 'start'))
    s.append(T(96, 146, '古人或飾系尾', 8.8, FADE, 'start'))
    s.append(T(96, 170, '西南夷亦然', 8.8, FADE, 'start'))
    s.append(T(96, 206, '微者其形　後者其位', 8.4, ZHE, 'start'))
    s.append(T(96, 230, '序至尾而盡者，借為末', 8.0, INK, 'start'))
    s.append(T(96, 254, '尾·匪·鬼·虫·隹 皆古', 7.6, FADE, 'start'))
    s.append(T(380, 380, '尾者，非末之謂，乃毛之在後之謂也', 12.0, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f072():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　語第八　偶舉切·獨用', 13, FADE))
    # 案
    s.append(R(250, 214, 220, 6, INK, 1.0))
    s.append(L(268, 220, 268, 290, 1.0))
    s.append(L(452, 220, 452, 290, 1.0))
    # 简
    s.append(R(316, 184, 30, 30, FADE, 0.9))
    s.append(L(321, 194, 341, 194, 0.5, FADE))
    s.append(L(321, 204, 341, 204, 0.5, FADE))
    # 左人
    for cx, dx in ((228, -1), (492, 1)):
        s.append(C(cx, 128, 13, INK, 1.1))
        s.append('<path d="M%s,141 C%s,172 %s,192 %s,214" stroke="%s" stroke-width="1.2" fill="none"/>' % (cx, cx, cx, cx + dx * 4, INK))
        s.append(L(cx, 158, cx + dx * 22, 182, 1.0))
        s.append(L(cx + dx * 4, 214, cx + dx * 4, 214, 0.6))
    s.append(L(228, 214, 212, 290, 1.0))
    s.append(L(228, 214, 246, 290, 1.0))
    s.append(L(492, 214, 476, 290, 1.0))
    s.append(L(492, 214, 510, 290, 1.0))
    s.append(T(360, 330, '說文：論也　二人相對而論', 8.4, FADE))
    s.append(T(96, 96, '語：論也（非言之謂）', 11.0, INK, 'start'))
    s.append(T(96, 122, '言者一人之辭', 8.6, FADE, 'start'))
    s.append(T(96, 146, '語者二人之交', 8.6, FADE, 'start'))
    s.append(T(96, 180, '齬：齒不相值也', 8.6, ZHE, 'start'))
    s.append(T(96, 202, '論不合，如齒之不值', 8.0, INK, 'start'))
    s.append(T(96, 236, '與·許·擧·胥　皆相與之義', 7.8, FADE, 'start'))
    s.append(L(96, 282, 560, 282, 0.8, FADE))
    s.append(T(380, 380, '語者，非言之謂，乃論之謂也', 12.0, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f073():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　噳第九　五矩切·獨用', 13, FADE))
    s.append(L(150, 300, 580, 300, 1.1, INK))
    deer = ((250, 1), (380, -1), (500, 1))
    for cx, f in deer:
        p = lambda v: cx + v * f
        # 身：臀高 肩低
        s.append('<path d="M%d,226 C%d,196 %d,192 %d,206 L%d,230 C%d,236 %d,236 %d,226 Z" '
                 'stroke="%s" stroke-width="1.0" fill="none"/>'
                 % (p(-56), p(-42), p(-4), p(22), p(26), p(4), p(-34), p(-56), INK))
        # 颈与头
        s.append('<path d="M%d,206 L%d,178" stroke="%s" stroke-width="1.0" fill="none"/>' % (p(22), p(44), INK))
        s.append(C(p(50), 174, 7, INK, 1.0))
        # 角
        s.append(L(p(46), 167, p(38), 146, 0.7, ZHE))
        s.append(L(p(52), 167, p(56), 146, 0.7, ZHE))
        # 四足
        for x in (-46, -32, 8, 20):
            s.append(L(p(x), 230, p(x - 2), 298, 0.9))
        # 尾
        s.append(L(p(-56), 216, p(-64), 240, 0.6, FADE))
    s.append(T(360, 330, '說文：麋鹿群口相聚皃　群口相向', 8.4, FADE))
    s.append(T(96, 96, '噳：麋鹿群口相聚', 11.0, INK, 'start'))
    s.append(T(96, 120, '今通行作麌　从鹿从吳', 8.4, FADE, 'start'))
    s.append(T(96, 152, '聚者人之合', 8.4, INK, 'start'))
    s.append(T(96, 174, '噳者鹿之就', 8.4, INK, 'start'))
    s.append(T(96, 208, '武：止戈為武', 8.8, ZHE, 'start'))
    s.append(T(96, 230, '楚莊王曰定功戢兵', 7.6, FADE, 'start'))
    s.append(T(96, 254, '父：家長率教者', 7.8, FADE, 'start'))
    s.append(T(380, 380, '噳者，非聚之謂，乃鹿羣相就之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f074():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　姥第十　滿補切·獨用', 13, FADE))
    s.append(L(150, 300, 580, 300, 1.0, INK))
    # 老妇侧坐（坐于矮榻）
    s.append(R(300, 258, 74, 8, FADE, 0.9))
    s.append(C(320, 150, 14, INK, 1.1))
    s.append('<path d="M320,164 C318,196 316,220 314,246" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M314,246 L348,252" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M314,220 L342,206" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    # 杖
    s.append(L(360, 206, 366, 296, 0.9, ZHE))
    s.append(T(374, 214, '杖', 8.0, ZHE, 'start'))
    # 幼者
    s.append(C(430, 196, 9, FADE, 0.9))
    s.append(L(430, 205, 430, 250, 0.9, FADE))
    s.append(L(430, 250, 422, 298, 0.8, FADE))
    s.append(L(430, 250, 438, 298, 0.8, FADE))
    s.append(T(268, 330, '姥：女老稱　母者生我，姥者年高', 8.4, FADE))
    s.append(T(96, 96, '姥：女老稱，亦姓', 11.0, INK, 'start'))
    s.append(T(96, 124, '今吳語稱老婦曰姥姥', 8.2, FADE, 'start'))
    s.append(T(96, 152, '娒·姆：女師也', 8.2, INK, 'start'))
    s.append(T(96, 174, '姥以年　姆以教', 8.0, INK, 'start'))
    s.append(T(96, 208, '古：从十口識前言者', 8.4, ZHE, 'start'))
    s.append(T(96, 230, '戶：半門曰戸', 8.2, FADE, 'start'))
    s.append(T(96, 254, '土：地之吐生物者', 7.8, FADE, 'start'))
    s.append(T(380, 380, '姥者，非母之謂，乃女老之稱之謂也', 11.6, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f075():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　薺第十一　在禮切·獨用', 13, FADE))
    s.append(L(200, 300, 580, 300, 1.0, INK))
    # 基生叶：五片，叶身含两曲线
    leafs = ((-130, 92), (-76, 120), (0, 130), (76, 120), (130, 92))
    for dx, h in leafs:
        tipx, tipy = 380 + dx, 300 - h
        s.append('<path d="M380,300 Q%d,%d %d,%d Q%d,%d 380,300 Z" stroke="%s" stroke-width="0.9" fill="none"/>'
                 % (380 + int(dx * 0.42), 300 - int(h * 1.25), tipx, tipy,
                    380 + int(dx * 0.72), 300 - int(h * 0.42), INK))
        s.append(L(380, 300, tipx, tipy, 0.5, FADE))
        for k in (0.5, 0.78):
            mx, my = 380 + int(dx * k), 300 - int(h * k * 0.9)
            s.append(L(mx, my, mx + (5 if dx > 0 else -5), my - 7, 0.5, FADE))
    # 花茎与花
    s.append(L(380, 300, 380, 200, 0.9, INK))
    s.append(L(380, 226, 360, 208, 0.7, INK))
    s.append(L(380, 226, 400, 208, 0.7, INK))
    for x, y in ((360, 206), (380, 198), (400, 206)):
        s.append(C(x, y, 3.0, ZHE, 0.8))
    s.append(T(380, 334, '薺：艸名　今之薺菜　訓止三字', 8.6, FADE))
    s.append(T(96, 96, '薺：艸名（訓止三字）', 11.0, INK, 'start'))
    s.append(T(96, 122, '字从艸，齊聲', 8.4, FADE, 'start'))
    s.append(T(96, 146, '齊者等也，薺者草也', 8.4, INK, 'start'))
    s.append(T(96, 180, '一韵亦多宮室：', 8.2, ZHE, 'start'))
    s.append(T(96, 202, '陛：升高階　邸：屬國舍', 7.8, INK, 'start'))
    s.append(T(96, 224, '禰：親廟也', 7.8, INK, 'start'))
    s.append(T(96, 256, '禮：履也，事神致福', 7.8, FADE, 'start'))
    s.append(T(380, 380, '薺者，非齊之謂，乃艸名之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f076():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　蠏第十二　下買切·獨用', 13, FADE))
    # 蟹身
    s.append('<path d="M322,224 C322,200 348,190 376,192 C406,190 432,202 434,226 C434,252 400,264 378,264 C352,264 322,250 322,224 Z" '
             'stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append(L(340, 214, 416, 214, 0.5, FADE))
    # 眼
    s.append(C(360, 204, 2.4, INK, 0.8))
    s.append(C(396, 204, 2.4, INK, 0.8))
    # 八足：四对
    legs = ((326, 220, 268, 196), (322, 234, 262, 236), (324, 248, 266, 282), (330, 256, 292, 300),
            (430, 220, 488, 196), (434, 234, 494, 236), (432, 248, 490, 282), (426, 256, 464, 300))
    for x1, y1, x2, y2 in legs:
        s.append(L(x1, y1, x2, y2, 1.0))
        s.append(L(x2, y2, x2 + (8 if x2 > 380 else -8), y2 + 10, 0.6, FADE))
    # 二敖（钳）
    s.append(L(332, 206, 288, 176, 1.2))
    s.append('<path d="M288,176 C276,166 282,152 296,156 C306,158 306,172 296,178 Z" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(L(424, 206, 470, 176, 1.2))
    s.append('<path d="M470,176 C482,166 476,152 462,156 C452,158 452,172 462,178 Z" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(T(286, 142, '敖（鉗）', 8.0, ZHE))
    s.append(T(474, 142, '敖（鉗）', 8.0, ZHE))
    s.append(T(378, 320, '說文：二敖八足，旁行　非蛇鮮之穴無所庇', 8.2, FADE))
    s.append(T(380, 348, '→ 旁行', 9.0, ZHE))
    s.append(T(96, 96, '蠏：蟲名（通作䲒）', 11.0, INK, 'start'))
    s.append(T(96, 122, '二敖：兩鉗', 8.4, INK, 'start'))
    s.append(T(96, 144, '八足：四對', 8.4, INK, 'start'))
    s.append(T(96, 166, '旁行：橫行', 8.4, INK, 'start'))
    s.append(T(96, 200, '不自穴，庇蛇鮮之穴', 8.0, FADE, 'start'))
    s.append(T(96, 230, '買：从网貝', 8.2, ZHE, 'start'))
    s.append(T(96, 252, '罷：从网能', 8.0, FADE, 'start'))
    s.append(T(380, 380, '蠏者，非蟲之謂，乃二敖八足之謂也', 11.6, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f077():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　駭第十三　下楷切·獨用', 13, FADE))
    s.append(L(140, 302, 600, 302, 1.0, INK))
    # 身
    s.append('<path d="M248,232 C248,206 320,198 390,216 C398,220 398,238 390,244 C330,256 262,254 248,232 Z" '
             'stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 颈
    s.append('<path d="M388,218 C396,196 410,178 424,166" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    # 头
    s.append('<path d="M424,166 C436,156 456,156 464,166 C470,174 458,180 444,178 C432,176 422,174 424,166 Z" '
             'stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(L(452, 160, 464, 168, 0.5, FADE))
    s.append(L(426, 160, 420, 146, 0.7, ZHE))
    # 后二足
    s.append(L(268, 240, 262, 300, 1.0))
    s.append(L(296, 250, 292, 300, 1.0))
    # 前：一立一抬
    s.append(L(356, 248, 352, 300, 1.0))
    s.append('<path d="M382,242 L398,262 L414,246" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 尾
    s.append('<path d="M248,232 C232,246 226,266 232,282" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE)
    # 人
    s.append(C(512, 190, 10, INK, 1.0))
    s.append(L(512, 200, 514, 250, 1.1))
    s.append(L(514, 250, 502, 300, 1.0))
    s.append(L(514, 250, 526, 300, 1.0))
    s.append(L(512, 218, 478, 190, 0.9))
    s.append('<path d="M478,190 C466,180 460,172 458,168" stroke="%s" stroke-width="0.5" fill="none"/>' % FADE)
    s.append(T(392, 326, '說文：驚也　馬驚則人駭', 8.4, FADE))
    s.append(T(96, 96, '駭：說文驚也', 11.0, INK, 'start'))
    s.append(T(96, 120, '字从馬　馬驚而後人驚', 8.2, FADE, 'start'))
    s.append(T(96, 152, '駴：疾雷擊鼓曰駴', 8.4, ZHE, 'start'))
    s.append(T(96, 174, '驚之至，比於雷', 8.0, INK, 'start'))
    s.append(T(96, 206, '鍇：九江謂鐵曰鍇', 7.8, FADE, 'start'))
    s.append(T(96, 228, '矲：短也（與矮相應）', 7.8, FADE, 'start'))
    s.append(T(380, 380, '駭者，非驚之謂，乃馬驚之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f078():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　賄第十四　虎猥切·獨用', 13, FADE))
    s.append(L(150, 300, 590, 300, 1.0, INK))
    # 案
    s.append(R(300, 232, 130, 6, INK, 1.0))
    s.append(L(316, 238, 316, 300, 1.0))
    s.append(L(414, 238, 414, 300, 1.0))
    # 束帛：三层横卷
    for i, y in enumerate((226, 214, 202)):
        w = 92 + (6 if i == 0 else 0)
        s.append('<path d="M%d,%d C%d,%d %d,%d %d,%d C%d,%d %d,%d %d,%d Z" stroke="%s" stroke-width="0.9" fill="none"/>'
                 % (365 - w / 2, y, 365 - w / 2 - 4, y - 9, 365 + w / 2 + 4, y - 9, 365 + w / 2, y,
                    365 + w / 2 + 4, y + 9, 365 - w / 2 - 4, y + 9, 365 - w / 2, y, INK))
    s.append(L(340, 202, 340, 240, 0.5, ZHE))
    s.append(L(392, 202, 392, 240, 0.5, ZHE))
    s.append(T(365, 190, '帛', 8.4, ZHE))
    # 奉者
    s.append(C(506, 176, 10, INK, 1.0))
    s.append(L(506, 186, 500, 236, 1.1))
    s.append(L(500, 236, 490, 298, 1.0))
    s.append(L(500, 236, 510, 298, 1.0))
    s.append(L(504, 202, 448, 214, 1.0))
    s.append(L(448, 214, 430, 230, 0.9))
    s.append(T(318, 330, '說文：財也　古者聘問有賄', 8.4, FADE))
    s.append(T(96, 96, '賄：說文財也', 11.0, INK, 'start'))
    s.append(T(96, 120, '貨以易，賄以贈', 8.4, INK, 'start'))
    s.append(T(96, 144, '聘問有賄　禮中之財', 8.2, FADE, 'start'))
    s.append(T(96, 178, '磊：衆石也（四十字）', 8.2, ZHE, 'start'))
    s.append(T(96, 200, '瘣：病也，譬彼瘣木', 7.8, INK, 'start'))
    s.append(T(96, 222, '辠：秦改作罪', 7.8, FADE, 'start'))
    s.append(T(96, 244, '一韵多病·醜·罪', 7.6, FADE, 'start'))
    s.append(T(380, 380, '賄者，非貨之謂，乃財之為禮者之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f079():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　海第十五　許亥切·獨用', 13, FADE))
    # 海面
    s.append('<path d="M120,300 C180,288 240,306 300,298 C360,290 420,308 480,298 C530,292 580,302 610,296" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    s.append('<path d="M150,316 C210,308 270,322 330,314 C390,306 450,322 510,314 C550,310 580,318 600,314" stroke="%s" stroke-width="0.5" fill="none"/>' % FADE)
    # 百川自左右入
    for x1, y1 in ((214, 156), (252, 178), (292, 162), (556, 158), (520, 180), (486, 166)):
        s.append('<path d="M%d,%d C%d,%d %d,%d %d,%d" stroke="%s" stroke-width="0.6" fill="none"/>'
                 % (x1, y1, x1 + 10, y1 + 70, 380 + (x1 - 340) * 0.4, 230, 380 + (x1 - 340) * 0.2, 292, FADE))
    s.append(T(380, 288, '海', 16.0, ZHE))
    s.append(T(380, 346, '說文：天池也，以納百川者', 8.6, FADE))
    s.append(T(96, 96, '海：說文天池也', 11.2, INK, 'start'))
    s.append(T(96, 122, '以納百川者', 8.8, INK, 'start'))
    s.append(T(96, 148, '不言其大，言其受', 8.4, ZHE, 'start'))
    s.append(T(96, 182, '待：俟也（一户二十字）', 8.0, INK, 'start'))
    s.append(T(96, 204, '改：更也　宰：辠人執事', 7.6, FADE, 'start'))
    s.append(T(96, 226, '亥：荄也，十月微陽', 7.6, FADE, 'start'))
    s.append(T(380, 380, '海者，非水之謂，乃納百川之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f080():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　軫第十六　止忍切·獨用', 13, FADE))
    s.append(L(150, 300, 600, 300, 1.0, INK))
    # 车箱
    s.append('<path d="M296,206 L296,266 L470,266 L470,206" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append(L(296, 206, 470, 206, 1.0))
    # 车辕
    s.append(L(470, 244, 552, 232, 1.1))
    s.append(L(470, 262, 552, 250, 1.1))
    # 轮
    s.append(C(330, 290, 22, INK, 1.1))
    s.append(C(330, 290, 6, INK, 0.8))
    s.append(C(438, 290, 22, INK, 1.1))
    s.append(C(438, 290, 6, INK, 0.8))
    # 轸：车后横木加粗
    s.append('<path d="M290,268 L290,196 M296,268 L296,196" stroke="%s" stroke-width="2.6" fill="none"/>' % ZHE)
    # 标注引力线
    s.append(L(242, 196, 288, 200, 0.6, ZHE))
    s.append(T(206, 190, '軫（車後横木）', 8.4, ZHE))
    s.append(T(206, 214, '木在車後，車賴以止', 7.6, FADE))
    s.append(T(380, 334, '說文：車後横木，亦姓　俗作[ ]非是', 8.2, FADE))
    s.append(T(96, 96, '軫：車後横木', 11.0, INK, 'start'))
    s.append(T(96, 120, '非車之全體，乃車之一木', 8.2, FADE, 'start'))
    s.append(T(96, 152, '五户六十九字', 8.4, ZHE, 'start'))
    s.append(T(96, 174, '一户三十九，余四户三十', 7.8, INK, 'start'))
    s.append(T(96, 206, '忍：能也（非徒受）', 8.0, INK, 'start'))
    s.append(T(96, 228, '胤：繼也　腎：水藏', 7.6, FADE, 'start'))
    s.append(T(380, 380, '軫者，非車之謂，乃車後横木之謂也', 11.6, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f081():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　準第十七　主尹切·獨用', 13, FADE))
    # 水器（矩形皿）与水面
    s.append(R(250, 210, 220, 76, INK, 1.1))
    s.append(L(250, 240, 470, 240, 1.4, ZHE))
    for x in (290, 340, 390, 440):
        s.append(L(x, 240, x + 10, 236, 0.5, ZHE))
    s.append(T(360, 266, '水', 11.0, ZHE))
    # 水平基准线延长
    s.append('<path d="M210,240 L250,240 M470,240 L520,240" stroke="%s" stroke-width="0.6" fill="none"/>' % FADE)
    # 匠人持器
    s.append(C(520, 150, 10, INK, 1.0))
    s.append(L(520, 160, 506, 208, 1.1))
    s.append(L(506, 208, 496, 286, 1.0))
    s.append(L(506, 208, 520, 286, 1.0))
    s.append(L(516, 176, 480, 190, 0.9))
    s.append(T(360, 316, '說文：平也　取水之面以為則', 8.4, FADE))
    s.append(T(96, 96, '準：說文平也', 11.0, INK, 'start'))
    s.append(T(96, 120, '字从水，隼聲', 8.4, FADE, 'start'))
    s.append(T(96, 144, '平者水之平', 8.6, ZHE, 'start'))
    s.append(T(96, 168, '俗作准非是', 8.2, INK, 'start'))
    s.append(T(96, 200, '四十二户，承軫之并', 8.2, INK, 'start'))
    s.append(T(96, 222, '愍：痛也（三十一字）', 7.8, FADE, 'start'))
    s.append(T(96, 244, '蠢：蟲動　筍：竹胎', 7.6, FADE, 'start'))
    s.append(T(380, 380, '準者，非平之謂，乃水之平之謂也', 11.6, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f082():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　吻第十八　武粉切·獨用', 13, FADE))
    s.append('<path d="M318,108 C346,102 372,114 382,140 C386,152 380,160 372,164 '
             'C376,172 382,180 384,188 C386,196 378,200 370,200 '
             'C376,206 380,212 378,220 C376,228 366,232 356,230 '
             'C344,252 320,250 310,232 C300,214 298,186 300,158 C302,138 308,120 318,108 Z" '
             'stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append(T(330, 150, '目', 7.6, FADE))
    s.append(T(352, 186, '鼻', 7.4, FADE))
    # 唇：上下两线加粗
    s.append('<path d="M370,200 C376,206 380,212 378,220" stroke="%s" stroke-width="2.2" fill="none"/>' % ZHE)
    s.append('<path d="M360,222 C366,226 372,226 378,220" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(L(398, 210, 372, 208, 0.6, ZHE))
    s.append(T(404, 208, '口邊', 8.2, ZHE, 'start'))
    # 边与边合
    s.append('<path d="M440,206 C456,198 472,198 488,206" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE)
    s.append('<path d="M440,212 C456,206 472,206 488,212" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE)
    s.append(T(464, 232, '吻合：邊與邊合', 7.6, FADE))
    s.append(T(360, 320, '說文：口邊也　或作肳㗃呅', 8.4, FADE))
    s.append(T(96, 96, '吻：說文口邊也', 11.0, INK, 'start'))
    s.append(T(96, 120, '口者全體，吻者其際', 8.2, FADE, 'start'))
    s.append(T(96, 152, '四户四十字——户之最少', 8.0, ZHE, 'start'))
    s.append(T(96, 174, '广韻吻韵九小韵，集韵四户', 7.6, INK, 'start'))
    s.append(T(96, 206, '忿：悁也　憤：懣也', 7.8, INK, 'start'))
    s.append(T(96, 228, '粉：傅面者也', 7.8, FADE, 'start'))
    s.append(T(380, 380, '吻者，非口之謂，乃口邊之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f083():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　隱第十九　倚謹切·獨用', 13, FADE))
    # 阜（山崖）
    s.append('<path d="M260,300 C262,250 274,210 300,180 C326,152 358,140 386,142" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(L(260, 300, 386, 300, 0.8, FADE))
    for x in (250, 285, 320, 355):
        s.append(L(x, 300, x + 6, 288, 0.5, FADE))
    # 草木覆之
    for x in (300, 330, 360, 390, 420):
        s.append('<path d="M%d,196 C%d,170 %d,152 %d,144" stroke="%s" stroke-width="0.8" fill="none"/>' % (x, x - 4, x - 2, x + 4, FADE))
        s.append('<path d="M%d,168 C%d,160 %d,158 %d,152" stroke="%s" stroke-width="0.5" fill="none"/>' % (x, x - 12, x - 16, x - 20, FADE))
    # 所蔽之点
    s.append(C(330, 262, 4.2, ZHE, 1.0))
    s.append(L(360, 244, 340, 258, 0.6, ZHE))
    s.append(T(366, 240, '所蔽', 8.0, ZHE, 'start'))
    s.append(T(380, 336, '說文：蔽也，一曰安也　障而後安', 8.2, FADE))
    s.append(T(96, 96, '隱：說文蔽也', 11.0, INK, 'start'))
    s.append(T(96, 120, '藏者入而不見', 8.2, FADE, 'start'))
    s.append(T(96, 142, '蔽者障而不露', 8.2, ZHE, 'start'))
    s.append(T(96, 174, '隱二十四　謹二十三', 8.0, INK, 'start'))
    s.append(T(96, 196, '謹：慎也　惲：重厚也', 7.8, INK, 'start'))
    s.append(T(96, 218, '齓：男八歲女七歲', 7.6, FADE, 'start'))
    s.append(T(96, 240, '一字之訓，一部小兒之歷', 7.4, FADE, 'start'))
    s.append(T(380, 380, '隱者，非藏之謂，乃蔽之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f084():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　阮第二十　五逺切·獨用', 13, FADE))
    s.append(L(150, 300, 610, 300, 1.0, INK))
    # 两山
    s.append('<path d="M170,300 L250,190 L330,300" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M430,300 L510,190 L590,300" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 关隘（缺口处两柱与半开门）
    s.append(L(336, 300, 336, 204, 1.3))
    s.append(L(424, 300, 424, 204, 1.3))
    s.append(L(336, 204, 424, 204, 1.0))
    s.append('<path d="M336,204 L336,300" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    s.append('<path d="M336,208 L376,262" stroke="%s" stroke-width="1.4" fill="none"/>' % ZHE)
    s.append(T(380, 190, '五阮關', 9.0, ZHE))
    s.append(T(380, 232, '開', 10.0, ZHE))
    s.append(T(380, 336, '說文：代郡五阮開也　姓由地出', 8.2, FADE))
    s.append(T(96, 96, '阮：代郡五阮開也', 11.0, INK, 'start'))
    s.append(T(96, 120, '姓由關出，非關由姓', 8.2, FADE, 'start'))
    s.append(T(96, 152, '一韵多覆與卷：', 8.2, ZHE, 'start'))
    s.append(T(96, 174, '宛：屈艸自覆（三十四）', 7.8, INK, 'start'))
    s.append(T(96, 196, '綣：繾綣不相離散', 7.8, INK, 'start'))
    s.append(T(96, 218, '車與冠：幰·軬·冕', 7.6, FADE, 'start'))
    s.append(T(96, 240, '反：覆也　返：還也', 7.6, FADE, 'start'))
    s.append(T(380, 380, '阮者，非姓之謂，乃五阮之關之謂也', 11.6, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f085():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　混第二十一　戸袞切·獨用', 13, FADE))
    # 众流汇为宽水
    for i in range(3):
        y = 196 + i * 26
        s.append('<path d="M190,%d C260,%d 300,%d 360,%d C430,%d 480,%d 560,%d" stroke="%s" stroke-width="0.8" fill="none"/>'
                 % (y - 8, y - 16, y + 10, y, y - 12, y - 20, y - 8, ZHE if i == 1 else FADE))
    s.append('<path d="M150,282 C220,270 300,290 380,284 C450,278 520,290 590,282" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(T(380, 316, '說文：豐流也，一曰雜流　流盛則容眾', 8.2, FADE))
    s.append(T(96, 96, '混：說文豐流也', 11.0, INK, 'start'))
    s.append(T(96, 120, '雜流乃其一義，非其本', 8.0, FADE, 'start'))
    s.append(T(96, 152, '衮：天子享先王', 8.4, ZHE, 'start'))
    s.append(T(96, 174, '卷龍繡於下幅', 7.8, INK, 'start'))
    s.append(T(96, 206, '梱：門橛　囤：篅也', 7.8, INK, 'start'))
    s.append(T(96, 228, '本：蒲器，盛種', 7.6, FADE, 'start'))
    s.append(T(96, 250, '惛：懣不憭（水混目惛）', 7.4, FADE, 'start'))
    s.append(T(380, 380, '混者，非雜之謂，乃豐流之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f086():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　很第二十二　下懇切·獨用', 13, FADE))
    s.append(L(150, 300, 600, 300, 1.0, INK))
    # 左人：向前（左），面向左
    s.append(C(320, 176, 12, INK, 1.0))
    s.append('<path d="M320,188 C316,218 312,244 308,262" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(L(316, 204, 288, 216, 1.0))
    s.append(L(308, 262, 296, 298, 1.0))
    s.append(L(308, 262, 322, 298, 1.0))
    # 右人：向后牵（面向右，手回伸）
    s.append(C(468, 176, 12, INK, 1.0))
    s.append('<path d="M468,188 C474,218 478,244 482,262" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(L(472, 204, 430, 214, 1.0))
    s.append(L(482, 262, 470, 298, 1.0))
    s.append(L(482, 262, 496, 298, 1.0))
    # 绳（相牵）与断意
    s.append('<path d="M288,216 C340,190 390,190 430,214" stroke="%s" stroke-width="0.7" fill="none"/>' % ZHE)
    s.append(L(360, 196, 350, 208, 0.6, ZHE))
    s.append(L(378, 196, 388, 208, 0.6, ZHE))
    s.append(T(340, 320, '說文：不聽从也　一曰行難也　一曰盭也', 8.2, FADE))
    s.append(T(96, 96, '很：不聽从也', 11.0, INK, 'start'))
    s.append(T(96, 120, '很非狠；狠者犬鬬', 8.2, ZHE, 'start'))
    s.append(T(96, 152, '五户十八字——字之最少', 8.0, ZHE, 'start'))
    s.append(T(96, 174, '懇：誠也', 7.8, INK, 'start'))
    s.append(T(96, 196, '墾：耕也　頎：至也', 7.6, FADE, 'start'))
    s.append(T(96, 218, '洒：驚貌（莊子洒然異之）', 7.4, FADE, 'start'))
    s.append(T(380, 380, '很者，非狠之謂，乃不聽從之謂也', 11.6, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f087():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　旱第二十三　下罕切·獨用', 13, FADE))
    # 日
    s.append(C(380, 128, 26, ZHE, 1.1))
    for (dx, dy) in ((0, -40), (0, 40), (-40, 0), (40, 0), (-28, -28), (28, 28), (28, -28), (-28, 28)):
        s.append(L(380 + dx, 128 + dy, 380 + int(dx * 1.28), 128 + int(dy * 1.28), 0.5, ZHE))
    # 地
    s.append(L(150, 268, 610, 268, 1.1, INK))
    for x in range(180, 600, 46):
        s.append('<path d="M%d,268 L%d,286 L%d,268" stroke="%s" stroke-width="0.7" fill="none"/>' % (x, x + 10, x + 20, FADE))
    s.append(T(380, 316, '不雨：赤地千里', 9.0, FADE))
    s.append(T(96, 96, '旱：不雨也', 11.2, INK, 'start'))
    s.append(T(96, 120, '干者物燥，旱者天時', 8.2, FADE, 'start'))
    s.append(T(96, 152, '悍：性急也，通作旱', 8.2, ZHE, 'start'))
    s.append(T(96, 174, '一音之轉，性情由此', 7.6, INK, 'start'))
    s.append(T(96, 206, '䍐：罔也，希也（即罕）', 7.8, INK, 'start'))
    s.append(T(96, 228, '笴：箭笴（二十一）', 7.8, FADE, 'start'))
    s.append(T(380, 380, '旱者，非乾之謂，乃不雨之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f088():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　緩第二十四　戸管切·獨用', 13, FADE))
    # 弓（不张）
    s.append('<path d="M330,126 C300,170 300,226 330,270" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append(L(330, 126, 330, 270, 1.2))
    # 松垂之弦
    s.append('<path d="M330,126 C346,170 350,200 348,226 C346,248 338,264 330,270" stroke="%s" stroke-width="0.8" fill="none"/>' % ZHE)
    s.append(T(300, 300, '弦寬而不張', 8.2, ZHE))
    # 人持弓
    s.append(C(452, 168, 11, INK, 1.0))
    s.append(L(452, 179, 438, 232, 1.1))
    s.append(L(438, 232, 428, 296, 1.0))
    s.append(L(438, 232, 452, 296, 1.0))
    s.append(L(446, 194, 400, 210, 0.9))
    s.append(T(380, 330, '說文：舒也（或从素）　不言遲，言其寬', 8.2, FADE))
    s.append(T(96, 96, '緩：說文舒也', 11.2, INK, 'start'))
    s.append(T(96, 120, '慢者遲，緩者寬', 8.2, ZHE, 'start'))
    s.append(T(96, 142, '重文从糸：緩本系於絲', 8.0, FADE, 'start'))
    s.append(T(96, 174, '三十户二百八十八字', 8.2, INK, 'start'))
    s.append(T(96, 196, '盌：小盂　管：六孔', 7.8, INK, 'start'))
    s.append(T(96, 218, '亶：多穀也，誠也，厚也', 7.6, FADE, 'start'))
    s.append(T(96, 240, '短：以矢為正', 7.6, FADE, 'start'))
    s.append(T(380, 380, '緩者，非慢之謂，乃舒之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f089():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　潸第二十五　數版切·獨用', 13, FADE))
    # 侧脸
    s.append('<path d="M368,112 C352,118 344,140 346,166 C347,180 344,188 340,196 C336,204 340,210 348,212 L352,220 C356,228 366,232 376,228 C386,224 392,214 392,200 C398,186 400,166 396,144 C392,122 384,108 368,112" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    # 眼
    s.append('<path d="M364,164 C370,160 378,160 383,164" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(C(373, 166, 1.9, INK, 1.0))
    # 泪（颊上）
    s.append('<path d="M366,172 C364,182 362,190 360,198" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE)
    s.append(C(357, 205, 4.2, ZHE, 1.0))
    s.append(T(404, 208, '淚', 11.0, ZHE, 'start'))
    s.append(T(380, 318, '說文：淚下貌　字从水，所狀者涕', 8.2, FADE))
    s.append(T(96, 96, '潸：淚下貌', 11.2, INK, 'start'))
    s.append(T(96, 120, '字从水，状泪非状水', 8.2, ZHE, 'start'))
    s.append(T(96, 144, '十五户八十字', 8.4, INK, 'start'))
    s.append(T(96, 168, '睅：大目也（十九）', 7.8, INK, 'start'))
    s.append(T(96, 190, '赧：面慚赤也，周赧王', 7.6, FADE, 'start'))
    s.append(T(96, 212, '版：判也', 7.6, FADE, 'start'))
    s.append(T(380, 380, '潸者，非水之謂，乃淚下之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f090():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷五　上聲上　産第二十六　所簡切·獨用', 13, FADE))
    # 地平线
    s.append(L(150, 262, 610, 262, 1.1, INK))
    # 根
    s.append('<path d="M374,262 C368,272 362,278 354,282" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE)
    s.append('<path d="M374,262 C380,272 388,276 396,280" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE)
    # 芽
    s.append(L(374, 262, 374, 196, 1.3))
    s.append('<path d="M374,206 C356,204 344,190 346,174 C362,176 372,190 374,206 Z" stroke="%s" stroke-width="0.9" fill="none"/>' % INK)
    s.append('<path d="M374,216 C392,214 404,200 402,184 C386,186 376,202 374,218 Z" stroke="%s" stroke-width="0.9" fill="none"/>' % INK)
    s.append(T(392, 306, '說文：生也（从生，彦省聲）', 8.2, FADE))
    s.append(T(96, 96, '産：說文生也', 11.2, INK, 'start'))
    s.append(T(96, 120, '不言其財，言其出', 8.2, ZHE, 'start'))
    s.append(T(96, 144, '十三户九十二字', 8.4, INK, 'start'))
    s.append(T(96, 168, '棧：竹木之車（十八）', 7.8, INK, 'start'))
    s.append(T(96, 190, '剗：平也，剪也（十三）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '限：說文阻也', 7.6, FADE, 'start'))
    s.append(T(96, 234, '卷五二十六韵至此盡', 7.2, ZHE, 'start'))
    s.append(T(380, 380, '産者，非財之謂，乃生之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f091():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　銑第二十七　穌典切·獨用', 13, FADE))
    # 钟架
    s.append(L(292, 120, 468, 120, 1.2, INK))
    s.append(L(380, 96, 380, 120, 1.0, INK))
    # 钟（钟身梯形）
    s.append('<path d="M332,120 L340,232 L420,232 L428,120" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(L(340, 232, 420, 232, 1.2, INK))
    # 两角加粗
    s.append('<path d="M332,120 L336,150" stroke="%s" stroke-width="2.4" fill="none"/>' % ZHE)
    s.append('<path d="M428,120 L424,150" stroke="%s" stroke-width="2.4" fill="none"/>' % ZHE)
    s.append(T(300, 138, '角', 7.6, ZHE, 'end'))
    s.append(T(462, 138, '角', 7.6, ZHE, 'start'))
    s.append(T(380, 258, '說文：金之澤者，一曰小鑿，一曰鐘兩角', 8.2, FADE))
    s.append(T(96, 96, '銑：金之澤者', 11.2, INK, 'start'))
    s.append(T(96, 120, '三義：光·小鑿·鐘兩角', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十二户二百六十一字', 8.2, INK, 'start'))
    s.append(T(96, 168, '腆：設膳腆腆，多也（三十六）', 7.6, INK, 'start'))
    s.append(T(96, 190, '繭：蠶衣也（二十五）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '畎：說文水小流也', 7.6, FADE, 'start'))
    s.append(T(96, 234, '五處首字脫，卷六之首已殘', 7.0, ZHE, 'start'))
    s.append(T(380, 380, '銑者，非金之謂，乃金之澤者之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f092():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　獮第二十八　息淺切·獨用', 13, FADE))
    # 秋日
    s.append(C(250, 118, 20, ZHE, 0.9))
    # 地平
    s.append(L(120, 272, 640, 272, 1.1, INK))
    s.append(L(120, 250, 640, 250, 0.5, FADE))
    # 落叶
    for (x, y) in ((300, 214), (322, 230), (286, 236)):
        s.append('<path d="M%d,%d C%d,%d %d,%d %d,%d" stroke="%s" stroke-width="0.7" fill="none"/>' % (x, y, x - 6, y - 4, x - 4, y + 6, x + 4, y + 6, FADE))
    # 人执弓
    s.append(C(452, 172, 11, INK, 1.0))
    s.append(L(452, 183, 444, 232, 1.1))
    s.append(L(444, 232, 436, 272, 1.0))
    s.append(L(444, 232, 456, 272, 1.0))
    s.append('<path d="M470,196 C484,210 484,224 470,236" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(L(470, 196, 470, 236, 0.7))
    s.append(L(444, 204, 470, 210, 0.9))
    # 犬
    s.append('<path d="M536,258 C536,248 548,244 560,244 C572,244 578,250 578,258" stroke="%s" stroke-width="0.9" fill="none"/>' % INK)
    s.append(L(542, 258, 540, 272, 0.8))
    s.append(L(552, 258, 552, 272, 0.8))
    s.append(L(566, 258, 566, 272, 0.8))
    s.append(L(576, 258, 578, 272, 0.8))
    s.append(C(584, 242, 6, INK, 0.9))
    s.append('<path d="M590,238 L596,230" stroke="%s" stroke-width="0.7" fill="none"/>' % INK)
    s.append('<path d="M536,250 C528,244 524,236 526,228" stroke="%s" stroke-width="0.7" fill="none"/>' % INK)
    s.append(T(380, 316, '說文：秋田也　春蒐·夏苗·秋獮·冬狩', 8.2, FADE))
    s.append(T(96, 96, '獮：秋田也', 11.2, INK, 'start'))
    s.append(T(96, 120, '獵凡四時，獮者秋一時', 8.2, ZHE, 'start'))
    s.append(T(96, 144, '五十六户五百七十三字', 8.2, INK, 'start'))
    s.append(T(96, 168, '耎：稍前大也（三十八）', 7.6, INK, 'start'))
    s.append(T(96, 190, '蹇：說文跛也，亦姓（三十二）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '善：說文吉也（二十五）', 7.6, FADE, 'start'))
    s.append(T(96, 234, '户碎而字豐　一字户九', 7.0, ZHE, 'start'))
    s.append(T(380, 380, '獮者，非獵之謂，乃秋田之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f093():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　篠第二十九　先了切·獨用', 13, FADE))
    # 石
    s.append('<path d="M292,278 L302,252 L324,246 L348,256 L358,278 Z" stroke="%s" stroke-width="1.0" fill="none"/>' % FADE)
    # 三竿细竹
    for i, (x0, top) in enumerate(((368, 116), (396, 104), (424, 126))):
        s.append(L(x0, 278, x0 + (i - 1) * 6, top, 1.2))
        for k in range(4):
            y = top + 22 + k * 30
            s.append('<path d="M%d,%d C%d,%d %d,%d %d,%d" stroke="%s" stroke-width="0.9" fill="none"/>' % (x0, y, x0 - 12, y - 20, x0 - 22, y - 22, x0 - 30, y - 12, INK))
            s.append('<path d="M%d,%d C%d,%d %d,%d %d,%d" stroke="%s" stroke-width="0.9" fill="none"/>' % (x0, y, x0 + 12, y - 20, x0 + 22, y - 22, x0 + 30, y - 12, INK))
        # 竹节
        for k in range(1, 5):
            y = top + 22 + k * 30
            s.append(L(x0 + (i - 1) * 6 * (1 - k / 5.0), y - 8, x0 + (i - 1) * 6 * (1 - k / 5.0) + 8, y - 8, 0.6, ZHE))
    # 箭
    s.append(L(470, 278, 510, 128, 0.9, ZHE))
    s.append('<path d="M510,128 L500,144 L514,142 Z" stroke="%s" stroke-width="0.7" fill="none"/>' % ZHE)
    s.append(T(380, 306, '說文：箭屬小竹也', 8.4, FADE))
    s.append(T(96, 96, '篠：箭屬小竹', 11.2, INK, 'start'))
    s.append(T(96, 120, '名其用，不名其體', 8.2, ZHE, 'start'))
    s.append(T(96, 144, '十四户一百九十四字', 8.2, INK, 'start'))
    s.append(T(96, 168, '杳：冥也，日在木下（三十二）', 7.6, INK, 'start'))
    s.append(T(96, 190, '了：從子無臂，慧也（二十九）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '皎：月之白也（二十六）', 7.6, FADE, 'start'))
    s.append(T(96, 234, '皛：從三白，顯也', 7.0, ZHE, 'start'))
    s.append(T(380, 380, '篠者，非竹之謂，乃箭屬小竹之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f094():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　小第三十　思兆切·獨用', 13, FADE))
    # 中心物
    s.append(C(380, 200, 9, INK, 1.1))
    # 八分线
    import math
    for k in range(8):
        a = math.pi * 2 * k / 8
        s.append(L(380 + 14 * math.cos(a), 200 + 14 * math.sin(a), 380 + 62 * math.cos(a), 200 + 62 * math.sin(a), 0.8, ZHE))
        s.append(C(380 + 68 * math.cos(a), 200 + 68 * math.sin(a), 2.6, ZHE, 0.9))
    s.append(T(380, 300, '从八，亅見而分之　說文：物之微也', 8.2, FADE))
    s.append(T(96, 96, '小：物之微也', 11.2, INK, 'start'))
    s.append(T(96, 120, '小者分之極，非數之少', 8.2, ZHE, 'start'))
    s.append(T(96, 144, '二十六户二百四十六字', 8.2, INK, 'start'))
    s.append(T(96, 168, '溔：浩溔，大水皃（二十三）', 7.6, INK, 'start'))
    s.append(T(96, 190, '矯：揉箭箝，一曰妄（二十二）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '縹：帛青白色也（十八）', 7.6, FADE, 'start'))
    s.append(T(96, 234, '韵名即字，小只四文', 7.0, ZHE, 'start'))
    s.append(T(380, 380, '小者，非少之謂，乃物之微之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f095():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　巧第三十一　苦絞切·獨用', 13, FADE))
    # 工字形
    s.append(L(340, 150, 420, 150, 1.4, INK))
    s.append(L(380, 150, 380, 270, 1.4, INK))
    s.append(L(340, 270, 420, 270, 1.4, INK))
    s.append(T(380, 292, '工　說文：技也', 8.6, ZHE))
    # 手执绳结
    s.append(C(452, 176, 10, INK, 1.0))
    s.append(L(452, 186, 448, 240, 1.0))
    s.append(L(448, 240, 442, 278, 0.9))
    s.append(L(448, 240, 456, 278, 0.9))
    s.append(L(448, 202, 424, 214, 0.9))
    s.append('<path d="M424,214 C418,228 414,242 416,258" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE)
    s.append('<path d="M416,258 C410,266 414,274 422,272 C430,270 430,260 424,258" stroke="%s" stroke-width="0.8" fill="none"/>' % ZHE)
    s.append(T(96, 96, '巧：說文技也', 11.2, INK, 'start'))
    s.append(T(96, 120, '不言其美，言其能', 8.2, ZHE, 'start'))
    s.append(T(96, 144, '十五户一百五十五字', 8.2, INK, 'start'))
    s.append(T(96, 168, '絞：縊也，一曰縛也（三十）', 7.6, INK, 'start'))
    s.append(T(96, 190, '澩：水聲（二十三）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '爪：覆手曰爪（十四）', 7.6, FADE, 'start'))
    s.append(T(96, 234, '首户巧只六文，居第九', 7.0, ZHE, 'start'))
    s.append(T(380, 380, '巧者，非美之謂，乃技之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f096():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　晧第三十二　下老切·獨用', 13, FADE))
    # 木
    s.append(L(380, 272, 380, 190, 1.4, INK))
    s.append(L(380, 232, 358, 200, 1.0))
    s.append(L(380, 232, 402, 200, 1.0))
    # 日在木上
    s.append(C(380, 164, 22, ZHE, 1.1))
    for (dx, dy) in ((0, -34), (-30, 0), (30, 0), (-22, -22), (22, -22)):
        s.append(L(380 + dx, 164 + dy, 380 + int(dx * 1.3), 164 + int(dy * 1.3), 0.5, ZHE))
    s.append(T(380, 300, '說文：日出皃　杲，日在木上', 8.2, FADE))
    s.append(T(96, 96, '晧：日出皃', 11.2, INK, 'start'))
    s.append(T(96, 120, '白者色，日出者時', 8.2, ZHE, 'start'))
    s.append(T(96, 144, '十九户四百零八字', 8.2, INK, 'start'))
    s.append(T(96, 168, '草：百芔也（一百）', 7.8, INK, 'start'))
    s.append(T(96, 190, '腦：頭也（三十三）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '老：七十曰老（二十二）', 7.6, FADE, 'start'))
    s.append(T(96, 234, '單户未有逾百者', 7.0, ZHE, 'start'))
    s.append(T(380, 380, '晧者，非白之謂，乃日出之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f097():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　哿第三十三　賈我切·獨用', 13, FADE))
    # 门（斜倾）
    s.append(L(330, 264, 350, 120, 1.4, INK))
    s.append(L(430, 264, 450, 120, 1.4, INK))
    s.append(L(350, 120, 450, 120, 1.2, INK))
    s.append(L(352, 122, 444, 258, 0.8, FADE))
    s.append(T(300, 140, '傾', 7.6, ZHE, 'end'))
    s.append(T(392, 292, '閜：門傾也', 8.2, FADE))
    s.append(T(96, 96, '哿：說文可也', 11.2, INK, 'start'))
    s.append(T(96, 120, '引詩：哿矣富人', 8.2, ZHE, 'start'))
    s.append(T(96, 144, '十三户一百一十一字', 8.2, INK, 'start'))
    s.append(T(96, 168, '砢：磊砢也（十八）', 7.6, INK, 'start'))
    s.append(T(96, 190, '我：施身自謂也（八）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '娜·嚲：柔長與垂下', 7.4, FADE, 'start'))
    s.append(T(96, 234, '訓只二字，可也', 7.0, ZHE, 'start'))
    s.append(T(380, 380, '哿者，非美之謂，乃可之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f098():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　果第三十四　古火切·獨用', 13, FADE))
    # 木
    s.append(L(380, 276, 380, 150, 1.4, INK))
    s.append('<path d="M380,214 C356,200 344,178 342,158" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append('<path d="M380,200 C404,188 416,166 418,148" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    # 果（圆形，带蒂）
    s.append(C(380, 132, 18, ZHE, 1.1))
    s.append(L(380, 114, 380, 104, 0.8, ZHE))
    s.append('<path d="M380,104 C388,96 396,98 400,104" stroke="%s" stroke-width="0.7" fill="none"/>' % ZHE)
    s.append(T(380, 300, '从木，象果形在木之上', 8.2, FADE))
    s.append(T(96, 96, '果：說文木實也', 11.2, INK, 'start'))
    s.append(T(96, 120, '實者凡穀，果者木結', 8.2, ZHE, 'start'))
    s.append(T(96, 144, '二十户二百一十六字', 8.2, INK, 'start'))
    s.append(T(96, 168, '朶：樹木垂朶朶也（三十二）', 7.4, INK, 'start'))
    s.append(T(96, 190, '妥：安也（二十二）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '憜：不敬也（二十）', 7.6, FADE, 'start'))
    s.append(T(96, 234, '五處首字脫', 7.0, ZHE, 'start'))
    s.append(T(380, 380, '果者，非實之謂，乃木實之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f099():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　馬第三十五　母下切·獨用', 13, FADE))
    s.append(L(150, 280, 610, 280, 1.0, INK))
    # 马身
    s.append('<path d="M300,268 C296,244 316,232 348,232 C380,232 396,246 396,268" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    for x in (312, 336, 366, 386):
        s.append(L(x, 268, x, 280, 1.0))
    # 颈与头
    s.append('<path d="M392,250 C404,214 414,192 424,178" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M424,178 C422,162 426,150 436,142 C446,134 458,136 462,144 C466,152 460,158 452,158 C444,158 438,164 434,172" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(L(436, 142, 432, 130, 0.7))
    s.append(L(446, 138, 444, 126, 0.7))
    s.append(C(444, 150, 1.8, INK, 1.0))
    # 鬃（竖立）
    for k in range(5):
        s.append(L(408 + k * 3, 206 - k * 8, 400 + k * 3, 192 - k * 8, 0.8, ZHE))
    # 尾
    s.append('<path d="M300,240 C286,236 278,246 276,262" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(T(300, 306, '說文：怒也，武也，象馬頭髦尾四足', 8.0, FADE))
    s.append(T(96, 96, '馬：怒也，武也', 11.2, INK, 'start'))
    s.append(T(96, 120, '訓其氣，不訓其形', 8.2, ZHE, 'start'))
    s.append(T(96, 144, '四十一户二百五十五字', 8.2, INK, 'start'))
    s.append(T(96, 168, '踝：說文足踝也（二十三）', 7.6, INK, 'start'))
    s.append(T(96, 190, '䱹：說文藏魚（十七）', 7.4, FADE, 'start'))
    s.append(T(96, 212, '十九户首字脫', 7.0, ZHE, 'start'))
    s.append(T(380, 380, '馬者，非畜之謂，乃怒也武也之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f100():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　養第三十六　以兩切·獨用', 13, FADE))
    # 手（双手捧）
    # 食器
    s.append('<path d="M338,214 C338,246 352,258 366,258 C380,258 394,246 394,214 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M330,214 L406,214" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(T(300, 232, '羊', 26.0, FADE, 'end'))
    s.append(T(310, 300, '養 ＝ 羊 ＋ 食', 8.4, ZHE, 'start'))
    for k in range(3):
        s.append('<path d="M%d,206 C%d,190 %d,182 %d,170" stroke="%s" stroke-width="0.6" fill="none"/>' % (356 + k * 24, 350 + k * 24, 366 + k * 24, 352 + k * 24, FADE))
    s.append(T(300, 330, '說文：供養也，一曰育也', 8.2, FADE))
    s.append(T(96, 96, '養：供養也，育也', 11.2, INK, 'start'))
    s.append(T(96, 120, '食者一餐，育者終身', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '三十一户二百八十四字', 8.2, INK, 'start'))
    s.append(T(96, 168, '网：罔也（二十一，最大）', 7.4, INK, 'start'))
    s.append(T(96, 190, '兩：二十四銖（十五）', 7.4, FADE, 'start'))
    s.append(T(96, 212, '百課之數', 7.2, ZHE, 'start'))
    s.append(T(380, 380, '養者，非食之謂，乃育之謂也', 11.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f101():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　蕩第三十七　待朗切·獨用', 13, FADE))
    # 山
    s.append('<path d="M226,262 L276,150 L326,262" stroke="%s" stroke-width="1.0" fill="none"/>' % FADE)
    # 宽水
    s.append(L(326, 262, 600, 262, 1.2, INK))
    s.append(L(326, 302, 600, 302, 0.8, FADE))
    for k in range(3):
        y = 274 + k * 10
        s.append('<path d="M336,%d C376,%d 404,%d 444,%d C484,%d 520,%d 560,%d" stroke="%s" stroke-width="0.6" fill="none"/>' % (y, y - 4, y + 4, y, y - 4, y + 4, y, FADE))
    s.append(T(400, 322, '水出河內蕩陰，東入黃澤', 8.0, FADE))
    s.append(T(96, 96, '蕩：先是一水', 11.2, INK, 'start'))
    s.append(T(96, 120, '大也·放也，後起之義', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十二户二百二十九字', 8.2, INK, 'start'))
    s.append(T(96, 168, '曭：日無光（二十一）', 7.6, INK, 'start'))
    s.append(T(96, 190, '朖：明也（二十一）', 7.6, INK, 'start'))
    s.append(T(96, 212, '黨：不鮮也（十四）', 7.4, FADE, 'start'))
    s.append(T(96, 234, '一晦一明，同數相抵', 7.0, ZHE, 'start'))
    s.append(T(380, 380, '蕩者，非放之謂，乃水之大之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f102():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　梗第三十八　古杏切·獨用', 13, FADE))
    s.append(L(140, 280, 620, 280, 1.1, INK))
    # 山脚
    s.append('<path d="M150,280 L206,236 L262,280" stroke="%s" stroke-width="1.0" fill="none"/>' % FADE)
    # 榆树
    s.append(L(420, 280, 420, 172, 1.4, INK))
    s.append('<path d="M420,230 C396,216 384,196 380,178" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append('<path d="M420,214 C444,202 458,182 462,164" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    # 树冠枝
    s.append('<path d="M420,172 C400,158 396,140 402,126" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append('<path d="M420,172 C440,158 446,140 440,126" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    # 束荚（三枚）
    for (x, y) in ((376, 186), (458, 172), (404, 138)):
        s.append('<path d="M%d,%d C%d,%d %d,%d %d,%d" stroke="%s" stroke-width="0.8" fill="none"/>' % (x - 6, y - 8, x + 6, y - 10, x + 8, y + 4, x, y + 10, ZHE))
    s.append(T(420, 306, '山枌榆，束莢可為蕪夷', 8.0, FADE))
    s.append(T(96, 96, '梗：先是一木', 11.2, INK, 'start'))
    s.append(T(96, 120, '略也·荒也，後起之義', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十八户一百八十三字', 8.2, INK, 'start'))
    s.append(T(96, 168, '省：說文視也（二十一，最大）', 7.2, INK, 'start'))
    s.append(T(96, 190, '梗：山枌榆（十九）', 7.4, INK, 'start'))
    s.append(T(96, 212, '一韵兩「景」，一光一影', 7.0, ZHE, 'start'))
    s.append(T(380, 380, '梗者，非塞之謂，乃山枌榆之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f103():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　耿第三十九　古幸切·獨用', 13, FADE))
    # 侧脸
    s.append('<path d="M352,116 C336,124 330,148 334,172 C337,192 346,208 360,216 C374,224 390,220 396,206 C402,190 398,166 394,146 C390,126 376,110 352,116" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append('<path d="M356,160 C362,156 370,156 375,160" stroke="%s" stroke-width="0.9" fill="none"/>' % INK)
    s.append('<path d="M340,168 C334,178 336,190 342,198" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append('<path d="M396,158 C408,166 410,182 402,194 C396,200 390,198 388,192" stroke="%s" stroke-width="1.8" fill="none"/>' % ZHE)
    s.append('<path d="M394,176 C400,180 400,188 394,190" stroke="%s" stroke-width="0.7" fill="none"/>' % ZHE)
    s.append(T(420, 190, '耳箸頰', 8.0, ZHE, 'start'))
    for k in range(3):
        s.append(L(414, 160 + k * 12, 432, 158 + k * 12, 0.5, FADE))
    s.append(T(320, 300, '說文：耳箸頰也　杜林說光也', 8.2, FADE))
    s.append(T(96, 96, '耿：耳箸頰也', 11.2, INK, 'start'))
    s.append(T(96, 120, '訓其形，光為一家之說', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '六户三十二字　户數之最少', 8.0, INK, 'start'))
    s.append(T(96, 168, '幸：吉而免凶也（七）', 7.6, INK, 'start'))
    s.append(T(96, 190, '黽：鼃黽也（六）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '戶少而義不簡', 7.0, ZHE, 'start'))
    s.append(T(380, 380, '耿者，非光之謂，乃耳箸頰之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f104():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　靜第四十　疾郢切·獨用', 13, FADE))
    # 案
    s.append(L(240, 268, 520, 268, 1.2, INK))
    s.append(L(262, 268, 262, 292, 1.0))
    s.append(L(498, 268, 498, 292, 1.0))
    # 简三枚
    for k in range(3):
        s.append('<path d="M%d,268 L%d,196" stroke="%s" stroke-width="1.0" fill="none"/>' % (300 + k * 40, 312 + k * 40, INK))
    # 目（审）
    s.append('<path d="M420,148 C440,132 468,132 488,148 C468,164 440,164 420,148 Z" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(C(454, 148, 6, INK, 1.0))
    s.append(T(454, 182, '審', 9.0, ZHE))
    s.append(T(380, 306, '說文：審也，一曰謀也', 8.2, FADE))
    s.append(T(96, 96, '靜：說文審也', 11.2, INK, 'start'))
    s.append(T(96, 120, '靜非無聲，乃審而後定', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十一户一百二十七字', 8.0, INK, 'start'))
    s.append(T(96, 168, '餅：麫餈也（十六）', 7.6, INK, 'start'))
    s.append(T(96, 190, '郢：故楚都（五）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '頸兩見，一頭莖一項', 7.0, ZHE, 'start'))
    s.append(T(380, 380, '靜者，非安之謂，乃審之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f105():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　迥第四十一　户茗切·獨用', 13, FADE))
    # 远山
    s.append('<path d="M420,240 L480,170 L540,240" stroke="%s" stroke-width="0.9" fill="none"/>' % FADE)
    s.append('<path d="M470,240 L520,196 L580,240" stroke="%s" stroke-width="0.9" fill="none"/>' % FADE)
    # 路
    s.append('<path d="M200,262 C280,252 360,244 470,240" stroke="%s" stroke-width="0.8" fill="none"/>' % INK)
    s.append(L(206, 268, 470, 244, 0.4, FADE))
    s.append(L(150, 268, 620, 268, 1.0, INK))
    # 人（小）
    s.append(C(218, 226, 6, INK, 0.9))
    s.append(L(218, 232, 218, 252, 1.0))
    s.append(L(218, 240, 210, 250, 0.8))
    s.append(L(218, 240, 226, 252, 0.8))
    s.append(T(380, 300, '說文：遠也　迥然不同', 8.2, FADE))
    s.append(T(96, 96, '迥：說文遠也', 11.2, INK, 'start'))
    s.append(T(96, 120, '境遠而後行遠', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十二户二百一十六字', 8.0, INK, 'start'))
    s.append(T(96, 168, '壬：天干，訓為善（二十六）', 7.4, INK, 'start'))
    s.append(T(96, 190, '頂：頂顚也（二十四）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '茗：荼晚取者（十七）', 7.6, FADE, 'start'))
    s.append(T(380, 380, '迥者，非行之謂，乃境之遠之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f106():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　拯第四十二　舊說無切語·音蒸之上聲', 12.6, FADE))
    # 手（上举）
    s.append('<path d="M330,300 C330,272 348,258 366,258" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    for k in range(4):
        s.append('<path d="M%d,%d C%d,%d %d,%d %d,%d" stroke="%s" stroke-width="0.7" fill="none"/>' % (364 + k * 4, 258, 370 + k * 4, 240, 372 + k * 4, 226, 366 + k * 4, 222, INK))
    # 所举之物（石）
    s.append('<path d="M356,222 C344,206 348,188 366,184 C384,180 396,194 394,210 C392,222 380,230 366,228 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    # 升腾三线
    for k in range(3):
        s.append('<path d="M%d,170 C%d,158 %d,152 %d,140" stroke="%s" stroke-width="0.5" fill="none"/>' % (352 + k * 22, 348 + k * 22, 360 + k * 22, 354 + k * 22, FADE))
    s.append(T(380, 300, '說文：上舉也　音蒸之上聲', 8.2, FADE))
    s.append(T(96, 96, '拯：上舉也', 11.2, INK, 'start'))
    s.append(T(96, 120, '二百六韵唯一無切語', 8.2, ZHE, 'start'))
    s.append(T(96, 144, '九户二十二字', 8.0, INK, 'start'))
    s.append(T(96, 168, '庱：亭名在吳（四）', 7.6, INK, 'start'))
    s.append(T(96, 190, '殑：殑㱡，欲死貌', 7.6, FADE, 'start'))
    s.append(T(96, 212, '耳·齒：記方言', 7.0, ZHE, 'start'))
    s.append(T(380, 380, '拯者，非救之謂，乃上舉之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f107():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　等第四十三　得肯切·獨用', 13, FADE))
    # 五简并立，齐
    for k in range(5):
        s.append(L(300 + k * 34, 268, 300 + k * 34, 150, 1.0))
        s.append(C(300 + k * 34, 150, 2.2, INK, 0.8))
    s.append(L(276, 150, 452, 150, 1.2, ZHE))
    s.append(T(364, 172, '齊', 8.2, ZHE))
    s.append(L(276, 268, 452, 268, 1.2, INK))
    s.append(T(380, 300, '說文：齊簡也，從竹從寺', 8.2, FADE))
    s.append(T(96, 96, '等：齊簡也', 11.2, INK, 'start'))
    s.append(T(96, 120, '不平者削之使平', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十一户二十二字', 8.0, INK, 'start'))
    s.append(T(96, 168, '倗·能：各四（最大）', 7.6, INK, 'start'))
    s.append(T(96, 190, '等：只二文，韻名反寡', 7.4, ZHE, 'start'))
    s.append(T(96, 212, '瞢：目不明', 7.0, FADE, 'start'))
    s.append(T(380, 380, '等者，非級之謂，乃齊簡之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f108():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　有第四十四　云九切·獨用', 13, FADE))
    # 日
    s.append(C(380, 176, 44, ZHE, 1.2))
    # 月牙掩之（蚀）
    s.append('<path d="M404,132 C440,160 442,200 404,224 C428,198 424,158 404,132 Z" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(T(380, 288, '有：不宜有也，引春秋傳曰有蝕之', 8.0, FADE))
    s.append(T(96, 96, '有：不宜有也', 11.2, INK, 'start'))
    s.append(T(96, 120, '非「無」之對，乃不當有', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '三十户三百三十九字', 8.0, INK, 'start'))
    s.append(T(96, 168, '酉：就也，可為酒（三十六）', 7.4, INK, 'start'))
    s.append(T(96, 190, '桺：小楊也（三十二）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '婦：服也，從女持帚（二十二）', 7.2, FADE, 'start'))
    s.append(T(380, 380, '有者，非無之對，乃不宜有之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)



def f109():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　厚第四十五　很口切·獨用', 13, FADE))
    # 山崖（厂）：直立崖面＋顶上外探之唇
    s.append('<path d="M400,238 L400,112 L330,112" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    for i in range(6):
        x = 404 + i * 5
        s.append(L(x, 124 + i * 4, x + 18, 160 + i * 4, 0.8, FADE))
    s.append('<path d="M400,238 L436,238" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    # 崖下积土（阜）：三层
    for y in (160, 190, 220):
        s.append('<path d="M300,%d Q350,%d 398,%d" stroke="%s" stroke-width="1.3" fill="none"/>' % (y, y - 5, y, INK))
    s.append('<path d="M300,238 Q350,232 398,238" stroke="%s" stroke-width="1.6" fill="none"/>' % ZHE)
    s.append(L(300, 160, 300, 238, 1.1))
    s.append('<path d="M300,158 L296,168 L304,168 Z" stroke="%s" stroke-width="1.0" fill="%s"/>' % (ZHE, ZHE))
    s.append('<path d="M300,240 L296,230 L304,230 Z" stroke="%s" stroke-width="1.0" fill="%s"/>' % (ZHE, ZHE))
    s.append(T(380, 288, '厚：丘陵之厚也，从𨸏从厂', 8.0, FADE))
    s.append(T(96, 96, '厚：丘陵之厚也', 11.2, INK, 'start'))
    s.append(T(96, 120, '非「薄」之對，乃積土之高厚', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十一户二百六十三字', 8.0, INK, 'start'))
    s.append(T(96, 168, '母：牝也，象懷子形（三十）', 7.4, INK, 'start'))
    s.append(T(96, 190, '叟：老也（三十）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '耇：老人面凍黎若垢（二十一）', 7.2, FADE, 'start'))
    s.append(T(380, 380, '厚者，非薄之對，乃丘陵之厚之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f110():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　黝第四十六　於糾切·獨用', 13, FADE))
    # 五段之色：由淺入深，黝在第二段
    x0, w, y0, h = 296, 34, 152, 66
    for i in range(5):
        x = x0 + i * w
        s.append(R(x, y0, w, h, INK, 1.0))
        n = (1, 3, 6, 10, 15)[i]
        for k in range(n):
            xx = x + 4 + k * (w - 8) / float(max(n - 1, 1))
            s.append(L(xx, y0 + 3, xx, y0 + h - 3, 0.7, FADE))
    # 黝之标（第二段）
    s.append(L(x0 + w, y0 - 8, x0 + w, y0 + h + 8, 1.4, ZHE))
    s.append(T(x0 + w, y0 + h + 26, '黝', 10.0, ZHE))
    s.append(T(x0 - 14, y0 + h + 26, '青', 7.6, FADE))
    s.append(T(x0 + 5 * w + 12, y0 + h + 26, '黑', 7.6, FADE))
    s.append(T(x0 + w, y0 - 18, '微青黑', 7.4, FADE))
    s.append(T(380, 288, '黝：微青黑色，或作幽', 8.0, FADE))
    s.append(T(96, 96, '黝：微青黑色', 11.2, INK, 'start'))
    s.append(T(96, 120, '非黑之極，乃黑中之青', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '四户二十八字　户數之最少', 8.0, INK, 'start'))
    s.append(T(96, 168, '黝　十八', 7.6, INK, 'start'))
    s.append(T(96, 190, '糾：繩三合也（七）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '虬：龍皃（二）　孂：竦身（一）', 7.2, FADE, 'start'))
    s.append(T(380, 380, '黝者，非黑之謂，乃微青黑之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f111():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　寢第四十七　七稔切·獨用', 13, FADE))
    # 宀：屋宇
    s.append('<path d="M300,196 L300,152 Q380,112 460,152 L460,196" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    # 卧榻
    s.append(L(300, 252, 462, 252, 1.3))
    s.append(L(366, 252, 366, 266, 1.0))
    s.append(L(430, 252, 430, 266, 1.0))
    # 侧卧之人：背—臀—腿—足
    s.append('<path d="M412,232 Q392,224 366,230 L340,240 Q326,244 316,250" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    s.append('<path d="M316,250 L308,240" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    # 头与枕
    s.append(C(420, 220, 10, INK, 1.3))
    s.append(R(432, 210, 26, 13, ZHE, 1.3))
    s.append(T(380, 292, '寢：卧也，从宀', 8.0, FADE))
    s.append(T(96, 96, '寢：卧也（二字）', 11.2, INK, 'start'))
    s.append(T(96, 120, '非室之謂，乃人之臥', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十九户二百三十四字', 8.0, INK, 'start'))
    s.append(T(96, 168, '審：悉也（二十九，首户）', 7.4, INK, 'start'))
    s.append(T(96, 190, '寢·飪　各二十', 7.6, FADE, 'start'))
    s.append(T(96, 212, '枕：卧所薦首者（四）', 7.2, FADE, 'start'))
    s.append(T(380, 380, '寢者，非室之謂，乃臥之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f112():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　感第四十八　古禫切·獨用', 13, FADE))
    # 心
    s.append('<path d="M380,240 C338,214 330,182 352,166 C368,154 380,168 380,180 C380,168 392,154 408,166 C430,182 422,214 380,240 Z" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    # 三线外射（动）
    for dx, dy in ((-58, -34), (0, -52), (58, -34)):
        s.append(L(380, 180, 380 + dx, 180 + dy, 1.3, ZHE))
    s.append(T(380, 284, '感：動人心也，从心咸聲', 8.0, FADE))
    s.append(T(96, 96, '感：動人心也', 11.2, INK, 'start'))
    s.append(T(96, 120, '非覺之謂，乃心之受而搖', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十八户二百六十七字', 8.0, INK, 'start'))
    s.append(T(96, 168, '頷：面黃也（三十四）', 7.4, INK, 'start'))
    s.append(T(96, 190, '禫：除服祭名（三十二）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '晻：不明也（三十一）', 7.2, FADE, 'start'))
    s.append(T(380, 380, '感者，非覺之謂，乃動人心之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f113():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　敢第四十九　古覽切·獨用', 13, FADE))
    # 人持戈向前
    s.append(C(356, 158, 9, INK, 1.3))
    s.append(L(356, 168, 352, 206, 1.5))
    s.append(L(352, 206, 336, 236, 1.4))
    s.append(L(352, 206, 372, 232, 1.4))
    s.append(L(356, 176, 388, 188, 1.3))
    s.append(L(392, 150, 396, 214, 1.6, ZHE))
    s.append('<path d="M392,150 L400,142 L398,152 Z" stroke="%s" stroke-width="1.2" fill="%s"/>' % (ZHE, ZHE))
    # 前步之距
    for i in range(3):
        s.append('<path d="M424,%d L460,%d" stroke="%s" stroke-width="1.0" fill="none"/>' % (196 + i * 22, 196 + i * 22, FADE))
    s.append(T(380, 284, '敢：進也，从爪又古聲', 8.0, FADE))
    s.append(T(96, 96, '敢：進也（八字）', 11.2, INK, 'start'))
    s.append(T(96, 120, '非勇之謂，乃身之前', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十二户七十三字', 8.0, INK, 'start'))
    s.append(T(96, 168, '啖：噍也（二十，最大）', 7.4, INK, 'start'))
    s.append(T(96, 190, '膽：連肝之府（十一）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '覽：觀也（十）', 7.2, FADE, 'start'))
    s.append(T(380, 380, '敢者，非勇之謂，乃進之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f114():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　琰第五十　以冉切·獨用', 13, FADE))
    # 璧
    s.append(C(380, 178, 62, INK, 1.4))
    s.append(C(380, 178, 30, INK, 1.2))
    # 璧上美色纹
    s.append('<path d="M348,122 Q380,136 412,122" stroke="%s" stroke-width="1.8" fill="none"/>' % ZHE)
    s.append('<path d="M344,137 Q378,150 414,137" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    s.append('<path d="M354,228 Q380,214 406,228" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(T(380, 284, '琰：璧上起美色，一曰圭之銳上者', 8.0, FADE))
    s.append(T(96, 96, '琰：璧上起美色', 11.2, INK, 'start'))
    s.append(T(96, 120, '非玉之質，乃玉之紋與色', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十一户一百九十字', 8.0, INK, 'start'))
    s.append(T(96, 168, '奄：覆也，大有餘也（三十七）', 7.4, INK, 'start'))
    s.append(T(96, 190, '琰　二十五', 7.6, FADE, 'start'))
    s.append(T(96, 212, '漸：水名（十八）　閃：窺頭門（十六）', 7.0, FADE, 'start'))
    s.append(T(380, 380, '琰者，非玉之謂，乃璧上起美色之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)



def f115():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　忝第五十一　他點切·獨用', 13, FADE))
    # 心（下）
    s.append('<path d="M380,258 C346,236 340,208 358,196 C370,186 380,198 380,206 C380,198 390,186 402,196 C420,208 414,236 380,258 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    # 手自上按（天）
    s.append(L(380, 168, 380, 132, 1.2, FADE))
    s.append('<path d="M344,168 Q380,178 416,168" stroke="%s" stroke-width="2.0" fill="none"/>' % ZHE)
    for i, x in enumerate((358, 374, 390, 404)):
        s.append(L(x, 178, x, 190, 1.0, ZHE))
    s.append(T(380, 292, '忝：辱也，从心天聲', 8.0, FADE))
    s.append(T(96, 96, '忝：辱也（二字）', 11.2, INK, 'start'))
    s.append(T(96, 120, '非愧之謂，乃見加於身', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十二户五十九字', 8.0, INK, 'start'))
    s.append(T(96, 168, '忝　十三', 7.6, INK, 'start'))
    s.append(T(96, 190, '點：小黑也（八）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '玷：玉瑕　䍄：器缺（同在首户）', 7.0, FADE, 'start'))
    s.append(T(380, 380, '忝者，非愧之謂，乃辱之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f116():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　儼第五十二　魚檢切·獨用', 13, FADE))
    # 仰首侧脸（面朝右）
    s.append('<path d="M368,132 L396,124 L406,150 L418,168 L414,182 L420,190 L408,196 L404,214 L384,222 L370,208" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append(C(393, 148, 3.2, INK, 0.8))
    s.append(C(379, 182, 6.0, INK, 0.9))
    # 冠
    s.append('<path d="M362,130 Q382,110 406,118 L410,134" stroke="%s" stroke-width="1.6" fill="none"/>' % ZHE)
    s.append('<path d="M362,130 L352,140" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    # 颈与肩
    s.append(L(380, 222, 372, 240, 1.2))
    s.append('<path d="M330,268 Q372,240 412,262" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append(T(380, 300, '儼：昂頭，一曰好皃，一曰恭也', 7.8, FADE))
    s.append(T(96, 96, '儼：昂頭（二十一）', 11.2, INK, 'start'))
    s.append(T(96, 120, '非莊之謂，乃首之仰', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '六户三十二字', 8.0, INK, 'start'))
    s.append(T(96, 168, '儼二十一　餘五户共十一', 7.6, INK, 'start'))
    s.append(T(96, 190, '貶：損也（六）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '隒：崖也　嶮：高峻皃', 7.2, FADE, 'start'))
    s.append(T(380, 380, '儼者，非莊之謂，乃昂頭之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f117():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　豏第五十三　下斬切·獨用', 13, FADE))
    # 豆荚（横长）
    s.append('<path d="M302,172 Q302,140 344,134 L420,134 Q458,140 458,172 Q458,204 420,210 L344,210 Q302,204 302,172 Z" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append(L(302, 172, 458, 172, 0.6, '#D9CFBF'))
    for i, x in enumerate((344, 380, 416)):
        s.append(C(x, 172, 9, INK, 1.1))
    s.append(C(344, 172, 4.2, ZHE, 1.0, fill=ZHE))
    s.append(C(416, 172, 4.2, ZHE, 1.0, fill=ZHE))
    s.append(T(380, 240, '豏：豆半生也（二熟一青）', 8.0, FADE))
    s.append(T(96, 96, '豏：豆半生也', 11.2, INK, 'start'))
    s.append(T(96, 120, '非鹹之謂，乃物之未成', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十五户九十二字', 8.0, INK, 'start'))
    s.append(T(96, 168, '槏：户也（十三）', 7.6, INK, 'start'))
    s.append(T(96, 190, '減·黯·摻　各十一', 7.6, FADE, 'start'))
    s.append(T(96, 212, '黯：深黑也　黭：黭黮', 7.2, FADE, 'start'))
    s.append(T(380, 380, '豏者，非鹹之謂，乃豆半生之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f118():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　檻第五十四　戶黤切·獨用', 13, FADE))
    # 笼框
    s.append(L(310, 150, 450, 150, 1.4))
    s.append(L(310, 246, 450, 246, 1.4))
    for i in range(5):
        x = 320 + i * 30
        s.append(L(x, 150, x, 246, 1.1, FADE))
    # 小兽
    s.append('<path d="M360,240 Q356,214 372,208 L396,208 Q410,212 408,232 L400,240" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append(C(402, 212, 5, INK, 1.0))
    s.append(T(380, 274, '檻：籠也，一曰圈', 8.0, FADE))
    s.append(T(96, 96, '檻：籠也（二十）', 11.2, INK, 'start'))
    s.append(T(96, 120, '非欄之謂，乃圍而拘之', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '八户三十二字', 8.0, INK, 'start'))
    s.append(T(96, 168, '檻二十　餘七户共十二', 7.6, INK, 'start'))
    s.append(T(96, 190, '艦：四方施板以御矢，狀如牢', 6.9, FADE, 'start'))
    s.append(T(96, 212, '闞：虎聲（三）　黤：青黑（二）', 7.0, FADE, 'start'))
    s.append(T(380, 380, '檻者，非欄之謂，乃籠之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f119():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷六　上聲下　范第五十五　父錽切·獨用', 13, FADE))
    # 艸三叶
    s.append('<path d="M354,214 Q360,180 334,142" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append('<path d="M380,214 Q380,172 380,128" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append('<path d="M406,214 Q400,180 426,142" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append(L(346, 214, 414, 214, 1.2, INK))
    # 竹简（法）
    s.append(R(346, 226, 66, 18, ZHE, 1.3))
    s.append(L(346, 235, 412, 235, 0.9, FADE))
    s.append(T(380, 72, '范', 17, ZHE))
    s.append(T(380, 268, '范：艸也，又姓；笵，法也，从竹', 8.0, FADE))
    s.append(T(96, 96, '范：艸也，又姓（八）', 11.2, INK, 'start'))
    s.append(T(96, 120, '非範之謂，乃艸之名', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '九户二十五字　上聲之末', 8.0, INK, 'start'))
    s.append(T(96, 168, '范八　錽五', 7.6, INK, 'start'))
    s.append(T(96, 190, '笵：竹簡書也，古法有竹刑', 6.9, FADE, 'start'))
    s.append(T(96, 212, '凵·冂：張口', 7.2, FADE, 'start'))
    s.append(T(380, 366, '范者，非範之謂，乃艸之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)



def f120():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　送第一　蘇弄切·獨用', 13, FADE))
    # 门（左）
    s.append(L(300, 130, 300, 240, 1.4))
    s.append(L(340, 130, 340, 240, 1.4))
    s.append(L(300, 130, 340, 130, 1.4))
    s.append(L(340, 130, 358, 146, 1.0, FADE))
    # 出路
    for i in range(3):
        s.append(L(340, 210 + i * 12, 456, 210 + i * 12, 0.9, FADE))
    # 已出之人（背影小影）
    s.append(C(392, 172, 7, INK, 1.2))
    s.append('<path d="M392,180 L392,206" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M392,206 L382,222 M392,206 L402,220" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M392,188 L380,198 M392,188 L404,198" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append(T(380, 274, '送：遣也', 8.0, FADE))
    s.append(T(96, 96, '送：遣也（五字）', 11.2, INK, 'start'))
    s.append(T(96, 120, '非贈之謂，乃使之去', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十七户二百一十三字', 8.0, INK, 'start'))
    s.append(T(96, 168, '洞：疾也（二十一，最大）', 7.4, INK, 'start'))
    s.append(T(96, 190, '弄：玩也（二十）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '哄：衆聲（十六）　糉：角黍（十五）', 7.0, FADE, 'start'))
    s.append(T(380, 380, '送者，非贈之謂，乃遣之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f121():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　宋第二　蘇綜切·獨用', 13, FADE))
    # 屋（宀）
    s.append('<path d="M306,196 L306,148 Q380,106 454,148 L454,196" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append(L(306, 250, 454, 250, 1.3))
    # 木柱承梁
    s.append(L(380, 250, 380, 160, 1.6))
    s.append(L(352, 160, 408, 160, 1.2))
    s.append(T(380, 274, '宋：居也，一曰木者所以成室以居人', 7.6, FADE))
    s.append(T(96, 96, '宋：居也（三字）', 11.2, INK, 'start'))
    s.append(T(96, 120, '非國之謂，乃木之室', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '七户十六字　户數之最少', 8.0, INK, 'start'))
    s.append(T(96, 168, '綜：機縷也（四）', 7.6, INK, 'start'))
    s.append(T(96, 190, '統：紀也（二）', 7.6, FADE, 'start'))
    s.append(T(96, 212, '䃔·䃧：石（各二）　湩：乳汁', 7.0, FADE, 'start'))
    s.append(T(380, 380, '宋者，非國之謂，乃居之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f122():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　用第三　余頌切·獨用', 13, FADE))
    # 龟甲
    s.append('<path d="M380,118 C342,118 322,148 322,178 C322,208 342,232 380,232 C418,232 438,208 438,178 C438,148 418,118 380,118 Z" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append(L(380, 122, 380, 228, 1.6))
    s.append(L(344, 150, 416, 150, 0.9, FADE))
    s.append(L(340, 178, 420, 178, 0.9, FADE))
    s.append(L(344, 206, 416, 206, 0.9, FADE))
    s.append(L(352, 130, 352, 226, 0.8, FADE))
    s.append(L(408, 130, 408, 226, 0.8, FADE))
    s.append(T(380, 262, '用：可施行也，从卜从中', 8.0, FADE))
    s.append(T(96, 96, '用：可施行也', 11.2, INK, 'start'))
    s.append(T(96, 120, '非使之謂，乃卜而中', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十九户一百二字', 8.0, INK, 'start'))
    s.append(T(96, 168, '雍：地名（十二）', 7.6, INK, 'start'))
    s.append(T(96, 190, '俸：秩祿（八）　頌：貌也（八）', 7.2, FADE, 'start'))
    s.append(T(96, 212, '重：厚也（七）　供：設也（五）', 7.2, FADE, 'start'))
    s.append(T(380, 380, '用者，非使之謂，乃可施行之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f123():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　絳第四　古巷切·獨用', 13, FADE))
    # 一匹帛
    s.append(R(310, 146, 140, 54, INK, 1.4))
    for i in range(12):
        x = 316 + i * 11
        s.append(L(x, 148, x, 198, 0.9, ZHE))
    s.append(L(310, 160, 450, 160, 0.6, FADE))
    # 结
    s.append(C(307, 173, 4.2, INK, 1.1))
    s.append('<path d="M304,168 L292,154 M310,178 L296,192" stroke="%s" stroke-width="1.1" fill="none"/>' % ZHE)
    s.append(T(380, 232, '絳：大赤也', 8.0, FADE))
    s.append(T(96, 96, '絳：大赤也', 11.2, INK, 'start'))
    s.append(T(96, 120, '非赤之謂，乃赤之深', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十三户六十一字', 8.0, INK, 'start'))
    s.append(T(96, 168, '巷：里中道（十二，最大）', 7.2, INK, 'start'))
    s.append(T(96, 190, '絳：大赤（十一）　䡴：衝城車（八）', 7.0, FADE, 'start'))
    s.append(T(96, 212, '降：下也　虹：螮蝀　洚：水不遵道', 7.0, FADE, 'start'))
    s.append(T(380, 380, '絳者，非赤之謂，乃大赤之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f124():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　寘第五　支義切·獨用', 13, FADE))
    # 几
    s.append(L(318, 214, 442, 214, 1.6))
    s.append(L(330, 214, 322, 246, 1.2))
    s.append(L(430, 214, 438, 246, 1.2))
    # 器置于几
    s.append('<path d="M362,214 L366,182 Q380,176 394,182 L398,214" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append(L(354, 180, 406, 180, 1.6))
    s.append('<path d="M406,180 Q416,188 408,198" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M354,180 Q344,188 352,198" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M370,198 Q380,204 390,198" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    s.append(T(380, 274, '寘：止也，置也，廢也', 8.0, FADE))
    s.append(T(96, 96, '寘：止·置·廢（三義一訓）', 10.6, INK, 'start'))
    s.append(T(96, 120, '非棄之謂，乃置而止之', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '五十三户四百一十四字', 8.0, INK, 'start'))
    s.append(T(96, 168, '刺：君殺臣（二十二）', 7.2, INK, 'start'))
    s.append(T(96, 190, '翅：十九　漬·縋·㑥·䞈　各十五', 7.2, FADE, 'start'))
    s.append(T(96, 212, '智·僞同韻　賜·詈同韻', 7.2, ZHE, 'start'))
    s.append(T(380, 380, '寘者，非棄之謂，乃置而止之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f125():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　至第六　脂利切·獨用', 13, FADE))
    # 地（一）
    s.append(L(300, 250, 460, 250, 1.8))
    for i in range(6):
        s.append(L(306 + i * 28, 250, 316 + i * 28, 258, 0.8, FADE))
    # 鸟自上下至地
    s.append(C(380, 158, 11, INK, 1.3))
    s.append('<path d="M380,166 L380,196" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append('<path d="M380,176 C352,166 336,182 330,200" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append('<path d="M380,176 C408,166 424,182 430,200" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append('<path d="M380,196 L372,214 M380,196 L388,214" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M391,154 L400,159 L391,165 Z" stroke="%s" stroke-width="1.0" fill="%s"/>' % (ZHE, ZHE))
    s.append(L(372, 192, 356, 204, 1.1))
    s.append(L(370, 184, 352, 190, 1.1))
    # 下至之矢
    s.append(L(380, 200, 380, 244, 1.0, ZHE))
    s.append('<path d="M380,246 L375,236 L385,236 Z" stroke="%s" stroke-width="1.0" fill="%s"/>' % (ZHE, ZHE))
    s.append(T(380, 274, '至：鳥飛从鳥下至地，从一', 7.8, FADE))
    s.append(T(96, 96, '至：鳥下至地（二十五）', 11.0, INK, 'start'))
    s.append(T(96, 120, '非到之謂，乃落而至地', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '五十六户七百一十一字', 8.0, INK, 'start'))
    s.append(T(96, 168, '遂：從意也（四十六，最大）', 7.0, INK, 'start'))
    s.append(T(96, 190, '致：送詣（三十七）　緻：密（三十一）', 7.0, FADE, 'start'))
    s.append(T(96, 212, '鼻：引气自畀（二十九）　祕：神（二十九）', 6.6, FADE, 'start'))
    s.append(T(380, 380, '至者，非到之謂，乃鳥下至地之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)



def f126():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　志第七　職吏切·獨用', 13, FADE))
    # 士（上）
    s.append(L(380, 112, 380, 168, 1.7))
    s.append(L(352, 128, 408, 128, 1.5))
    s.append(L(362, 168, 398, 168, 1.5))
    # 心（下）
    s.append('<path d="M380,258 C344,234 338,206 356,194 C368,184 380,196 380,204 C380,196 392,184 404,194 C422,206 416,234 380,258 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append(T(380, 288, '志：意也，从心之聲', 8.0, FADE))
    s.append(T(96, 96, '志：意也（二十）', 11.2, INK, 'start'))
    s.append(T(96, 120, '非願之謂，乃心之所向', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十六户二百四十八字', 8.0, INK, 'start'))
    s.append(T(96, 168, '熾：盛也（二十二）', 7.4, INK, 'start'))
    s.append(T(96, 190, '餌·忌　各二十　胾：大臠（十六）', 7.0, FADE, 'start'))
    s.append(T(96, 212, '寺：廷也，有法度（九）', 7.2, FADE, 'start'))
    s.append(T(380, 380, '志者，非願之謂，乃意之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f127():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　未第八　無沸切·獨用', 13, FADE))
    # 木本
    s.append(L(380, 250, 380, 132, 2.0))
    # 枝（二重）
    s.append('<path d="M380,170 L338,144 M380,170 L422,146" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    s.append('<path d="M380,196 L348,176 M380,196 L412,178" stroke="%s" stroke-width="1.3" fill="none"/>' % FADE)
    # 重叶
    for x, y in ((332,136),(344,126),(420,138),(410,128),(380,116),(380,246),(352,236),(408,236)):
        s.append(C(x, y, 6, ZHE, 0.9))
    s.append(T(380, 288, '未：味也，象木重枝葉也', 8.0, FADE))
    s.append(T(96, 96, '未：味也（十四）', 11.2, INK, 'start'))
    s.append(T(96, 120, '非「不」之謂，乃木重枝葉', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十九户二百九十一字', 8.0, INK, 'start'))
    s.append(T(96, 168, '屝：履也（四十九）', 7.4, INK, 'start'))
    s.append(T(96, 190, '沸：涫也（三十六）　欷：泣餘聲（三十三）', 6.8, FADE, 'start'))
    s.append(T(96, 212, '胃：穀府（二十九）　貴：物不賤（八）', 6.8, FADE, 'start'))
    s.append(T(380, 380, '未者，非「不」之謂，乃木重枝葉之謂也', 10.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f128():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　御第九　牛據切·獨用', 13, FADE))
    # 马：身—四足—颈—长首—耳—尾
    s.append('<path d="M356,196 Q354,172 380,168 L412,170 Q424,176 422,196 Q420,208 402,210 L370,210 Q358,208 356,196 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    for x in (366, 384, 400, 414):
        s.append(L(x, 210, x - 2, 244, 1.2))
    s.append('<path d="M412,170 L436,140" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append('<path d="M436,140 L452,132 L458,146 L446,156 Z" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append(L(438, 128, 436, 118, 1.2))
    s.append(L(450, 128, 448, 118, 1.2))
    s.append('<path d="M356,176 L338,196" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    # 人执缰
    s.append(C(316, 168, 8, INK, 1.2))
    s.append(L(316, 176, 314, 206, 1.4))
    s.append(L(314, 206, 302, 232, 1.2))
    s.append(L(314, 206, 328, 230, 1.2))
    s.append(L(316, 186, 344, 194, 1.2))
    s.append('<path d="M344,194 Q400,208 456,152" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    s.append(T(380, 276, '御：使馬也，从彳从卸', 8.0, FADE))
    s.append(T(96, 96, '御：使馬也（十一）', 11.0, INK, 'start'))
    s.append(T(96, 120, '非侍之謂，乃解而使之', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十四户二百三十八字', 8.0, INK, 'start'))
    s.append(T(96, 168, '豫：三十二（象之大者）', 7.4, INK, 'start'))
    s.append(T(96, 190, '據：杖持（二十二）　慮：謀思（二十二）', 6.9, FADE, 'start'))
    s.append(T(96, 212, '飫：燕食（十七）　翥：飛舉（十四）', 7.0, FADE, 'start'))
    s.append(T(380, 380, '御者，非侍之謂，乃使馬之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f129():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　遇第十　元具切·獨用', 13, FADE))
    # 路
    s.append(L(296, 236, 464, 236, 1.6))
    for i in range(4):
        s.append(L(306 + i * 40, 236, 316 + i * 40, 244, 0.8, FADE))
    # 左人（向右）
    s.append(C(336, 168, 8, INK, 1.2))
    s.append(L(336, 176, 334, 206, 1.4))
    s.append(L(334, 206, 322, 232, 1.2))
    s.append(L(334, 206, 346, 232, 1.2))
    s.append(L(336, 186, 356, 196, 1.1))
    # 右人（向左）
    s.append(C(428, 168, 8, INK, 1.2))
    s.append(L(428, 176, 430, 206, 1.4))
    s.append(L(430, 206, 418, 232, 1.2))
    s.append(L(430, 206, 442, 232, 1.2))
    s.append(L(428, 186, 408, 196, 1.1))
    s.append(T(380, 268, '遇：逢也', 8.0, FADE))
    s.append(T(96, 96, '遇：逢也（十二）', 11.2, INK, 'start'))
    s.append(T(96, 120, '非合之謂，乃不期而值', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十七户三百二十四字', 8.0, INK, 'start'))
    s.append(T(96, 168, '附：近也，託也（三十六）', 7.2, INK, 'start'))
    s.append(T(96, 190, '敄：強也（二十六）　注：灌也（二十四）', 6.9, FADE, 'start'))
    s.append(T(96, 212, '屨：履也（二十三）　樹：生植（十七）', 6.9, FADE, 'start'))
    s.append(T(380, 380, '遇者，非合之謂，乃逢之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f130():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　莫第十一　莫故切·獨用', 13, FADE))
    # 地
    s.append(L(300, 236, 462, 236, 1.5, INK))
    # 日（已半冥）
    s.append(C(380, 200, 30, ZHE, 1.2))
    for i in range(7):
        s.append(L(354 + i * 9, 214, 350 + i * 9, 228, 0.7, FADE))
    # 茻：四草自地起、越日而过
    s.append('<path d="M322,236 Q316,150 348,108 Q334,160 340,236" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M356,236 Q352,140 388,96 Q370,152 374,236" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M440,236 Q446,150 414,108 Q428,160 422,236" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M406,236 Q410,140 374,96 Q392,152 388,236" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append(T(380, 262, '莫：曰且冥也，从日在茻中', 8.0, FADE))
    s.append(T(96, 96, '莫：曰且冥也（十一）', 11.0, INK, 'start'))
    s.append(T(96, 120, '非「無」之謂，乃日没草中', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十二户三百一十六字', 8.0, INK, 'start'))
    s.append(T(96, 168, '護：救視也（三十九）', 7.4, INK, 'start'))
    s.append(T(96, 190, '誤：謬也（二十九）　顧：還視（二十七）', 6.9, FADE, 'start'))
    s.append(T(96, 212, '歩：行也（二十五）　素·妒　各二十三', 6.9, FADE, 'start'))
    s.append(T(380, 380, '莫者，非無之謂，乃日且冥之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f131():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　霽第十二　子計切·獨用', 13, FADE))
    # 云
    s.append('<path d="M322,168 Q322,140 356,138 Q368,120 396,124 Q420,126 424,148 Q452,152 450,172 Q448,190 420,192 L334,192 Q320,188 322,168 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    # 雨止：三点悬而断
    for x in (352, 380, 408):
        s.append(L(x, 198, x, 212, 1.2, ZHE))
    s.append(L(352, 216, 352, 222, 0.9, FADE))
    # 天光
    s.append(L(300, 244, 460, 244, 1.4, INK))
    s.append('<path d="M318,240 L330,206 M340,240 L350,210" stroke="%s" stroke-width="0.9" fill="none"/>' % FADE)
    s.append(T(380, 274, '霽：雨止也，从雨齊聲', 8.0, FADE))
    s.append(T(96, 96, '霽：雨止也（十三）', 11.0, INK, 'start'))
    s.append(T(96, 120, '非晴之謂，乃雨之息', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十三户五百二十四字', 8.0, INK, 'start'))
    s.append(T(96, 168, '麗：旅行也（五十九）', 7.4, INK, 'start'))
    s.append(T(96, 190, '帝：諦也（五十五）　弟：次弟（五十）', 6.9, FADE, 'start'))
    s.append(T(96, 212, '暜：四十五　医：四十　系：三十一', 7.0, FADE, 'start'))
    s.append(T(380, 380, '霽者，非晴之謂，乃雨止之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)



def f132():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　祭第十三　子例切·獨用', 13, FADE))
    # 示：一横一竖两点
    s.append(L(352, 120, 408, 120, 1.6, INK))
    s.append(L(380, 120, 380, 236, 1.8, INK))
    s.append(L(362, 178, 398, 178, 1.4, INK))
    s.append(L(366, 138, 372, 152, 1.1, FADE))
    s.append(L(394, 138, 388, 152, 1.1, FADE))
    # 手持肉
    s.append('<path d="M336,96 Q356,84 372,92" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(C(392, 92, 14, ZHE, 1.2))
    for i in range(3):
        s.append(L(384 + i * 7, 84, 384 + i * 7, 100, 0.6, FADE))
    s.append(T(380, 268, '祭：祭祀也，从示从手持肉', 8.0, FADE))
    s.append(T(96, 96, '祭：手持肉（十三）', 11.0, INK, 'start'))
    s.append(T(96, 120, '非祀之謂，乃以物獻', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '三十四户五百零二字', 8.0, INK, 'start'))
    s.append(T(96, 168, '曵：六十五（一韵最大）', 7.4, INK, 'start'))
    s.append(T(96, 190, '例列：五十四　丗：三十（一世）', 6.9, FADE, 'start'))
    s.append(T(96, 212, '誓：二十七　衞：二十一　彗：二十', 6.9, FADE, 'start'))
    s.append(T(380, 380, '祭者，非祀之謂，乃手持肉以獻之謂也', 10.6, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f133():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　夳第十四　他蓋切·獨用', 13, FADE))
    # 大
    s.append(L(380, 120, 380, 196, 1.8, INK))
    s.append('<path d="M348,150 L412,150" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    s.append(L(380, 196, 350, 232, 1.5, INK))
    s.append(L(380, 196, 410, 232, 1.5, INK))
    # 水（三点）
    for x in (344, 380, 416):
        s.append('<path d="M%d,250 Q%d,262 %d,274" stroke="%s" stroke-width="1.2" fill="none"/>' % (x, x - 4, x - 2, ZHE))
    s.append(T(380, 300, '夳：滑也，从大从水', 8.0, FADE))
    s.append(T(96, 96, '夳：滑也（十五）', 11.0, INK, 'start'))
    s.append(T(96, 120, '非安之謂，乃滑而通', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十五户三百零八字', 8.0, INK, 'start'))
    s.append(T(96, 168, '賴：赢也（三十二）', 7.4, INK, 'start'))
    s.append(T(96, 190, '貝：海介蟲（三十）　礚：二十六', 6.9, FADE, 'start'))
    s.append(T(96, 212, '藹：十九　大·旆·蓋　各十六', 6.9, FADE, 'start'))
    s.append(T(380, 380, '夳者，非安之謂，乃滑而通之謂也', 10.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f134():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　卦第十五　古賣切·獨用', 13, FADE))
    # 六爻
    ys = [96, 118, 140, 162, 184, 206]
    broken = [1, 0, 1, 0, 0, 1]
    for y, b in zip(ys, broken):
        if b:
            s.append(L(340, y, 366, y, 1.5, INK))
            s.append(L(394, y, 420, y, 1.5, INK))
        else:
            s.append(L(340, y, 420, y, 1.5, INK))
    # 蓍草
    s.append(L(446, 216, 446, 92, 1.3, ZHE))
    for i, y in enumerate((130, 160, 190)):
        s.append(L(440, y, 452, y - 4, 0.8, FADE))
    s.append(T(380, 264, '卦：筮也，从卜圭聲', 8.0, FADE))
    s.append(T(96, 96, '卦：筮也（十一）', 11.2, INK, 'start'))
    s.append(T(96, 120, '非象之謂，乃蓍之所出', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十三户九十二字', 8.0, INK, 'start'))
    s.append(T(96, 168, '隘：陋也（十八）', 7.4, INK, 'start'))
    s.append(T(96, 190, '畫：界也（十五）　卦：十一', 6.9, FADE, 'start'))
    s.append(T(96, 212, '粺：八　懈·厓·差·債　各七', 6.9, FADE, 'start'))
    s.append(T(380, 380, '卦者，非象之謂，乃筮之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f135():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　怪第十六　古壞切·獨用', 13, FADE))
    # 圣（上又下土）
    s.append('<path d="M358,104 L394,120 M394,104 L358,120" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append(L(380, 120, 380, 152, 1.6, INK))
    s.append(L(350, 168, 410, 168, 1.5, INK))
    s.append(L(358, 190, 402, 190, 1.4, INK))
    # 心
    s.append('<path d="M380,262 C344,238 338,210 356,198 C368,188 380,200 380,208 C380,200 392,188 404,198 C422,210 416,238 380,262 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append(T(380, 292, '怪：異也，从心圣聲　俗作恠非是', 7.6, FADE))
    s.append(T(96, 96, '怪：異也（十三）', 11.2, INK, 'start'))
    s.append(T(96, 120, '非妖之謂，乃不恒之異', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十七户二百零六字', 8.0, INK, 'start'))
    s.append(T(96, 168, '戒：警也（五十四）', 7.4, INK, 'start'))
    s.append(T(96, 190, '械：桎梏（二十四）　蒯·譮　各十七', 6.9, FADE, 'start'))
    s.append(T(96, 212, '憊：十四　拜·聵　各七', 6.9, FADE, 'start'))
    s.append(T(380, 380, '怪者，非妖之謂，乃異之謂也', 11.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f136():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　夬第十七　古邁切·獨用', 13, FADE))
    # 玉玦：环而缺其右
    s.append('<path d="M418,176 A40,40 0 1 1 418,148" stroke="%s" stroke-width="2.4" fill="none"/>' % INK)
    # 缺口处一手自右执之
    s.append('<path d="M418,162 L452,150" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    for i in range(3):
        s.append('<path d="M418,%d Q436,%d 452,%d" stroke="%s" stroke-width="0.9" fill="none"/>' % (155 + i * 5, 144 + i * 5, 150 + i * 5, ZHE))
    s.append(T(380, 268, '夬：分決也，从又中，象決形', 8.0, FADE))
    s.append(T(96, 96, '夬：分決也（七）', 11.2, INK, 'start'))
    s.append(T(96, 120, '非斷之謂，乃分而決之', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十二户六十九字', 8.0, INK, 'start'))
    s.append(T(96, 168, '敗·嘬　各十一', 7.4, INK, 'start'))
    s.append(T(96, 190, '夬·邁　各七　話譮：六', 7.0, FADE, 'start'))
    s.append(T(96, 212, '快·餲　各五　咶·啐　各四', 6.9, FADE, 'start'))
    s.append(T(380, 380, '夬者，非斷之謂，乃分而決之謂也', 10.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f137():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　隊第十八　徒對切·獨用', 13, FADE))
    # 阜：三级阶
    s.append('<path d="M310,236 L310,196 L340,196 L340,168 L370,168 L370,138 L400,138" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    s.append(L(310, 236, 400, 236, 1.3, INK))
    # 豕自高坠：长吻＋耳＋身＋四足＋尾
    s.append('<path d="M426,132 L418,120 L438,116 Q462,118 468,136 Q474,158 458,164 L432,162 Q420,156 426,132 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append('<path d="M418,120 L412,130" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    for x in (432, 444, 456):
        s.append(L(x, 163, x - 4, 186, 1.2))
    s.append('<path d="M468,134 Q482,150 480,166" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    # 坠落线
    for x, y in ((426, 174), (444, 180), (462, 172)):
        s.append(L(x, y, x, y + 16, 0.7, ZHE))
    s.append(T(380, 268, '隊：從高隊也', 8.0, FADE))
    s.append(T(96, 96, '隊：從高墜（三十）', 11.0, INK, 'start'))
    s.append(T(96, 120, '非列之謂，乃自高而下', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十八户三百零五字', 8.0, INK, 'start'))
    s.append(T(96, 168, '妹：三十六　纇：三十三', 7.2, INK, 'start'))
    s.append(T(96, 190, '潰：三十一　隊·佩　各三十', 6.9, FADE, 'start'))
    s.append(T(96, 212, '誨：二十一　背：十七', 6.9, FADE, 'start'))
    s.append(T(380, 380, '隊者，非列之謂，乃從高墜之謂也', 10.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)



def f138():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　代第十九　待戴切·獨用', 13, FADE))
    # 人
    s.append('<path d="M352,120 L344,190 M352,120 L360,190" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append(L(352, 142, 336, 168, 1.2, INK))
    s.append(L(352, 142, 368, 166, 1.2, INK))
    s.append(C(352, 108, 9, INK, 1.2))
    # 弋
    s.append(L(424, 118, 424, 200, 1.6, INK))
    s.append('<path d="M424,138 L444,128" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M424,200 L432,214" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(T(380, 262, '代：更也，从人弋聲', 8.0, FADE))
    s.append(T(96, 96, '代：更也（三十一）', 11.0, INK, 'start'))
    s.append(T(96, 120, '一韵之首即其韻名', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十六户一百四十七字', 8.0, INK, 'start'))
    s.append(T(96, 168, '漑：十八　愛：十七', 7.2, INK, 'start'))
    s.append(T(96, 190, '倈來逨：十五　瀣漑潰：十四', 6.9, FADE, 'start'))
    s.append(T(96, 212, '耏耐：十三　貸：十　菜·在：各十', 6.8, FADE, 'start'))
    s.append(T(380, 380, '代者，非世之謂，乃更之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f139():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　廢第二十　放吠切·獨用', 13, FADE))
    # 广：屋脊倾侧
    s.append('<path d="M326,156 L378,120 L432,148" stroke="%s" stroke-width="1.8" fill="none"/>' % INK)
    # 左柱直立
    s.append('<path d="M334,158 L336,222" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    # 右柱折：先斜后断
    s.append('<path d="M428,150 L414,186" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append('<path d="M410,196 L404,222" stroke="%s" stroke-width="1.1" fill="none"/>' % FADE)
    # 落地之梁（断木两截）
    s.append(L(346, 236, 386, 234, 1.2, FADE))
    s.append(L(400, 240, 430, 238, 1.2, FADE))
    # 癶：二足
    s.append('<path d="M300,240 L284,266 M300,240 L316,266" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M456,240 L442,266 M456,240 L472,266" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(T(380, 296, '廢：屋頓也，一曰置也', 8.0, FADE))
    s.append(T(96, 96, '廢：屋頓也（十九）', 11.0, INK, 'start'))
    s.append(T(96, 120, '非棄之謂，乃屋傾而舍', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '七户五十七字——去聲最少', 8.0, INK, 'start'))
    s.append(T(96, 168, '吠：十二　穢：九', 7.2, INK, 'start'))
    s.append(T(96, 190, '喙：十　肺：五', 7.0, FADE, 'start'))
    s.append(T(96, 212, '歇·訐·瞥·隑　各一', 6.9, FADE, 'start'))
    s.append(T(380, 380, '廢者，非棄之謂，乃屋頓之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f140():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　震第二十一　之刃切·獨用', 13, FADE))
    # 雨
    s.append(L(344, 104, 416, 104, 1.6, INK))
    for x in (352, 372, 392, 412):
        s.append(L(x - 3, 104, x, 120, 1.0, FADE))
    # 雷折线
    s.append('<path d="M384,124 L370,156 L386,160 L368,196" stroke="%s" stroke-width="1.6" fill="none"/>' % ZHE)
    # 辰
    s.append(L(336, 214, 424, 214, 1.4, INK))
    s.append(L(336, 236, 412, 236, 1.3, INK))
    s.append('<path d="M348,214 L336,236" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M396,236 L410,254" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(T(380, 282, '震：劈厯振物者，引春秋傳震夷伯之廟', 7.6, FADE))
    s.append(T(96, 96, '震：劈厯振物（三十六）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非動之謂，乃雷之擊', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '四户七十一字——户最少', 8.0, INK, 'start'))
    s.append(T(96, 168, '刃：二十　愼：十', 7.2, INK, 'start'))
    s.append(T(96, 190, '眒瞋：五', 7.0, FADE, 'start'))
    s.append(T(380, 380, '震者，非動之謂，乃劈厯振物之謂也', 10.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f141():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　稕第二十二　朱閏切·獨用', 13, FADE))
    # 禾
    s.append(L(360, 214, 360, 108, 1.8, INK))
    s.append('<path d="M360,132 L340,120 M360,132 L380,120 M360,164 L342,152 M360,164 L378,152" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M360,108 Q356,96 364,92 M360,108 Q366,96 358,92" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    s.append(L(360, 214, 344, 236, 1.2, INK))
    s.append(L(360, 214, 376, 236, 1.2, INK))
    # 束绳三匝
    for i, y in enumerate((150, 168, 186)):
        s.append('<path d="M330,%d Q380,%d 424,%d" stroke="%s" stroke-width="1.2" fill="none"/>' % (y, y + 6, y + 2, ZHE))
    s.append(T(380, 268, '稕：束稈也　古作[ ]', 8.0, FADE))
    s.append(T(96, 96, '稕：束稈也（十二）', 11.0, INK, 'start'))
    s.append(T(96, 120, '非純之謂，乃禾莖之束', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '三十三户二百八十一字', 8.0, INK, 'start'))
    s.append(T(96, 168, '吝：四十六　信：三十三', 7.2, INK, 'start'))
    s.append(T(96, 190, '晉：二十一　俊：二十　堇：十七', 6.8, FADE, 'start'))
    s.append(T(96, 212, '舜俊：十五　櫬：十三　稕：十二', 6.8, FADE, 'start'))
    s.append(T(380, 380, '稕者，非純之謂，乃束稈之謂也', 11.0, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f142():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　問第二十三　文運切·獨用', 13, FADE))
    # 門
    s.append(L(340, 112, 340, 226, 1.6, INK))
    s.append(L(412, 112, 412, 226, 1.6, INK))
    s.append(L(330, 112, 422, 112, 1.5, INK))
    s.append(L(334, 226, 418, 226, 1.2, INK))
    s.append(L(376, 112, 376, 226, 1.2, FADE))
    # 口（门外）
    s.append(C(444, 176, 14, ZHE, 1.2))
    s.append(T(380, 262, '問：訊也，从口门聲', 8.0, FADE))
    s.append(T(96, 96, '問：訊也（二十一）', 11.0, INK, 'start'))
    s.append(T(96, 120, '非疑之謂，乃以口訊', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十一户一百三十六字', 8.0, INK, 'start'))
    s.append(T(96, 168, '運：三十四　糞：二十七', 7.2, INK, 'start'))
    s.append(T(96, 190, '問：二十一　訓：十六　醖：十三', 6.8, FADE, 'start'))
    s.append(T(96, 212, '湓·攗：各八　分：六', 6.9, FADE, 'start'))
    s.append(T(380, 380, '問者，非疑之謂，乃訊之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f143():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　焮第二十四　香靳切·獨用', 13, FADE))
    # 燄：三焰，尖顶、底宽
    s.append('<path d="M366,240 C360,214 372,196 380,166 C382,198 388,216 384,240 Z" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M346,240 C342,220 350,208 356,192 C360,212 362,226 360,240 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M404,240 C408,218 414,206 420,190 C424,210 426,226 422,240 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 火光：焰心一线
    s.append('<path d="M380,232 L380,196" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE)
    s.append(L(338, 242, 424, 242, 1.3, INK))
    # 欣：斤在上
    s.append('<path d="M392,112 L392,158" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append('<path d="M392,112 L372,126" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M392,134 L406,144" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append(T(380, 292, '焮：炙也，春秋傳行火所焮', 7.6, FADE))
    s.append(T(96, 96, '焮：炙也（九）', 11.0, INK, 'start'))
    s.append(T(96, 120, '非熱之謂，乃火所炙', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '五户三十九字——卷七最少', 8.0, INK, 'start'))
    s.append(T(96, 168, '靳：當膺（十六）', 7.2, INK, 'start'))
    s.append(T(96, 190, '近：九　垽：三　掀：二', 6.9, FADE, 'start'))
    s.append(T(380, 380, '焮者，非熱之謂，乃火所炙之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)



def f144():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　願第二十五　虞怨切·獨用', 13, FADE))
    # 頁（首）
    s.append('<path d="M352,140 L352,116 L408,116 L408,140" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append(L(356, 156, 404, 156, 1.4, INK))
    s.append(L(356, 176, 404, 176, 1.4, INK))
    s.append(L(368, 156, 368, 176, 1.0, FADE))
    s.append(L(392, 156, 392, 176, 1.0, FADE))
    s.append(L(380, 140, 380, 156, 1.0, FADE))
    s.append('<path d="M366,190 L360,206 M394,190 L400,206" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 原（厂下泉）
    s.append('<path d="M348,238 L348,214 L412,214" stroke="%s" stroke-width="1.3" fill="none"/>' % FADE)
    for x in (366, 380, 394):
        s.append(C(x, 230, 3, ZHE, 0.8))
    s.append(T(380, 282, '願：犬頭也，或从愿', 8.0, FADE))
    s.append(T(96, 96, '願：犬頭也（八）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非欲之謂，乃獸首之象', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十二户九十字', 8.0, INK, 'start'))
    s.append(T(96, 168, '萬：二十五（一曰十千）', 7.2, INK, 'start'))
    s.append(T(96, 190, '怨：十四　卛·飯　各九', 6.9, FADE, 'start'))
    s.append(T(96, 212, '願·遠·獻·建·健　各六', 6.8, FADE, 'start'))
    s.append(T(380, 380, '願者，非欲之謂，乃犬頭之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f145():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　圂第二十六　胡困切·獨用', 13, FADE))
    # 囗
    s.append(L(336, 112, 336, 236, 1.5, INK))
    s.append(L(424, 112, 424, 236, 1.5, INK))
    s.append(L(336, 112, 424, 112, 1.5, INK))
    s.append(L(336, 236, 424, 236, 1.3, INK))
    # 豕
    s.append('<path d="M356,196 Q352,172 368,168 L388,168 Q402,172 402,190 Q404,206 390,208 L368,208 Q356,204 356,196 Z" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    for x in (366, 380, 394):
        s.append(L(x, 208, x - 2, 230, 1.0))
    s.append('<path d="M404,176 Q414,190 412,204" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append('<path d="M356,180 L346,176" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(T(380, 272, '圂：廁也，从囗，象豕在囗中也', 7.6, FADE))
    s.append(T(96, 96, '圂：豕在囗中（六）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非混之謂，乃豕之圈', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十六户一百字', 8.0, INK, 'start'))
    s.append(T(96, 168, '鈍：十八　睔：十五', 7.2, INK, 'start'))
    s.append(T(96, 190, '巽：十二　噴·坌　各九', 6.9, FADE, 'start'))
    s.append(T(96, 212, '困·頓·悶　各八', 6.9, FADE, 'start'))
    s.append(T(380, 380, '圂者，非混之謂，乃豕在囗中之謂也', 10.6, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f146():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　恨第二十七　胡艮切·獨用', 13, FADE))
    # 艮：目＋匕
    s.append('<path d="M356,116 L404,116 L404,152 L356,152 Z" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append(L(364, 152, 396, 152, 1.0, FADE))
    s.append('<path d="M380,152 L366,190 M380,152 L394,190" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append(L(354, 124, 406, 124, 0.9, FADE))
    # 心
    s.append('<path d="M380,258 C342,234 336,204 356,192 C370,184 380,196 380,204 C380,196 390,184 404,192 C424,204 418,234 380,258 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append(T(380, 288, '恨：怨也，隷作恨', 8.0, FADE))
    s.append(T(96, 96, '恨：怨也（三）', 11.0, INK, 'start'))
    s.append(T(96, 120, '非怒之謂，乃怨之積', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '五户十九字——全書最少', 8.0, INK, 'start'))
    s.append(T(96, 168, '艮：很也（八）', 7.2, INK, 'start'))
    s.append(T(96, 190, '硍：石有痕（二）　垠·䭓　各一', 6.6, FADE, 'start'))
    s.append(T(380, 380, '恨者，非怒之謂，乃怨之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f147():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　翰第二十八　侯旰切·獨用', 13, FADE))
    # 鳥
    s.append(C(362, 138, 15, INK, 1.3))
    s.append('<path d="M377,138 L392,132 L396,140 L380,146" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M360,152 Q378,178 366,214" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M362,152 L348,168" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    for i in range(4):
        s.append('<path d="M368,214 L%d,246" stroke="%s" stroke-width="1.1" fill="none"/>' % (352 + i * 8, ZHE))
    s.append('<path d="M366,190 L390,196" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(T(380, 274, '翰：天雞赤羽也', 8.0, FADE))
    s.append(T(96, 96, '翰：赤羽（五）', 11.0, INK, 'start'))
    s.append(T(96, 120, '非筆之謂，乃鳥之赤羽', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '六户八十四字', 8.0, INK, 'start'))
    s.append(T(96, 168, '倝：日光（二十七）', 7.2, INK, 'start'))
    s.append(T(96, 190, '岸：水厓（二十一）　漢：十四', 6.9, FADE, 'start'))
    s.append(T(96, 212, '按：十　看：七', 7.0, FADE, 'start'))
    s.append(T(380, 380, '翰者，非筆之謂，乃天雞赤羽之謂也', 10.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f148():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　換第二十九　胡玩切·獨用', 13, FADE))
    # 二手相易：左环、右环、中间一手
    s.append(C(330, 176, 26, INK, 1.4))
    s.append(C(430, 176, 26, ZHE, 1.4))
    s.append('<path d="M352,168 Q380,150 408,168" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    for dy in (0, 8):
        s.append(L(356, 186 + dy, 404, 186 + dy, 0.9, FADE))
    s.append(T(380, 258, '換：易也，从手奐聲', 8.0, FADE))
    s.append(T(96, 96, '換：易也（二十八）', 11.0, INK, 'start'))
    s.append(T(96, 120, '非改之謂，乃以此易彼', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十五户三百五十三字', 8.0, INK, 'start'))
    s.append(T(96, 168, '貫：錢貝之貫（四十六）', 7.0, INK, 'start'))
    s.append(T(96, 190, '縵：二十三　判·憚　各二十一', 6.7, FADE, 'start'))
    s.append(T(96, 212, '爛·賛　各二十　鍛：十七', 6.8, FADE, 'start'))
    s.append(T(380, 380, '換者，非改之謂，乃易之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f149():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　諫第三十　居晏切·獨用', 13, FADE))
    # 言
    s.append(L(330, 112, 330, 220, 1.5, INK))
    s.append(L(318, 128, 342, 128, 1.3, INK))
    s.append(L(318, 150, 342, 150, 1.3, INK))
    s.append(C(330, 186, 9, INK, 1.1))
    # 柬
    s.append(L(392, 112, 392, 220, 1.5, INK))
    s.append(L(370, 146, 414, 146, 1.4, INK))
    s.append('<path d="M378,166 L362,196 M406,166 L422,196" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M378,196 L406,196" stroke="%s" stroke-width="1.1" fill="none"/>' % FADE)
    s.append(T(380, 262, '諫：証也，从言柬聲', 8.0, FADE))
    s.append(T(96, 96, '諫：証也（二）', 11.0, INK, 'start'))
    s.append(T(96, 120, '非阻之謂，乃以言正之', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十三户一百一十四字', 8.0, INK, 'start'))
    s.append(T(96, 168, '患：二十四　訕：十八', 7.2, INK, 'start'))
    s.append(T(96, 190, '晏·慣　各十四至十五', 6.9, FADE, 'start'))
    s.append(T(96, 212, '慢：十一　鴈：十', 7.0, FADE, 'start'))
    s.append(T(380, 380, '諫者，非阻之謂，乃証之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)



def f150():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷七　去聲上　襇第三十一　居蒐切·獨用', 13, FADE))
    # 两幅裙裾相叠（左右交错成齿）
    s.append('<path d="M330,124 L366,124 L372,232 L318,232 Z" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M392,124 L428,124 L434,232 L378,232 Z" stroke="%s" stroke-width="1.3" fill="none"/>' % FADE)
    s.append('<path d="M366,124 L372,232 M378,232 L392,124" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    for y in (152, 176, 200):
        s.append(L(356, y, 402, y - 4, 0.8, FADE))
    s.append(T(380, 262, '襇：帬幅相厠也', 8.0, FADE))
    s.append(T(96, 96, '襇：幅相厠（十五）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非裙之謂，乃幅之相次', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '九户四十六字——卷七最少', 8.0, INK, 'start'))
    s.append(T(96, 168, '瓣：十一　莧·眩　各五', 7.2, INK, 'start'))
    s.append(T(96, 190, '盼：三　羼·鰥·扮　各二', 6.9, FADE, 'start'))
    s.append(T(96, 212, '蔄：一', 7.0, FADE, 'start'))
    s.append(T(380, 380, '襇者，非裙之謂，乃幅相厠之謂也', 10.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f151():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　霰第三十二　先見切·獨用', 13, FADE))
    # 云
    s.append('<path d="M316,140 Q316,112 350,110 Q364,94 392,98 Q416,100 420,122 Q448,126 446,146 Q444,162 416,164 L330,164 Q314,160 316,140 Z" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    # 稷雪：细粒散落
    for x, y in ((330,180),(348,196),(366,186),(384,202),(400,186),(418,198),(356,216),(392,220),(332,214),(410,228),(370,238),(394,240)):
        s.append(C(x, y, 3, ZHE, 0.8))
    s.append(T(380, 272, '霰：稷雪也，或作䨘', 8.0, FADE))
    s.append(T(96, 96, '霰：稷雪也（十四）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非雪之謂，乃雪之粒', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十六户二百四十五字', 8.0, INK, 'start'))
    s.append(T(96, 168, '電：四十二　縣：三十二', 7.2, INK, 'start'))
    s.append(T(96, 190, '絢：三十　練：二十六　宴：二十二', 6.7, FADE, 'start'))
    s.append(T(96, 212, '俔：十六　睊：十五　霰：十四', 6.9, FADE, 'start'))
    s.append(T(380, 380, '霰者，非雪之謂，乃稷雪之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f152():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　綫第三十三　私箭切·獨用', 13, FADE))
    # 紡輪
    s.append(C(380, 150, 34, INK, 1.5))
    s.append(C(380, 150, 6, ZHE, 1.0))
    s.append(L(346, 150, 414, 150, 1.0, FADE))
    s.append(L(380, 116, 380, 184, 1.0, FADE))
    # 垂下之线三折
    s.append('<path d="M380,184 L380,206 Q380,214 372,214 Q364,214 364,222 Q364,230 372,230 L372,246" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    s.append(T(380, 274, '綫：縷也，或作線綖絤', 8.0, FADE))
    s.append(T(96, 96, '綫：縷也（九）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非絲之謂，乃縷之析', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '三十九户三百一十九字', 8.0, INK, 'start'))
    s.append(T(96, 168, '漩·卞　各二十五', 7.2, INK, 'start'))
    s.append(T(96, 190, '箭：二十二　券：二十一　衍：二十', 6.6, FADE, 'start'))
    s.append(T(96, 212, '陟—鍊之類不与　一字四寫', 6.6, FADE, 'start'))
    s.append(T(380, 380, '綫者，非絲之謂，乃縷之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f153():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　嘯第三十四　先弔切·獨用', 13, FADE))
    # 口
    s.append(C(348, 176, 16, INK, 1.2))
    # 肅（一竖两横四点）
    s.append(L(408, 118, 408, 216, 1.5, INK))
    s.append(L(390, 146, 426, 146, 1.3, INK))
    s.append(L(392, 176, 424, 176, 1.3, INK))
    for dx in (-10, 10):
        s.append(C(408 + dx, 200, 3, ZHE, 0.8))
    # 声纹三缕
    for i in range(3):
        s.append('<path d="M366,%d Q380,%d 392,%d" stroke="%s" stroke-width="0.9" fill="none"/>' % (170 + i * 8, 162 + i * 8, 168 + i * 8, ZHE))
    s.append(T(380, 258, '嘯：吹聲也，籕作歗', 8.0, FADE))
    s.append(T(96, 96, '嘯：吹聲也（十）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非呼之謂，乃口之吹', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十户九十九字', 8.0, INK, 'start'))
    s.append(T(96, 168, '糶·嫽　各二十二', 7.2, INK, 'start'))
    s.append(T(96, 190, '弔：十六　穾窈：十二　嘯：十', 6.7, FADE, 'start'))
    s.append(T(96, 212, '竅：九　尿·叫　各四至二', 6.8, FADE, 'start'))
    s.append(T(380, 380, '嘯者，非呼之謂，乃吹聲之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f154():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　笑第三十五　仙妙切·獨用', 13, FADE))
    # 竹
    s.append(L(362, 104, 362, 160, 1.3, INK))
    s.append(L(398, 104, 398, 160, 1.3, INK))
    for y in (116, 132, 148):
        s.append('<path d="M362,%d L350,%d M398,%d L410,%d" stroke="%s" stroke-width="1.0" fill="none"/>' % (y, y - 6, y, y - 6, INK))
    # 夭（侧首之姿）
    s.append('<path d="M380,172 L380,206" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append('<path d="M380,178 L358,192" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M380,206 L362,240 M380,206 L400,240" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append(C(380, 166, 6, ZHE, 0.9))
    s.append(T(380, 266, '笑：喜也，古作咲，俗作㗛非是', 7.6, FADE))
    s.append(T(96, 96, '笑：喜也（十一）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非樂之謂，乃喜之形', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十六户二百一十字', 8.0, INK, 'start'))
    s.append(T(96, 168, '燿：三十三　勡：二十六', 7.2, INK, 'start'))
    s.append(T(96, 190, '陗峭：十八　貌·疱：各十六', 6.7, FADE, 'start'))
    s.append(T(96, 212, '尞燎·驃　各十二　妙：六', 6.8, FADE, 'start'))
    s.append(T(380, 380, '笑者，非樂之謂，乃喜之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f155():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　效第三十六　後教切·獨用', 13, FADE))
    # 交
    s.append('<path d="M336,120 L368,158 M368,120 L336,158" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append(L(352, 158, 352, 190, 1.2, INK))
    # 攴（手持小击）
    s.append('<path d="M404,126 L404,190" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append('<path d="M404,146 L420,136" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append(C(414, 196, 9, ZHE, 1.0))
    # 效者：一人俯而象之
    s.append(C(300, 200, 8, INK, 1.1))
    s.append('<path d="M300,208 L298,232 M298,232 L286,254 M298,232 L310,254" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append(T(380, 272, '效：象也，一曰功也', 8.0, FADE))
    s.append(T(96, 96, '效：象也（二）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非學之謂，乃外象其形', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十四户一百七十四字', 8.0, INK, 'start'))
    s.append(T(96, 168, '敎學：二十六　稍：二十一', 7.2, INK, 'start'))
    s.append(T(96, 190, '奅：二十　貌·疱：各十六', 6.8, FADE, 'start'))
    s.append(T(96, 212, '鈔：十五　豹：十　孝：九', 6.8, FADE, 'start'))
    s.append(T(380, 380, '效者，非學之謂，乃象之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)




def f156():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　号第三十七　後到切·獨用', 13, FADE))
    s.append(C(380, 142, 20, INK, 1.2))   # 口
    s.append('<path d="M380,176 L380,214 Q380,226 396,226 Q412,226 412,214" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append(L(366, 200, 394, 200, 1.2, INK))
    for i in range(2):
        s.append('<path d="M352,%d Q338,%d 352,%d" stroke="%s" stroke-width="0.9" fill="none"/>' % (150 + i * 12, 144 + i * 12, 138 + i * 12, ZHE))
    s.append(T(380, 262, '号：痛聲也，文十五', 8.0, FADE))
    s.append(T(96, 96, '号：痛聲也（十五）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非名之謂，乃痛之出聲', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十六户二百一十三字', 8.0, INK, 'start'))
    s.append(T(96, 168, '導道衟　三十七', 7.2, INK, 'start'))
    s.append(T(96, 190, '冃帽：三十三　喿噪：二十二', 6.6, FADE, 'start'))
    s.append(T(96, 212, '奥：二十一　暴：十七　号：十五', 6.6, FADE, 'start'))
    s.append(T(380, 380, '号者，非名之謂，乃痛聲之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f157():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　箇第三十八　居賀切·獨用', 13, FADE))
    # 竹
    s.append(L(360, 108, 360, 160, 1.3, INK))
    s.append(L(396, 108, 396, 160, 1.3, INK))
    for y in (120, 136):
        s.append('<path d="M360,%d L348,%d M396,%d L408,%d" stroke="%s" stroke-width="1.0" fill="none"/>' % (y, y - 6, y, y - 6, INK))
    # 固：口内一口
    s.append(C(380, 206, 30, INK, 1.4))
    s.append(C(380, 206, 13, ZHE, 1.0))
    s.append(T(380, 262, '箇：仿枚也，或作个介個', 7.8, FADE))
    s.append(T(96, 96, '箇：仿枚也（五）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非數之謂，乃竹之一枚', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十二户六十九字', 8.0, INK, 'start'))
    s.append(T(96, 168, '坷·跢　各八　呵·賀·左·邏·柰　各七', 6.4, INK, 'start'))
    s.append(T(96, 190, '一字四寫，韻中最簡之户', 6.8, FADE, 'start'))
    s.append(T(380, 380, '箇者，非數之謂，乃枚之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f158():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　過第三十九　古卧切·獨用', 13, FADE))
    # 辵（一曲线下行，下加三短画）
    s.append('<path d="M330,120 Q316,150 330,178 L338,196" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    for y in (180, 196, 212):
        s.append(L(342, y, 358, y + 6, 1.0, FADE))
    # 咼：口 + 冂 + 竖
    s.append(C(404, 134, 14, INK, 1.0))
    s.append('<path d="M386,160 L386,226 L422,226 L422,160" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append(L(404, 158, 404, 226, 1.1, ZHE))
    s.append(T(380, 264, '過：越也，文九', 8.0, FADE))
    s.append(T(96, 96, '過：越也（九）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非失之謂，乃逾度而行', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十四户一百零一字', 8.0, INK, 'start'))
    s.append(T(96, 168, '播·唾　各十二　挫：十', 7.2, INK, 'start'))
    s.append(T(96, 190, '過·桗　各九　座·拕　各八', 6.8, FADE, 'start'))
    s.append(T(96, 212, '磨·涴·和·剉　各六至七', 6.8, FADE, 'start'))
    s.append(T(380, 380, '過者，非失之謂，乃越之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f159():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　禡第四十　莫駕切·獨用', 13, FADE))
    # 示（一横一竖旁三点）
    s.append(L(340, 124, 364, 124, 1.4, INK))
    s.append(L(352, 124, 352, 214, 1.5, INK))
    s.append('<path d="M364,142 L374,156 M364,168 L374,182" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(C(366, 198, 3, ZHE, 0.8))
    # 馬（目 + 四足）
    s.append('<path d="M392,132 L424,132 L418,176 L398,176 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(L(400, 146, 414, 146, 0.9, ZHE))
    for x in (396, 406, 416, 426):
        s.append('<path d="M%d,176 L%d,214" stroke="%s" stroke-width="1.0" fill="none"/>' % (x, x, INK))
    s.append(T(380, 262, '禡：師行所止之祭，或作貉', 7.6, FADE))
    s.append(T(96, 96, '禡：師止之祭（十五）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非常祀之謂，乃因事而祭', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十八户三百一十四字', 8.0, INK, 'start'))
    s.append(T(96, 168, '駕：二十七　吒咤喥：二十', 6.8, INK, 'start'))
    s.append(T(96, 190, '柘·乍·罅·亞·崋　各十六至十八', 6.2, FADE, 'start'))
    s.append(T(96, 212, '杷·禡·迓·詐·霸　各十三至十五', 6.2, FADE, 'start'))
    s.append(T(380, 380, '禡者，非常祀之謂，乃師止之祭之謂也', 10.6, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f160():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　漾第四十一　弋亮切·獨用', 13, FADE))
    # 水（三波）
    s.append('<path d="M318,146 Q330,136 342,146 Q354,156 366,146" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M318,172 Q330,162 342,172 Q354,182 366,172" stroke="%s" stroke-width="1.2" fill="none"/>' % ZHE)
    s.append('<path d="M318,198 Q330,188 342,198 Q354,208 366,198" stroke="%s" stroke-width="1.2" fill="none"/>' % FADE)
    # 羕：羊上永下
    s.append('<path d="M396,120 L418,120 M407,120 L400,142 M407,120 L414,142" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append(L(392, 152, 426, 152, 1.3, INK))
    s.append('<path d="M396,176 Q410,196 396,216 M418,176 Q404,196 418,216" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(T(380, 266, '漾：水出隴西氐道，東至武都為漢', 7.2, FADE))
    s.append(T(96, 96, '漾：漢之源（二十三）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非泛之謂，乃一水之出', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '二十七户二百二十五字', 8.0, INK, 'start'))
    s.append(T(96, 168, '諒亮：二十五　餉饟攘：十八', 6.8, INK, 'start'))
    s.append(T(96, 190, '悵：十四　仗·壯·讓·帳　各九', 6.6, FADE, 'start'))
    s.append(T(96, 212, '創·夜　各八　放·誯·况　各七', 6.6, FADE, 'start'))
    s.append(T(380, 380, '漾者，非泛之謂，乃漢源之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f161():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　宕第四十二　大浪切·獨用', 13, FADE))
    # 宀
    s.append('<path d="M348,150 L380,118 L412,150" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append(C(354, 148, 2.6, INK, 0.8))
    s.append(C(406, 148, 2.6, INK, 0.8))
    # 洞屋之形：一横一石，中空
    s.append(L(356, 178, 404, 178, 1.3, INK))
    s.append('<path d="M360,178 L360,224 L400,224 L400,178" stroke="%s" stroke-width="1.0" fill="none"/>' % FADE)
    s.append('<path d="M372,200 L388,200 M380,192 L380,208" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE)
    s.append(T(380, 260, '宕：過也，一曰洞屋', 8.0, FADE))
    s.append(T(96, 96, '宕：洞屋（十三）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非蕩之謂，乃山間空室', 8.0, ZHE, 'start'))
    s.append(T(96, 144, '十二户一百零四字', 8.0, INK, 'start'))
    s.append(T(96, 168, '亢：十八　宕：十三', 7.2, INK, 'start'))
    s.append(T(96, 190, '曠爌：十一　讜譡·頑肮·儻·儾　各八至九', 6.0, FADE, 'start'))
    s.append(T(96, 212, '潢：七　喪·藏　各五', 6.8, FADE, 'start'))
    s.append(T(380, 380, '宕者，非蕩之謂，乃洞屋之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)




def f162():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　映第四十三　於慶切·獨用', 13, FADE))
    # 日
    s.append(C(344, 158, 22, INK, 1.3))
    s.append(C(344, 158, 3, ZHE, 0.8))
    # 央（大上加一横）
    s.append(L(388, 128, 424, 128, 1.4, INK))
    s.append('<path d="M406,128 L406,150 M406,150 L390,176 M406,150 L422,176" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M390,176 L422,196 M422,176 L390,196" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    # 影（右侧虚点拥日）
    for x, y in ((372,140),(374,168),(372,196),(404,214),(430,214)):
        s.append(C(x, y, 2.2, FADE, 0.7))
    s.append(T(380, 262, '映：隱也，或作暎，文十一', 7.6, FADE))
    s.append(T(96, 96, '映：隱也（十一）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非照之謂，乃光盛而物隱', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '二十五户一百四十四字', 8.0, INK, 'start'))
    s.append(T(96, 168, '棅枋秉：十四　競：十二', 6.8, INK, 'start'))
    s.append(T(96, 190, '映暎·詠咏永：各十一　牚：十', 6.6, FADE, 'start'))
    s.append(T(96, 212, '敬·蝗·榜·孟：各九', 6.8, FADE, 'start'))
    s.append(T(380, 380, '映者，非照之謂，乃隱之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f163():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　諍第四十四　側迸切·獨用', 13, FADE))
    # 言（一横下两口）
    s.append(L(352, 118, 352, 214, 1.4, INK))
    for y in (132, 152, 172):
        s.append(L(352, y, 380, y, 1.1, INK))
    s.append(C(392, 132, 11, INK, 0.9))
    s.append(C(412, 132, 11, INK, 0.9))
    s.append(C(402, 200, 11, INK, 0.9))
    s.append(C(422, 200, 11, INK, 0.9))
    s.append(T(380, 250, '諍：說文止也，通作争，文二', 7.6, FADE))
    s.append(T(96, 96, '諍：止也（二）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非爭之謂，乃以言止之', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '三户一十四字——全書最少', 8.0, INK, 'start'))
    s.append(T(96, 168, '迸跰：八　軯：四　諍：二', 7.0, INK, 'start'))
    s.append(T(96, 190, '軯切「叵迓」，卷八第一錯簡', 6.6, FADE, 'start'))
    s.append(T(96, 212, '二百六韻中之最小者', 6.8, FADE, 'start'))
    s.append(T(380, 380, '諍者，非爭之謂，乃止之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f164():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　勁第四十五　堅正切·獨用', 13, FADE))
    # 巠（一横，三竖，下横）
    s.append(L(348, 130, 404, 130, 1.5, INK))
    for x in (360, 376, 392):
        s.append(L(x, 130, x, 196, 1.2, INK))
    s.append(L(348, 196, 404, 196, 1.2, INK))
    # 力
    s.append('<path d="M412,140 L412,214 M412,158 L430,146" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append(T(380, 264, '勁：說文强也，文五', 8.0, FADE))
    s.append(T(96, 96, '勁：强也（五）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非力之謂，乃體之剛', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '十九户八十八字', 8.0, INK, 'start'))
    s.append(T(96, 168, '疋：十二　淨：十', 7.2, INK, 'start'))
    s.append(T(96, 190, '竀靗：七　性·婧·盛·纓：各六', 6.6, FADE, 'start'))
    s.append(T(96, 212, '勁·夐·聖·令：各三至五', 6.8, FADE, 'start'))
    s.append(T(380, 380, '勁者，非力之謂，乃强之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f165():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　徑第四十六　古定切·獨用', 13, FADE))
    s.append('<path d="M338,124 L338,214 M338,150 L354,138 M338,172 L354,160" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append(L(384, 132, 424, 132, 1.4, INK))
    for x in (394, 410):
        s.append(L(x, 132, x, 200, 1.1, INK))
    s.append(L(384, 200, 424, 200, 1.1, INK))
    s.append('<path d="M404,208 L422,208" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    s.append(T(380, 262, '徑：歩道，一曰直也，或作逕', 7.6, FADE))
    s.append(T(96, 96, '徑：歩道（十一）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非塗之謂，乃小而直', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '十四户八十七字', 8.0, INK, 'start'))
    s.append(T(96, 168, '徑·罄·聽·寗：各十一', 6.8, INK, 'start'))
    s.append(T(96, 190, '鎣：八　腥·零：各六', 6.8, FADE, 'start'))
    s.append(T(96, 212, '四户并列，一韻之奇', 6.8, FADE, 'start'))
    s.append(T(380, 380, '徑者，非塗之謂，乃直之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f166():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　證第四十七　諸應切·獨用', 13, FADE))
    s.append(L(342, 120, 342, 210, 1.4, INK))
    for y in (134, 154, 174):
        s.append(L(342, y, 368, y, 1.1, INK))
    s.append(C(388, 132, 13, INK, 0.9))
    # 登：癶（两撇两捺） + 豆
    s.append('<path d="M392,150 L404,168 M412,150 L400,168" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M396,172 L416,172 L414,214 L398,214 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append(L(400, 192, 412, 192, 0.9, ZHE))
    s.append(T(380, 256, '證：說文告也，唐武后作', 7.6, FADE))
    s.append(T(96, 96, '證：告也（十）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非據之謂，乃以言告', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '十一户六十二字', 8.0, INK, 'start'))
    s.append(T(96, 168, '乘椉：十六　證：十', 7.0, INK, 'start'))
    s.append(T(96, 190, '憑：八　認：六　丞·甑：各五', 6.7, FADE, 'start'))
    s.append(T(96, 212, '唐武后作字，一韻存一代之制', 6.4, FADE, 'start'))
    s.append(T(380, 380, '證者，非據之謂，乃告之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f167():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　隥第四十八　丁鄧切·獨用', 13, FADE))
    # 阜（三横一竖，下折）
    s.append(L(348, 138, 368, 138, 1.2, INK))
    s.append(L(348, 172, 368, 172, 1.2, INK))
    s.append(L(348, 206, 368, 206, 1.2, INK))
    s.append('<path d="M348,120 L348,214 L362,214" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    # 登
    s.append('<path d="M392,130 L406,152 M414,130 L400,152" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M396,158 L418,158 L416,212 L398,212 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append(L(400, 180, 414, 180, 0.9, ZHE))
    # 仰视之目（一举首）
    s.append('<path d="M300,190 Q312,176 324,190 Q312,204 300,190" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    s.append(T(380, 260, '隥：說文仰也，或从山从石', 7.6, FADE))
    s.append(T(96, 96, '隥：仰也（十三）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非山之謂，乃舉首而望', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '九户六十七字', 8.0, INK, 'start'))
    s.append(T(96, 168, '隥嶝磴：十三　亘·懵：各十二', 6.6, INK, 'start'))
    s.append(T(96, 190, '鄧：十一　塴窆封：七', 6.8, FADE, 'start'))
    s.append(T(96, 212, '阜·山·石，一字而三體', 6.8, FADE, 'start'))
    s.append(T(380, 380, '隥者，非山之謂，乃仰之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)




def f168():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　宥第四十九　尤救切·獨用', 13, FADE))
    s.append('<path d="M348,150 L380,118 L412,150" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append(C(354, 148, 2.6, INK, 0.8))
    s.append(C(406, 148, 2.6, INK, 0.8))
    # 有：一横一撇 + 月
    s.append(L(352, 176, 408, 176, 1.4, INK))
    s.append('<path d="M366,176 L356,214" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M382,180 L382,224 L400,224 L400,180" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(L(386, 192, 396, 192, 0.9, ZHE))
    s.append(L(386, 204, 396, 204, 0.9, ZHE))
    s.append(T(380, 258, '宥：說文寬也，文二十七', 7.8, FADE))
    s.append(T(96, 96, '宥：寬也（二十七）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非赦之謂，乃室寬而容', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '二十一户二百六十四字', 8.0, INK, 'start'))
    s.append(T(96, 168, '溜：三十三　胄育伷：二十八', 6.7, INK, 'start'))
    s.append(T(96, 190, '宥：二十七　救：二十二', 7.0, FADE, 'start'))
    s.append(T(96, 212, '復：十五　秀：十四　富：七', 6.8, FADE, 'start'))
    s.append(T(380, 380, '宥者，非赦之謂，乃寬之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f169():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　候第五十　下遘切·獨用', 13, FADE))
    # 亻
    s.append('<path d="M340,124 L328,154 M340,124 L340,214" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    # 侯：厂 + 矢
    s.append(L(366, 136, 430, 136, 1.4, INK))
    s.append('<path d="M372,136 L396,178" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append('<path d="M404,150 L404,212 M404,150 L418,166 M404,176 L416,176 M396,212 L412,212" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(T(380, 256, '候：說文伺望也，文二十八', 7.8, FADE))
    s.append(T(96, 96, '候：伺望也（二十八）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非時之謂，乃立而伺之', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '十户二百二十五字', 8.0, INK, 'start'))
    s.append(T(96, 168, '冓：五十六——單户之最多', 6.8, INK, 'start'))
    s.append(T(96, 190, '戊：四十　候：二十八', 7.0, FADE, 'start'))
    s.append(T(96, 212, '漚·屚：各二十　鬬：十八', 6.8, FADE, 'start'))
    s.append(T(380, 380, '候者，非時之謂，乃伺望之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f170():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　㓜第五十一　伊謬切·獨用', 13, FADE))
    # 幺（两折小）
    s.append('<path d="M354,126 L372,144 L354,162 L372,180" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append(C(354, 126, 2.4, ZHE, 0.8))
    # 力
    s.append('<path d="M394,138 L394,208 M394,156 L414,142" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append(T(380, 254, '㓜：說文少也，文四', 8.0, FADE))
    s.append(T(96, 96, '㓜：少也（四）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非小之謂，乃年之少', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '六户一十七字——全書最少', 7.6, INK, 'start'))
    s.append(T(96, 168, '㓜·祁幼·赳：各四', 7.0, INK, 'start'))
    s.append(T(96, 190, '䡂·䠗：各二　螑：一', 7.0, FADE, 'start'))
    s.append(T(96, 212, '祁幼切一户首字闕', 6.8, FADE, 'start'))
    s.append(T(380, 380, '㓜者，非小之謂，乃少之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f171():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　沁第五十二　七鴆切·獨用', 13, FADE))
    for y, c in ((142, INK), (168, ZHE), (194, FADE)):
        s.append('<path d="M320,%d Q332,%d 344,%d Q356,%d 368,%d" stroke="%s" stroke-width="1.2" fill="none"/>' % (y, y - 10, y, y + 10, y, c))
    s.append(C(404, 168, 26, INK, 1.3))
    s.append('<path d="M404,148 L390,158 M404,148 L418,158 M404,148 L404,162" stroke="%s" stroke-width="1.0" fill="none"/>' % ZHE)
    s.append(T(380, 254, '沁：水出上黨羊頭山，東南入河', 7.2, FADE))
    s.append(T(96, 96, '沁：水名（十五）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非浸之謂，乃一水之源委', 7.6, ZHE, 'start'))
    s.append(T(96, 144, '十八户九十一字', 8.0, INK, 'start'))
    s.append(T(96, 168, '沁·浸湛：各十五', 7.2, INK, 'start'))
    s.append(T(96, 190, '甚·滲：各八　揕·禁：各七', 6.8, FADE, 'start'))
    s.append(T(96, 212, '臨：六　深：五　讖·鐔：各一', 6.6, FADE, 'start'))
    s.append(T(380, 380, '沁者，非浸之謂，乃水名之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f172():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　勘第五十三　苦紺切·獨用', 13, FADE))
    # 甚：甘上匹下
    s.append(L(344, 128, 390, 128, 1.3, INK))
    s.append('<path d="M352,128 L352,166 L382,166 L382,128" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append(L(358, 148, 376, 148, 0.8, ZHE))
    s.append('<path d="M348,176 L386,176 M358,176 L350,206 M378,176 L386,206" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 力
    s.append('<path d="M404,140 L404,212 M404,158 L426,144" stroke="%s" stroke-width="1.5" fill="none"/>' % INK)
    s.append(T(380, 254, '勘：校也，文二十二', 8.0, FADE))
    s.append(T(96, 96, '勘：校也（二十二）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非問之謂，乃比而正之', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '十二户一百一十六字', 8.0, INK, 'start'))
    s.append(T(96, 168, '勘：二十二——首户即最大', 6.8, INK, 'start'))
    s.append(T(96, 190, '憾·醰：各十五　僋·馾：各十三', 6.4, FADE, 'start'))
    s.append(T(96, 212, '紺·暗·謲：各十　姏：一', 6.8, FADE, 'start'))
    s.append(T(380, 380, '勘者，非問之謂，乃校之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f173():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　闞第五十四　苦濫切·獨用', 13, FADE))
    # 門
    s.append(L(338, 120, 338, 214, 1.5, INK))
    s.append(L(378, 120, 378, 214, 1.5, INK))
    s.append(L(338, 120, 378, 120, 1.2, INK))
    s.append(L(338, 214, 378, 214, 1.2, INK))
    for y in (146, 172):
        s.append(L(338, y, 378, y, 0.9, FADE))
    # 敢：一横下耳与攴
    s.append(L(392, 128, 436, 128, 1.3, INK))
    s.append('<path d="M398,140 L398,182 L426,182 L426,140" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append(L(402, 160, 422, 160, 0.8, ZHE))
    s.append('<path d="M404,192 L428,192 M414,192 L414,214 M414,204 L404,214" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(T(380, 250, '闞：望也，一曰邑名在魯，又姓', 7.2, FADE))
    s.append(T(96, 96, '闞：望也（十四）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非喊之謂，乃門内之望', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '七户六十二字', 8.0, INK, 'start'))
    s.append(T(96, 168, '憺惔倓：十七　闞：十四', 7.0, INK, 'start'))
    s.append(T(96, 190, '歛：十二　檐：六　暫：五', 6.8, FADE, 'start'))
    s.append(T(96, 212, '望·邑·姓，一訓三名', 6.8, FADE, 'start'))
    s.append(T(380, 380, '闞者，非喊之謂，乃望之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)




def f174():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　豔第五十五　以贍切·獨用', 13, FADE))
    # 豐：豆上三横
    for i, y in enumerate((120, 132, 144)):
        s.append(L(332, y, 380, y, 1.2, INK))
    s.append(L(338, 144, 338, 168, 1.0, FADE))
    s.append(L(374, 144, 374, 168, 1.0, FADE))
    s.append('<path d="M340,168 L372,168 L372,214 L340,214 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    # 色：人 + 巴
    s.append('<path d="M406,120 L394,146 M406,120 L406,150" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M396,152 L418,152 L418,214 L396,214 Z" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M402,176 L412,176 L412,200" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE)
    s.append(T(380, 258, '豔：好而長也，从豐，隸作艷', 7.4, FADE))
    s.append(T(96, 96, '豔：好而長（十）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非色之謂，乃好而長者', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '七户四十八字', 8.0, INK, 'start'))
    s.append(T(96, 168, '豔·厭猒：各十　閃：九　贍：八', 6.6, INK, 'start'))
    s.append(T(96, 190, '占：五　染：四　潛：二', 7.0, FADE, 'start'))
    s.append(T(96, 212, '引春秋傳：美而豔', 6.8, FADE, 'start'))
    s.append(T(380, 380, '豔者，非色之謂，乃好而長之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f175():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　栝第五十六　他念切·獨用', 13, FADE))
    # 木
    s.append(L(344, 122, 344, 214, 1.5, INK))
    s.append('<path d="M344,158 L326,178 M344,158 L362,178" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    # 舌
    s.append('<path d="M388,132 L424,132 M400,132 L388,158" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append(C(406, 182, 22, INK, 1.2))
    s.append(L(370, 214, 426, 214, 1.0, FADE))
    # 火（灶下之火）
    for x in (384, 400, 416):
        s.append('<path d="M%d,226 Q%d,236 %d,226" stroke="%s" stroke-width="0.9" fill="none"/>' % (x, x + 2, x + 5, ZHE))
    s.append(T(380, 262, '栝：說文炊竈木，或作柄㮇', 7.4, FADE))
    s.append(T(96, 96, '栝：炊竈木（十五）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非筆之謂，乃撥火之木', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '八户七十二字', 8.0, INK, 'start'))
    s.append(T(96, 168, '店：二十三　栝：十五', 6.8, INK, 'start'))
    s.append(T(96, 190, '磹·稴·念·兼：各七　傔：四', 6.4, FADE, 'start'))
    s.append(T(96, 212, '一韵之内，一灶一店一石', 6.6, FADE, 'start'))
    s.append(T(380, 380, '栝者，非筆之謂，乃炊竈木之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f176():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　驗第五十七　魚窆切·獨用', 13, FADE))
    # 馬
    s.append('<path d="M330,128 L362,128 L356,170 L336,170 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(L(338, 142, 352, 142, 0.9, ZHE))
    for x in (334, 344, 354, 364):
        s.append('<path d="M%d,170 L%d,214" stroke="%s" stroke-width="1.0" fill="none"/>' % (x, x, INK))
    # 僉：人 + 两口 + 从
    s.append('<path d="M410,120 L398,146 M410,120 L410,152" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(C(398, 162, 9, INK, 0.9))
    s.append(C(420, 162, 9, INK, 0.9))
    s.append('<path d="M394,182 L402,214 M410,182 L410,214 M420,182 L420,214" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(T(380, 258, '驗：說文馬名也，文十二', 8.0, FADE))
    s.append(T(96, 96, '驗：馬名（十二）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非證之謂，乃一馬之名', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '八户四十一字', 8.0, INK, 'start'))
    s.append(T(96, 168, '驗·斂：各十二　脅：六', 7.0, INK, 'start'))
    s.append(T(96, 190, '窆封：五　劍：三　黏·僉：各一', 6.3, FADE, 'start'))
    s.append(T(96, 212, '相马而后有验，名在义先', 6.6, FADE, 'start'))
    s.append(T(380, 380, '驗者，非證之謂，乃馬名之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f177():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　陷第五十八　乎韽切·獨用', 13, FADE))
    # 阜
    s.append('<path d="M340,120 L340,214 L356,214" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    for y in (140, 170, 200):
        s.append(L(340, y, 362, y, 1.1, INK))
    # 臽：人入臼
    s.append('<path d="M410,120 L398,148 M410,120 L410,152" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M384,152 L426,152 L420,214 L390,214 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(L(392, 178, 418, 178, 0.9, FADE))
    s.append(C(404, 200, 3, ZHE, 0.8))
    s.append(T(380, 256, '陷：說文髙下也，一曰陊也', 7.6, FADE))
    s.append(T(96, 96, '陷：髙下也（十七）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非坑之謂，乃地有高下', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '五户三十二字', 8.0, INK, 'start'))
    s.append(T(96, 168, '陷埳：十七　歉·韽：各五', 7.0, INK, 'start'))
    s.append(T(96, 190, '賺：三　諵：二', 7.0, FADE, 'start'))
    s.append(T(96, 212, '高下之陷、声之韽、食之歉', 6.4, FADE, 'start'))
    s.append(T(380, 380, '陷者，非坑之謂，乃高下之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f178():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　㽉第五十九　胡懺切·獨用', 13, FADE))
    # 監：臣（目竖）+ 皿
    s.append('<path d="M348,120 L348,158 L380,158 M366,120 L366,158" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M336,170 L392,170 L386,200 L342,200 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    # 瓦
    s.append('<path d="M404,124 L426,124 L422,168 L408,168 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(C(415, 146, 2.6, ZHE, 0.8))
    # 冰：六点散
    for x, y in ((360,212),(376,222),(392,212),(406,224),(420,212)):
        s.append('<path d="M%d,%d L%d,%d M%d,%d L%d,%d" stroke="%s" stroke-width="0.8" fill="none"/>' % (x - 4, y, x + 4, y, x, y - 4, x, y + 4, FADE))
    s.append(T(380, 258, '㽉：博雅以為盛氷之器，或从金', 7.4, FADE))
    s.append(T(96, 96, '㽉：可以盛氷（五）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非鑑之謂，乃瓦中之冰', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '九户六十三字', 8.0, INK, 'start'))
    s.append(T(96, 168, '鑱：二十　懺讖：十三', 6.9, INK, 'start'))
    s.append(T(96, 190, '釤：七　鑑：五至六　埿·覱：各三', 6.2, FADE, 'start'))
    s.append(T(96, 212, '一韵之中，瓮、镜、凿、镰俱', 6.4, FADE, 'start'))
    s.append(T(380, 380, '㽉者，非鑑之謂，乃盛氷之器之謂也', 10.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f179():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷八　去聲下　梵第六十　扶泛切·獨用', 13, FADE))
    # 林：双木
    for x in (352, 396):
        s.append(L(x, 118, x, 196, 1.4, INK))
        s.append('<path d="M%d,%d L%d,%d M%d,%d L%d,%d" stroke="%s" stroke-width="1.1" fill="none"/>' % (x, 148, x - 14, 168, x, 148, x + 14, 168, INK))
    # 凡
    s.append('<path d="M362,206 L400,206 L400,242 L382,242" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append(L(382, 218, 392, 230, 0.9, ZHE))
    s.append(T(380, 268, '梵：西域種號，出浮圖書', 7.8, FADE))
    s.append(T(96, 96, '梵：西域種號（六）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非淨之謂，乃西方之号', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '二户一十九字——去聲收官', 7.4, INK, 'start'))
    s.append(T(96, 168, '泛：十三　梵：六', 7.0, INK, 'start'))
    s.append(T(96, 190, '去聲六十韻　至此而盡', 6.8, FADE, 'start'))
    s.append(T(96, 212, '卷八亦至此而尽', 6.8, FADE, 'start'))
    s.append(T(380, 380, '梵者，非淨之謂，乃西域種號之謂也', 10.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)




def f180():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　屋第一　烏谷切·獨用', 13, FADE))
    # 尸：横折撇
    s.append('<path d="M348,120 L386,120 L386,146 L340,214" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    # 至：一横 + 撇折 + 土
    s.append(L(340, 180, 420, 180, 1.4, INK))
    s.append('<path d="M380,180 L360,196 L420,196 L420,224" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append(L(370, 236, 404, 236, 1.0, ZHE))
    s.append(T(380, 268, '屋：說文居也，从尸，至所至止', 7.4, FADE))
    s.append(T(96, 96, '屋：居也（十三）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非室之謂，乃至而後止', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '四十户　八百九十四字', 8.0, INK, 'start'))
    s.append(T(96, 168, '禄：八十八——單户之最', 6.8, INK, 'start'))
    s.append(T(96, 190, '匊掬·牘·伏：各五十七至六十四', 6.0, FADE, 'start'))
    s.append(T(96, 212, '居·形·具，一訓三義', 6.8, FADE, 'start'))
    s.append(T(380, 380, '屋者，非室之謂，乃至所止之謂也', 11.0, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f181():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　沃第二　烏酷切·獨用', 13, FADE))
    for y, c in ((140, INK), (166, ZHE), (192, FADE)):
        s.append('<path d="M318,%d Q330,%d 342,%d Q354,%d 366,%d" stroke="%s" stroke-width="1.2" fill="none"/>' % (y, y - 10, y, y + 10, y, c))
    s.append('<path d="M402,124 L402,208 M402,146 L392,166 M402,146 L412,166" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append(L(386, 176, 418, 176, 1.2, INK))
    s.append('<path d="M402,208 L386,238 M402,208 L418,238" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(T(380, 264, '沃：說文溉灌也，亦姓', 7.8, FADE))
    s.append(T(96, 96, '沃：溉灌也（十五）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非肥之謂，乃以水沃之', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '十一户九十一字', 8.0, INK, 'start'))
    s.append(T(96, 168, '篤：十七　告誥：十六　沃·酷：十二至十五', 6.2, INK, 'start'))
    s.append(T(96, 190, '傶·傉：各八　襮·儥·蒪：各四', 6.4, FADE, 'start'))
    s.append(T(96, 212, '肥者灌之所致，非沃之本', 6.6, FADE, 'start'))
    s.append(T(380, 380, '沃者，非肥之謂，乃溉灌之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f182():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　燭第三　朱欲切·獨用', 13, FADE))
    # 火
    s.append(L(344, 130, 344, 208, 1.3, INK))
    s.append(C(344, 120, 8, INK, 1.0))
    s.append('<path d="M330,168 L344,180 M358,168 L344,180" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    # 蜀：目 + 虫
    s.append('<path d="M386,120 L420,120 L420,164 L386,164 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    for x in (396, 410):
        s.append(L(x, 120, x, 164, 0.9, ZHE))
    s.append('<path d="M386,176 L420,176 L412,212 L394,212 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(L(392, 194, 414, 194, 0.8, FADE))
    s.append(T(380, 258, '燭：說文燎火燭也，亦姓', 8.0, FADE))
    s.append(T(96, 96, '燭：燎火（二十）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非燈之謂，乃薪燃而明', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '二十二户二百零一字', 8.0, INK, 'start'))
    s.append(T(96, 168, '蜀蠋蠾：二十二　燭：二十', 6.8, INK, 'start'))
    s.append(T(96, 190, '辱·促：各十六　曲·欲·幞：各十四', 6.2, FADE, 'start'))
    s.append(T(96, 212, '曲·局·促，一韻皆屈', 6.6, FADE, 'start'))
    s.append(T(380, 380, '燭者，非燈之謂，乃燎火之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f183():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　覺第四　訖岳切·獨用', 13, FADE))
    # 臼
    s.append('<path d="M348,124 L372,124 L368,168 L352,168 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(L(354, 146, 366, 146, 0.8, ZHE))
    # 見：目在儿上
    s.append(C(388, 152, 12, INK, 1.1))
    s.append(C(388, 152, 3, ZHE, 0.8))
    s.append('<path d="M376,180 L376,214 M400,180 L400,214 M376,214 L410,214" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append(T(380, 256, '覺：說文寤也，古作覐', 8.0, FADE))
    s.append(T(96, 96, '覺：寤也（三十五）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非知之謂，乃寐而初醒', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '十五户三百六十二字', 8.0, INK, 'start'))
    s.append(T(96, 168, '雹：四十五　覺覐：三十五', 6.8, INK, 'start'))
    s.append(T(96, 190, '渥：三十二　剥：三十　朔·濁：各廿八至九', 6.0, FADE, 'start'))
    s.append(T(96, 212, '斆學二十二，与效韻敎學相应', 6.0, FADE, 'start'))
    s.append(T(380, 380, '覺者，非知之謂，乃寤之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f184():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　質第五　職曰切·獨用', 13, FADE))
    # 斦：双斤
    for x in (344, 396):
        s.append('<path d="M%d,120 L%d,214" stroke="%s" stroke-width="1.2" fill="none"/>' % (x, x, INK))
        s.append('<path d="M%d,144 L%d,160" stroke="%s" stroke-width="1.0" fill="none"/>' % (x, x + 12, FADE))
    # 貝
    s.append('<path d="M352,152 L386,152 L386,214 L352,214 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(L(358, 174, 380, 174, 0.9, ZHE))
    s.append(L(358, 192, 380, 192, 0.9, ZHE))
    s.append(T(380, 258, '質：說文以物相贅，一曰朴也成也正也形也', 6.6, FADE))
    s.append(T(96, 96, '質：以物相贅（二十七）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非實之謂，乃以物爲信', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '四十户四百零八字', 8.0, INK, 'start'))
    s.append(T(96, 168, '邲：三十　栗·窒：各廿七至八', 6.6, INK, 'start'))
    s.append(T(96, 190, '質·逸·蜜：各十三至廿六', 6.6, FADE, 'start'))
    s.append(T(96, 212, '切語越韻者六，入聲之最杂', 6.2, FADE, 'start'))
    s.append(T(380, 380, '質者，非實之謂，乃以物相贅之謂也', 10.6, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f185():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　術第六　食律切·獨用', 13, FADE))
    s.append('<path d="M340,120 L340,214 M340,148 L356,136 M340,172 L356,160" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    # 朮：一横一竖旁点
    s.append(L(388, 132, 428, 132, 1.4, INK))
    s.append(L(408, 132, 408, 214, 1.4, INK))
    s.append(C(396, 152, 3, ZHE, 0.8))
    s.append('<path d="M400,214 L400,232" stroke="%s" stroke-width="1.0" fill="none"/>' % FADE)
    s.append('<path d="M400,232 L392,246 M400,232 L408,246" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(T(380, 264, '術：說文邑中道也，一曰技也', 7.6, FADE))
    s.append(T(96, 96, '術：邑中道（二十八）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非技之謂，乃城中之街', 7.8, ZHE, 'start'))
    s.append(T(96, 144, '十户一百四十三字', 8.0, INK, 'start'))
    s.append(T(96, 168, '聿：三十二　律：二十九', 6.9, INK, 'start'))
    s.append(T(96, 190, '術：二十八　黜：十三　崒·卒：各八至十二', 6.0, FADE, 'start'))
    s.append(T(96, 212, '由道生術，術非自為術', 6.6, FADE, 'start'))
    s.append(T(380, 380, '術者，非技之謂，乃邑中道之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)




def f186():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　櫛第七　側瑟切·獨用', 13, FADE))
    s.append(L(348, 122, 348, 214, 1.5, INK))
    s.append('<path d="M348,158 L330,180 M348,158 L366,180" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    # 節：竹 + 即
    for x in (388, 404):
        s.append(L(x, 120, x, 152, 1.2, INK))
        s.append('<path d="M%d,132 L%d,126" stroke="%s" stroke-width="0.9" fill="none"/>' % (x, x - 6, FADE))
    s.append('<path d="M384,160 L424,160 L424,190 L384,190 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M390,198 L390,224 M400,198 L400,224 M412,198 L412,224" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(T(380, 262, '櫛：說文梳枇之總名也', 7.6, FADE))
    s.append(T(96, 96, '櫛：梳枇總名（十一）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非梳之謂，乃疏密之統名', 7.6, ZHE, 'start'))
    s.append(T(96, 144, '四户三十九字', 8.0, INK, 'start'))
    s.append(T(96, 168, '瑟：十七　櫛：十一', 7.0, INK, 'start'))
    s.append(T(96, 190, '㓼：十　闕首：一', 7.0, FADE, 'start'))
    s.append(T(96, 212, '底本跨頁割裂，逐行校讀', 6.4, FADE, 'start'))
    s.append(T(380, 380, '櫛者，非梳之謂，乃梳枇總名之謂也', 11.0, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f187():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　勿第八　文拂切·獨用', 13, FADE))
    s.append(L(372, 116, 372, 226, 1.6, INK))
    for y in (134, 158, 182):
        s.append('<path d="M372,%d Q392,%d 406,%d" stroke="%s" stroke-width="1.1" fill="none"/>' % (y, y - 4, y + 6, INK))
    s.append(C(372, 116, 3, ZHE, 0.8))
    s.append(T(380, 258, '勿：州里所建旗也，有三㳺', 7.6, FADE))
    s.append(T(96, 96, '勿：州里之旗（十二）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非禁之謂，乃旗以趣民', 7.6, ZHE, 'start'))
    s.append(T(96, 144, '三户六十六字', 8.0, INK, 'start'))
    s.append(T(96, 168, '拂：三十三　佛拂：二十一', 6.8, INK, 'start'))
    s.append(T(96, 190, '旗→促→禁，一字三義', 6.8, FADE, 'start'))
    s.append(T(96, 212, '首户异体底本作實體，暫闕', 6.0, FADE, 'start'))
    s.append(T(380, 380, '勿者，非禁之謂，乃州里之旗之謂也', 11.0, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f188():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　迄第九　許訖切·獨用', 13, FADE))
    s.append('<path d="M336,124 Q320,150 336,180 L346,200" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    for y in (186, 202, 218):
        s.append(L(350, y, 366, y + 6, 0.9, FADE))
    s.append('<path d="M400,124 L420,124 L404,168 M404,168 L404,196 L420,196" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append(T(380, 252, '迄：爾雅至也，或作愾訖', 7.6, FADE))
    s.append(T(96, 96, '迄：至也（十九）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非止之謂，乃行而至此', 7.6, ZHE, 'start'))
    s.append(T(96, 144, '十户一百三十八字', 8.0, INK, 'start'))
    s.append(T(96, 168, '鬱欝：三十二　倔誳：二十', 6.6, INK, 'start'))
    s.append(T(96, 190, '迄·孒亥：各十九　疙忥：十五', 6.2, FADE, 'start'))
    s.append(T(96, 212, '五户以「勿」爲切，越韻過半', 5.8, FADE, 'start'))
    s.append(T(380, 380, '迄者，非止之謂，乃至之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f189():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　月第十　魚厥切·獨用', 13, FADE))
    s.append('<path d="M380,110 Q434,150 426,206 Q420,240 380,244" stroke="%s" stroke-width="1.6" fill="none"/>' % INK)
    s.append('<path d="M380,110 Q392,152 386,196 Q382,220 380,244" stroke="%s" stroke-width="0.8" fill="none"/>' % FADE)
    s.append(L(346, 176, 372, 176, 1.0, ZHE))
    s.append(T(380, 268, '月：太隂之精，象形，唐武后作囝', 7.0, FADE))
    s.append(T(96, 96, '月：太隂之精（十八）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非時之謂，乃精之象形', 7.6, ZHE, 'start'))
    s.append(T(96, 144, '十五户一百八十六字', 8.0, INK, 'start'))
    s.append(T(96, 168, '厥：三十三　越：二十四', 6.8, INK, 'start'))
    s.append(T(96, 190, '月·伐·訐·襪：各十三至二十', 6.2, FADE, 'start'))
    s.append(T(96, 212, '武后作字，與證韻同例', 6.6, FADE, 'start'))
    s.append(T(380, 380, '月者，非時之謂，乃太隂之精之謂也', 10.6, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f190():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　沒第十一　莫勃切·獨用', 13, FADE))
    for y, c in ((128, INK), (154, ZHE), (180, FADE)):
        s.append('<path d="M318,%d Q330,%d 342,%d Q354,%d 366,%d" stroke="%s" stroke-width="1.2" fill="none"/>' % (y, y - 9, y, y + 9, y, c))
    # 殳：手持杖
    s.append('<path d="M396,124 L396,214" stroke="%s" stroke-width="1.4" fill="none"/>' % INK)
    s.append('<path d="M396,150 L416,138" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append(C(412, 210, 12, INK, 1.0))
    # 沉入水之物
    s.append(C(332, 208, 7, ZHE, 0.9))
    s.append(T(380, 256, '沒：說文沈也', 8.0, FADE))
    s.append(T(96, 96, '沒：沈也（九）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非亡之謂，乃沉于水', 7.6, ZHE, 'start'))
    s.append(T(96, 144, '十三户二百三十四字', 8.0, INK, 'start'))
    s.append(T(96, 168, '孛：四十六　忽：三十五', 6.6, INK, 'start'))
    s.append(T(96, 190, '搰·骨：各二十七　揬：二十五', 6.2, FADE, 'start'))
    s.append(T(96, 212, '窣·猝·捽·咄·忽，一韻皆倉卒', 5.8, FADE, 'start'))
    s.append(T(380, 380, '沒者，非亡之謂，乃沈之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f191():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　曷第十二　何葛切·獨用', 13, FADE))
    s.append(C(380, 140, 22, INK, 1.3))
    s.append(C(380, 140, 3, ZHE, 0.8))
    s.append('<path d="M344,180 L420,180 L414,226 L390,226" stroke="%s" stroke-width="1.3" fill="none"/>' % INK)
    s.append('<path d="M390,196 L404,214 M404,196 L390,214" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE)
    s.append(T(380, 258, '曷：說文何也，或作害', 7.8, FADE))
    s.append(T(96, 96, '曷：何也（三十三）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非時之謂，乃問之「何」', 7.6, ZHE, 'start'))
    s.append(T(96, 144, '十二户二百四十四字', 8.0, INK, 'start'))
    s.append(T(96, 168, '葛：三十六　剌：三十四', 6.8, INK, 'start'))
    s.append(T(96, 190, '曷害：三十三　闥：三十一', 6.8, FADE, 'start'))
    s.append(T(96, 212, '「害」借爲「何」，古語之轉', 6.2, FADE, 'start'))
    s.append(T(380, 380, '曷者，非時之謂，乃何之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)




def f192():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　末第十三　莫葛切·獨用', 13, FADE))
    s.append(L(372, 122, 372, 226, 1.8, INK))
    s.append(L(352, 118, 396, 118, 1.6, INK))
    s.append(L(340, 130, 352, 156, 1.2, INK))
    s.append(L(404, 130, 392, 156, 1.2, INK))
    s.append('<path d="M352,160 L392,160" stroke="%s" stroke-width="0.7" fill="none"/>' % FADE)
    s.append(T(380, 258, '末：木上曰末，从木，一在其上', 7.4, FADE))
    s.append(T(96, 96, '末：木上（四十）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非終之謂，乃梢在木上', 7.4, ZHE, 'start'))
    s.append(T(96, 144, '十三户一百五十字', 8.0, INK, 'start'))
    s.append(T(96, 166, '末：四十　撥：三十', 7.4, INK, 'start'))
    s.append(T(96, 186, '活·㔇：各二十　掇：十二', 6.6, FADE, 'start'))
    s.append(T(96, 206, '十户以「括」「活」為切下字', 5.6, FADE, 'start'))
    s.append(T(380, 380, '末者，非終之謂，乃木上之謂也', 11.2, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f193():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　黠第十四　下八切·獨用', 13, FADE))
    s.append('<path d="M344,116 L344,164 L414,164" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(L(352, 128, 406, 128, 0.9, INK))
    s.append(L(352, 150, 406, 150, 0.9, INK))
    for x in (352, 366, 380, 394):
        s.append(L(x, 178, x - 4, 200, 0.9, ZHE))
    s.append('<path d="M356,214 L404,214 L404,244 L356,244 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append(T(380, 272, '黠：堅固也，一曰慧也', 7.8, FADE))
    s.append(T(96, 96, '黠：堅而慧（六）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非狡之謂，乃堅而慧', 7.4, ZHE, 'start'))
    s.append(T(96, 144, '二十户七十三字', 8.0, INK, 'start'))
    s.append(T(96, 166, '㑻：十二　察：十一', 7.4, INK, 'start'))
    s.append(T(96, 186, '傄·札：各九　黠·汃：各六', 6.4, FADE, 'start'))
    s.append(T(96, 206, '户多而字少，入声之散韻', 5.8, FADE, 'start'))
    s.append(T(380, 380, '黠者，非狡之謂，乃堅而慧之謂也', 10.8, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f194():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　舝第十五　下轄切·獨用', 13, FADE))
    s.append(L(320, 170, 440, 170, 1.6, INK))
    s.append('<path d="M336,162 L336,178 L348,178 L348,162 Z" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE)
    s.append('<path d="M412,178 L412,162 L424,162 L424,178 Z" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE)
    s.append(L(380, 138, 380, 200, 2.0, ZHE))
    s.append('<path d="M368,138 L392,138" stroke="%s" stroke-width="1.8" fill="none"/>' % ZHE)
    s.append(T(380, 240, '舝：車軸耑鍵也，兩穿相背', 7.2, FADE))
    s.append(T(96, 96, '舝：軸端之鍵（二十）', 10.4, INK, 'start'))
    s.append(T(96, 120, '非轄之謂，乃鍵穿軸端', 7.4, ZHE, 'start'))
    s.append(T(96, 144, '十二户七十四字', 8.0, INK, 'start'))
    s.append(T(96, 166, '舝：二十　頢：十九', 7.4, INK, 'start'))
    s.append(T(96, 186, '刮：九　瞎：七　鵽：五', 6.4, FADE, 'start'))
    s.append(T(96, 206, '一物之微，治理之義寓焉', 5.8, FADE, 'start'))
    s.append(T(380, 380, '舝者，非轄之謂，乃軸端之鍵之謂也', 10.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f195():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　㞕第十六　先結切·獨用', 13, FADE))
    s.append('<path d="M336,118 L416,118 L406,146 L326,146 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    s.append(L(340, 160, 412, 160, 1.0, INK))
    s.append('<path d="M360,164 L360,232 M400,164 L400,232" stroke="%s" stroke-width="0.9" fill="none"/>' % INK)
    s.append(C(380, 198, 12, ZHE, 0.9))
    s.append(T(380, 262, '㞕：動作切切也，一曰敬也', 7.4, FADE))
    s.append(T(96, 96, '㞕：動作切切（十九）', 10.2, INK, 'start'))
    s.append(T(96, 120, '非碎之謂，乃細而不苟', 7.4, ZHE, 'start'))
    s.append(T(96, 144, '二十户三百七十二字', 7.8, INK, 'start'))
    s.append(T(96, 166, '姪㜼：七十　玦璚：五十', 6.6, INK, 'start'))
    s.append(T(96, 186, '纈·結·蹩·蔑：各三十', 6.2, FADE, 'start'))
    s.append(T(96, 206, '不屑者，不肯細作', 6.0, FADE, 'start'))
    s.append(T(380, 380, '㞕者，非碎之謂，乃動作切切之謂也', 10.4, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def f196():
    s = [svg_open()]
    s.append(T(380, 26, '集韻卷九　入聲上　薛第十七　私列切·獨用', 13, FADE))
    for x in (360, 396):
        s.append(L(x, 112, x, 142, 1.2, INK))
        s.append('<path d="M%d,126 L%d,120" stroke="%s" stroke-width="0.9" fill="none"/>' % (x, x + 6, FADE))
    s.append(L(340, 148, 416, 148, 1.0, INK))
    s.append('<path d="M348,158 L348,254 L404,254" stroke="%s" stroke-width="1.2" fill="none"/>' % INK)
    s.append('<path d="M366,172 L366,196 M382,172 L382,196" stroke="%s" stroke-width="0.9" fill="none"/>' % ZHE)
    s.append('<path d="M358,208 L392,208 L384,240 L366,240 Z" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    s.append(T(380, 272, '薛：艸也，一曰國名，亦姓', 7.2, FADE))
    s.append(T(96, 96, '薛：艸也（四十）', 10.8, INK, 'start'))
    s.append(T(96, 120, '非姓之謂，乃草為其根', 7.4, ZHE, 'start'))
    s.append(T(96, 144, '四十三户三百一十三字', 7.4, INK, 'start'))
    s.append(T(96, 166, '薛：四十　孽：三十', 6.8, INK, 'start'))
    s.append(T(96, 186, '叕·傑：各二十　拙·劣：各十八', 5.8, FADE, 'start'))
    s.append(T(96, 206, '入聲户數之冠', 6.2, FADE, 'start'))
    s.append(T(380, 380, '薛者，非姓之謂，乃草之謂也', 11.0, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)




def fig_std(title, draw, left, gloss, quote, cap):
    s = [svg_open(), T(380, 26, title, 13, FADE)]
    s.append(draw)
    s.append(T(380, 272, gloss, 7.4, FADE))
    y = 96
    for i, ln in enumerate(left):
        col = INK if i in (0, 1) else FADE
        sz = 10.6 if i == 0 else (7.6 if i == 1 else (7.2 if i == 2 else 6.4))
        s.append(T(96, y, ln, sz, col, 'start'))
        y += 26 if i < 2 else 22
    s.append(T(380, 380, quote, 11.0, INK))
    s.append(seal(688, 322))
    s.append('</svg>')
    return ''.join(s)


def g_cao(x, y, w=44):
    return (L(x, y + 14, x + w, y + 14, 1.0, INK) + L(x + 8, y, x + 8, y + 26, 1.1, INK)
            + L(x + w - 10, y, x + w - 10, y + 26, 1.1, INK))


def g_shui(x, y, w=46):
    o = ''
    for yy in (y, y + 16, y + 32):
        o += '<path d="M%d,%d Q%d,%d %d,%d Q%d,%d %d,%d" stroke="%s" stroke-width="1.2" fill="none"/>' % (
            x, yy + 6, x + 8, yy - 2, x + w / 2, yy + 6, x + w - 8, yy + 12, x + w, yy + 4, INK)
    return o


def g_jin(x, y, w=40):
    return ('<path d="M%d,%d L%d,%d L%d,%d" stroke="%s" stroke-width="1.1" fill="none"/>' % (x + 10, y, x + w - 6, y + 2, x + 4, y + 16, INK)
            + L(x + 2, y + 22, x + w - 2, y + 22, 0.9, INK) + L(x + 4, y + 30, x + w - 4, y + 30, 0.9, INK)
            + L(x + 4, y + 38, x + w - 4, y + 38, 0.9, INK) + L(x + w / 2, y + 20, x + w / 2, y + 46, 1.1, INK))


def g_mu(x, y, w=40):
    return (L(x + w / 2, y, x + w / 2, y + 46, 1.4, INK)
            + '<path d="M%d,%d L%d,%d M%d,%d L%d,%d" stroke="%s" stroke-width="1.0" fill="none"/>'
            % (x + w / 2, y + 22, x + 2, y + 44, x + w / 2, y + 22, x + w - 2, y + 44, INK))


def g_ri(x, y, w=40):
    return (R(x, y, w, w - 4, INK, 1.2) + L(x + w / 2, y + 4, x + w / 2, y + w - 8, 1.0, INK) + L(x + 4, y + (w - 4) / 2, x + w - 4, y + (w - 4) / 2, 1.0, INK))


def g_kou(x, y, w=34):
    return R(x, y, w, w - 6, INK, 1.2)


def g_ti(x, y, w=36):
    return (L(x + w / 2, y, x + w / 2, y + 44, 1.1, INK) + L(x + w / 2, y + 8, x + 4, y + 26, 1.0, INK)
            + L(x + w / 2, y + 8, x + w - 4, y + 26, 1.0, INK))


def g_er(x, y, w=40):
    return (L(x, y, x + w, y, 1.1, INK) + L(x, y + 30, x + w, y + 30, 1.1, INK)
            + L(x + 4, y, x + 4, y + 30, 1.0, INK) + L(x + w - 4, y, x + w - 4, y + 30, 1.0, INK)
            + L(x + w / 2, y + 4, x + w / 2, y + 26, 0.8, FADE))




def f197():
    d = (g_cao(352, 96) + g_ri(358, 128, 44) +
         L(344, 182, 416, 182, 0.9, INK) +
         C(366, 198, 9, ZHE, 0.9) + C(394, 198, 9, ZHE, 0.9) +
         L(380, 186, 380, 238, 1.4, INK) +
         '<path d="M380,214 L358,238 M380,214 L402,238" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    return fig_std('集韻卷十　入聲下　藥第十八　弋灼切·與鐸通', d,
                   ['藥：治病艸（四十）', '非方之謂，乃草之性', '二十九户二百四十字',
                    '藥：四十　碏·鑠·灼·弱：各二十', '略·噱：各十六　辵：十四', '卷十之首，以草開篇'],
                   '藥：說文治病艸，从艸从樂', '藥者，非方之謂，乃治病之艸之謂也', '')


def f198():
    d = (g_jin(326, 140) +
         R(392, 132, 42, 26, INK, 1.1) + L(392, 145, 434, 145, 0.8, FADE) +
         L(412, 158, 412, 214, 1.4, INK) + L(394, 172, 430, 172, 1.0, INK) +
         L(396, 188, 428, 188, 0.9, INK) + L(400, 204, 424, 204, 0.9, INK))
    return fig_std('集韻卷十　入聲下　鐸第十九　達各切·與藥通', d,
                   ['鐸：大鈴也（二十）', '非鈴之謂，乃軍令之器', '二十五户一百八十七字',
                    '託·㖾咢：各四十　昨：三十', '鐸：二十　錯：十五', '兩有司馬執鐸'],
                   '鐸：說文大鈴也，軍法兩執鐸', '鐸者，非鈴之謂，乃軍令之器之謂也', '')


def f199():
    d = ('<path d="M336,132 L360,132 L360,196 L336,196 M348,146 L336,146 M348,160 L336,160" stroke="%s" stroke-width="1.2" fill="none"/>' % INK +
         L(390, 132, 430, 132, 1.2, INK) + R(392, 146, 36, 26, INK, 1.1) + L(392, 159, 428, 159, 0.8, FADE) +
         L(340, 214, 436, 214, 0.8, FADE))
    return fig_std('集韻卷十　陌第二十　莫白切·與麥㫺通', d,
                   ['陌：田界（二十）', '非路之謂，乃阡陌之界', '二十六户二百八字',
                    '陌·拍·度·謋·索·迮：各二十', '㦸·齰：各十四　垎：十三', '六户並峙，一韻多峰'],
                   '陌：南北曰阡，東西曰陌', '陌者，非路之謂，乃田界之謂也', '')


def f200():
    d = ('<path d="M380,104 L380,160 M356,128 L404,128 M380,128 L360,158 M380,128 L400,158" stroke="%s" stroke-width="1.3" fill="none"/>' % INK +
         '<path d="M352,176 Q364,206 380,196 Q396,186 408,176" stroke="%s" stroke-width="1.2" fill="none"/>' % INK +
         '<path d="M380,196 L380,232 M380,210 L362,232 M380,210 L398,232" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    return fig_std('集韻卷十　麥第二十一　莫獲切·與陌㫺通', d,
                   ['麥：芒穀（文佚）', '非穀之謂，乃時令之器', '二十户二百一十八字',
                    '莿：三十　六户各二十', '薜：十六　賾：十五　蹢：十二', '秋種厚薶，金王火死'],
                   '麥：秋種厚薶，金王而生', '麥者，非穀之謂，乃時令之器之謂也', '')


def f201():
    d = (g_ri(356, 112, 48) +
         '<path d="M380,176 L356,196 L380,244 L404,196 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK +
         '<path d="M366,202 L394,202 M362,218 L398,218" stroke="%s" stroke-width="0.9" fill="none"/>' % FADE +
         L(380, 196, 380, 226, 1.0, INK))
    return fig_std('集韻卷十　㫺第二十二　思積切·與陌麥通', d,
                   ['㫺：乾肉（文佚）', '非往之謂，乃日晞之肉', '二十七户一百八十九字',
                    '睪：五十　積·澤繹：各三十', '擗：十八　辟：十七', '四户以「彳」爲切下字'],
                   '㫺：說文乾肉也，从殘肉日以晞之', '㫺者，非往之謂，乃乾肉之謂也', '')


def f202():
    d = (g_jin(322, 134) + g_ri(392, 122, 36) +
         '<path d="M390,172 L428,172 M394,186 L418,186 M398,200 L412,200" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    return fig_std('集韻卷十　錫第二十三　先的切·獨用', d,
                   ['錫：銀鉛之間（二十）', '非賜之謂，乃柔金之質', '二十户一百七十四字',
                    '覓：四十　錫：二十　䦧：十八', '戚：十六　霹：十四', '求與予，一韻相對'],
                   '錫：說文銀鉛之間也，一曰與也', '錫者，非賜之謂，乃銀鉛之間之謂也', '')


def f203():
    d = (R(330, 132, 40, 34, INK, 1.2) + L(330, 146, 370, 146, 0.9, INK) + L(330, 158, 370, 158, 0.8, FADE) +
         L(340, 132, 340, 196, 1.0, INK) +
         g_ri(392, 120, 34) +
         L(386, 160, 424, 160, 1.0, INK) + L(386, 174, 418, 174, 0.9, INK) +
         '<path d="M430,186 L414,214 L444,214" stroke="%s" stroke-width="1.1" fill="none"/>' % INK +
         C(436, 206, 12, ZHE, 1.0))
    return fig_std('集韻卷十　職第二十四　質力切·與德通', d,
                   ['職：記微也（二十）', '非官之謂，乃記微而主', '二十五户二百七十字',
                    '弋：四十　億：三十', '職·即·㽣·堛·愎：各二十', '字数入聲之冠'],
                   '職：說文記微也，一曰主也業也', '職者，非官之謂，乃記微而主之之謂也', '')


def f204():
    d = ('<path d="M336,120 L316,144 M336,150 L320,172 M336,148 L336,214" stroke="%s" stroke-width="1.2" fill="none"/>' % INK +
         L(392, 118, 412, 118, 1.1, INK) + L(402, 118, 402, 138, 1.0, INK) +
         R(380, 146, 44, 18, INK, 1.0) +
         L(380, 176, 424, 176, 0.9, INK) +
         '<path d="M384,192 Q402,208 420,192 Q402,226 384,192 Z" stroke="%s" stroke-width="1.1" fill="none"/>' % INK)
    return fig_std('集韻卷十　德第二十五　的則切·與職通', d,
                   ['德：升也（十三）', '非道之謂，乃行而有得', '十七户七十二字',
                    '特：十五　德·忒：各十三', '或：七　國戜圀：六', '字少而字重，與㓜相反'],
                   '德：說文升也，一曰行之得也', '德者，非道之謂，乃升與得之謂也', '')


def f205():
    d = ('<path d="M330,110 L346,126 L330,142 L346,158 L330,174" stroke="%s" stroke-width="1.2" fill="none"/>' % INK +
         C(336, 190, 3, ZHE, 0.8) + C(348, 200, 3, ZHE, 0.8) + C(334, 208, 3, ZHE, 0.8) +
         g_kou(384, 112, 36) + R(384, 158, 36, 32, INK, 1.0) + L(384, 172, 420, 172, 0.9, INK) + L(402, 158, 402, 220, 1.0, INK))
    return fig_std('集韻卷十　緝第二十六　七入切·獨用', d,
                   ['緝：績也（十六）', '非捕之謂，乃續麻成綫', '二十二户一百四十六字',
                    '習：二十　急·緝：各十六至十八', '邑·岌：各十五　泣：十四', '入·立·邑，皆有所止'],
                   '緝：說文績也，从糸从咠', '緝者，非捕之謂，乃績之謂也', '')


def f206():
    d = ('<path d="M330,118 L380,142 L430,118" stroke="%s" stroke-width="1.4" fill="none"/>' % INK +
         g_kou(356, 156, 48) + L(356, 178, 404, 178, 0.8, FADE) +
         L(320, 216, 440, 216, 0.6, LINE))
    return fig_std('集韻卷十　合第二十七　曷閣切·與盇通', d,
                   ['合：合口也（二十）', '非聚之謂，乃唇之相合', '十二户一百八十五字',
                    '錔·沓：各四十　合·閤·拹：各二十', '答：十九　趿：十八', '二户八十，幾居其半'],
                   '合：說文合口也，从亼从口', '合者，非聚之謂，乃口之合之謂也', '')


def f207():
    d = ('<path d="M320,120 Q380,146 440,120" stroke="%s" stroke-width="1.4" fill="none"/>' % INK +
         '<path d="M380,140 L380,176 M380,150 L340,188 M380,150 L420,188" stroke="%s" stroke-width="1.1" fill="none"/>' % INK +
         '<path d="M330,196 L430,196 L420,244 L340,244 Z" stroke="%s" stroke-width="1.2" fill="none"/>' % INK +
         L(346, 214, 414, 214, 0.9, INK) + L(350, 230, 410, 230, 0.8, FADE))
    return fig_std('集韻卷十　盇第二十八　轄臘切·與合通', d,
                   ['盇：覆也（十五）', '非蓋之謂，乃覆而合之器', '十三户一百八字',
                    '榻·臘：各二十　醘：十七', '䨿：十四　鰪：八', '器與祭相并，酒器三見'],
                   '盇：說文覆也，隷作盍，通作蓋', '盇者，非蓋之謂，乃覆而合之之謂也', '')


def f208():
    d = (g_cao(352, 100) +
         '<path d="M368,150 L392,150 M368,150 L368,176 M392,150 L392,176" stroke="%s" stroke-width="1.1" fill="none"/>' % INK +
         L(356, 162, 404, 162, 0.9, INK) + g_mu(360, 186, 40))
    return fig_std('集韻卷十　葉第二十九　弋涉切·與帖業通', d,
                   ['葉：艸木之葉（二十）', '非頁之謂，乃木上之薄', '二十五户一百九十二字',
                    '巤：三十　葉·魘·接·讋：各二十', '謵：十四　輒：十二', '接與攝，一交一引'],
                   '葉：說文艸木之葉也，亦姓', '葉者，非頁之謂，乃艸木之葉之謂也', '')


def f209():
    d = ('<path d="M336,116 L336,232 M336,150 L306,168 M336,150 L366,168" stroke="%s" stroke-width="1.3" fill="none"/>' % INK +
         '<path d="M336,232 L306,214 M336,232 L366,214" stroke="%s" stroke-width="1.1" fill="none"/>' % INK +
         L(400, 120, 400, 168, 1.2, INK) + L(386, 138, 414, 130, 0.9, INK) + g_kou(382, 176, 40))
    return fig_std('集韻卷十　帖第三十　託協切·與葉業通', d,
                   ['帖：帛書署也（二十）', '非紙之謂，乃帛上題名', '十三户一百三十字',
                    '牒：四十　帖·㼲：各二十', '劦：十九　頰：十三', '牒與諜，同自片出'],
                   '帖：說文帛書署也，从巾从占', '帖者，非紙之謂，乃帛書之署之謂也', '')


def f210():
    d = (L(300, 132, 460, 132, 1.6, INK) +
         ''.join('<path d="M%d,132 L%d,112 L%d,132" stroke="%s" stroke-width="1.0" fill="none"/>' % (x, x + 10, x + 20, INK) for x in range(302, 460, 20)) +
         L(300, 168, 460, 168, 1.6, INK) +
         ''.join('<path d="M%d,168 L%d,188 L%d,168" stroke="%s" stroke-width="1.0" fill="none"/>' % (x, x + 10, x + 20, FADE) for x in range(302, 460, 20)) +
         L(380, 188, 380, 232, 1.4, INK) +
         '<path d="M362,206 L380,232 L398,206" stroke="%s" stroke-width="1.0" fill="none"/>' % INK)
    return fig_std('集韻卷十　業第三十一　逆怯切·與葉帖通', d,
                   ['業：大板也', '非事之謂，乃懸鍾鼓之板', '八户三十九字',
                    '劫：十八　怯：十三　殜：三', '脅：一　磼：一　跲：一', '三十九字而脅迫居半'],
                   '業：大板，飾懸鍾鼓，捷業如鋸齒', '業者，非事之謂，乃懸鍾鼓之大板之謂也', '')


def f211():
    d = (g_shui(322, 130) +
         '<path d="M400,124 L380,146 L420,146" stroke="%s" stroke-width="1.2" fill="none"/>' % INK + g_kou(384, 152, 36))
    return fig_std('集韻卷十　洽第三十二　轄夾切·與狎乏通', d,
                   ['洽：霑也（二十）', '非談之謂，乃霑而徧', '十二户一百六字',
                    '洽：二十　恰：十九　萐：十六', '眨：十五　㘝：十三', '狹與夾，並在一韻'],
                   '洽：說文霑也，一曰和也徧也', '洽者，非談之謂，乃霑而徧之謂也', '')


def f212():
    d = ('<path d="M330,124 Q336,180 356,196 Q368,206 376,196" stroke="%s" stroke-width="1.4" fill="none"/>' % INK +
         '<path d="M330,124 Q320,150 336,172" stroke="%s" stroke-width="1.0" fill="none"/>' % INK +
         C(362, 152, 3, ZHE, 0.8) +
         R(392, 120, 40, 28, INK, 1.1) + L(392, 134, 432, 134, 0.9, INK) + L(412, 148, 412, 196, 1.2, INK))
    return fig_std('集韻卷十　狎第三十三　轄甲切·與洽乏通', d,
                   ['狎：犬可習也（十八）', '非褻之謂，乃犬之習人', '七户三十七字',
                    '狎：十八　霅：九　呷：六', '甲·攝·霅·挾：各一', '入聲之次簡'],
                   '狎：說文犬可習也，一曰近也', '狎者，非褻之謂，乃犬可習之謂也', '')


def f213():
    d = (L(298, 128, 352, 128, 1.3, INK) + L(326, 140, 326, 200, 1.2, INK) +
         L(310, 168, 326, 168, 0.9, INK) + L(298, 200, 352, 200, 1.3, INK) +
         '<path d="M380,116 L380,214" stroke="%s" stroke-width="0.6" stroke-dasharray="3,4" fill="none"/>' % FADE +
         L(408, 128, 462, 128, 1.3, INK) + L(434, 140, 434, 200, 1.2, INK) +
         L(434, 168, 450, 168, 0.9, INK) + L(408, 200, 462, 200, 1.3, INK) +
         T(300, 224, '正', 13, ZHE, 'middle') + T(436, 224, '乏', 13, ZHE, 'middle') +
         T(380, 224, '反', 9, FADE, 'middle'))
    return fig_std('集韻卷十　乏第三十四　扶法切·與洽狎通', d,
                   ['乏：反正爲乏（六）', '非貧之謂，乃正之反書', '四户十一字　全書末韻',
                    '乏：六　䎎：三', '灋法佱·饁：各一', '十一字終二百六韻'],
                   '乏：引春秋傳反正爲乏，一曰匱也', '乏者，非貧之謂，乃反正之謂也', '')


FIGS = {1: f001, 2: f002, 3: f003, 4: f004, 5: f005, 6: f006, 7: f007, 8: f008, 9: f009, 10: f010, 11: f011, 12: f012, 13: f013, 14: f014, 15: f015, 16: f016, 17: f017, 18: f018, 19: f019, 20: f020, 21: f021, 22: f022, 23: f023, 24: f024, 25: f025, 26: f026, 27: f027, 28: f028, 29: f029, 30: f030, 31: f031, 32: f032, 33: f033, 34: f034, 35: f035, 36: f036, 37: f037, 38: f038, 39: f039, 40: f040, 41: f041, 42: f042, 43: f043, 44: f044, 45: f045, 46: f046, 47: f047, 48: f048, 49: f049, 50: f050, 51: f051, 52: f052, 53: f053, 54: f054, 55: f055, 56: f056, 57: f057, 58: f058, 59: f059, 60: f060, 61: f061, 62: f062, 63: f063, 64: f064, 65: f065, 66: f066, 67: f067, 68: f068, 69: f069, 70: f070, 71: f071, 72: f072, 73: f073, 74: f074, 75: f075, 76: f076, 77: f077, 78: f078, 79: f079, 80: f080, 81: f081, 82: f082, 83: f083, 84: f084, 85: f085, 86: f086, 87: f087, 88: f088, 89: f089, 90: f090,
 91: f091, 92: f092, 93: f093, 94: f094, 95: f095, 96: f096,
 97: f097, 98: f098, 99: f099, 100: f100, 101: f101, 102: f102,
 103: f103, 104: f104, 105: f105, 106: f106, 107: f107, 108: f108,
 109: f109, 110: f110, 111: f111, 112: f112, 113: f113, 114: f114,
 115: f115, 116: f116, 117: f117, 118: f118, 119: f119,
 120: f120, 121: f121, 122: f122, 123: f123, 124: f124, 125: f125,
 126: f126, 127: f127, 128: f128, 129: f129, 130: f130, 131: f131,
 132: f132, 133: f133, 134: f134, 135: f135, 136: f136, 137: f137,
 138: f138, 139: f139, 140: f140, 141: f141, 142: f142, 143: f143,
 144: f144, 145: f145, 146: f146, 147: f147, 148: f148, 149: f149,
 150: f150, 151: f151, 152: f152, 153: f153, 154: f154, 155: f155,
 156: f156, 157: f157, 158: f158, 159: f159, 160: f160, 161: f161,
 162: f162, 163: f163, 164: f164, 165: f165, 166: f166, 167: f167,
 168: f168, 169: f169, 170: f170, 171: f171, 172: f172, 173: f173,
 174: f174, 175: f175, 176: f176, 177: f177, 178: f178, 179: f179,
 180: f180, 181: f181, 182: f182, 183: f183, 184: f184, 185: f185,
 186: f186, 187: f187, 188: f188, 189: f189, 190: f190, 191: f191,
 192: f192, 193: f193, 194: f194, 195: f195, 196: f196,
 197: f197, 198: f198, 199: f199, 200: f200, 201: f201, 202: f202, 203: f203, 204: f204, 205: f205, 206: f206, 207: f207, 208: f208, 209: f209, 210: f210, 211: f211, 212: f212, 213: f213}


def build(n):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, '%03d.svg' % n)
    open(p, 'w', encoding='utf-8').write(FIGS[n]())
    print('fig2', n, '->', p)


if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or sorted(FIGS)
    for n in ns:
        build(n)
