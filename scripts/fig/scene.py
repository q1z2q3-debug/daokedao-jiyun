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




def yuncol(d, x, names, y0=96, step=None, size=7.5, col=INK, head=''):
    if head:
        txt(d, x, y0 - 14, head, 8, ZHE)
    if step is None:
        step = min(10.5, 174.0 / max(1, len(names) - 1))
    for i, n in enumerate(names):
        txt(d, x, y0 + i * step, n, size, col)


def yunsplit(d, x, names, head='', y0=104, step=10.5, size=8, width=30):
    """超过 18 名则分两小栏。"""
    if len(names) <= 18:
        yuncol(d, x, names, y0=y0, step=step, size=size, head=head)
        return
    h = (len(names) + 1) // 2
    yuncol(d, x, names[:h], y0=y0, step=step, size=size, head=head)
    yuncol(d, x + width, names[h:], y0=y0, step=step, size=size)


def sc_001(d):
    txt(d, 300, 24, '集韻卷一　韻例　十二凡　總字五萬三千五百二十五', 12, FADE)
    box(d, 96, 62, 452, 292, w=1.4)
    fans = [('一', '字訓本說文'), ('二', '古文可辨者取'), ('三', '數讀並著'), ('四', '同音止一音'),
            ('五', '假借言通作'), ('六', '別體入子注'), ('七', '異寫注或作'), ('八', '舊切不煩載'),
            ('九', '姓望但曰某'), ('十', '成文相因闕'), ('十一', '俗字直釋非'), ('十二', '翻切用本字')]
    for i, (n, k) in enumerate(fans):
        x = 118 + i * 27
        line(d, x, 78, x, 260, w=0.8, col=FADE)
        txt(d, x + 13, 96, n, 8, ZHE)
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


PING = ['東', '冬', '鍾', '江', '支', '脂', '之', '微', '魚', '虞', '模', '齊', '佳', '皆', '灰',
        '咍', '眞', '諄', '臻', '文', '欣', '元', '魂', '痕', '寒', '桓', '刪', '山', '先', '僊',
        '蕭', '宵', '爻', '豪', '歌', '戈', '麻', '陽', '唐', '庚', '耕', '清', '青', '蒸', '登',
        '尤', '侯', '幽', '侵', '覃', '談', '鹽', '沾', '嚴', '咸', '銜', '凡']
SHANG = ['蕫', '腫', '講', '紙', '㫖', '止', '尾', '語', '噳', '姥', '薺', '蟹', '駭', '賄', '海',
         '軫', '準', '吻', '隱', '阮', '混', '很', '旱', '緩', '潜', '産', '銑', '獮', '筱', '小',
         '巧', '晧', '哿', '果', '馬', '養', '蕩', '梗', '耿', '靜', '迥', '拯', '等', '有', '厚',
         '黝', '寑', '感', '敢', '琰', '忝', '儼', '豏', '檻', '范']
QU = ['送', '宋', '用', '絳', '寘', '至', '志', '未', '御', '遇', '莫', '霽', '祭', '夳', '卦',
      '怪', '夬', '隊', '代', '廢', '震', '稕', '問', '焮', '願', '圂', '恨', '翰', '換', '諫',
      '襇', '霰', '綫', '嘯', '笑', '效', '号', '箇', '過', '禡', '漾', '宕', '映', '諍', '勁',
      '徑', '證', '隥', '宥', '候', '㓜', '沁', '勘', '闞', '豔', '栝', '驗', '陷', '㽉', '梵']
RU = ['屋', '沃', '燭', '覺', '質', '術', '櫛', '勿', '迄', '月', '没', '曷', '末', '黠', '舝',
      '㞕', '薛', '藥', '鐸', '陌', '麥', '㫺', '錫', '職', '德', '緝', '合', '盇', '葉', '帖',
      '業', '洽', '狎', '乏']


def sc_002(d):
    txt(d, 300, 24, '集韻　十卷　平四 上二 去二 入二', 12, FADE)
    box(d, 96, 62, 452, 292, w=1.4)
    vols = [('一', '平', 9), ('二', '平', 19), ('三', '平', 11), ('四', '平', 18),
            ('五', '上', 26), ('六', '上', 29), ('七', '去', 31), ('八', '去', 29),
            ('九', '入', 17), ('十', '入', 17)]
    for i, (n, sh, c) in enumerate(vols):
        x = 112 + i * 33
        box(d, x, 84, x + 28, 254, w=1.0, col=FADE)
        txt(d, x + 14, 104, n, 10, ZHE)
        txt(d, x + 14, 126, sh, 9, INK)
        txt(d, x + 14, 242, str(c), 8, INK)
    txt(d, 275, 276, '冊上記卷次與聲　冊下記韻數　合五十七 五十五 六十 三十四', 8, FADE)
    txt(d, 572, 108, '平四卷', 10, ZHE, anchor='lm')
    txt(d, 572, 132, '上二卷', 9, FADE, anchor='lm')
    txt(d, 572, 154, '去二卷', 9, FADE, anchor='lm')
    txt(d, 572, 176, '入二卷', 9, FADE, anchor='lm')
    txt(d, 572, 210, '卷因字立', 9, INK, anchor='lm')
    txt(d, 572, 232, '不為韻立', 9, INK, anchor='lm')
    txt(d, 300, 316, '「上蕫」「下銑」者，位置之記，非韻名', 9, FADE)
    txt(d, 300, 346, '十卷者，非卷帙之十，乃四聲各分其卷之十也', 12, INK)
    caption(d, 690, 46, '集韻　十卷')
    seal(d, 688, 322)


def sc_003(d):
    txt(d, 300, 24, '集韻　平聲五十七　卷一 九　卷二 十九　卷三 十一　卷四 十八', 11, FADE)
    box(d, 96, 62, 452, 292, w=1.4)
    segs = [(0, 9, '卷一', '九'), (9, 28, '卷二', '十九'), (28, 39, '卷三', '十一'), (39, 57, '卷四', '十八')]
    for i, (a, b, v, n) in enumerate(segs):
        x = 118 + i * 88
        yunsplit(d, x, PING[a:b], head=v + '（' + n + '）', y0=100, step=9.6 if len(PING[a:b]) > 15 else 10.5)
    txt(d, 300, 314, '卷一止於魚　卷二止於山　卷三止於唐　卷四止於凡', 9, FADE)
    txt(d, 300, 342, '平聲者，非平之謂，乃不上去入之謂也', 12, INK)
    caption(d, 690, 46, '集韻　平聲')
    seal(d, 688, 322)


def sc_004(d):
    txt(d, 300, 24, '集韻　上聲五十五　卷五 二十六　卷六 二十九', 12, FADE)
    box(d, 96, 62, 452, 292, w=1.4)
    yunsplit(d, 136, SHANG[:26], head='卷五（二十六）')
    yunsplit(d, 300, SHANG[26:], head='卷六（二十九）')
    txt(d, 300, 314, '蕫即董　㫖即旨　噳即麌　潜即潸　晧即皓　拯最窄', 9, FADE)
    txt(d, 300, 342, '上聲者，非升之謂，乃由平而轉之謂也', 12, INK)
    caption(d, 690, 46, '集韻　上聲')
    seal(d, 688, 322)


def sc_005(d):
    txt(d, 300, 24, '集韻　去聲六十　卷七 三十一　卷八 二十九', 12, FADE)
    box(d, 96, 62, 452, 292, w=1.4)
    yunsplit(d, 124, QU[:31], head='卷七（三十一）')
    yunsplit(d, 300, QU[31:], head='卷八（二十九）')
    txt(d, 300, 314, '莫即暮　夳即泰　圂即慁　綫即線　栝即㮇　㓜即幼', 9, FADE)
    txt(d, 300, 342, '去聲者，非去之謂，乃送之謂也', 12, INK)
    caption(d, 690, 46, '集韻　去聲')
    seal(d, 688, 322)


def sc_006(d):
    txt(d, 300, 24, '集韻　入聲三十四　卷九 十七　卷十 十七', 12, FADE)
    box(d, 96, 62, 452, 292, w=1.4)
    yunsplit(d, 160, RU[:17], head='卷九（十七）')
    yunsplit(d, 300, RU[17:], head='卷十（十七）')
    txt(d, 300, 314, '-k 十二韻（屋至德）　-t 十三韻（質至薛）　-p 九韻（緝至乏）', 9, FADE)
    txt(d, 300, 342, '入聲者，非入之謂，乃塞之謂也', 12, INK)
    caption(d, 690, 46, '集韻　入聲')
    seal(d, 688, 322)


def sc_007(d):
    txt(d, 300, 24, '集韻　同用獨用　平十七組　上十七組　去十七組　入十三組', 11, FADE)
    box(d, 96, 62, 452, 292, w=1.4)
    rows = [('平', ['冬|鍾', '虞|模', '佳|皆', '灰|咍', '文|欣', '寒|桓', '刪|山']),
            ('上', ['紙|㫖|止', '蟹|駭', '賄|海', '軫|準', '吻|隱', '旱|緩']),
            ('去', ['寘|至|志', '卦|怪|夬', '隊|代|廢', '震|稕', '問|焮', '翰|換']),
            ('入', ['沃|燭', '質|術|櫛', '勿|迄', '月|没', '曷|末', '藥|鐸'])]
    for r, (sh, groups) in enumerate(rows):
        y = 96 + r * 58
        txt(d, 112, y, sh, 10, ZHE, anchor='lm')
        for i, g in enumerate(groups):
            x = 140 + i * 52
            for k, p in enumerate(g.split('|')):
                cx = x + k * 15
                txt(d, cx, y, p, 8, INK)
                if k:
                    line(d, cx - 13, y - 1, cx - 3, y - 1, w=0.8, col=FADE)
    txt(d, 300, 314, '同用者，押韻可通；獨用者，無伴', 9, FADE)
    txt(d, 300, 342, '同用者，非音同之謂，乃可通押之謂也', 12, INK)
    caption(d, 690, 46, '集韻　同用獨用')
    seal(d, 688, 322)


def circ(d, cx, cy, r, w=1.2, col=INK):
    d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS],
              outline=col, width=max(1, int(w * SS * 0.7)))


def sc_008(d):
    txt(d, 300, 24, '集韻卷一　平聲一　東第一（都籠切·獨用）　三十九户　六百八十九字', 10, FADE)
    box(d, 96, 62, 400, 292, w=1.4)
    heads = ['東', '通', '同', '籠', '蓬', '蒙', '檧', '怱', '㚇', '叢',
             '洪', '灴', '空', '公', '翁', '㟅', '□', '豐', '風', '馮',
             '瞢', '嵩', '充', '終', '戎', '崇', '中', '忡', '蟲', '隆',
             '融', '雄', '弓', '穹', '焢', '窮', '□', '□', '魟']
    for i, ch in enumerate(heads):
        c, r = i % 8, i // 8
        cx, cy = 122 + c * 35, 88 + r * 38
        circ(d, cx, cy, 13, 1.1, INK if ch != '□' else FADE)
        txt(d, cx, cy + 1, ch, 8, INK if ch != '□' else FADE)
    line(d, 110, 280, 386, 280, w=0.8, col=FADE)
    txt(d, 248, 306, '一圓一户　自東至魟　三十九户止於末', 8, FADE)
    txt(d, 500, 100, '户　三十九', 11, ZHE, anchor='lm')
    txt(d, 500, 126, '字　六百八十九', 10, INK, anchor='lm')
    txt(d, 500, 152, '最户　同七十二字', 10, INK, anchor='lm')
    txt(d, 500, 178, '小户　魟一字', 10, INK, anchor='lm')
    txt(d, 500, 210, '户之大小，不関音理', 9, FADE, anchor='lm')
    txt(d, 300, 322, '廣韻東韵三十四户　集韻三十九户', 9, FADE)
    txt(d, 300, 350, '東者，非方位之謂，乃動之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷一　東第一')
    seal(d, 688, 322)


def sc_009(d):
    txt(d, 300, 24, '集韻卷一　平聲一　冬第二（都宗切·與鍾通）　十二户　一百三字', 10, FADE)
    box(d, 96, 62, 400, 268, w=1.4)
    heads = ['冬', '炵', '彤', '䃧', '農', '鬆', '宗', '賨', '䃔', '攻', '㳘', '䃔']
    for i, ch in enumerate(heads):
        c, r = i % 6, i // 6
        cx, cy = 130 + c * 45, 108 + r * 70
        circ(d, cx, cy, 16, 1.2, ZHE if i == 11 else INK)
        txt(d, cx, cy + 1, ch, 9, ZHE if i == 11 else INK)
    line(d, 110, 240, 386, 240, w=0.8, col=FADE)
    txt(d, 248, 256, '十二圓　末户䃔同字異切　赭者别之', 7.5, FADE)
    txt(d, 500, 100, '户　十二', 11, ZHE, anchor='lm')
    txt(d, 500, 126, '字　一百三', 10, INK, anchor='lm')
    txt(d, 500, 152, '最户　彤三十三字', 10, INK, anchor='lm')
    txt(d, 500, 178, '孤户　㳘·䃔 各一字', 9, INK, anchor='lm')
    txt(d, 500, 212, '東六百八十九字而獨用', 9, FADE, anchor='lm')
    txt(d, 500, 232, '冬一百三字而與鍾通', 9, FADE, anchor='lm')
    txt(d, 300, 312, '窄者不足供押，故許其與鄰韵相通', 9, FADE)
    txt(d, 300, 348, '冬者，非寒之謂，乃終之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷一　冬第二')
    seal(d, 688, 322)


def sc_010(d):
    txt(d, 300, 24, '集韻卷一　平聲一　鍾第三（諸容切）　二十八户　三百八十字', 10, FADE)
    box(d, 96, 62, 412, 292, w=1.4)
    heads = [('鍾', 33), ('舂', 10), ('衝', 17), ('鱅', 11), ('茸', 18), ('蜙', 9),
             ('樅', 20), ('從', 17), ('松', 7), ('从', 9), ('丰', 35), ('封', 10),
             ('逢', 14), ('夆', 1), ('蹱', 8), ('重', 13), ('龍', 20), ('醲', 10),
             ('容', 4), ('銎', 3), ('恭', 18), ('匈', 17), ('邕', 35), ('顒', 8),
             ('蛩', 29), ('蠭', 1), ('蓬', 1), ('□', 2)]
    for i, (ch, n) in enumerate(heads):
        c, r = i % 7, i // 7
        cx, cy = 122 + c * 43, 92 + r * 52
        rad = 8 + (n / 35.0) * 9
        circ(d, cx, cy, rad, 1.1, ZHE if n >= 30 else (INK if ch != '□' else FADE))
        txt(d, cx, cy + 1, ch, 8 if n < 30 else 9, ZHE if n >= 30 else INK)
    line(d, 108, 264, 400, 264, w=0.8, col=FADE)
    txt(d, 254, 278, '圓之大小即字數　大者三十五　小者一', 7.5, FADE)
    txt(d, 512, 100, '户　二十八', 11, ZHE, anchor='lm')
    txt(d, 512, 126, '字　三百八十', 10, INK, anchor='lm')
    txt(d, 512, 152, '大户　丰·邕 三十五', 10, INK, anchor='lm')
    txt(d, 512, 178, '孤户　夆·蠭·蓬', 9, INK, anchor='lm')
    txt(d, 512, 212, '廣韻鍾韵十八户', 9, FADE, anchor='lm')
    txt(d, 512, 232, '集韻二十八户', 9, FADE, anchor='lm')
    txt(d, 300, 322, '冬十二户而與此通　此二十八户而受其通', 9, FADE)
    txt(d, 300, 350, '鍾者，非酒器之謂，乃聚之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷一　鍾第三')
    seal(d, 688, 322)


def sc_011(d):
    txt(d, 300, 24, '集韻卷一　平聲一　江第四（古雙切·獨用）　十八户　一百七十五字', 10, FADE)
    box(d, 96, 62, 400, 292, w=1.4)
    heads = [('江', 16), ('腔', 19), ('肛', 9), ('夅', 16), ('胦', 2), ('㟅', 2),
             ('胮', 7), ('邦', 6), ('龐', 7), ('尨', 22), ('雙', 13), ('囱', 13),
             ('淙', 6), ('樁', 5), ('憃', 6), ('幢', 12), ('瀧', 2), ('□', 12)]
    for i, (ch, n) in enumerate(heads):
        c, r = i % 6, i // 6
        cx, cy = 126 + c * 46, 96 + r * 54
        rad = 9 + (n / 22.0) * 9
        circ(d, cx, cy, rad, 1.1, INK if ch != '□' else FADE)
        txt(d, cx, cy + 1, ch, 9 if n >= 16 else 8, INK)
    line(d, 108, 300, 386, 300, w=0.8, col=FADE)
    # 独用之墙
    line(d, 432, 96, 432, 268, w=3.2, col=ZHE)
    line(d, 432, 96, 452, 96, w=1.0, col=ZHE)
    line(d, 432, 268, 452, 268, w=1.0, col=ZHE)
    txt(d, 448, 150, '獨', 9, ZHE, anchor='lm')
    txt(d, 448, 176, '用', 9, ZHE, anchor='lm')
    txt(d, 448, 202, '之', 9, ZHE, anchor='lm')
    txt(d, 448, 228, '界', 9, ZHE, anchor='lm')
    txt(d, 512, 100, '户　十八', 11, ZHE, anchor='lm')
    txt(d, 512, 126, '字　一百七十五', 10, INK, anchor='lm')
    txt(d, 512, 152, '最户　尨 二十二', 10, INK, anchor='lm')
    txt(d, 512, 178, '小户　胦·㟅·瀧 各二', 9, INK, anchor='lm')
    txt(d, 512, 212, '廣韻江韵十八户一百八字', 8.5, FADE, anchor='lm')
    txt(d, 512, 232, '户同而字增，增在異體', 8.5, FADE, anchor='lm')
    txt(d, 300, 322, '東六百八十九　冬一百三　鍾三百八十　江一百七十五', 9, FADE)
    txt(d, 300, 350, '江者，非水名之謂，乃眾流之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷一　江第四')
    seal(d, 688, 322)


def sc_012(d):
    txt(d, 300, 24, '集韻卷一　平聲一　支第五（章移切·與脂之通）　六十七户　一千一百二十一字', 9.5, FADE)
    box(d, 96, 62, 492, 292, w=1.4)
    ns = [54, 3, 1, 32, 19, 5, 5, 4, 15, 4, 34, 22, 7, 6, 48, 5, 10, 36, 19, 13,
          22, 13, 10, 3, 23, 33, 3, 69, 7, 1, 1, 1, 2, 6, 1, 1, 21, 28, 19, 28,
          29, 27, 39, 68, 2, 44, 16, 20, 2, 14, 19, 38, 23, 25, 21, 27, 9, 10,
          1, 8, 10, 19, 10, 3, 1, 1, 1]
    big = {0: '支', 27: '離', 43: '移'}
    for i, n in enumerate(ns):
        c, r = i % 12, i // 12
        cx, cy = 118 + c * 33, 88 + r * 38
        rad = 6 + (n / 69.0) * 9
        circ(d, cx, cy, rad, 1.0, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 9, ZHE)
    line(d, 108, 300, 480, 300, w=0.8, col=FADE)
    txt(d, 294, 314, '六十七圓　不署首字　唯三大户以赭標', 7.5, FADE)
    txt(d, 520, 96, '户　六十七', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　一千一百二十一', 9.5, INK, anchor='lm')
    txt(d, 520, 148, '離　六十九', 9.5, INK, anchor='lm')
    txt(d, 520, 168, '移　六十八', 9.5, INK, anchor='lm')
    txt(d, 520, 188, '支　五十四', 9.5, INK, anchor='lm')
    txt(d, 520, 214, '孤户　七户各一字', 8.5, FADE, anchor='lm')
    txt(d, 520, 236, '闕字户　七', 8.5, FADE, anchor='lm')
    txt(d, 300, 336, '三分而至六十七户　一合而仍為支韵', 9, FADE)
    txt(d, 300, 358, '支者，非竹枝之謂，乃分之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷一　支第五')
    seal(d, 688, 322)


def sc_013(d):
    txt(d, 300, 24, '集韻卷一　平聲一　脂第六（蒸夷切·與支之通）　四十六户　七百二十字', 9.5, FADE)
    box(d, 96, 62, 492, 280, w=1.4)
    ns = [18, 11, 7, 2, 10, 13, 5, 7, 22, 8,
          21, 19, 37, 10, 28, 8, 4, 11, 40, 15,
          42, 45, 18, 45, 16, 2, 11, 7, 13, 2,
          6, 8, 19, 1, 14, 9, 6, 16, 27, 3,
          51, 25, 35, 1, 1, 1]
    big = {40: '毗', 23: '夷', 21: '棃', 18: '墀'}
    for i, n in enumerate(ns):
        c, r = i % 10, i // 10
        cx, cy = 126 + c * 37, 92 + r * 40
        rad = 7 + (n / 51.0) * 9
        circ(d, cx, cy, rad, 1.0, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 8.5, ZHE)
    line(d, 108, 288, 480, 288, w=0.8, col=FADE)
    txt(d, 294, 302, '四十六圓　唯毗夷棃墀四户以赭標', 7.5, FADE)
    txt(d, 512, 96, '户　四十六', 10.5, ZHE, anchor='lm')
    txt(d, 512, 120, '字　七百二十', 9.5, INK, anchor='lm')
    txt(d, 512, 146, '毗　五十一', 9.5, INK, anchor='lm')
    txt(d, 512, 166, '夷·纍　各四十五', 9.5, INK, anchor='lm')
    txt(d, 512, 186, '棃　四十二', 9.5, INK, anchor='lm')
    txt(d, 512, 212, '孤户　四户各一字', 8.5, FADE, anchor='lm')
    txt(d, 512, 234, '廣韻脂韵四十一户', 8.5, FADE, anchor='lm')
    txt(d, 300, 330, '支一千一百二十一　脂七百二十　同組而豐儉相補', 8.5, FADE)
    txt(d, 300, 356, '脂者，非膏之謂，乃凝之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷一　脂第六')
    seal(d, 688, 322)


def sc_014(d):
    txt(d, 300, 24, '集韻卷一　平聲一　之第七（真而切）　二十四户　四百八十二字', 9.5, FADE)
    box(d, 96, 62, 470, 282, w=1.4)
    ns = [6, 24, 6, 3, 18, 5, 4, 2, 2, 41, 30, 24,
          13, 15, 11, 11, 43, 46, 35, 17, 40, 17, 12, 57]
    big = {9: '而', 17: '飴', 20: '姬', 23: '其', 16: '釐'}
    for i, n in enumerate(ns):
        c, r = i % 6, i // 6
        cx, cy = 132 + c * 56, 96 + r * 50
        rad = 9 + (n / 57.0) * 12
        circ(d, cx, cy, rad, 1.1, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 9, ZHE)
    line(d, 108, 290, 458, 290, w=0.8, col=FADE)
    txt(d, 283, 304, '二十四圓　其·飴·姬·而·釐五大户以赭標', 7.5, FADE)
    txt(d, 508, 96, '户　二十四', 10.5, ZHE, anchor='lm')
    txt(d, 508, 120, '字　四百八十二', 9.5, INK, anchor='lm')
    txt(d, 508, 146, '其　五十七', 9.5, INK, anchor='lm')
    txt(d, 508, 166, '飴　四十六', 9.5, INK, anchor='lm')
    txt(d, 508, 186, '釐　四十三', 9.5, INK, anchor='lm')
    txt(d, 508, 206, '而　四十一', 9.5, INK, anchor='lm')
    txt(d, 508, 232, '廣韻之韵二十五户', 8.5, FADE, anchor='lm')
    txt(d, 508, 252, '户減一户　字增三百餘', 8.5, FADE, anchor='lm')
    txt(d, 300, 336, '支六十七　脂四十六　之二十四　三韵一束而境寬', 8.5, FADE)
    txt(d, 300, 360, '之者，非往之謂，乃出之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷一　之第七')
    seal(d, 688, 322)


def sc_015(d):
    txt(d, 300, 24, '集韻卷一　平聲一　微第八（無非切·獨用）　十八户　二百六十四字', 9.5, FADE)
    box(d, 96, 62, 470, 272, w=1.4)
    ns = [16, 15, 20, 18, 26, 5,
          26, 27, 15, 11, 9, 9,
          39, 21, 4, 1, 1, 1]
    big = {12: '祈', 7: '暉', 4: '機', 6: '希'}
    for i, n in enumerate(ns):
        c, r = i % 6, i // 6
        cx, cy = 132 + c * 56, 100 + r * 56
        rad = 8 + (n / 39.0) * 12
        circ(d, cx, cy, rad, 1.1, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 9, ZHE)
    line(d, 108, 280, 458, 280, w=0.8, col=FADE)
    txt(d, 283, 294, '十八圓　祈·暉·機·希四大户以赭標', 7.5, FADE)
    txt(d, 508, 96, '户　十八', 10.5, ZHE, anchor='lm')
    txt(d, 508, 120, '字　二百六十四', 9.5, INK, anchor='lm')
    txt(d, 508, 146, '祈　三十九', 9.5, INK, anchor='lm')
    txt(d, 508, 166, '暉　二十七', 9.5, INK, anchor='lm')
    txt(d, 508, 186, '機·希　各二十六', 9.5, INK, anchor='lm')
    txt(d, 508, 212, '孤户　頄·脢·□ 各一', 8.5, FADE, anchor='lm')
    txt(d, 508, 234, '廣韻微韵十四户六十餘字', 8.5, FADE, anchor='lm')
    txt(d, 300, 326, '同一韵名　廣韻六十餘字　集韻二百六十四字', 8.5, FADE)
    txt(d, 300, 354, '微者，非小之謂，乃隱之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷一　微第八')
    seal(d, 688, 322)


def sc_016(d):
    txt(d, 300, 24, '集韻卷一　平聲一　魚第九（牛居切·獨用）　二十五户　四百五十八字', 9.5, FADE)
    box(d, 96, 62, 486, 282, w=1.4)
    ns = [22, 9, 12, 21, 26, 53, 19, 28, 14, 13, 20, 21, 3,
          14, 13, 10, 6, 20, 10, 9, 22, 31, 11, 1, 50]
    big = {5: '渠', 24: '余', 21: '臚', 7: '疽', 4: '居'}
    for i, n in enumerate(ns):
        c, r = i % 7, i // 7
        cx, cy = 122 + c * 51, 96 + r * 56
        rad = 8 + (n / 53.0) * 12
        circ(d, cx, cy, rad, 1.1, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 9, ZHE)
    line(d, 108, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '二十五圓　渠·余·臚·疽·居五大户以赭標', 7.5, FADE)
    txt(d, 520, 96, '户　二十五', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　四百五十八', 9.5, INK, anchor='lm')
    txt(d, 520, 146, '渠　五十三', 9.5, INK, anchor='lm')
    txt(d, 520, 166, '余　五十', 9.5, INK, anchor='lm')
    txt(d, 520, 186, '臚　三十一', 9.5, INK, anchor='lm')
    txt(d, 520, 212, '孤户　貙 一字', 8.5, FADE, anchor='lm')
    txt(d, 520, 234, '廣韻魚韵二十四户', 8.5, FADE, anchor='lm')
    txt(d, 300, 330, '魚韵乃卷一之末　虞模開卷二', 9, FADE)
    txt(d, 300, 356, '魚者，非水蟲之謂，乃象之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷一　魚第九')
    seal(d, 688, 322)


def sc_017(d):
    txt(d, 300, 24, '集韻卷二　平聲二　虞第十（元俱切·與模通）　二十九户　七百九十六字', 9.0, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [32, 37, 51, 20, 80, 23, 70, 85, 32, 36,
          38, 24, 6, 13, 9, 17, 12, 6, 14, 5,
          14, 9, 30, 20, 5, 9, 29, 69, 1]
    big = {7: '敷', 4: '區', 6: '劬', 27: '俞', 2: '訏'}
    for i, n in enumerate(ns):
        c, r = i % 6, i // 6
        cx, cy = 118 + c * 64, 88 + r * 42
        rad = 8 + (n / 85.0) * 14
        circ(d, cx, cy, rad, 1.1, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 9, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '二十九圓　敷·區·劬·俞·訏五大户以赭標', 7.5, FADE)
    txt(d, 520, 96, '户　二十九', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　七百九十六', 9.5, INK, anchor='lm')
    txt(d, 520, 146, '敷　八十五', 9.5, INK, anchor='lm')
    txt(d, 520, 166, '區　八十', 9.5, INK, anchor='lm')
    txt(d, 520, 186, '劬　七十', 9.5, INK, anchor='lm')
    txt(d, 520, 212, '孤户　兔 一字', 8.5, FADE, anchor='lm')
    txt(d, 520, 234, '廣韻虞韵二十七户', 8.5, FADE, anchor='lm')
    txt(d, 520, 254, '與模通　非合一韵', 8.5, FADE, anchor='lm')
    txt(d, 300, 330, '虞韵乃卷二之首　虞模相束', 9, FADE)
    txt(d, 300, 356, '虞者，非騶虞之謂，乃備之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　虞第十')
    seal(d, 688, 322)


def sc_018(d):
    txt(d, 300, 24, '集韻卷二　平聲二　模第十一（蒙晡切·與虞通）　二十户　五百一十一字', 9.0, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [21, 20, 21, 20, 13, 10, 8, 14, 12, 19,
          56, 44, 11, 62, 48, 19, 39, 39, 34, 1]
    big = {13: '胡', 10: '□', 14: '孤', 11: '盧', 16: '呼'}
    for i, n in enumerate(ns):
        c, r = i % 5, i // 5
        cx, cy = 132 + c * 74, 92 + r * 46
        rad = 8 + (n / 62.0) * 14
        circ(d, cx, cy, rad, 1.1, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 9, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '二十圓　胡·□·孤·盧·呼五大户以赭標', 7.5, FADE)
    txt(d, 520, 96, '户　二十', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　五百一十一', 9.5, INK, anchor='lm')
    txt(d, 520, 146, '胡　六十二', 9.5, INK, anchor='lm')
    txt(d, 520, 166, '□　五十六', 9.5, INK, anchor='lm')
    txt(d, 520, 186, '孤　四十八', 9.5, INK, anchor='lm')
    txt(d, 520, 212, '孤户　侉 一字', 8.5, FADE, anchor='lm')
    txt(d, 520, 234, '廣韻模韵十八户', 8.5, FADE, anchor='lm')
    txt(d, 520, 254, '虞模一束　七百九十六對五百一十一', 8.0, FADE, anchor='lm')
    txt(d, 300, 330, '虞肥模瘦　一束始齊', 9, FADE)
    txt(d, 300, 356, '模者，非法之謂，乃型之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　模第十一')
    seal(d, 688, 322)


def sc_019(d):
    txt(d, 300, 24, '集韻卷二　平聲二　齊第十二（前西切·獨用）　二十九户　六百三十八字', 9.0, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [20, 27, 16, 28, 1, 3, 41, 19, 111, 10,
          46, 21, 17, 10, 25, 22, 24, 1, 28, 18,
          4, 38, 6, 36, 15, 19, 28, 2, 2]
    big = {8: '題', 10: '黎', 6: '氐', 21: '攜', 23: '豍'}
    for i, n in enumerate(ns):
        c, r = i % 6, i // 6
        cx, cy = 118 + c * 64, 88 + r * 42
        rad = 7 + (n / 111.0) * 15
        circ(d, cx, cy, rad, 1.1, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 9, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '二十九圓　題·黎·氐·攜·豍五大户以赭標', 7.5, FADE)
    txt(d, 520, 96, '户　二十九', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　六百三十八', 9.5, INK, anchor='lm')
    txt(d, 520, 146, '題　一百一十一', 9.5, INK, anchor='lm')
    txt(d, 520, 166, '黎　四十六', 9.5, INK, anchor='lm')
    txt(d, 520, 186, '氐　四十一', 9.5, INK, anchor='lm')
    txt(d, 520, 212, '一户之極　題 百十一字', 8.5, FADE, anchor='lm')
    txt(d, 520, 234, '廣韻齊韵二十五户', 8.5, FADE, anchor='lm')
    txt(d, 520, 254, '獨用　不與佳皆通', 8.5, FADE, anchor='lm')
    txt(d, 300, 330, '-i 之界　獨用自守', 9, FADE)
    txt(d, 300, 356, '齊者，非齊一之謂，乃平之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　齊第十二')
    seal(d, 688, 322)


def sc_020(d):
    txt(d, 300, 24, '集韻卷二　平聲二　佳第十三（居膎切·與皆通）　二十一户　一百五十二字', 8.6, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [2, 11, 4, 18, 11, 11, 13, 1, 1, 4,
          9, 15, 6, 6, 17, 13, 2, 4, 1, 1, 2]
    big = {3: '厓', 14: '釵', 11: '牌', 15: '柴', 6: '咼'}
    for i, n in enumerate(ns):
        c, r = i % 7, i // 7
        cx, cy = 120 + c * 56, 96 + r * 62
        rad = 7 + (n / 18.0) * 13
        circ(d, cx, cy, rad, 1.1, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 8.5, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '二十一圓　厓·釵·牌·柴·咼五户稍大', 7.5, FADE)
    txt(d, 520, 96, '户　二十一', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　一百五十二', 9.5, INK, anchor='lm')
    txt(d, 520, 146, '厓　十八', 9.5, INK, anchor='lm')
    txt(d, 520, 166, '釵　十七', 9.5, INK, anchor='lm')
    txt(d, 520, 186, '牌　十五', 9.5, INK, anchor='lm')
    txt(d, 520, 212, '首户　佳 二字', 8.5, FADE, anchor='lm')
    txt(d, 520, 234, '廣韻佳韵十六户', 8.5, FADE, anchor='lm')
    txt(d, 520, 254, '與皆通　佳薄皆厚', 8.5, FADE, anchor='lm')
    txt(d, 300, 330, '十二韵中字最少者　一百五十二', 9, FADE)
    txt(d, 300, 356, '佳者，非美之謂，乃善之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　佳第十三')
    seal(d, 688, 322)


def sc_021(d):
    txt(d, 300, 24, '集韻卷二　平聲二　皆第十四（居諧切·與佳通）　三十三户　一百七十九字', 8.6, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [28, 5, 2, 4, 14, 1, 9, 6, 6, 10, 21,
          4, 4, 10, 6, 9, 8, 3, 1, 2, 2, 2,
          2, 3, 2, 1, 1, 2, 1, 5, 1, 3, 1]
    big = {1: '諧', 10: '懷', 0: '皆', 13: '齋', 6: '乖', 15: '排'}
    for i, n in enumerate(ns):
        c, r = i % 7, i // 7
        cx, cy = 126 + c * 54, 92 + r * 44
        rad = 6 + (n / 28.0) * 12
        circ(d, cx, cy, rad, 1.05, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 8, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '三十三圓　皆·諧·懷·齋·乖·排六户稍大', 7.5, FADE)
    txt(d, 520, 96, '户　三十三', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　一百七十九', 9.5, INK, anchor='lm')
    txt(d, 520, 146, '懷　二十一', 9.5, INK, anchor='lm')
    txt(d, 520, 166, '諧　十四', 9.5, INK, anchor='lm')
    txt(d, 520, 186, '崴齋　各十', 9.5, INK, anchor='lm')
    txt(d, 520, 212, '首字阙　四户', 8.5, FADE, anchor='lm')
    txt(d, 520, 234, '廣韻皆韵二十四户', 8.5, FADE, anchor='lm')
    txt(d, 520, 254, '佳皆一束　五十四户三三一字', 8.0, FADE, anchor='lm')
    txt(d, 300, 330, '蟹攝二等　一束始齐', 9, FADE)
    txt(d, 300, 356, '皆者，非盡數之謂，乃同之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　皆第十四')
    seal(d, 688, 322)


def sc_022(d):
    txt(d, 300, 24, '集韻卷二　平聲二　灰第十五（呼回切·與咍通）　十九户　四百零三字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [16, 14, 22, 21, 27, 15, 45, 14, 35, 7,
          36, 16, 15, 10, 14, 13, 26, 27, 30]
    big = {6: '塠', 10: '靁', 8: '穨', 18: '枚', 4: '回', 17: '裴'}
    for i, n in enumerate(ns):
        c, r = i % 5, i // 5
        cx, cy = 132 + c * 74, 96 + r * 56
        rad = 8 + (n / 45.0) * 13
        circ(d, cx, cy, rad, 1.1, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 9, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '十九圓　塠·靁·穨·枚·回·裴六户稍大', 7.5, FADE)
    txt(d, 520, 96, '户　十九', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　四百零三', 9.5, INK, anchor='lm')
    txt(d, 520, 146, '塠　四十五', 9.5, INK, anchor='lm')
    txt(d, 520, 166, '靁　三十六', 9.5, INK, anchor='lm')
    txt(d, 520, 186, '穨　三十五', 9.5, INK, anchor='lm')
    txt(d, 520, 212, '无孤户　最少者獶七', 8.5, FADE, anchor='lm')
    txt(d, 520, 234, '廣韻灰韵十八户', 8.5, FADE, anchor='lm')
    txt(d, 520, 254, '與咍通　合口對開口', 8.5, FADE, anchor='lm')
    txt(d, 300, 330, '蟹攝一等　灰咍一束', 9, FADE)
    txt(d, 300, 356, '灰者，非燼之謂，乃可執之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　灰第十五')
    seal(d, 688, 322)


def sc_023(d):
    txt(d, 300, 24, '集韻卷二　平聲二　咍第十六（呼來切·與灰通）　二十户　二百四十四字', 8.6, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [8, 12, 34, 15, 9, 6, 21, 24, 4, 41,
          12, 7, 22, 10, 1, 4, 5, 6, 1, 2]
    big = {9: '來', 2: '該', 7: '臺', 12: '哉', 6: '胎'}
    for i, n in enumerate(ns):
        c, r = i % 5, i // 5
        cx, cy = 132 + c * 74, 96 + r * 56
        rad = 8 + (n / 41.0) * 13
        circ(d, cx, cy, rad, 1.1, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 9, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '二十圓　來·該·臺·哉·胎五户稍大', 7.5, FADE)
    txt(d, 520, 96, '户　二十', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　二百四十四', 9.5, INK, anchor='lm')
    txt(d, 520, 146, '來　四十一', 9.5, INK, anchor='lm')
    txt(d, 520, 166, '該　三十四', 9.5, INK, anchor='lm')
    txt(d, 520, 186, '臺　二十四', 9.5, INK, anchor='lm')
    txt(d, 520, 212, '孤户　㹗·栘 各一字', 8.5, FADE, anchor='lm')
    txt(d, 520, 234, '廣韻咍韵十六户', 8.5, FADE, anchor='lm')
    txt(d, 520, 254, '灰咍一束　三十九户六四七字', 8.0, FADE, anchor='lm')
    txt(d, 300, 330, '蟹攝一等　至此收齐', 9, FADE)
    txt(d, 300, 356, '咍者，非笑之謂，乃嗤之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　咍第十六')
    seal(d, 688, 322)


def sc_024(d):
    txt(d, 300, 24, '集韻卷二　平聲二　眞第十七（之人切·與諄臻通）　二十五户　三百四十七字', 8.2, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [35, 26, 10, 25, 11, 9, 7, 17, 9, 12, 22,
          27, 10, 3, 20, 2, 57, 6, 13, 17, 5, 1, 1, 1, 1]
    big = {16: '珉', 0: '眞', 11: '頻', 1: '申', 3: '辰', 10: '賔'}
    for i, n in enumerate(ns):
        c, r = i % 7, i // 7
        cx, cy = 126 + c * 54, 92 + r * 44
        rad = 7 + (n / 57.0) * 13
        circ(d, cx, cy, rad, 1.05, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 8.5, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '二十五圓　珉·眞·頻·申·辰·賔六户稍大', 7.5, FADE)
    txt(d, 520, 96, '户　二十五', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　三百四十七', 9.5, INK, anchor='lm')
    txt(d, 520, 146, '珉　五十七', 9.5, INK, anchor='lm')
    txt(d, 520, 166, '眞　三十五', 9.5, INK, anchor='lm')
    txt(d, 520, 186, '頻　二十七', 9.5, INK, anchor='lm')
    txt(d, 520, 212, '孤户　㡒·㭄·□·紉 各一', 8.0, FADE, anchor='lm')
    txt(d, 520, 234, '廣韻眞韵三十三户', 8.5, FADE, anchor='lm')
    txt(d, 520, 254, '户減八　字增百餘', 8.5, FADE, anchor='lm')
    txt(d, 300, 330, '平聲大韵之首　天地人三才皆具', 9, FADE)
    txt(d, 300, 356, '眞者，非虛實之謂，乃化之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　眞第十七')
    seal(d, 688, 322)


def sc_025(d):
    txt(d, 300, 24, '集韻卷二　平聲二　諄第十八（朱倫切）　三十九户　四百五十三字', 8.6, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [13, 10, 1, 31, 22, 6, 30, 18, 8, 41, 1, 8, 19, 2, 26, 42, 11, 3, 8, 30, 6, 14, 1, 1, 30, 9, 8, 9, 17, 14, 1, 3, 3, 2, 1, 1, 1, 1, 1]
    he = set([0,1,3,4,5,6,7,8,9,11,12,13,14,18,19,20,21,26,27,28,29,30,31,32,33])
    big = {15: '因', 9: '旬', 3: '純', 6: '荀', 19: '鈞', 24: '銀'}
    for i, n in enumerate(ns):
        c, r = i % 10, i // 10
        cx, cy = 116 + c * 39, 92 + r * 50
        rad = 6 + (n / 42.0) * 12
        col = ZHE if i in he else INK
        circ(d, cx, cy, rad, 1.05, col)
        if i in big:
            txt(d, cx, cy + 1, big[i], 8, col)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '三十九圓　赭為合口　墨為開口雜入', 7.5, FADE)
    txt(d, 520, 96, '户　三十九', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　四百五十三', 9.5, INK, anchor='lm')
    txt(d, 520, 146, '因　四十二', 9.5, INK, anchor='lm')
    txt(d, 520, 166, '旬　四十一', 9.5, INK, anchor='lm')
    txt(d, 520, 186, '純　三十一', 9.5, INK, anchor='lm')
    txt(d, 520, 212, '開合雜出　疑底本錯簡', 8.2, FADE, anchor='lm')
    txt(d, 520, 234, '廣韻諄韵十七户', 8.5, FADE, anchor='lm')
    txt(d, 520, 254, '户逾兩倍　字逾三倍', 8.5, FADE, anchor='lm')
    txt(d, 300, 330, '真諄一束　開合兩支', 9, FADE)
    txt(d, 300, 356, '諄者，非懇之謂，乃告曉之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　諄第十八')
    seal(d, 688, 322)


def sc_026(d):
    txt(d, 300, 24, '集韻卷二　平聲二　臻第十九（緇詵切）　四户　六十字', 9.2, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [17, 34, 8, 1]
    big = {1: '莘', 0: '臻'}
    for i, n in enumerate(ns):
        cx, cy = 220 + i * 74, 170
        rad = 8 + (n / 34.0) * 22
        circ(d, cx, cy, rad, 1.1, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 10, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '四圓　莘一户独占半韵', 7.5, FADE)
    txt(d, 520, 96, '户　四', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　六十', 9.5, INK, anchor='lm')
    txt(d, 520, 146, '莘　三十四', 9.5, INK, anchor='lm')
    txt(d, 520, 166, '臻　十七', 9.5, INK, anchor='lm')
    txt(d, 520, 186, '榛　八', 9.5, INK, anchor='lm')
    txt(d, 520, 212, '孤户　瀙 一字', 8.5, FADE, anchor='lm')
    txt(d, 520, 234, '廣韻臻韵五户', 8.5, FADE, anchor='lm')
    txt(d, 520, 254, '真諄臻　三十三·十七·四', 8.2, FADE, anchor='lm')
    txt(d, 300, 330, '三韵收束　層層遞減', 9, FADE)
    txt(d, 300, 356, '臻者，非至之謂，乃盡至之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　臻第十九')
    seal(d, 688, 322)


def sc_027(d):
    txt(d, 300, 24, '集韻卷二　平聲二　文第二十（無分切·與欣通）　十二户　二百六十六字', 8.6, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [31, 30, 24, 71, 36, 17, 22, 18, 13, 1, 2, 1]
    big = {3: '汾', 4: '雲', 0: '文', 1: '㞣', 2: '分', 6: '熏'}
    for i, n in enumerate(ns):
        c, r = i % 6, i // 6
        cx, cy = 128 + c * 62, 116 + r * 88
        rad = 8 + (n / 71.0) * 16
        circ(d, cx, cy, rad, 1.1, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 9, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '十二圓　汾一户独大', 7.5, FADE)
    txt(d, 520, 96, '户　十二', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　二百六十六', 9.5, INK, anchor='lm')
    txt(d, 520, 146, '汾　七十一', 9.5, INK, anchor='lm')
    txt(d, 520, 166, '雲　三十六', 9.5, INK, anchor='lm')
    txt(d, 520, 186, '文　三十一', 9.5, INK, anchor='lm')
    txt(d, 520, 212, '孤户　輑·磌 各一', 8.5, FADE, anchor='lm')
    txt(d, 520, 234, '廣韻文韵九户', 8.5, FADE, anchor='lm')
    txt(d, 520, 254, '文欣一束　合口對開口', 8.0, FADE, anchor='lm')
    txt(d, 300, 330, '文者，交錯之畫也', 9, FADE)
    txt(d, 300, 356, '文者，非文章之謂，乃錯畫之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　文第二十')
    seal(d, 688, 322)


def sc_028(d):
    txt(d, 300, 24, '集韻卷二　平聲二　欣第二十一（許斤切·與文通）　六户　七十七字', 8.6, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [15, 8, 10, 18, 25, 1]
    big = {4: '䖐', 3: '勤', 0: '欣'}
    for i, n in enumerate(ns):
        c, r = i % 3, i // 3
        cx, cy = 168 + c * 96, 130 + r * 100
        rad = 8 + (n / 25.0) * 16
        circ(d, cx, cy, rad, 1.1, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 9.5, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '六圓　䖐·勤·欣三户稍大', 7.5, FADE)
    txt(d, 520, 96, '户　六', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　七十七', 9.5, INK, anchor='lm')
    txt(d, 520, 146, '䖐　二十五', 9.5, INK, anchor='lm')
    txt(d, 520, 166, '勤　十八', 9.5, INK, anchor='lm')
    txt(d, 520, 186, '欣　十五', 9.5, INK, anchor='lm')
    txt(d, 520, 212, '孤户　□ 一字', 8.5, FADE, anchor='lm')
    txt(d, 520, 234, '廣韻欣韵六户', 8.5, FADE, anchor='lm')
    txt(d, 520, 254, '文二百六十六　欣七十七', 8.0, FADE, anchor='lm')
    txt(d, 300, 330, '文欣一束　一盛一衰', 9, FADE)
    txt(d, 300, 356, '欣者，非喜之謂，乃笑喜之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　欣第二十一')
    seal(d, 688, 322)


def sc_029(d):
    txt(d, 300, 24, '集韻卷二　平聲二　元第二十二（愚袁切·與魂痕通）　十八户　三百零九字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [39, 30, 40, 31, 8, 6, 9, 25, 2, 10, 22, 11, 63, 9, 1, 1, 1, 1]
    big = {12: '煩', 2: '煖', 0: '元', 3: '鴛', 1: '袁', 7: '□'}
    for i, n in enumerate(ns):
        c, r = i % 6, i // 6
        cx, cy = 126 + c * 62, 100 + r * 66
        rad = 7 + (n / 63.0) * 15
        circ(d, cx, cy, rad, 1.05, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 8.5, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '十八圓　煩一户独大', 7.5, FADE)
    txt(d, 520, 96, '户　十八', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　三百零九', 9.5, INK, anchor='lm')
    txt(d, 520, 146, '煩　六十三', 9.5, INK, anchor='lm')
    txt(d, 520, 166, '煖　四十', 9.5, INK, anchor='lm')
    txt(d, 520, 186, '元　三十九', 9.5, INK, anchor='lm')
    txt(d, 520, 212, '孤户　拳·圈·□·棬', 8.5, FADE, anchor='lm')
    txt(d, 520, 234, '廣韻元韵十三户', 8.5, FADE, anchor='lm')
    txt(d, 520, 254, '元魂痕一組　山攝之始', 8.0, FADE, anchor='lm')
    txt(d, 300, 330, '元者，其端也', 9, FADE)
    txt(d, 300, 356, '元者，非首之謂，乃始之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　元第二十二')
    seal(d, 688, 322)


def sc_030(d):
    txt(d, 300, 24, '集韻卷二　平聲二　魂第二十三（胡昆切·與元痕通）　二十户　三百六十五字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [46, 44, 25, 23, 14, 7, 6, 14, 4, 10, 28, 16, 5, 12, 11, 25, 21, 41, 11, 2]
    big = {0: '魂', 1: '昆', 17: '屯', 10: '門', 2: '温', 15: '敦'}
    for i, n in enumerate(ns):
        c, r = i % 5, i // 5
        cx, cy = 132 + c * 74, 100 + r * 60
        rad = 7 + (n / 46.0) * 14
        circ(d, cx, cy, rad, 1.05, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 9, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '二十圓　魂·昆·屯三大户', 7.5, FADE)
    txt(d, 520, 96, '户　二十', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　三百六十五', 9.5, INK, anchor='lm')
    txt(d, 520, 146, '魂　四十六', 9.5, INK, anchor='lm')
    txt(d, 520, 166, '昆　四十四', 9.5, INK, anchor='lm')
    txt(d, 520, 186, '屯　四十一', 9.5, INK, anchor='lm')
    txt(d, 520, 212, '無孤字　最少者二', 8.5, FADE, anchor='lm')
    txt(d, 520, 234, '廣韻魂韵十九户', 8.5, FADE, anchor='lm')
    txt(d, 520, 254, '元三等　魂一等', 8.5, FADE, anchor='lm')
    txt(d, 300, 330, '魂者，氣之精也', 9, FADE)
    txt(d, 300, 356, '魂者，非鬼神之謂，乃陽氣之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　魂第二十三')
    seal(d, 688, 322)


def sc_031(d):
    txt(d, 300, 24, '集韻卷二　平聲二　痕第二十四（胡恩切·與元魂通）　四户　二十三字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [9, 6, 5, 3]
    big = {0: '痕'}
    for i, n in enumerate(ns):
        cx, cy = 220 + i * 74, 170
        rad = 8 + (n / 9.0) * 20
        circ(d, cx, cy, rad, 1.1, ZHE if i in big else INK)
        if i in big:
            txt(d, cx, cy + 1, big[i], 10, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '四圓　痕九字为最大', 7.5, FADE)
    txt(d, 520, 96, '户　四', 10.5, ZHE, anchor='lm')
    txt(d, 520, 120, '字　二十三', 9.5, INK, anchor='lm')
    txt(d, 520, 146, '痕　九', 9.5, INK, anchor='lm')
    txt(d, 520, 166, '恩　六', 9.5, INK, anchor='lm')
    txt(d, 520, 186, '根　五', 9.5, INK, anchor='lm')
    txt(d, 520, 206, '吞　三', 9.5, INK, anchor='lm')
    txt(d, 520, 232, '廣韻痕韵五户', 8.5, FADE, anchor='lm')
    txt(d, 520, 252, '元·魂·痕　收山攝一等', 8.0, FADE, anchor='lm')
    txt(d, 300, 330, '全书最窄之韵之一', 9, FADE)
    txt(d, 300, 356, '痕者，非傷之謂，乃留之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　痕第二十四')
    seal(d, 688, 322)


def sc_032(d):
    txt(d, 300, 24, '集韻卷二　平聲二　寒第二十五（河干切·與桓通）　十六户　二百二十三字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [28,3,10,29,8,6,13,9,15,16,21,30,25,8,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 130 + c * 58, 118 + r * 66
        rad = 5 + (n / 30.0) * 19
        circ(d, cx, cy, rad, 1.0, ZHE if n >= 25 else INK)
        if n >= 25:
            txt(d, cx, cy + 1, str(n), 7, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '十六圓　六列三行　壇三十为最大', 7.2, FADE)
    txt(d, 528, 90, '户　十六', 10.5, ZHE, anchor='lm')
    txt(d, 528, 114, '字　二百二十三', 9.2, INK, anchor='lm')
    txt(d, 528, 140, '壇　三十', 9, INK, anchor='lm')
    txt(d, 528, 160, '干　二十九', 9, INK, anchor='lm')
    txt(d, 528, 180, '寒　二十八', 9, INK, anchor='lm')
    txt(d, 528, 200, '䦨　二十五', 9, INK, anchor='lm')
    txt(d, 528, 220, '灘　二十一', 9, INK, anchor='lm')
    txt(d, 528, 246, '孤户：籛·□　各一', 8.2, FADE, anchor='lm')
    txt(d, 528, 266, '廣韻寒韵十二户', 8.2, FADE, anchor='lm')
    txt(d, 300, 330, '寒開口　桓合口　一開一合同用', 9, FADE)
    txt(d, 300, 356, '寒者，非冷之謂，乃人之避冷之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　寒第二十五')
    seal(d, 688, 322)


def sc_033(d):
    txt(d, 300, 24, '集韻卷二　平聲二　桓第二十六（胡官切·與寒通）　十八户　三百五十字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [50,17,4,25,14,23,10,9,42,51,9,8,5,16,9,34,2,22]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 130 + c * 58, 118 + r * 62
        rad = 4 + (n / 51.0) * 20
        circ(d, cx, cy, rad, 1.0, ZHE if n >= 30 else INK)
        if n >= 30:
            txt(d, cx, cy + 1, str(n), 6.5, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '十八圓　六列三行　瞞五十一为最大', 7.2, FADE)
    txt(d, 528, 90, '户　十八', 10.5, ZHE, anchor='lm')
    txt(d, 528, 114, '字　三百五十', 9.2, INK, anchor='lm')
    txt(d, 528, 140, '瞞　五十一', 9, INK, anchor='lm')
    txt(d, 528, 160, '桓　五十', 9, INK, anchor='lm')
    txt(d, 528, 180, '槃　四十二', 9, INK, anchor='lm')
    txt(d, 528, 200, '團　三十四', 9, INK, anchor='lm')
    txt(d, 528, 224, '寛四　渜二', 8.6, FADE, anchor='lm')
    txt(d, 528, 248, '廣韻桓韵十五户', 8.4, FADE, anchor='lm')
    txt(d, 528, 268, '山攝一等合口之主', 8.4, FADE, anchor='lm')
    txt(d, 300, 330, '寒開口　桓合口　一開一合', 9, FADE)
    txt(d, 300, 356, '桓者，非柱之謂，乃表之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　桓第二十六')
    seal(d, 688, 322)


def sc_034(d):
    txt(d, 300, 24, '集韻卷二　平聲二　刪第二十七（師姦切·與山通）　十七户　一百四十三字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [8,13,12,2,30,1,1,9,4,6,3,2,23,9,16,3,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 130 + c * 58, 118 + r * 64
        rad = 4 + (n / 30.0) * 20
        circ(d, cx, cy, rad, 1.0, ZHE if n == 30 else INK)
        if n == 30:
            txt(d, cx, cy + 1, '30', 6.5, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '十七圓　六列三行　還三十为最大', 7.2, FADE)
    txt(d, 528, 90, '户　十七', 10.5, ZHE, anchor='lm')
    txt(d, 528, 114, '字　一百四十三', 9.2, INK, anchor='lm')
    txt(d, 528, 140, '還　三十', 9, INK, anchor='lm')
    txt(d, 528, 160, '班　二十三', 9, INK, anchor='lm')
    txt(d, 528, 180, '蠻　十六', 9, INK, anchor='lm')
    txt(d, 528, 200, '關　十三', 9, INK, anchor='lm')
    txt(d, 528, 220, '彎　十二', 9, INK, anchor='lm')
    txt(d, 528, 246, '廣韻刪韵十一户', 8.2, FADE, anchor='lm')
    txt(d, 528, 266, '山攝二等之開', 8.2, FADE, anchor='lm')
    txt(d, 300, 330, '戶多字少　二等之常', 9, FADE)
    txt(d, 300, 356, '刪者，非削之謂，乃定之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　刪第二十七')
    seal(d, 688, 322)


def sc_035(d):
    txt(d, 300, 24, '集韻卷二　平聲二　山第二十八（師間切·與刪通）　二十五户　一百二十四字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [5,1,1,7,1,3,8,4,2,1,1,2,1,1,19,1,20,13,9,11,2,1,7,1,2]
    for i, n in enumerate(ns):
        r, c = divmod(i, 7)
        cx, cy = 118 + c * 52, 104 + r * 58
        rad = 3 + (n / 20.0) * 17
        circ(d, cx, cy, rad, 1.0, ZHE if n >= 13 else INK)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '二十五圓　七列四行　掔二十为最大', 7.2, FADE)
    txt(d, 528, 88, '户　二十五', 10.5, ZHE, anchor='lm')
    txt(d, 528, 112, '字　一百二十四', 9.2, INK, anchor='lm')
    txt(d, 528, 138, '掔　二十', 9, INK, anchor='lm')
    txt(d, 528, 158, '閑　十九', 9, INK, anchor='lm')
    txt(d, 528, 178, '閒　十三', 9, INK, anchor='lm')
    txt(d, 528, 198, '訮　十一', 9, INK, anchor='lm')
    txt(d, 528, 222, '一字之户　十一', 8.6, FADE, anchor='lm')
    txt(d, 528, 246, '廣韻山韵十四户', 8.4, FADE, anchor='lm')
    txt(d, 528, 266, '上平二十八韻　至此而盡', 8.4, ZHE, anchor='lm')
    txt(d, 300, 330, '說文：宣也　宣氣散生萬物', 9, FADE)
    txt(d, 300, 356, '山者，非高之謂，乃宣之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷二　山第二十八')
    seal(d, 688, 322)


def sc_036(d):
    txt(d, 300, 24, '集韻卷三　平聲三　先第一（蕭前切·與僊通）　二十三户　四百八十字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [8,13,34,14,30,31,19,21,11,37,7,14,52,25,3,32,26,13,24,12,26,26,2]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 130 + c * 58, 116 + r * 62
        rad = 3.5 + (n / 52.0) * 21
        circ(d, cx, cy, rad, 1.0, ZHE if n >= 30 else INK)
        if n >= 30:
            txt(d, cx, cy + 1, str(n), 6.2, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '二十三圓　六列四行　堅五十二为最大', 7.2, FADE)
    txt(d, 528, 86, '户　二十三', 10.2, ZHE, anchor='lm')
    txt(d, 528, 110, '字　四百八十', 9.0, INK, anchor='lm')
    txt(d, 528, 134, '堅　五十二', 8.8, INK, anchor='lm')
    txt(d, 528, 152, '田　三十七', 8.8, INK, anchor='lm')
    txt(d, 528, 170, '箋　三十四', 8.8, INK, anchor='lm')
    txt(d, 528, 188, '賢　三十二', 8.8, INK, anchor='lm')
    txt(d, 528, 206, '蹁·邊　三十一·三十', 8.8, INK, anchor='lm')
    txt(d, 528, 230, '廣韻先韵二十二户', 8.2, FADE, anchor='lm')
    txt(d, 528, 250, '卷三之首　下平一號', 8.2, ZHE, anchor='lm')
    txt(d, 300, 330, '說文：前進也　一曰始也', 9, FADE)
    txt(d, 300, 356, '先者，非前之謂，乃始之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷三　先第一')
    seal(d, 688, 322)


def sc_037(d):
    txt(d, 300, 24, '集韻卷三　平聲三　僊第二（相然切·與先通）　五十四户　四百五十四字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [29,18,10,6,6,19,6,28,1,15,8,15,9,16,20,24,9,7,18,3,9,22,19,4,18,13,23,2,20,28,5,34,25,9,6,16,3,19,3,6,1,1,4,5,17,21,16,11,8,3,2,3,18,51]
    for i, n in enumerate(ns):
        r, c = divmod(i, 9)
        cx, cy = 112 + c * 42, 96 + r * 44
        rad = 2.4 + (n / 51.0) * 15
        circ(d, cx, cy, rad, 0.9, ZHE if n >= 30 else INK)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '五十四圓　九列六行　權五十一为最大', 7.2, FADE)
    txt(d, 522, 84, '户　五十四', 10.2, ZHE, anchor='lm')
    txt(d, 522, 106, '字　四百五十四', 8.8, INK, anchor='lm')
    txt(d, 522, 130, '權　五十一', 8.8, INK, anchor='lm')
    txt(d, 522, 148, '旋　三十四', 8.8, INK, anchor='lm')
    txt(d, 522, 166, '僊　二十九', 8.8, INK, anchor='lm')
    txt(d, 522, 184, '饘·詮　各二十八', 8.8, INK, anchor='lm')
    txt(d, 522, 202, '仝　二十五', 8.8, INK, anchor='lm')
    txt(d, 522, 226, '孤字户　七', 8.2, FADE, anchor='lm')
    txt(d, 522, 246, '廣韻仙韵四十九户', 8.0, FADE, anchor='lm')
    txt(d, 522, 266, '開合兼收　三等之制', 8.0, ZHE, anchor='lm')
    txt(d, 300, 330, '說文：長生㒨去　隸作僊　通作仙', 9, FADE)
    txt(d, 300, 356, '僊者，非不死之謂，乃遷之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷三　僊第二')
    seal(d, 688, 322)


def sc_038(d):
    txt(d, 300, 24, '集韻卷三　平聲三　蕭第三（先彫切·與宵通）　十二户　三百一十六字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [25,47,27,48,78,29,16,19,13,8,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 150 + c * 70, 132 + r * 84
        rad = 4 + (n / 78.0) * 22
        circ(d, cx, cy, rad, 1.0, ZHE if n >= 47 else INK)
        if n >= 47:
            txt(d, cx, cy + 1, str(n), 6.5, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '十二圓　六列二行　聊七十八为最大', 7.2, FADE)
    txt(d, 528, 96, '户　十二', 10.5, ZHE, anchor='lm')
    txt(d, 528, 120, '字　三百一十六', 9.2, INK, anchor='lm')
    txt(d, 528, 146, '聊　七十八', 8.8, INK, anchor='lm')
    txt(d, 528, 166, '迢　四十八', 8.8, INK, anchor='lm')
    txt(d, 528, 186, '貂　四十七', 8.8, INK, anchor='lm')
    txt(d, 528, 206, '驍　二十九', 8.8, INK, anchor='lm')
    txt(d, 528, 226, '祧　二十七', 8.8, INK, anchor='lm')
    txt(d, 528, 250, '廣韻蕭韵十二户', 8.0, FADE, anchor='lm')
    txt(d, 528, 268, '户同而字倍', 8.0, FADE, anchor='lm')
    txt(d, 300, 330, '效攝首韵　蕭四等·宵三等', 9, FADE)
    txt(d, 300, 356, '蕭者，非艾之謂，乃肅之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷三　蕭第三')
    seal(d, 688, 322)


def sc_039(d):
    txt(d, 300, 24, '集韻卷三　平聲三　宵第四（思邀切·與蕭通）　三十户　四百六十字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [38,25,30,29,42,42,11,10,12,7,2,6,16,17,9,8,3,10,5,17,15,9,3,13,20,18,14,25,3,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 130 + c * 58, 112 + r * 44
        rad = 2.6 + (n / 42.0) * 15
        circ(d, cx, cy, rad, 0.9, ZHE if n >= 30 else INK)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '三十圓　六列五行　猋·漂各四十二为最大', 7.2, FADE)
    txt(d, 524, 84, '户　三十', 10.2, ZHE, anchor='lm')
    txt(d, 524, 106, '字　四百六十', 8.8, INK, anchor='lm')
    txt(d, 524, 130, '猋　四十二', 8.8, INK, anchor='lm')
    txt(d, 524, 148, '漂　四十二', 8.8, INK, anchor='lm')
    txt(d, 524, 166, '宵　三十八', 8.8, INK, anchor='lm')
    txt(d, 524, 184, '焦　三十', 8.8, INK, anchor='lm')
    txt(d, 524, 202, '樵　二十九', 8.8, INK, anchor='lm')
    txt(d, 524, 220, '喬　二十五', 8.8, INK, anchor='lm')
    txt(d, 524, 244, '廣韻宵韵二十八户', 8.0, FADE, anchor='lm')
    txt(d, 524, 264, '肅宵一片　历代之盛', 8.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：夜也　从宀　宀下㝠也', 9, FADE)
    txt(d, 300, 356, '宵者，非夜之謂，乃屋下之暗之謂也', 11.6, INK)
    caption(d, 690, 46, '集韻卷三　宵第四')
    seal(d, 688, 322)


def sc_040(d):
    txt(d, 300, 24, '集韻卷三　平聲三　爻第五（何交切·與宵通）　十九户　三百五十六字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [34,30,28,42,18,14,13,34,21,29,11,17,20,6,14,1,21,1,2]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 150 + c * 82, 122 + r * 56
        rad = 4 + (n / 42.0) * 20
        circ(d, cx, cy, rad, 1.0, ZHE if n >= 29 else INK)
        if n >= 29:
            txt(d, cx, cy + 1, str(n), 6.5, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '十九圓　五列四行　虓四十二为最大', 7.2, FADE)
    txt(d, 524, 90, '户　十九', 10.2, ZHE, anchor='lm')
    txt(d, 524, 112, '字　三百五十六', 8.8, INK, anchor='lm')
    txt(d, 524, 136, '虓　四十二', 8.8, INK, anchor='lm')
    txt(d, 524, 154, '爻　三十四', 8.8, INK, anchor='lm')
    txt(d, 524, 172, '庖　三十四', 8.8, INK, anchor='lm')
    txt(d, 524, 190, '交　三十', 8.8, INK, anchor='lm')
    txt(d, 524, 208, '梢　二十九', 8.8, INK, anchor='lm')
    txt(d, 524, 232, '廣韻肴韵十七户', 8.0, FADE, anchor='lm')
    txt(d, 524, 250, '巢字两户并出', 8.0, FADE, anchor='lm')
    txt(d, 524, 268, '效攝二等', 8.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：交也　象易六爻頭交也', 9, FADE)
    txt(d, 300, 356, '爻者，非畫之謂，乃交之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷三　爻第五')
    seal(d, 688, 322)


def sc_041(d):
    txt(d, 300, 24, '集韻卷三　平聲三　豪第六（乎刀切·與肴通）　十九户　四百四十九字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [33,14,8,34,7,42,9,7,6,25,39,20,17,2,12,50,57,48,19]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 150 + c * 82, 122 + r * 58
        rad = 4 + (n / 57.0) * 19
        circ(d, cx, cy, rad, 1.0, ZHE if n >= 39 else INK)
        if n >= 39:
            txt(d, cx, cy + 1, str(n), 6.2, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '十九圓　五列四行　匋五十七为最大', 7.2, FADE)
    txt(d, 526, 90, '户　十九', 10.2, ZHE, anchor='lm')
    txt(d, 526, 112, '字　四百四十九', 8.8, INK, anchor='lm')
    txt(d, 526, 136, '匋　五十七', 8.8, INK, anchor='lm')
    txt(d, 526, 154, '饕　五十', 8.8, INK, anchor='lm')
    txt(d, 526, 172, '勞　四十八', 8.8, INK, anchor='lm')
    txt(d, 526, 190, '敖　四十二', 8.8, INK, anchor='lm')
    txt(d, 526, 208, '騷　三十九', 8.8, INK, anchor='lm')
    txt(d, 526, 232, '廣韻豪韵十七户', 8.0, FADE, anchor='lm')
    txt(d, 526, 252, '效攝一等之韵', 8.0, FADE, anchor='lm')
    txt(d, 526, 270, '萧·宵·肴·豪　四等皆具', 7.8, ZHE, anchor='lm')
    txt(d, 300, 330, '說文：豕鬛如筆管者', 9, FADE)
    txt(d, 300, 356, '豪者，非大之謂，乃毛之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷三　豪第六')
    seal(d, 688, 322)


def sc_042(d):
    txt(d, 300, 24, '集韻卷三　平聲三　歌第七（居何切·與戈通）　六户　八十四字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [21,5,12,12,11,23]
    for i, n in enumerate(ns):
        cx, cy = 170 + i * 62, 178
        rad = 6 + (n / 23.0) * 18
        circ(d, cx, cy, rad, 1.1, ZHE if n >= 21 else INK)
        if n >= 21:
            txt(d, cx, cy + 1, str(n), 7.5, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '六圓　户數之最少', 7.4, FADE)
    txt(d, 150, 130, '户　六　　字　八十四', 10, ZHE)
    txt(d, 528, 110, '歌　二十一', 9, INK, anchor='lm')
    txt(d, 528, 132, '莪　二十三', 9, INK, anchor='lm')
    txt(d, 528, 150, '訶　十二', 9, INK, anchor='lm')
    txt(d, 528, 168, '阿　十二', 9, INK, anchor='lm')
    txt(d, 528, 186, '何　十一', 9, INK, anchor='lm')
    txt(d, 528, 204, '珂　五', 9, INK, anchor='lm')
    txt(d, 528, 228, '廣韻歌韵十一户', 8.2, FADE, anchor='lm')
    txt(d, 528, 248, '多·羅·那 移至戈韵', 8.2, FADE, anchor='lm')
    txt(d, 528, 268, '歌開　戈合', 8.2, ZHE, anchor='lm')
    txt(d, 300, 332, '說文：詠也　声有词，乃成歌', 9, FADE)
    txt(d, 300, 358, '歌者，非聲之謂，乃詠之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷三　歌第七')
    seal(d, 688, 322)


def sc_043(d):
    txt(d, 300, 24, '集韻卷三　平聲三　戈第八（古禾切·與歌通）　三十七户　四百七十二字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [26,21,17,14,13,16,14,18,18,18,12,25,22,4,7,9,9,14,53,20,20,7,8,15,33,5,5,1,10,2,1,1,1,3,2,5,3]
    for i, n in enumerate(ns):
        r, c = divmod(i, 8)
        cx, cy = 108 + c * 46, 92 + r * 42
        rad = 2.2 + (n / 53.0) * 14
        circ(d, cx, cy, rad, 0.9, ZHE if n >= 22 else INK)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '三十七圓　八列五行　駝五十三为最大', 7.2, FADE)
    txt(d, 522, 80, '户　三十七', 10.2, ZHE, anchor='lm')
    txt(d, 522, 102, '字　四百七十二', 8.8, INK, anchor='lm')
    txt(d, 522, 126, '駝　五十三', 8.6, INK, anchor='lm')
    txt(d, 522, 144, '□盧戈切　三十三', 8.6, INK, anchor='lm')
    txt(d, 522, 162, '戈　二十六', 8.6, INK, anchor='lm')
    txt(d, 522, 180, '醝　二十五', 8.6, INK, anchor='lm')
    txt(d, 522, 198, '科　二十一', 8.6, INK, anchor='lm')
    txt(d, 522, 222, '廣韻戈韵二十六户', 8.0, FADE, anchor='lm')
    txt(d, 522, 242, '多·佗·駝·羅·那 移入', 8.0, ZHE, anchor='lm')
    txt(d, 522, 262, '兼收三等合口（伽·靴）', 7.8, FADE, anchor='lm')
    txt(d, 300, 330, '說文：平頭也　横刃而无直刺', 9, FADE)
    txt(d, 300, 356, '戈者，非兵之謂，乃平頭之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷三　戈第八')
    seal(d, 688, 322)


def sc_044(d):
    txt(d, 300, 24, '集韻卷三　平聲三　麻第九（謨加切·與歌戈通）　四十三户　五百六十八字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [15,15,19,9,4,20,16,10,9,9,17,3,21,17,26,2,21,1,24,5,8,2,21,26,28,19,10,46,18,19,23,11,18,23,18,6,1,1,1,1,1,1,3]
    for i, n in enumerate(ns):
        r, c = divmod(i, 9)
        cx, cy = 106 + c * 42, 90 + r * 40
        rad = 2.0 + (n / 46.0) * 13
        circ(d, cx, cy, rad, 0.85, ZHE if n >= 23 else INK)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '四十三圓　九列五行　嘉四十六为最大', 7.2, FADE)
    txt(d, 522, 78, '户　四十三', 10.0, ZHE, anchor='lm')
    txt(d, 522, 100, '字　五百六十八', 8.6, INK, anchor='lm')
    txt(d, 522, 124, '嘉　四十六', 8.4, INK, anchor='lm')
    txt(d, 522, 142, '遐·邪　各二十八', 8.4, INK, anchor='lm')
    txt(d, 522, 160, '樝　二十六', 8.4, INK, anchor='lm')
    txt(d, 522, 178, '奓　二十四', 8.4, INK, anchor='lm')
    txt(d, 522, 196, '華·瓜　各二十三', 8.4, INK, anchor='lm')
    txt(d, 522, 220, '廣韻麻韵二十七户', 8.0, FADE, anchor='lm')
    txt(d, 522, 240, '開口三等＋合口二等', 7.8, ZHE, anchor='lm')
    txt(d, 522, 258, '已落诸韵字數第三', 7.8, FADE, anchor='lm')
    txt(d, 300, 330, '說文：與林同　人所治　在屋下', 9, FADE)
    txt(d, 300, 356, '麻者，非草之謂，乃治之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷三　麻第九')
    seal(d, 688, 322)


def sc_045(d):
    txt(d, 300, 24, '集韻卷三　平聲三　陽第十（余章切·與唐通）　三十四户　五百六十七字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [56,7,24,13,21,22,25,13,17,16,43,16,22,16,27,11,10,10,6,7,4,18,35,4,10,7,22,12,20,10,24,17,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 7)
        cx, cy = 116 + c * 50, 92 + r * 40
        rad = 2.4 + (n / 56.0) * 15
        circ(d, cx, cy, rad, 0.9, ZHE if n >= 25 else INK)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '三十四圓　七列五行　陽五十六为最大', 7.2, FADE)
    txt(d, 522, 80, '户　三十四', 10.0, ZHE, anchor='lm')
    txt(d, 522, 102, '字　五百六十七', 8.6, INK, anchor='lm')
    txt(d, 522, 126, '陽　五十六', 8.4, INK, anchor='lm')
    txt(d, 522, 144, '商　四十三', 8.4, INK, anchor='lm')
    txt(d, 522, 162, '良　三十五', 8.4, INK, anchor='lm')
    txt(d, 522, 180, '穰　二十七', 8.4, INK, anchor='lm')
    txt(d, 522, 198, '瑲　二十五', 8.4, INK, anchor='lm')
    txt(d, 522, 222, '廣韻陽韵三十一户', 8.0, FADE, anchor='lm')
    txt(d, 522, 240, '字數居已落诸韵第二', 7.8, ZHE, anchor='lm')
    txt(d, 522, 258, '陽三等　唐一等', 7.8, FADE, anchor='lm')
    txt(d, 300, 330, '說文：高明也　山之南水之北', 9, FADE)
    txt(d, 300, 356, '陽者，非日之謂，乃向明之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷三　陽第十')
    seal(d, 688, 322)


def sc_046(d):
    txt(d, 300, 24, '集韻卷三　平聲三　唐第十一（徒郎切·與陽通）　二十六户　五百四十九字', 9.0, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [66,18,23,38,11,12,13,33,28,14,17,12,8,19,7,27,29,10,28,8,33,3,25,64,2,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 128 + c * 60, 116 + r * 60
        rad = 3 + (n / 66.0) * 20
        circ(d, cx, cy, rad, 1.0, ZHE if n >= 33 else INK)
        if n >= 33:
            txt(d, cx, cy + 1, str(n), 6.0, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '二十六圓　六列五行　唐六十六为最大', 7.2, FADE)
    txt(d, 524, 84, '户　二十六', 10.0, ZHE, anchor='lm')
    txt(d, 524, 106, '字　五百四十九', 8.6, INK, anchor='lm')
    txt(d, 524, 130, '唐　六十六', 8.4, INK, anchor='lm')
    txt(d, 524, 148, '黄　六十四', 8.4, INK, anchor='lm')
    txt(d, 524, 166, '郎　三十八', 8.4, INK, anchor='lm')
    txt(d, 524, 184, '旁·巟　各三十三', 8.4, INK, anchor='lm')
    txt(d, 524, 208, '廣韻唐韵二十四户', 8.0, FADE, anchor='lm')
    txt(d, 524, 226, '陽·唐 合一千一百一十六字', 7.6, FADE, anchor='lm')
    txt(d, 524, 250, '卷三終　十一韻', 8.2, ZHE, anchor='lm')
    txt(d, 524, 268, '卷四自庚第十二續', 7.8, FADE, anchor='lm')
    txt(d, 300, 330, '說文：大言也　又國名　亦姓', 9, FADE)
    txt(d, 300, 356, '唐者，非國之謂，乃大言之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷三　唐第十一')
    seal(d, 688, 322)


def sc_047(d):
    txt(d, 300, 24, '集韻卷四　平聲四　庚第十二（居行切·與耕清通）　三十户　三百六十二字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [22,7,9,14,22,8,11,22,23,26,19,5,17,18,10,3,14,13,19,7,8,10,3,14,1,23,10,1,1,2]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 128 + c * 60, 112 + r * 50
        rad = 2.6 + (n / 26.0) * 14
        circ(d, cx, cy, rad, 0.9, ZHE if n >= 22 else INK)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '三十圓　六列五行　彭二十六为最大', 7.2, FADE)
    txt(d, 522, 84, '户　三十', 10.0, ZHE, anchor='lm')
    txt(d, 522, 106, '字　三百六十二', 8.6, INK, anchor='lm')
    txt(d, 522, 130, '彭　二十六', 8.4, INK, anchor='lm')
    txt(d, 522, 148, '磅·英　二十三', 8.4, INK, anchor='lm')
    txt(d, 522, 166, '庚·横·□　二十二', 8.4, INK, anchor='lm')
    txt(d, 522, 190, '廣韻庚韵二十九户', 8.0, FADE, anchor='lm')
    txt(d, 522, 210, '梗攝四韵之首', 7.8, ZHE, anchor='lm')
    txt(d, 522, 230, '卷四首韻　號承卷三', 7.8, FADE, anchor='lm')
    txt(d, 300, 330, '說文：位西方　象秋時萬物庚庚有實', 8.8, FADE)
    txt(d, 300, 356, '庚者，非干名之謂，乃成實之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷四　庚第十二')
    seal(d, 688, 322)


def sc_048(d):
    txt(d, 300, 24, '集韻卷四　平聲四　耕第十三（古莖切·與庚清通）　二十户　二百九十九字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [2,29,3,30,9,33,9,30,10,18,17,13,15,9,15,28,6,16,3,4]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 150 + c * 82, 120 + r * 58
        rad = 4 + (n / 33.0) * 18
        circ(d, cx, cy, rad, 1.0, ZHE if n >= 28 else INK)
        if n >= 28:
            txt(d, cx, cy + 1, str(n), 6.5, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '二十圓　五列四行　宏三十三为最大', 7.2, FADE)
    txt(d, 524, 96, '户　二十', 10.0, ZHE, anchor='lm')
    txt(d, 524, 118, '字　二百九十九', 8.6, INK, anchor='lm')
    txt(d, 524, 142, '宏　三十三', 8.4, INK, anchor='lm')
    txt(d, 524, 160, '罌·訇　各三十', 8.4, INK, anchor='lm')
    txt(d, 524, 178, '銵　二十九', 8.4, INK, anchor='lm')
    txt(d, 524, 196, '怦　二十八', 8.4, INK, anchor='lm')
    txt(d, 524, 220, '廣韻耕韵十八户', 8.0, FADE, anchor='lm')
    txt(d, 524, 240, '梗攝字最少之韵', 7.8, FADE, anchor='lm')
    txt(d, 524, 260, '耕　二等', 7.8, ZHE, anchor='lm')
    txt(d, 300, 330, '說文：犂也　古者井田，故从井', 9, FADE)
    txt(d, 300, 356, '耕者，非犂之謂，乃井之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷四　耕第十三')
    seal(d, 688, 322)


def sc_049(d):
    txt(d, 300, 24, '集韻卷四　平聲四　清第十四（親盈切·與庚耕通）　二十九户　二百七十八字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [6,26,1,10,7,10,6,3,23,18,11,18,12,5,25,9,4,13,18,4,6,25,10,1,2,1,2,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 130 + c * 58, 108 + r * 48
        rad = 2.4 + (n / 26.0) * 14
        circ(d, cx, cy, rad, 0.9, ZHE if n >= 18 else INK)
        if n >= 23:
            txt(d, cx, cy + 1, str(n), 6.0, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '二十九圓　六列五行　精·瓊各二十六·二十五', 7.0, FADE)
    txt(d, 522, 84, '户　二十九', 10.0, ZHE, anchor='lm')
    txt(d, 522, 106, '字　二百七十八', 8.6, INK, anchor='lm')
    txt(d, 522, 130, '精　二十六', 8.4, INK, anchor='lm')
    txt(d, 522, 148, '盈·瓊　二十五', 8.4, INK, anchor='lm')
    txt(d, 522, 166, '征　二十三', 8.4, INK, anchor='lm')
    txt(d, 522, 184, '成·檉·營　各十八', 8.4, INK, anchor='lm')
    txt(d, 522, 208, '廣韻清韵二十二户', 8.0, FADE, anchor='lm')
    txt(d, 522, 226, '頸字两户并出', 7.8, FADE, anchor='lm')
    txt(d, 522, 244, '梗攝三等', 7.8, ZHE, anchor='lm')
    txt(d, 300, 330, '說文：朖也　澂水之貌', 9, FADE)
    txt(d, 300, 356, '清者，非潔之謂，乃澄之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷四　清第十四')
    seal(d, 688, 322)


def sc_050(d):
    txt(d, 300, 24, '集韻卷四　平聲四　青第十五（倉經切·與清通）　二十五户　四百六十一字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [11,23,18,25,23,15,29,38,160,16,12,6,27,18,17,1,2,4,4,5,1,1,1,3,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 150 + c * 82, 122 + r * 58
        rad = 3 + (min(n, 40) / 40.0) * 20
        circ(d, cx, cy, rad, 1.0, ZHE if n >= 25 else INK)
    # 靈户特标
    line(d, 148, 150, 200, 196, w=0.9, col=ZHE)
    txt(d, 158, 214, '靈　一百六十', 7.4, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '二十五圓　五列五行　靈为全书单户之最', 7.0, FADE)
    txt(d, 522, 84, '户　二十五', 10.0, ZHE, anchor='lm')
    txt(d, 522, 106, '字　四百六十一', 8.6, INK, anchor='lm')
    txt(d, 522, 130, '靈　一百六十', 8.6, ZHE, anchor='lm')
    txt(d, 522, 148, '庭　三十八', 8.4, INK, anchor='lm')
    txt(d, 522, 166, '聽　二十九', 8.4, INK, anchor='lm')
    txt(d, 522, 184, '形　二十七', 8.4, INK, anchor='lm')
    txt(d, 522, 208, '廣韻青韵二十三户', 8.0, FADE, anchor='lm')
    txt(d, 522, 226, '梗攝四等之末', 7.8, ZHE, anchor='lm')
    txt(d, 522, 244, '庚·耕·清·青 四等皆具', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：東方色也　木生火　从生丹', 9, FADE)
    txt(d, 300, 356, '青者，非色之謂，乃生之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷四　青第十五')
    seal(d, 688, 322)


def sc_051(d):
    txt(d, 300, 24, '集韻卷四　平聲四　蒸第十六（諸仍切·與登通）　二十七户　二百二十四字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [12,14,21,10,7,19,6,7,8,16,7,6,11,34,3,11,4,4,1,1,11,1,1,1,1,1,4,2]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 128 + c * 58, 108 + r * 44
        rad = 2.4 + (n / 34.0) * 14
        circ(d, cx, cy, rad, 0.9, ZHE if n >= 16 else INK)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '二十七圓　六列五行　夌三十四为最大', 7.2, FADE)
    txt(d, 522, 84, '户　二十七', 10.0, ZHE, anchor='lm')
    txt(d, 522, 106, '字　二百二十四', 8.6, INK, anchor='lm')
    txt(d, 522, 130, '夌　三十四', 8.4, INK, anchor='lm')
    txt(d, 522, 148, '繩　二十一', 8.4, INK, anchor='lm')
    txt(d, 522, 166, '仍　十九', 8.4, INK, anchor='lm')
    txt(d, 522, 184, '繒　十六', 8.4, INK, anchor='lm')
    txt(d, 522, 202, '承　十四', 8.4, INK, anchor='lm')
    txt(d, 522, 226, '廣韻蒸韵二十四户', 8.0, FADE, anchor='lm')
    txt(d, 522, 244, '曾攝三等', 7.8, ZHE, anchor='lm')
    txt(d, 300, 330, '說文：折麻中榦也', 9, FADE)
    txt(d, 300, 356, '蒸者，非氣之謂，乃榦之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷四　蒸第十六')
    seal(d, 688, 322)


def sc_052(d):
    txt(d, 300, 24, '集韻卷四　平聲四　登第十七（都騰切·與蒸通）　二十一户　一百九十八字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [24,9,25,15,6,8,3,10,19,3,19,14,7,7,8,5,2,4,6,1,1,2]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 150 + c * 82, 118 + r * 56
        rad = 4 + (n / 25.0) * 17
        circ(d, cx, cy, rad, 1.0, ZHE if n >= 19 else INK)
        if n >= 24:
            txt(d, cx, cy + 1, str(n), 6.5, ZHE)
    line(d, 104, 292, 474, 292, w=0.8, col=FADE)
    txt(d, 291, 306, '二十一圓　五列五行　騰·登为最大', 7.2, FADE)
    txt(d, 522, 90, '户　二十一', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　一百九十八', 8.6, INK, anchor='lm')
    txt(d, 522, 136, '騰　二十五', 8.4, INK, anchor='lm')
    txt(d, 522, 154, '登　二十四', 8.4, INK, anchor='lm')
    txt(d, 522, 172, '瞢·増　各十九', 8.4, INK, anchor='lm')
    txt(d, 522, 190, '棱　十五', 8.4, INK, anchor='lm')
    txt(d, 522, 208, '層　十四', 8.4, INK, anchor='lm')
    txt(d, 522, 232, '廣韻登韵十八户', 8.0, FADE, anchor='lm')
    txt(d, 522, 250, '曾攝一等　蒸·登相成', 7.6, ZHE, anchor='lm')
    txt(d, 300, 330, '說文：上車也　从豆，象登車形', 8.8, FADE)
    txt(d, 300, 356, '登者，非升之謂，乃上車之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷四　登第十七')
    seal(d, 688, 322)


def sc_053(d):
    txt(d, 300, 24, '集韻卷四　平聲四　尤第十八（于求切·與侯幽通）　三十户　八百三十六字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [87,86,66,65,53,39,36,34,34,31,30,28,24,23,22,21,21,20,20,20,18,14,13,10,6,5,4,3,2,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 124 + c * 60, 104 + r * 40
        rad = 3.2 + (n / 87.0) * 12.5
        circ(d, cx, cy, rad, 1.2 if n >= 60 else 0.9, ZHE if n >= 50 else INK)
        if n >= 60:
            txt(d, cx, cy + 1, str(n), 6.0, ZHE)
    txt(d, 291, 300, '三十圓　六列五行　留·由·求·儔为最大', 7.2, FADE)
    txt(d, 522, 90, '户　三十', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　八百三十六', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '留　八十七', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '由　八十六', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '求　六十六', 8.4, INK, anchor='lm')
    txt(d, 522, 188, '儔　六十五', 8.4, INK, anchor='lm')
    txt(d, 522, 206, '四户五百零四字', 8.0, FADE, anchor='lm')
    txt(d, 522, 230, '已落諸韻字數之最', 8.0, ZHE, anchor='lm')
    txt(d, 522, 250, '户數正同廣韻　字則大增', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '徐鍇曰：乙欲出而見閡　見閡則顯其尤異者也', 8.6, FADE)
    txt(d, 300, 356, '尤者，非異之謂，乃顯之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷四　尤第十八')
    seal(d, 688, 322)


def sc_054(d):
    txt(d, 300, 24, '集韻卷四　平聲四　矦第十九（胡侯切·與尤幽通）　十八户　四百零六字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [62,48,44,42,37,25,25,24,22,20,15,11,9,8,5,4,4,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 134 + c * 58, 118 + r * 62
        rad = 4 + (n / 62.0) * 16
        circ(d, cx, cy, rad, 1.2 if n >= 40 else 0.9, ZHE if n >= 40 else INK)
        if n >= 42:
            txt(d, cx, cy + 1, str(n), 6.2, ZHE)
    txt(d, 291, 300, '十八圓　六列三行　謀为最大', 7.2, FADE)
    txt(d, 522, 90, '户　十八', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　四百零六', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '謀　六十二', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '婁　四十八', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '鉤　四十四', 8.4, INK, anchor='lm')
    txt(d, 522, 188, '矦　四十二', 8.4, INK, anchor='lm')
    txt(d, 522, 206, '謳　三十七', 8.4, INK, anchor='lm')
    txt(d, 522, 232, '廣韻侯韵十五小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 250, '尤三等　侯一等　幽四等', 7.4, ZHE, anchor='lm')
    txt(d, 300, 330, '說文：春饗所䠶矦也　从人从厂，象張布，矢在其下', 8.4, FADE)
    txt(d, 300, 356, '侯者，非爵之謂，乃射之的之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷四　矦第十九')
    seal(d, 688, 322)


def sc_055(d):
    txt(d, 300, 24, '集韻卷四　平聲四　幽第二十（於虬切·與尤侯通）　十五户　九十四字', 8.8, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [20,19,14,6,5,5,4,4,4,3,3,3,2,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 148 + c * 72, 126 + r * 66
        rad = 4 + (n / 20.0) * 15
        circ(d, cx, cy, rad, 1.1 if n >= 14 else 0.9, ZHE if n >= 14 else INK)
        if n >= 14:
            txt(d, cx, cy + 1, str(n), 6.0, ZHE)
    txt(d, 291, 300, '十五圓　五列三行　樛·虯·幽为最大', 7.2, FADE)
    txt(d, 522, 90, '户　十五', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　九十四', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '樛　二十', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '虯　十九', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '幽　十四', 8.4, INK, anchor='lm')
    txt(d, 522, 192, '廣韻幽韵十一小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 214, '四等　流摄之末', 8.0, ZHE, anchor='lm')
    txt(d, 522, 240, '龍·馬·虎·鹿·風·雨', 7.6, FADE, anchor='lm')
    txt(d, 522, 258, '十五户幾盡為物象', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：幽，隱也　又州名，亦姓', 8.8, FADE)
    txt(d, 300, 356, '幽者，非隱之謂，乃微之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷四　幽第二十')
    seal(d, 688, 322)


def sc_056(d):
    txt(d, 300, 24, '集韻卷四　平聲四　侵第二十一（千㝷切·與覃談鹽添咸銜嚴凡通）　二十七户　四百零五字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [47,34,27,23,23,22,21,20,19,18,15,15,13,13,13,13,11,10,10,9,7,6,5,5,4,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 124 + c * 60, 102 + r * 40
        rad = 3.2 + (n / 47.0) * 12.5
        circ(d, cx, cy, rad, 1.2 if n >= 30 else 0.9, ZHE if n >= 30 else INK)
        if n >= 34:
            txt(d, cx, cy + 1, str(n), 6.0, ZHE)
    txt(d, 291, 300, '二十七圓　六列五行　琴为最大', 7.2, FADE)
    txt(d, 522, 90, '户　二十七', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　四百零五', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '琴　四十七', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '尋　三十四', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '淫　二十七', 8.4, INK, anchor='lm')
    txt(d, 522, 192, '廣韻侵韵二十六小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 216, '閉口九韻自此始', 8.2, ZHE, anchor='lm')
    txt(d, 522, 238, '金·木·水·心·音并在', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：漸進也　从人又持帚，若埽之進', 8.6, FADE)
    txt(d, 300, 356, '侵者，非犯之謂，乃漸進之謂也', 11.6, INK)
    caption(d, 690, 46, '集韻卷四　侵第二十一')
    seal(d, 688, 322)


def sc_057(d):
    txt(d, 300, 24, '集韻卷四　平聲四　覃第二十二（徒南切·與侵談鹽添咸銜嚴凡通）　十八户　二百九十八字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [48,43,42,22,21,20,17,15,12,12,11,9,8,8,7,1,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 134 + c * 58, 118 + r * 62
        rad = 4 + (n / 48.0) * 16
        circ(d, cx, cy, rad, 1.2 if n >= 40 else 0.9, ZHE if n >= 40 else INK)
        if n >= 40:
            txt(d, cx, cy + 1, str(n), 6.2, ZHE)
    txt(d, 291, 300, '十八圓　六列三行　含·覃·諳为最大', 7.2, FADE)
    txt(d, 522, 90, '户　十八', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　二百九十八', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '含　四十八', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '覃　四十三', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '諳　四十二', 8.4, INK, anchor='lm')
    txt(d, 522, 192, '廣韻覃韵十五小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 216, '閉口之二　一等', 8.2, ZHE, anchor='lm')
    txt(d, 522, 238, '味·耳·毛·龍·谷·蟲', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：長味也　引詩實覃實訏', 8.8, FADE)
    txt(d, 300, 356, '覃者，非深之謂，乃長味之謂也', 11.6, INK)
    caption(d, 690, 46, '集韻卷四　覃第二十二')
    seal(d, 688, 322)


def sc_058(d):
    txt(d, 300, 24, '集韻卷四　平聲四　談第二十三（徒甘切·與侵覃鹽添咸銜嚴凡通）　二十户　一百五十八字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [25,23,18,17,14,12,10,8,7,6,4,3,2,2,2,1,1,1,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 132 + c * 80, 110 + r * 50
        rad = 3.5 + (n / 25.0) * 12
        circ(d, cx, cy, rad, 1.2 if n >= 18 else 0.9, ZHE if n >= 18 else INK)
        if n >= 18:
            txt(d, cx, cy + 1, str(n), 6.0, ZHE)
    txt(d, 291, 300, '二十圓　五列四行　藍·談·甘为最大', 7.2, FADE)
    txt(d, 522, 90, '户　二十', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　一百五十八', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '藍　二十五', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '談　二十三', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '甘　十八', 8.4, INK, anchor='lm')
    txt(d, 522, 192, '廣韻談韵十二小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 216, '閉口之三　一等', 8.2, ZHE, anchor='lm')
    txt(d, 522, 238, '草·器·酒·竹·蛇', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：談，語也　亦姓', 8.8, FADE)
    txt(d, 300, 356, '談者，非言之謂，乃相語之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷四　談第二十三')
    seal(d, 688, 322)


def sc_059(d):
    txt(d, 300, 24, '集韻卷四　平聲四　鹽第二十四（余廉切·與侵覃談添咸銜嚴凡通）　二十八户　四百一十七字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [47,36,34,33,25,25,23,22,19,17,16,16,12,12,10,9,9,8,8,6,4,4,3,3,2,1,9,4]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 124 + c * 60, 100 + r * 40
        rad = 3.2 + (n / 47.0) * 12.5
        circ(d, cx, cy, rad, 1.2 if n >= 30 else 0.9, ZHE if n >= 30 else INK)
        if n >= 33:
            txt(d, cx, cy + 1, str(n), 6.0, ZHE)
    txt(d, 291, 300, '二十八圓　六列五行　廉为最大', 7.2, FADE)
    txt(d, 522, 90, '户　二十八', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　四百一十七', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '廉　四十七', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '銛　三十六', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '鹽　三十四', 8.4, INK, anchor='lm')
    txt(d, 522, 188, '箝　三十三', 8.4, INK, anchor='lm')
    txt(d, 522, 210, '廣韻鹽韵二十四小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 232, '閉口九韻之最', 8.2, ZHE, anchor='lm')
    txt(d, 522, 254, '四等　海·火·水·竹·鬚', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：鹹也　古者宿沙初作煮海鹽', 8.6, FADE)
    txt(d, 300, 356, '鹽者，非鹹之謂，乃煮海之謂也', 11.6, INK)
    caption(d, 690, 46, '集韻卷四　鹽第二十四')
    seal(d, 688, 322)


def sc_060(d):
    txt(d, 300, 24, '集韻卷四　平聲四　沾第二十五（他兼切·與鹽添嚴咸銜凡通）　十一户　八十三字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [12,12,12,11,9,8,7,6,3,2,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 4)
        cx, cy = 162 + c * 90, 128 + r * 62
        rad = 4 + (n / 12.0) * 15
        circ(d, cx, cy, rad, 1.1 if n >= 11 else 0.9, ZHE if n >= 11 else INK)
        txt(d, cx, cy + 1, str(n), 5.8, ZHE if n >= 11 else FADE)
    txt(d, 291, 300, '十一圓　四列三行　三户十二为最大', 7.2, FADE)
    txt(d, 522, 90, '户　十一', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　八十三', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '兼　十二', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '沾　十一', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '馦　九', 8.4, INK, anchor='lm')
    txt(d, 522, 192, '廣韻添韵十二小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 216, '閉口之五　諸韻之第三小', 7.6, ZHE, anchor='lm')
    txt(d, 522, 238, '水·舌·香·魚·髮', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：水出壺關東入淇　一曰沾益也', 8.4, FADE)
    txt(d, 300, 356, '沾者，非濕之謂，乃益之謂也', 11.8, INK)
    caption(d, 690, 46, '集韻卷四　沾第二十五')
    seal(d, 688, 322)


def sc_061(d):
    txt(d, 300, 24, '集韻卷四　平聲四　嚴第二十六（魚杴切·與鹽添咸銜凡通）　九户　四十一字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [12,11,7,4,3,1,1,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 3)
        cx, cy = 190 + c * 100, 126 + r * 62
        rad = 4 + (n / 12.0) * 16
        circ(d, cx, cy, rad, 1.2 if n >= 11 else 0.9, ZHE if n >= 11 else INK)
        txt(d, cx, cy + 1, str(n), 6.0, ZHE if n >= 11 else FADE)
    txt(d, 291, 300, '九圓　三列三行　虚嚴·嚴为最大', 7.2, FADE)
    txt(d, 522, 90, '户　九', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　四十一', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '虚嚴　十二', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '嚴　十一', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '欦　七', 8.4, INK, anchor='lm')
    txt(d, 522, 192, '廣韻嚴韵八小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 214, '閉口之六　九户四孤', 7.4, ZHE, anchor='lm')
    txt(d, 522, 236, '山·寒·草·射·屋', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：嚴，教命急也　古作，亦姓', 8.4, FADE)
    txt(d, 300, 356, '嚴者，非威之謂，乃教令之急之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷四　嚴第二十六')
    seal(d, 688, 322)


def sc_062(d):
    txt(d, 300, 24, '集韻卷四　平聲四　咸第二十七（胡䜛切·與鹽添嚴銜凡通）　十五户　一百三十八字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [25,24,18,17,13,11,10,6,4,4,2,1,1,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 148 + c * 72, 126 + r * 62
        rad = 4 + (n / 25.0) * 15
        circ(d, cx, cy, rad, 1.2 if n >= 18 else 0.9, ZHE if n >= 18 else INK)
        if n >= 18:
            txt(d, cx, cy + 1, str(n), 6.0, ZHE)
    txt(d, 291, 300, '十五圓　五列三行　讒·咸·緘为最大', 7.2, FADE)
    txt(d, 522, 90, '户　十五', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　一百三十八', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '讒　二十五', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '咸　二十四', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '緘　十八', 8.4, INK, anchor='lm')
    txt(d, 522, 192, '廣韻咸韵十五小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 216, '户數正同　字則增', 7.6, ZHE, anchor='lm')
    txt(d, 522, 238, '口·山·手·魚·草', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：皆也，悉也　从口从戍，戍悉也', 8.2, FADE)
    txt(d, 300, 356, '咸者，非味之謂，乃皆之謂也', 11.8, INK)
    caption(d, 690, 46, '集韻卷四　咸第二十七')
    seal(d, 688, 322)


def sc_063(d):
    txt(d, 300, 24, '集韻卷四　平聲四　銜第二十八（行乎監切·與鹽添嚴咸凡通）　十三户　一百零二字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [24,15,11,10,10,9,7,3,3,3,3,3,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 148 + c * 72, 126 + r * 64
        rad = 4 + (n / 24.0) * 14
        circ(d, cx, cy, rad, 1.2 if n >= 11 else 0.9, ZHE if n >= 11 else INK)
        txt(d, cx, cy + 1, str(n), 5.8, ZHE if n >= 11 else FADE)
    txt(d, 291, 300, '十三圓　五列三行　衫为最大', 7.2, FADE)
    txt(d, 522, 90, '户　十三', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　一百零二', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '衫　二十四', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '巉　十五', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '銜　十一', 8.4, INK, anchor='lm')
    txt(d, 522, 192, '廣韻銜韵十一小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 216, '閉口之八　二等', 8.2, ZHE, anchor='lm')
    txt(d, 522, 238, '馬·山·衣·星·瓦', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：馬勒口中　从金从行，銜行馬者也', 8.2, FADE)
    txt(d, 300, 356, '銜者，非含之謂，乃勒之謂也', 11.8, INK)
    caption(d, 690, 46, '集韻卷四　銜第二十八')
    seal(d, 688, 322)


def sc_064(d):
    txt(d, 300, 24, '集韻卷四　平聲四　凡第二十九（符咸切·與鹽添嚴咸銜通）　五户　三十七字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [17,10,8,1,1]
    for i, n in enumerate(ns):
        cx, cy = 158 + i * 72, 176
        rad = 5 + (n / 17.0) * 22
        circ(d, cx, cy, rad, 1.3 if n >= 8 else 0.9, ZHE if n >= 8 else INK)
        txt(d, cx, cy + 1, str(n), 7.0, ZHE if n >= 8 else FADE)
    txt(d, 291, 300, '五圓　一列　户數之最寡', 7.2, FADE)
    txt(d, 522, 90, '户　五', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　三十七', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '凡　十七', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '顩　十', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '䒦　八', 8.4, INK, anchor='lm')
    txt(d, 522, 192, '廣韻凡韵四小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 214, '閉口之九　平聲至此盡', 7.4, ZHE, anchor='lm')
    txt(d, 522, 236, '舟·馬·水·木', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：最栝也　从二，二偶也；从了，了古及字', 8.2, FADE)
    txt(d, 300, 356, '凡者，非皆之謂，乃括之謂也', 11.8, INK)
    caption(d, 690, 46, '集韻卷四　凡第二十九')
    seal(d, 688, 322)


def sc_065(d):
    txt(d, 300, 24, '集韻卷五　上聲上　蕫第一（覩動切·獨用）　十五户　一百九十二字', 8.6, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [28,21,20,18,18,17,17,13,12,11,9,5,1,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 148 + c * 72, 126 + r * 62
        rad = 4 + (n / 28.0) * 15
        circ(d, cx, cy, rad, 1.2 if n >= 18 else 0.9, ZHE if n >= 18 else INK)
        if n >= 20:
            txt(d, cx, cy + 1, str(n), 6.0, ZHE)
    txt(d, 291, 300, '十五圓　五列三行　緫为最大', 7.2, FADE)
    txt(d, 522, 90, '户　十五', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　一百九十二', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '緫　二十八', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '動　二十一', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '蓊　二十', 8.4, INK, anchor='lm')
    txt(d, 522, 192, '廣韻董韵十五小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 214, '卷五上聲之首　獨用', 7.6, ZHE, anchor='lm')
    txt(d, 522, 236, '草·竹·水·蟲·刀·虹', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：鼎蕫也　杜林曰蕅根', 8.4, FADE)
    txt(d, 300, 356, '蕫者，非督之謂，乃草之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷五　蕫第一')
    seal(d, 688, 322)


def sc_066(d):
    txt(d, 300, 24, '集韻卷五　上聲上　腫第二（主勇切·獨用）　二十三户　二百二十四字', 8.6, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [34,34,29,22,10,9,8,7,7,7,7,7,6,5,5,4,4,4,3,3,3,4,2]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 116 + c * 63, 100 + r * 40
        rad = 3.4 + (n / 34.0) * 12.5
        circ(d, cx, cy, rad, 1.2 if n >= 22 else 0.9, ZHE if n >= 22 else INK)
        if n >= 29:
            txt(d, cx, cy + 1, str(n), 6.0, ZHE)
    txt(d, 291, 300, '二十三圓　六列四行　宂·甬为最大', 7.2, FADE)
    txt(d, 522, 90, '户　二十三', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　二百二十四', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '宂　三十四', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '甬　三十四', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '拱　二十九', 8.4, INK, anchor='lm')
    txt(d, 522, 192, '廣韻腫韵十八小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 214, '上聲之二　三等', 8.2, ZHE, anchor='lm')
    txt(d, 522, 236, '手·山·水·衣·冢', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：腫，癰也', 8.8, FADE)
    txt(d, 300, 356, '腫者，非大之謂，乃癰之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷五　腫第二')
    seal(d, 688, 322)


def sc_067(d):
    txt(d, 300, 24, '集韻卷五　上聲上　講第三（古項切·獨用）　十二户　六十八字', 8.6, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [17,9,7,7,6,6,4,3,3,3,2,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 4)
        cx, cy = 162 + c * 90, 126 + r * 62
        rad = 4 + (n / 17.0) * 16
        circ(d, cx, cy, rad, 1.2 if n >= 9 else 0.9, ZHE if n >= 9 else INK)
        txt(d, cx, cy + 1, str(n), 6.0, ZHE if n >= 7 else FADE)
    txt(d, 291, 300, '十二圓　四列三行　棓为最大', 7.2, FADE)
    txt(d, 522, 90, '户　十二', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　六十八', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '棓　十七', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '講　九', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '傋·母項　各七', 8.4, INK, anchor='lm')
    txt(d, 522, 192, '廣韻講韵七小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 214, '上聲之三　二等', 8.2, ZHE, anchor='lm')
    txt(d, 522, 236, '水·耕·虹·杖·履', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：和解也　一曰謀也、習也', 8.6, FADE)
    txt(d, 300, 356, '講者，非說之謂，乃和解之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷五　講第三')
    seal(d, 688, 322)


def sc_068(d):
    txt(d, 300, 24, '集韻卷五　上聲上　紙第四（掌氏切·與㫖止通）　五十二户　六百七十七字', 8.2, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [33,29,26,25,24,24,23,22,20,20,19,18,17,17,16,16,15,15,15,15,15,14,14,14,13,13,13,13,
          12,12,12,12,12,9,9,9,9,8,8,8,8,7,7,7,5,5,5,5,4,4,3,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 8)
        cx, cy = 112 + c * 47, 92 + r * 29
        rad = 2.6 + (n / 33.0) * 9
        circ(d, cx, cy, rad, 1.1 if n >= 20 else 0.7, ZHE if n >= 25 else INK)
        if n >= 29:
            txt(d, cx, cy + 1, str(n), 5.0, ZHE)
    txt(d, 291, 300, '五十二圓　八列七行　選標其大', 7.2, FADE)
    txt(d, 522, 90, '户　五十二', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　六百七十七', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '詭　三十三', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '紙　二十九', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '豸　二十六', 8.4, INK, anchor='lm')
    txt(d, 522, 188, '弭　二十五', 8.4, INK, anchor='lm')
    txt(d, 522, 212, '廣韻紙韵四十七小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 234, '諸韻字數之次多', 8.0, ZHE, anchor='lm')
    txt(d, 522, 254, '紙·旨·止　合為一片', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：絮一苫也　釋名：紙，砥也，平滑如砥', 8.2, FADE)
    txt(d, 300, 356, '紙者，非帛之謂，乃絮之謂也', 11.8, INK)
    caption(d, 690, 46, '集韻卷五　紙第四')
    seal(d, 688, 322)


def sc_069(d):
    txt(d, 300, 24, '集韻卷五　上聲上　㫖第五（軫視切·與紙止通）　三十九户　三百一十九字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [44,24,19,19,19,18,16,15,13,11,11,10,10,9,9,7,7,6,6,6,5,5,5,4,4,3,3,2,2,2,2,1,1,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 116 + c * 63, 86 + r * 32
        rad = 2.8 + (n / 44.0) * 10.6
        circ(d, cx, cy, rad, 1.2 if n >= 19 else 0.8, ZHE if n >= 24 else INK)
        if n >= 19:
            txt(d, cx, cy + 1, str(n), 5.8, ZHE)
    txt(d, 291, 300, '三十九圓　六列七行　壘为最大', 7.2, FADE)
    txt(d, 522, 90, '户　三十九', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　三百一十九', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '壘　四十四', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '匕　二十四', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '唯·旨·軌　各十九', 8.4, INK, anchor='lm')
    txt(d, 522, 194, '廣韻旨韵三十六小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 216, '上聲之五　紙旨止一片', 7.4, ZHE, anchor='lm')
    txt(d, 522, 238, '指·脂·几·履·水', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：美也　古作，或作', 8.6, FADE)
    txt(d, 300, 356, '旨者，非意之謂，乃美之謂也', 12, INK)
    caption(d, 690, 46, '集韻卷五　㫖第五')
    seal(d, 688, 322)


def sc_070(d):
    txt(d, 300, 24, '集韻卷五　上聲上　止第六（渚市切·與紙旨通）　三十二户　二百七十七字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [34,19,16,15,15,15,14,14,13,11,11,9,9,8,8,8,8,6,6,6,6,5,5,4,3,2,2,1,1,1,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 116 + c * 63, 86 + r * 32
        rad = 2.8 + (n / 34.0) * 10.6
        circ(d, cx, cy, rad, 1.1 if n >= 15 else 0.75, ZHE if n >= 16 else INK)
        if n >= 19:
            txt(d, cx, cy + 1, str(n), 5.8, ZHE)
    txt(d, 291, 300, '三十二圓　六列六行　佀为最大', 7.2, FADE)
    txt(d, 522, 90, '户　三十二', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　二百七十七', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '佀　三十四', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '峙　十九', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '起　十六', 8.4, INK, anchor='lm')
    txt(d, 522, 194, '廣韻止韵三十小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 216, '上聲之六　紙旨止一片', 7.4, ZHE, anchor='lm')
    txt(d, 522, 238, '足·齒·耳·手·麻·酒', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：下基也　象艸木出有址，故以為足', 8.2, FADE)
    txt(d, 300, 356, '止者，非停之謂，乃址之謂也', 11.8, INK)
    caption(d, 690, 46, '集韻卷五　止第六')
    seal(d, 688, 322)


def sc_071(d):
    txt(d, 300, 24, '集韻卷五　上聲上　尾第七（武斐切·獨用）　十八户　一百三十九字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [32,19,15,15,11,10,9,7,5,4,3,2,2,1,1,1,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 132 + c * 76, 96 + r * 38
        rad = 3.2 + (n / 32.0) * 12.0
        circ(d, cx, cy, rad, 1.1 if n >= 15 else 0.75, ZHE if n >= 19 else INK)
        if n >= 15:
            txt(d, cx, cy + 1, str(n), 5.8, ZHE)
    txt(d, 291, 300, '十八圓　五列四行　韙为最大', 7.2, FADE)
    txt(d, 522, 90, '户　十八', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　一百三十九', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '韙　三十二', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '匪　十九', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '尾·斐　十五', 8.4, INK, anchor='lm')
    txt(d, 522, 194, '廣韻尾韵十二小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 216, '上聲之七　獨用', 7.4, ZHE, anchor='lm')
    txt(d, 522, 238, '毛·篋·豕·户·虫·鬼', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：微也　从到毛在尸後，古人或飾系尾', 8.2, FADE)
    txt(d, 300, 356, '尾者，非末之謂，乃毛之在後之謂也', 11.8, INK)
    caption(d, 690, 46, '集韻卷五　尾第七')
    seal(d, 688, 322)


def sc_072(d):
    txt(d, 300, 24, '集韻卷五　上聲上　語第八（偶舉切·獨用）　二十五户　三百三十字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [43,26,26,24,23,21,20,20,18,11,10,10,9,8,8,7,7,6,6,6,6,5,4,3,3]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 132 + c * 76, 96 + r * 38
        rad = 3.2 + (n / 43.0) * 12.2
        circ(d, cx, cy, rad, 1.1 if n >= 20 else 0.75, ZHE if n >= 26 else INK)
        if n >= 24:
            txt(d, cx, cy + 1, str(n), 5.8, ZHE)
    txt(d, 291, 300, '二十五圓　五列五行　巨为最大', 7.2, FADE)
    txt(d, 522, 90, '户　二十五', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　三百三十', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '巨　四十三', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '敘·吕　二十六', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '宁　二十四', 8.4, INK, anchor='lm')
    txt(d, 522, 194, '廣韻語韵二十五小韵', 8.0, FADE, anchor='lm')
    txt(d, 522, 216, '上聲之八　户數正同', 7.4, ZHE, anchor='lm')
    txt(d, 522, 238, '語·齒·暑·杵·榖·女', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：論也　古作　齬，齒不相值也', 8.2, FADE)
    txt(d, 300, 356, '語者，非言之謂，乃論之謂也', 11.8, INK)
    caption(d, 690, 46, '集韻卷五　語第八')
    seal(d, 688, 322)


def sc_073(d):
    txt(d, 300, 24, '集韻卷五　上聲上　噳第九（五矩切·獨用）　二十三户　三百三十三字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [47,32,32,27,27,25,21,20,19,10,10,9,8,7,6,6,5,4,3,3,2,2,2]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 132 + c * 76, 96 + r * 38
        rad = 3.2 + (n / 47.0) * 12.2
        circ(d, cx, cy, rad, 1.1 if n >= 20 else 0.75, ZHE if n >= 27 else INK)
        if n >= 25:
            txt(d, cx, cy + 1, str(n), 5.8, ZHE)
    txt(d, 291, 300, '二十三圓　五列五列　武为最大', 7.2, FADE)
    txt(d, 522, 90, '户　二十三', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　三百三十三', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '武　四十七', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '甫·父　三十二', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '矩·羽　二十七', 8.4, INK, anchor='lm')
    txt(d, 522, 194, '廣韻麌韵　集韻作噳', 8.0, FADE, anchor='lm')
    txt(d, 522, 216, '上聲之九　語噳姥一片', 7.4, ZHE, anchor='lm')
    txt(d, 522, 238, '武·父·羽·齒·乳·柱', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：麋鹿群口相聚皃　引詩', 8.2, FADE)
    txt(d, 300, 356, '噳者，非聚之謂，乃鹿羣相就之謂也', 11.6, INK)
    caption(d, 690, 46, '集韻卷五　噳第九')
    seal(d, 688, 322)


def sc_074(d):
    txt(d, 300, 24, '集韻卷五　上聲上　姥第十（滿補切·獨用）　十八户　二百六十四字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [41,36,31,18,16,16,16,15,13,10,10,9,7,6,6,6,5,3]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 132 + c * 76, 100 + r * 46
        rad = 3.4 + (n / 41.0) * 12.4
        circ(d, cx, cy, rad, 1.1 if n >= 15 else 0.75, ZHE if n >= 16 else INK)
        if n >= 31:
            txt(d, cx, cy + 1, str(n), 5.8, ZHE)
    txt(d, 291, 300, '十八圓　五列四行　戶为最大', 7.2, FADE)
    txt(d, 522, 90, '户　十八', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　二百六十四', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '戶　四十一', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '古　三十六', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '魯　三十一', 8.4, INK, anchor='lm')
    txt(d, 522, 194, '上聲之十　語噳姥終', 7.4, ZHE, anchor='lm')
    txt(d, 522, 216, '老·門·古·虎·土·怒', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：女老稱　半門曰戸', 8.2, FADE)
    txt(d, 300, 356, '姥者，非母之謂，乃女老之稱之謂也', 11.6, INK)
    caption(d, 690, 46, '集韻卷五　姥第十')
    seal(d, 688, 322)


def sc_075(d):
    txt(d, 300, 24, '集韻卷五　上聲上　薺第十一（在禮切·獨用）　二十户　二百三十四字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [32,28,20,18,16,14,14,13,13,13,12,11,9,8,3,3,3,2,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 132 + c * 76, 100 + r * 46
        rad = 3.4 + (n / 32.0) * 12.2
        circ(d, cx, cy, rad, 1.1 if n >= 14 else 0.75, ZHE if n >= 20 else INK)
        if n >= 20:
            txt(d, cx, cy + 1, str(n), 5.8, ZHE)
    txt(d, 291, 300, '二十圓　五列四行　邸为最大', 7.2, FADE)
    txt(d, 522, 90, '户　二十', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　二百三十四', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '邸　三十二', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '禰　二十八', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '禮　二十', 8.4, INK, anchor='lm')
    txt(d, 522, 194, '上聲之十一　獨用', 7.4, ZHE, anchor='lm')
    txt(d, 522, 216, '艸·米·階·廟·弟·禮', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：艸名　禮，履也，所以事神致福也', 8.2, FADE)
    txt(d, 300, 356, '薺者，非齊之謂，乃艸名之謂也', 11.6, INK)
    caption(d, 690, 46, '集韻卷五　薺第十一')
    seal(d, 688, 322)


def sc_076(d):
    txt(d, 300, 24, '集韻卷五　上聲上　蠏第十二（下買切·獨用）　二十四户　一百一十五字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [18,14,12,10,7,6,6,6,5,5,4,4,3,2,2,2,2,1,1,1,1,1,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 118 + c * 60, 96 + r * 44
        rad = 3.4 + (n / 18.0) * 11.6
        circ(d, cx, cy, rad, 0.95 if n >= 6 else 0.7, ZHE if n >= 12 else INK)
        if n >= 12:
            txt(d, cx, cy + 1, str(n), 5.6, ZHE)
    txt(d, 291, 300, '二十四圓　六列四行　蠏为最大', 7.2, FADE)
    txt(d, 522, 90, '户　二十四', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　一百一十五', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '蠏　十八', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '罷　十四', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '矖　十二', 8.4, INK, anchor='lm')
    txt(d, 522, 194, '上聲之十二　字少户碎', 7.4, ZHE, anchor='lm')
    txt(d, 522, 216, '鉗·足·橫·網·貝', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：二敖八足旁行　非蛇鮮之穴無所庇', 8.0, FADE)
    txt(d, 300, 356, '蠏者，非蟲之謂，乃二敖八足之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷五　蠏第十二')
    seal(d, 688, 322)


def sc_077(d):
    txt(d, 300, 24, '集韻卷五　上聲上　駭第十三（下楷切·獨用）　十一户　三十七字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [8,7,4,4,3,3,2,2,1,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 4)
        cx, cy = 150 + c * 96, 108 + r * 58
        rad = 4.0 + (n / 8.0) * 13.0
        circ(d, cx, cy, rad, 1.0 if n >= 4 else 0.75, ZHE if n >= 7 else INK)
        if n >= 7:
            txt(d, cx, cy + 1, str(n), 6.0, ZHE)
    txt(d, 291, 300, '十一圓　四列三行　鍇为最大', 7.2, FADE)
    txt(d, 522, 90, '户　十一', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　三十七', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '鍇　八', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '駭　七', 8.4, INK, anchor='lm')
    txt(d, 522, 174, '上聲之十三　字之最寡者', 7.4, ZHE, anchor='lm')
    txt(d, 522, 196, '馬·鐵·鼓·竹器', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：驚也　駴，疾雷擊鼓曰駴', 8.2, FADE)
    txt(d, 300, 356, '駭者，非驚之謂，乃馬驚之謂也', 11.6, INK)
    caption(d, 690, 46, '集韻卷五　駭第十三')
    seal(d, 688, 322)


def sc_078(d):
    txt(d, 300, 24, '集韻卷五　上聲上　賄第十四（虎猥切·獨用）　二十三户　二百四十九字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [40,29,20,18,16,15,15,14,12,10,10,9,9,9,5,5,4,4,1,1,1,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 118 + c * 60, 96 + r * 44
        rad = 3.2 + (n / 40.0) * 12.4
        circ(d, cx, cy, rad, 0.95 if n >= 8 else 0.7, ZHE if n >= 18 else INK)
        if n >= 20:
            txt(d, cx, cy + 1, str(n), 5.6, ZHE)
    txt(d, 291, 300, '二十三圓　六列四行　磊为最大', 7.2, FADE)
    txt(d, 522, 90, '户　二十三', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　二百四十九', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '磊　四十', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '瘣　二十九', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '猥　二十', 8.4, INK, anchor='lm')
    txt(d, 522, 194, '上聲之十四　字多不祥', 7.4, ZHE, anchor='lm')
    txt(d, 522, 216, '財·石·犬·矛·股·飢', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：財也　辠，秦以辠似皇字改為罪', 8.0, FADE)
    txt(d, 300, 356, '賄者，非貨之謂，乃財之為禮者之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷五　賄第十四')
    seal(d, 688, 322)


def sc_079(d):
    txt(d, 300, 24, '集韻卷五　上聲上　海第十五（許亥切·獨用）　二十二户　一百六十字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [20,16,15,14,14,13,12,10,8,8,5,4,4,4,4,3,1,1,1,1,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 118 + c * 60, 96 + r * 44
        rad = 3.4 + (n / 20.0) * 12.4
        circ(d, cx, cy, rad, 0.95 if n >= 8 else 0.7, ZHE if n >= 14 else INK)
        if n >= 15:
            txt(d, cx, cy + 1, str(n), 5.8, ZHE)
    txt(d, 291, 300, '二十二圓　六列四行　待为最大', 7.2, FADE)
    txt(d, 522, 90, '户　二十二', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　一百六十', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '待　二十', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '欸　十六', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '愷　十五', 8.4, INK, anchor='lm')
    txt(d, 522, 194, '上聲之十五　多政事之字', 7.4, ZHE, anchor='lm')
    txt(d, 522, 216, '海·醬·禾·竹·弓·風', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：天池也　以納百川者', 8.4, FADE)
    txt(d, 300, 356, '海者，非水之謂，乃納百川之謂也', 11.6, INK)
    caption(d, 690, 46, '集韻卷五　海第十五')
    seal(d, 688, 322)


def sc_080(d):
    txt(d, 300, 24, '集韻卷五　上聲上　軫第十六（止忍切·獨用）　五户　六十九字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [39,12,11,6,1]
    pos = [(166, 140), (286, 140), (404, 140), (236, 238), (354, 238)]
    for n, (cx, cy) in zip(ns, pos):
        rad = 5.0 + (n / 39.0) * 16.0
        circ(d, cx, cy, rad, 1.2 if n >= 11 else 0.8, ZHE if n >= 11 else INK)
        if n >= 6:
            txt(d, cx, cy + 1, str(n), 6.2, ZHE)
    txt(d, 291, 300, '五圓　户之最寡　軫一户三十九', 7.2, FADE)
    txt(d, 522, 90, '户　五', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　六十九', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '軫　三十九', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '腎　十二', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '矤　十一', 8.4, INK, anchor='lm')
    txt(d, 522, 194, '上聲之十六　并户不并字', 7.4, ZHE, anchor='lm')
    txt(d, 522, 216, '車·腎·矢·忍·繼', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：車後横木　忍，能也', 8.2, FADE)
    txt(d, 300, 356, '軫者，非車之謂，乃車後横木之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷五　軫第十六')
    seal(d, 688, 322)


def sc_081(d):
    txt(d, 300, 24, '集韻卷五　上聲上　準第十七（主尹切·獨用）　四十二户　三百一十五字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [31,20,20,19,19,16,16,13,10,9,9,9,9,8,7,6,6,5,4,4,4,4,4,4,3,3,3,2,2,2,2,2,2,1,1,1,1,1,1,1,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 7)
        cx, cy = 112 + c * 52, 84 + r * 38
        rad = 2.6 + (n / 31.0) * 9.4
        circ(d, cx, cy, rad, 0.9 if n >= 6 else 0.65, ZHE if n >= 16 else INK)
        if n >= 16:
            txt(d, cx, cy + 1, str(n), 5.2, ZHE)
    txt(d, 291, 300, '四十二圓　七列六行　愍为最大', 7.2, FADE)
    txt(d, 522, 90, '户　四十二', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　三百一十五', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '愍　三十一', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '蠢·窘·引　二十', 8.2, INK, anchor='lm')
    txt(d, 522, 170, '筍·嶙　十九', 8.2, INK, anchor='lm')
    txt(d, 522, 194, '上聲之十七　承軫之并', 7.4, ZHE, anchor='lm')
    txt(d, 522, 216, '水·蟲·竹·山·弓·牝', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：平也　俗作准非是', 8.2, FADE)
    txt(d, 300, 356, '準者，非平之謂，乃水之平之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷五　準第十七')
    seal(d, 688, 322)


def sc_082(d):
    txt(d, 300, 24, '集韻卷五　上聲上　吻第十八（武粉切·獨用）　四户　四十字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    for n, (cx, cy) in zip([19,13,6,2], [(200,140),(340,140),(200,242),(340,242)]):
        rad = 6.0 + (n / 19.0) * 14.0
        circ(d, cx, cy, rad, 1.2 if n >= 6 else 0.8, ZHE if n >= 13 else INK)
        txt(d, cx, cy + 1, str(n), 6.4, ZHE if n >= 13 else INK)
    txt(d, 291, 300, '四圓　户之最少　吻一户十九', 7.2, FADE)
    txt(d, 522, 90, '户　四', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　四十', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '吻　十九', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '憤　十三', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '粉　六　忿　二', 8.2, INK, anchor='lm')
    txt(d, 522, 194, '上聲之十八　户之最少', 7.4, ZHE, anchor='lm')
    txt(d, 522, 216, '唇·怒·粉·魚', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：口邊也　憤，懣也　粉，傅面者也', 7.8, FADE)
    txt(d, 300, 356, '吻者，非口之謂，乃口邊之謂也', 11.6, INK)
    caption(d, 690, 46, '集韻卷五　吻第十八')
    seal(d, 688, 322)


def sc_083(d):
    txt(d, 300, 24, '集韻卷五　上聲上　隱第十九（倚謹切·獨用）　十二户　一百一十二字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [24,23,18,11,9,6,6,6,3,3,2,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 4)
        cx, cy = 150 + c * 96, 108 + r * 58
        rad = 4.0 + (n / 24.0) * 13.4
        circ(d, cx, cy, rad, 1.05 if n >= 6 else 0.75, ZHE if n >= 18 else INK)
        if n >= 18:
            txt(d, cx, cy + 1, str(n), 6.0, ZHE)
    txt(d, 291, 300, '十二圓　四列三行　隱为最大', 7.2, FADE)
    txt(d, 522, 90, '户　十二', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　一百一十二', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '隱　二十四', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '謹　二十三', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '惲　十八', 8.4, INK, anchor='lm')
    txt(d, 522, 194, '上聲之十九　多持身之字', 7.4, ZHE, anchor='lm')
    txt(d, 522, 216, '蔽·慎·齒·蚓·近', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：蔽也，一曰安也　齓：男八歲女七歲', 7.8, FADE)
    txt(d, 300, 356, '隱者，非藏之謂，乃蔽之謂也', 11.6, INK)
    caption(d, 690, 46, '集韻卷五　隱第十九')
    seal(d, 688, 322)


def sc_084(d):
    txt(d, 300, 24, '集韻卷五　上聲上　阮第二十（五逺切·獨用）　二十二户　二百三十字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [34,22,20,20,20,14,14,14,12,11,10,9,8,7,4,3,3,1,1,1,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 118 + c * 60, 96 + r * 44
        rad = 3.0 + (n / 34.0) * 12.6
        circ(d, cx, cy, rad, 0.95 if n >= 8 else 0.7, ZHE if n >= 20 else INK)
        if n >= 20:
            txt(d, cx, cy + 1, str(n), 5.4, ZHE)
    txt(d, 291, 300, '二十二圓　六列四行　宛为最大', 7.2, FADE)
    txt(d, 522, 90, '户　二十二', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　二百三十', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '宛　三十四', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '匽　二十二', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '咺·湕·晚　二十', 8.0, INK, anchor='lm')
    txt(d, 522, 194, '上聲之二十　多覆與卷', 7.4, ZHE, anchor='lm')
    txt(d, 522, 216, '關·草·車·冠·旗·飯', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：代郡五阮開也　宛，屈艸自覆也', 8.0, FADE)
    txt(d, 300, 356, '阮者，非姓之謂，乃五阮之關之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷五　阮第二十')
    seal(d, 688, 322)


def sc_085(d):
    txt(d, 300, 24, '集韻卷五　上聲上　混第二十一（戸袞切·獨用）　十九户　二百二十一字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [40,36,25,24,14,10,9,9,8,8,8,6,6,5,3,3,3,2,2]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 132 + c * 76, 96 + r * 38
        rad = 3.0 + (n / 40.0) * 12.4
        circ(d, cx, cy, rad, 1.05 if n >= 6 else 0.75, ZHE if n >= 24 else INK)
        if n >= 24:
            txt(d, cx, cy + 1, str(n), 5.8, ZHE)
    txt(d, 291, 300, '十九圓　五列四行　混为最大', 7.2, FADE)
    txt(d, 522, 90, '户　十九', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　二百二十一', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '混　四十', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '衮　三十六', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '梱·囤　二十五/二十四', 7.8, INK, anchor='lm')
    txt(d, 522, 194, '上聲之二十一　多門與器', 7.4, ZHE, anchor='lm')
    txt(d, 522, 216, '水·龍衣·門橛·囤·犬·魚', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：豐流也，一曰雜流　衮，卷龍繡於下幅', 7.6, FADE)
    txt(d, 300, 356, '混者，非雜之謂，乃豐流之謂也', 11.6, INK)
    caption(d, 690, 46, '集韻卷五　混第二十一')
    seal(d, 688, 322)


def sc_086(d):
    txt(d, 300, 24, '集韻卷五　上聲上　很第二十二（下懇切·獨用）　五户　十八字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    pos = [(210, 140), (350, 140), (210, 240), (350, 240)]
    for n, (cx, cy) in zip([8,5,3],[(210,140),(350,140),(210,240)]):
        rad = 6.4 + (n / 8.0) * 13.0
        circ(d, cx, cy, rad, 1.1, ZHE if n >= 5 else INK)
        txt(d, cx, cy + 1, str(n), 6.2, ZHE)
    for cx, cy in [(350, 240), (290, 178)]:
        circ(d, cx, cy, 4.6, 0.8, INK)
    txt(d, 291, 300, '五圓　三列二行　字之最少　恳一户八', 7.2, FADE)
    txt(d, 522, 90, '户　五', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　十八', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '懇　八', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '很　五', 8.4, INK, anchor='lm')
    txt(d, 522, 174, '上聲之二十二　字之最少', 7.2, ZHE, anchor='lm')
    txt(d, 522, 196, '聽·誠·頰·草·驚', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：不聽从也，一曰行難也　懇，誠也', 7.8, FADE)
    txt(d, 300, 356, '很者，非狠之謂，乃不聽從之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷五　很第二十二')
    seal(d, 688, 322)


def sc_087(d):
    txt(d, 300, 24, '集韻卷五　上聲上　旱第二十三（下罕切·獨用）　四户　五十三字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    for n, (cx, cy) in zip([21,16,13,3], [(200,140),(340,140),(200,242),(340,242)]):
        rad = 6.0 + (n / 21.0) * 14.6
        circ(d, cx, cy, rad, 1.2 if n >= 13 else 0.8, ZHE if n >= 13 else INK)
        txt(d, cx, cy + 1, str(n), 6.4, ZHE if n >= 13 else INK)
    txt(d, 291, 300, '四圓　二列二行　笴为最大　四户四义', 7.2, FADE)
    txt(d, 522, 90, '户　四', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　五十三', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '笴　二十一', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '䍐　十六', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '旱　十三　侃　三', 8.2, INK, anchor='lm')
    txt(d, 522, 194, '上聲之二十三　四户四義', 7.4, ZHE, anchor='lm')
    txt(d, 522, 216, '雨·網·箭·侃侃', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：不雨也　悍，性急也，通作旱', 8.0, FADE)
    txt(d, 300, 356, '旱者，非乾之謂，乃不雨之謂也', 11.6, INK)
    caption(d, 690, 46, '集韻卷五　旱第二十三')
    seal(d, 688, 322)


def sc_088(d):
    txt(d, 300, 24, '集韻卷五　上聲上　緩第二十四（戸管切·獨用）　三十户　二百八十八字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [31,23,22,20,19,17,15,14,13,11,11,11,9,9,9,8,8,7,5,4,4,4,2,2,2,2,2,2,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 6)
        cx, cy = 118 + c * 60, 88 + r * 36
        rad = 2.8 + (n / 31.0) * 10.4
        circ(d, cx, cy, rad, 0.95 if n >= 8 else 0.7, ZHE if n >= 19 else INK)
        if n >= 22:
            txt(d, cx, cy + 1, str(n), 5.6, ZHE)
    txt(d, 291, 300, '三十圓　六列五行　緩为最大', 7.2, FADE)
    txt(d, 522, 90, '户　三十', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　二百八十八', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '緩　三十一', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '但　二十三', 8.4, INK, anchor='lm')
    txt(d, 522, 170, '亶　二十二', 8.4, INK, anchor='lm')
    txt(d, 522, 194, '上聲之二十四　多器物與食', 7.2, ZHE, anchor='lm')
    txt(d, 522, 216, '絲·盂·管·卵·暖·餅', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：舒也　短，以矢為正', 8.2, FADE)
    txt(d, 300, 356, '緩者，非慢之謂，乃舒之謂也', 11.6, INK)
    caption(d, 690, 46, '集韻卷五　緩第二十四')
    seal(d, 688, 322)


def sc_089(d):
    txt(d, 300, 24, '集韻卷五　上聲上　潸第二十五（數版切·獨用）　十五户　八十字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [19,8,8,8,7,6,5,5,3,3,2,2,2,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 132 + c * 76, 108 + r * 52
        rad = 3.6 + (n / 19.0) * 11.0
        circ(d, cx, cy, rad, 1.0 if n >= 5 else 0.75, ZHE if n >= 8 else INK)
        if n >= 8:
            txt(d, cx, cy + 1, str(n), 5.8, ZHE)
    txt(d, 291, 300, '十五圓　五列三行　睅为最大　字少户碎', 7.2, FADE)
    txt(d, 522, 90, '户　十五', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　八十', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '睅　十九', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '赧·版·阪　八', 8.4, INK, anchor='lm')
    txt(d, 522, 174, '上聲之二十五　字少户碎', 7.4, ZHE, anchor='lm')
    txt(d, 522, 196, '淚·目·慚·版·齒', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：淚下貌　赧，面慚赤也', 8.2, FADE)
    txt(d, 300, 356, '潸者，非水之謂，乃淚下之謂也', 11.6, INK)
    caption(d, 690, 46, '集韻卷五　潸第二十五')
    seal(d, 688, 322)


def sc_090(d):
    txt(d, 300, 24, '集韻卷五　上聲上　産第二十六（所簡切·獨用）　十三户　九十二字', 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    ns = [18,13,13,12,11,8,6,3,2,2,2,1,1]
    for i, n in enumerate(ns):
        r, c = divmod(i, 5)
        cx, cy = 132 + c * 76, 108 + r * 52
        rad = 3.6 + (n / 18.0) * 11.0
        circ(d, cx, cy, rad, 1.0 if n >= 6 else 0.72, ZHE if n >= 12 else INK)
        if n >= 12:
            txt(d, cx, cy + 1, str(n), 5.8, ZHE)
    txt(d, 291, 300, '十三圓　五列三行　棧为最大　卷五至此盡', 7.2, FADE)
    txt(d, 522, 90, '户　十三', 10.0, ZHE, anchor='lm')
    txt(d, 522, 112, '字　九十二', 8.6, INK, anchor='lm')
    txt(d, 522, 134, '棧　十八', 8.4, INK, anchor='lm')
    txt(d, 522, 152, '剗·簡　十三', 8.4, INK, anchor='lm')
    txt(d, 522, 174, '上聲之二十六　卷五之末', 7.4, ZHE, anchor='lm')
    txt(d, 522, 196, '生·剪·棧·限·目', 7.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：生也　限，說文阻也', 8.2, FADE)
    txt(d, 300, 356, '産者，非財之謂，乃生之謂也', 11.6, INK)
    caption(d, 690, 46, '集韻卷五　産第二十六')
    seal(d, 688, 322)


def dz(d, head, ns, cols, cx0, cy0, dx, dy, rmax, big=None, lab=0.25, floor=3.2):
    txt(d, 300, 24, head, 8.4, FADE)
    box(d, 92, 62, 486, 282, w=1.4)
    mx = max(ns)
    for i, n in enumerate(ns):
        r, c = divmod(i, cols)
        cx, cy = cx0 + c * dx, cy0 + r * dy
        rad = max(floor, 3.2 + (n / float(mx)) * rmax)
        tone = ZHE if n >= mx * 0.55 else INK
        circ(d, cx, cy, rad, 1.0 if n >= mx * 0.2 else 0.72, tone)
        if n >= mx * lab:
            txt(d, cx, cy + 1, str(n), 5.6 if n >= mx * 0.25 else 4.8, tone)


def sc_091(d):
    dz(d, '集韻卷六　上聲下　銑第二十七（穌典切·獨用）　二十二户　二百六十一字',
       [36,28,25,21,19,16,16,16,15,15,14,10,8,7,5,2,2,2,1,1,1,1], 6, 118, 86, 60, 40, 10.6)
    txt(d, 291, 300, '二十二圓　六列四行　腆为最大', 7.2, FADE)
    txt(d, 520, 90, '户　二十二', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二百六十一', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '腆　三十六', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '泫　二十八', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '卷六之首　五處首字脫', 7.2, ZHE, anchor='lm')
    txt(d, 520, 196, '金·山·蠶·蟲', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：金之澤者　一曰鐘兩角謂之銑', 8.2, FADE)
    txt(d, 300, 356, '銑者，非金之謂，乃金之澤者之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷六　銑第二十七')
    seal(d, 688, 322)


def sc_092(d):
    dz(d, '集韻卷六　上聲下　獮第二十八（息淺切·獨用）　五十六户　五百七十三字',
       [38,32,27,27,25,25,22,20,17,16,16,16,15,15,14,13,13,12,12,12,12,11,11,11,10,10,9,9,9,8,7,7,7,7,6,6,5,5,4,4,4,3,3,3,2,2,2,1,1,1,1,1,1,1,1,1],
       8, 114, 86, 49, 30, 8.0)
    txt(d, 291, 300, '五十六圓　八列七行　耎为最大　户碎字豐', 7.2, FADE)
    txt(d, 520, 90, '户　五十六', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　五百七十三', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '耎　三十八', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '蹇　三十二', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '户均十字　一字户九', 7.2, ZHE, anchor='lm')
    txt(d, 520, 196, '秋田·足·羽·絲·車', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：秋田也　春蒐夏苗秋獮冬狩', 8.2, FADE)
    txt(d, 300, 356, '獮者，非獵之謂，乃秋田之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷六　獮第二十八')
    seal(d, 688, 322)


def sc_093(d):
    dz(d, '集韻卷六　上聲下　篠第二十九（先了切·獨用）　十四户　一百九十四字',
       [32,29,26,23,18,15,12,11,10,8,4,4,1,1], 5, 132, 108, 76, 52, 11.0)
    txt(d, 291, 300, '十四圓　五列三行　杳为最大', 7.2, FADE)
    txt(d, 520, 90, '户　十四', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　一百九十四', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '杳　三十二', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '了　二十九', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '户寡而字不寡', 7.2, ZHE, anchor='lm')
    txt(d, 520, 196, '小竹·冥·月·深', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：箭屬小竹也　杳，日在木下', 8.2, FADE)
    txt(d, 300, 356, '篠者，非竹之謂，乃箭屬小竹之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷六　篠第二十九')
    seal(d, 688, 322)


def sc_094(d):
    dz(d, '集韻卷六　上聲下　小第三十（思兆切·獨用）　二十六户　二百四十六字',
       [23,22,22,22,18,16,16,13,13,12,10,10,10,9,8,7,5,4,4,3,3,3,2,1,1,1],
       6, 118, 84, 60, 39, 10.0)
    txt(d, 291, 300, '二十六圓　六列五行　溔为最大', 7.2, FADE)
    txt(d, 520, 90, '户　二十六', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二百四十六', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '溔　二十三', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '劋·趙·矯　二十二', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '韵名即字　小只四文', 7.2, ZHE, anchor='lm')
    txt(d, 520, 196, '大水·絕·趨·箭·帛', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：物之微也，从八，亅見而分之', 8.2, FADE)
    txt(d, 300, 356, '小者，非少之謂，乃物之微之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷六　小第三十')
    seal(d, 688, 322)


def sc_095(d):
    dz(d, '集韻卷六　上聲下　巧第三十一（苦絞切·獨用）　十五户　一百五十五字',
       [30,23,15,14,13,12,10,7,7,6,6,5,3,2,2], 5, 132, 108, 76, 52, 11.0)
    txt(d, 291, 300, '十五圓　五列三行　絞为最大　首户居第九', 7.2, FADE)
    txt(d, 520, 90, '户　十五', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　一百五十五', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '絞　三十', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '澩　二十三', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：技也　訓只二字', 7.2, ZHE, anchor='lm')
    txt(d, 520, 196, '技·繩·聲·手·火', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：技也　絞，縊也，一曰縛也', 8.2, FADE)
    txt(d, 300, 356, '巧者，非美之謂，乃技之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷六　巧第三十一')
    seal(d, 688, 322)


def sc_096(d):
    dz(d, '集韻卷六　上聲下　晧第三十二（下老切·獨用）　十九户　四百零八字',
       [100,40,33,30,27,26,23,22,19,19,19,12,10,8,5,5,4,4,4], 5, 132, 100, 76, 46, 9.0)
    txt(d, 291, 300, '十九圓　五列四行　草一百独占　單户未有逾百者', 7.2, FADE)
    txt(d, 520, 90, '户　十九', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　四百零八', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '草　一百', 8.2, ZHE, anchor='lm')
    txt(d, 520, 152, '晧　四十', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '一韵之半，尽在一草', 7.2, ZHE, anchor='lm')
    txt(d, 520, 196, '草·日·頭·老·道', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：日出貌　草，百芔也', 8.2, FADE)
    txt(d, 300, 356, '晧者，非白之謂，乃日出之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷六　晧第三十二')
    seal(d, 688, 322)


def sc_097(d):
    dz(d, '集韻卷六　上聲下　哿第三十三（賈我切·獨用）　十三户　一百一十一字',
       [18,12,12,10,10,10,8,8,6,6,5,4,2], 5, 132, 108, 76, 52, 10.6)
    txt(d, 291, 300, '十三圓　五列三行　砢为最大　訓只二字', 7.2, FADE)
    txt(d, 520, 90, '户　十三', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　一百一十一', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '砢　十八', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '閜·娜　十二', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：可也　引詩哿矣富人', 7.2, ZHE, anchor='lm')
    txt(d, 520, 196, '可·門·玉·荷·我', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：可也　閜，門傾也', 8.2, FADE)
    txt(d, 300, 356, '哿者，非美之謂，乃可之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷六　哿第三十三')
    seal(d, 688, 322)


def sc_098(d):
    dz(d, '集韻卷六　上聲下　果第三十四（古火切·獨用）　二十户　二百一十六字',
       [32,23,22,22,20,19,11,11,8,8,8,8,6,5,3,2,2,2,1,1], 5, 132, 100, 76, 46, 11.0)
    txt(d, 291, 300, '二十圓　五列四行　朶为最大', 7.2, FADE)
    txt(d, 520, 90, '户　二十', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二百一十六', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '朶　三十二', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '裸　二十三', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：木實也，象果形在木上', 7.0, ZHE, anchor='lm')
    txt(d, 520, 196, '木實·裸·安·惰·坐', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：木實也　朶，樹木垂朶朶也', 8.2, FADE)
    txt(d, 300, 356, '果者，非實之謂，乃木實之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷六　果第三十四')
    seal(d, 688, 322)


def sc_099(d):
    dz(d, '集韻卷六　上聲下　馬第三十五（母下切·獨用）　四十一户　二百五十五字',
       [23,17,16,15,12,11,11,10,10,9,9,7,7,7,6,6,6,5,5,5,4,4,4,3,3,3,2,2,2,2,2,2,1,1,1,1,1,1,1,1,1],
       7, 116, 88, 56, 34, 7.6)
    txt(d, 291, 300, '四十一圓　七列六行　踝为最大', 7.2, FADE)
    txt(d, 520, 90, '户　四十一', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二百五十五', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '踝　二十三', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '䱹　十七', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：怒也，武也', 7.4, ZHE, anchor='lm')
    txt(d, 520, 196, '馬·踝·魚·寡·野', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：怒也武也，象馬頭髦尾四足', 8.2, FADE)
    txt(d, 300, 356, '馬者，非畜之謂，乃怒也武也之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷六　馬第三十五')
    seal(d, 688, 322)


def sc_100(d):
    dz(d, '集韻卷六　上聲下　養第三十六（以兩切·獨用）　三十一户　二百八十四字',
       [21,19,19,17,15,15,15,15,13,12,11,10,10,9,8,8,7,7,6,6,5,5,4,4,3,3,2,2,2,1,1],
       6, 118, 84, 60, 38, 9.0)
    txt(d, 291, 300, '三十一圓　六列六行　网为最大　首户非韵名', 7.2, FADE)
    txt(d, 520, 90, '户　三十一', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二百八十四', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '网　二十一', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '鞅·壤　十九', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '百課之數　二十卷二百六韵', 7.2, ZHE, anchor='lm')
    txt(d, 520, 196, '育·网·土·明·兩', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：供養也，一曰育也', 8.2, FADE)
    txt(d, 300, 356, '養者，非食之謂，乃育之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷六　養第三十六')
    seal(d, 688, 322)


def sc_101(d):
    dz(d, '集韻卷六　上聲下　蕩第三十七（待朗切·獨用）　二十二户　二百二十九字',
       [27,21,21,19,19,17,14,12,12,11,10,8,8,5,4,3,3,2,2,2,1,1], 6, 118, 86, 60, 40, 10.2)
    txt(d, 291, 300, '二十二圓　六列四行　蕩为最大　明暗同量', 7.2, FADE)
    txt(d, 520, 90, '户　二十二', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二百二十九', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '蕩　二十七', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '曭·朖　二十一', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '一晦一明，同數相抵', 7.2, ZHE, anchor='lm')
    txt(d, 520, 196, '水·日·廣·黨', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：水出河內蕩陰　一曰大也放也', 8.0, FADE)
    txt(d, 300, 356, '蕩者，非放之謂，乃水之大之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷六　蕩第三十七')
    seal(d, 688, 322)


def sc_102(d):
    dz(d, '集韻卷六　上聲下　梗第三十八（古杏切·獨用）　二十八户　一百八十三字',
       [21,19,17,16,13,12,12,8,7,6,6,6,5,5,4,4,3,3,3,2,2,2,2,1,1,1,1,1], 6, 118, 90, 60, 42, 9.6)
    txt(d, 291, 300, '二十八圓　六列五行　省为最大，大于韵名之梗', 7.2, FADE)
    txt(d, 520, 90, '户　二十八', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　一百八十三', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '省　二十一', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '梗　十九', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '一韵兩「景」，一光一影', 7.2, ZHE, anchor='lm')
    txt(d, 520, 196, '木·視·光·影·猛', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：山枌榆，束莢可為蕪夷', 8.2, FADE)
    txt(d, 300, 356, '梗者，非塞之謂，乃山枌榆之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷六　梗第三十八')
    seal(d, 688, 322)


def sc_103(d):
    dz(d, '集韻卷六　上聲下　耿第三十九（古幸切·獨用）　六户　三十二字',
       [7,6,6,5,4,4], 3, 196, 120, 88, 66, 12.0)
    txt(d, 291, 300, '六圓　三列二行　幸为最大　户數之最少', 7.2, FADE)
    txt(d, 520, 90, '户　六', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　三十二', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '幸　七', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '黽·並　六', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '全書户數之最少者', 7.2, ZHE, anchor='lm')
    txt(d, 520, 196, '耳·幸·蛙·並', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：耳箸頰也　杜林說光也', 8.2, FADE)
    txt(d, 300, 356, '耿者，非光之謂，乃耳箸頰之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷六　耿第三十九')
    seal(d, 688, 322)


def sc_104(d):
    dz(d, '集韻卷六　上聲下　靜第四十（疾郢切·獨用）　二十一户　一百二十七字',
       [19,16,14,11,11,8,8,8,5,5,5,3,3,2,2,2,1,1,1,1,1], 7, 116, 100, 56, 60, 11.0)
    txt(d, 291, 300, '二十一圓　七列三行　靜为最大', 7.2, FADE)
    txt(d, 520, 90, '户　二十一', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　一百二十七', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '靜　十九', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '餅　十六', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：審也，一曰謀也', 7.2, ZHE, anchor='lm')
    txt(d, 520, 196, '審·餅·通·察·頸', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：審也　郢，故楚都', 8.2, FADE)
    txt(d, 300, 356, '靜者，非安之謂，乃審之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷六　靜第四十')
    seal(d, 688, 322)


def sc_105(d):
    dz(d, '集韻卷六　上聲下　迥第四十一（户茗切·獨用）　二十二户　二百一十六字',
       [26,24,23,17,17,17,14,13,10,10,8,7,6,5,4,4,3,3,2,1,1,1], 6, 118, 86, 60, 40, 10.6)
    txt(d, 291, 300, '二十二圓　六列四行　壬为最大　首户非韻名', 7.2, FADE)
    txt(d, 520, 90, '户　二十二', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二百一十六', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '壬　二十六', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '頂　二十四', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：遠也　茗，荼晚取者', 7.2, ZHE, anchor='lm')
    txt(d, 520, 196, '遠·頂·挺·光·茶', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：遠也　天干之壬，訓為善', 8.2, FADE)
    txt(d, 300, 356, '迥者，非行之謂，乃境之遠之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷六　迥第四十一')
    seal(d, 688, 322)


def sc_106(d):
    dz(d, '集韻卷六　上聲下　拯第四十二（舊說無切語·音蒸之上聲）　九户　二十二字',
       [9,4,2,2,1,1,1,1,1], 4, 172, 130, 86, 64, 12.0)
    txt(d, 291, 300, '九圓　四列三行　拯为最大　二百六韵唯一無切語', 7.0, FADE)
    txt(d, 520, 90, '户　九', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二十二', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '拯　九', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '庱　四', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '音蒸之上聲　二百六韵獨此', 7.0, ZHE, anchor='lm')
    txt(d, 520, 196, '舉·亭·死·耳·齒', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：上舉也　引易[ ]馬壯', 8.2, FADE)
    txt(d, 300, 356, '拯者，非救之謂，乃上舉之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷六　拯第四十二')
    seal(d, 688, 322)


def sc_107(d):
    dz(d, '集韻卷六　上聲下　等第四十三（得肯切·獨用）　十一户　二十二字',
       [4,4,3,3,2,2,1,1,1,1,1], 4, 172, 130, 86, 64, 11.0)
    txt(d, 291, 300, '十一圓　四列三行　韻名之等只二文', 7.2, FADE)
    txt(d, 520, 90, '户　十一', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二十二', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '倗·能　四', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '等　二', 8.2, ZHE, anchor='lm')
    txt(d, 520, 174, '說文：齊簡也　從竹從寺', 7.2, ZHE, anchor='lm')
    txt(d, 520, 196, '齊·能·肯·瞢', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：齊簡也，寺官曹之等平也', 8.2, FADE)
    txt(d, 300, 356, '等者，非級之謂，乃齊簡之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷六　等第四十三')
    seal(d, 688, 322)


def sc_108(d):
    dz(d, '集韻卷六　上聲下　有第四十四（云九切·獨用）　三十户　三百三十九字',
       [36,32,30,22,22,20,19,19,15,11,10,10,9,9,8,8,7,7,6,6,6,6,6,4,4,3,2,1,0,0],
       6, 118, 84, 60, 40, 11.0)
    txt(d, 291, 300, '三十圓　六列五行　酉为最大　一韵之富在釀', 7.2, FADE)
    txt(d, 520, 90, '户　三十', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　三百三十九', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '酉　三十六', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '桺　三十二', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：不宜有也，引春秋有蝕之', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '酒·婦·缶·臼·丑', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：不宜有也　酉，八月黍成可為酒', 7.8, FADE)
    txt(d, 300, 356, '有者，非無之對，乃不宜有之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷六　有第四十四')
    seal(d, 688, 322)



def sc_109(d):
    dz(d, '集韻卷六　上聲下　厚第四十五（很口切·獨用）　二十一户　二百六十三字',
       [30,30,21,18,17,16,16,15,14,12,11,11,11,10,9,9,5,4,2,1,1],
       7, 110, 88, 52, 60, 11.0)
    txt(d, 291, 300, '二十一圓　七列三行　母與叟並為最大', 7.2, FADE)
    txt(d, 520, 90, '户　二十一', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二百六十三', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '母　三十', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '叟　三十', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：丘陵之厚也，从𨸏从厂', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '母·老·口·斗', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：丘陵之厚也　从皁从厂　隸作厚　古作垕', 7.8, FADE)
    txt(d, 300, 356, '厚者，非薄之對，乃丘陵之厚之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷六　厚第四十五')
    seal(d, 688, 322)


def sc_110(d):
    dz(d, '集韻卷六　上聲下　黝第四十六（於糾切·獨用）　四户　二十八字',
       [18,7,2,1], 2, 200, 100, 90, 90, 14.0)
    txt(d, 291, 300, '四圓　二列二行　黝十八特出　户數之最少', 7.2, FADE)
    txt(d, 520, 90, '户　四', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二十八', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '黝　十八', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '糾　七', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：微青黑色，或作幽', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '色·繩·龍·身', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：微青黑色　或作幽　文十八', 7.8, FADE)
    txt(d, 300, 356, '黝者，非黑之謂，乃微青黑之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷六　黝第四十六')
    seal(d, 688, 322)


def sc_111(d):
    dz(d, '集韻卷六　上聲下　寢第四十七（七稔切·獨用）　二十九户　二百三十四字',
       [29,20,20,19,11,11,11,11,10,10,10,9,9,9,7,5,5,4,4,4,3,3,3,2,1,1,1,1,1],
       6, 120, 84, 60, 46, 10.0)
    txt(d, 291, 300, '二十九圓　六列五行　審为最大　一韵之首在審', 7.2, FADE)
    txt(d, 520, 90, '户　二十九', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二百三十四', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '審　二十九', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '寢·飪　各二十', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：卧也，从宀', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '食·藏·寒·枕', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：卧也　从宀　審，悉也', 7.8, FADE)
    txt(d, 300, 356, '寢者，非室之謂，乃臥之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷六　寢第四十七')
    seal(d, 688, 322)


def sc_112(d):
    dz(d, '集韻卷六　上聲下　感第四十八（古禫切·獨用）　十八户　二百六十七字',
       [34,32,31,21,19,19,19,15,14,13,10,10,9,8,7,4,1,1],
       5, 140, 90, 66, 52, 11.0)
    txt(d, 291, 300, '十八圓　五列四行　頷为最大', 7.2, FADE)
    txt(d, 520, 90, '户　十八', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二百六十七', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '頷　三十四', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '禫　三十二', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：動人心也', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '坎·饉·低·服', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：動人心也　从心咸聲', 7.8, FADE)
    txt(d, 300, 356, '感者，非覺之謂，乃動人心之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷六　感第四十八')
    seal(d, 688, 322)


def sc_113(d):
    dz(d, '集韻卷六　上聲下　敢第四十九（古覽切·獨用）　十二户　七十三字',
       [20,11,10,9,8,4,3,2,2,2,1,1], 4, 150, 100, 80, 64, 12.0)
    txt(d, 291, 300, '十二圓　四列三行　啖为最大', 7.2, FADE)
    txt(d, 520, 90, '户　十二', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　七十三', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '啖　二十', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '膽　十一', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：進也，从爪又古聲', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '食·膽·觀·喊', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：進也　从爪又古聲　隸作敢', 7.8, FADE)
    txt(d, 300, 356, '敢者，非勇之謂，乃進之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷六　敢第四十九')
    seal(d, 688, 322)


def sc_114(d):
    dz(d, '集韻卷六　上聲下　琰第五十（以冉切·獨用）　二十一户　一百九十字',
       [37,25,18,16,15,15,13,11,6,4,4,4,4,3,3,3,2,2,2,1,0],
       7, 110, 88, 52, 60, 11.0)
    txt(d, 291, 300, '二十一圓　七列三行　奄为最大', 7.2, FADE)
    txt(d, 520, 90, '户　二十一', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　一百九十', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '奄　三十七', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '琰　二十五', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：璧上起美色', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '玉·覆·水·黑', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：璧上起美色　一曰圭之銳上者', 7.8, FADE)
    txt(d, 300, 356, '琰者，非玉之謂，乃璧上起美色之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷六　琰第五十')
    seal(d, 688, 322)



def sc_115(d):
    dz(d, '集韻卷六　上聲下　忝第五十一（他點切·獨用）　十二户　五十九字',
       [13,8,8,9,4,3,6,2,1,1,2,2], 4, 150, 100, 80, 64, 12.0)
    txt(d, 291, 300, '十二圓　四列三行　忝为最大', 7.2, FADE)
    txt(d, 520, 90, '户　十二', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　五十九', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '忝　十三', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '淰　九　點·簟　各八', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：辱也，从心天聲', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '辱·黑·缺·饑', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：辱也　古作㤁　文十三', 7.8, FADE)
    txt(d, 300, 356, '忝者，非愧之謂，乃辱之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷六　忝第五十一')
    seal(d, 688, 322)


def sc_116(d):
    dz(d, '集韻卷六　上聲下　儼第五十二（魚檢切·獨用）　六户　三十二字',
       [21,6,2,1,1,1], 3, 170, 100, 100, 78, 13.0)
    txt(d, 291, 300, '六圓　三列二行　儼二十一　餘五户共十一', 7.2, FADE)
    txt(d, 520, 90, '户　六', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　三十二', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '儼　二十一', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '貶　六', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：昂頭，一曰恭也', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '昂·崖·峻·覆', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：昂頭　一曰好皃　或作嚴', 7.8, FADE)
    txt(d, 300, 356, '儼者，非莊之謂，乃昂頭之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷六　儼第五十二')
    seal(d, 688, 322)


def sc_117(d):
    dz(d, '集韻卷六　上聲下　豏第五十三（下斬切·獨用）　十五户　九十二字',
       [10,3,13,11,11,11,2,2,10,3,5,3,6,1,1], 5, 140, 88, 66, 52, 10.5)
    txt(d, 291, 300, '十五圓　五列三行　槏为最大', 7.2, FADE)
    txt(d, 520, 90, '户　十五', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　九十二', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '槏　十三', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '減·黯·摻　各十一', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：豆半生也', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '半生·減·黑·取', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '豆半生也　博雅：塗也　文十', 7.8, FADE)
    txt(d, 300, 356, '豏者，非鹹之謂，乃豆半生之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷六　豏第五十三')
    seal(d, 688, 322)


def sc_118(d):
    dz(d, '集韻卷六　上聲下　檻第五十四（戶黤切·獨用）　八户　三十二字',
       [20,3,1,2,1,2,2,1], 4, 160, 100, 78, 64, 13.0)
    txt(d, 291, 300, '八圓　四列二行　檻二十　餘七户共十二', 7.2, FADE)
    txt(d, 520, 90, '户　八', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　三十二', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '檻　二十', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '闞　三', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：籠也，一曰圈', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '籠·艦·囚·犬', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：籠也　一曰圈　文二十', 7.8, FADE)
    txt(d, 300, 356, '檻者，非欄之謂，乃籠之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷六　檻第五十四')
    seal(d, 688, 322)


def sc_119(d):
    dz(d, '集韻卷六　上聲下　范第五十五（父錽切·獨用）　九户　二十五字',
       [8,2,1,2,3,5,2,1,1], 3, 170, 108, 100, 64, 13.0)
    txt(d, 291, 300, '九圓　三列三行　范为最大　上聲之末', 7.2, FADE)
    txt(d, 520, 90, '户　九', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二十五', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '范　八', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '錽　五', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：艸也，又姓', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '艸·法·口', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：艸也　又姓　笵，法也，从竹', 7.8, FADE)
    txt(d, 300, 356, '范者，非範之謂，乃艸之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷六　范第五十五')
    seal(d, 688, 322)



def sc_120(d):
    dz(d, '集韻卷七　去聲上　送第一（蘇弄切·獨用）　二十七户　二百一十三字',
       [21,20,16,15,14,13,13,12,12,9,8,8,8,5,5,5,4,4,3,3,3,3,3,2,2,1,1],
       7, 110, 82, 52, 44, 9.0)
    txt(d, 291, 300, '二十七圓　七列四行　洞为最大　去聲之首', 7.2, FADE)
    txt(d, 520, 90, '户　二十七', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二百一十三', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '洞　二十一', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '弄　二十', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：遣也　隸作送', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '遣·疾·病·夢', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：遣也　从辵　送者使之去', 7.8, FADE)
    txt(d, 300, 356, '送者，非贈之謂，乃遣之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　送第一')
    seal(d, 688, 322)


def sc_121(d):
    dz(d, '集韻卷七　去聲上　宋第二（蘇綜切·獨用）　七户　十六字',
       [4,3,2,2,2,2,1], 4, 160, 100, 78, 64, 13.0)
    txt(d, 291, 300, '七圓　四列二行　綜为最大　户數之最少', 7.2, FADE)
    txt(d, 520, 90, '户　七', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　十六', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '綜　四', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '宋　三', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：居也，木成室以居人', 6.6, ZHE, anchor='lm')
    txt(d, 520, 196, '居·機·紀·石', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：居也　一曰地名　亦姓', 7.8, FADE)
    txt(d, 300, 356, '宋者，非國之謂，乃居之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　宋第二')
    seal(d, 688, 322)


def sc_122(d):
    dz(d, '集韻卷七　去聲上　用第三（余頌切·獨用）　十九户　一百二字',
       [12,8,8,7,7,6,6,6,5,5,5,5,5,4,4,4,2,2,1], 5, 140, 88, 66, 52, 10.5)
    txt(d, 291, 300, '十九圓　五列四行　雍为最大', 7.2, FADE)
    txt(d, 520, 90, '户　十九', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　一百二', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '雍　十二', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '俸·頌　各八', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：可施行也，从卜从中', 6.6, ZHE, anchor='lm')
    txt(d, 520, 196, '施行·祿·頌·供', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：可施行也　从卜从中　衛宏說', 7.6, FADE)
    txt(d, 300, 356, '用者，非使之謂，乃可施行之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　用第三')
    seal(d, 688, 322)


def sc_123(d):
    dz(d, '集韻卷七　去聲上　絳第四（古巷切·獨用）　十三户　六十一字',
       [12,11,8,5,5,5,5,4,2,2,1,1,0], 5, 150, 96, 71, 56, 12.0)
    txt(d, 291, 300, '十三圓　五列三行　巷为最大', 7.2, FADE)
    txt(d, 520, 90, '户　十三', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　六十一', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '巷　十二', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '絳　十一', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：大赤也', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '赤·巷·降·虹', 7.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：大赤也　一曰地名　或从工', 7.8, FADE)
    txt(d, 300, 356, '絳者，非赤之謂，乃大赤之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　絳第四')
    seal(d, 688, 322)


def sc_124(d):
    dz(d, '集韻卷七　去聲上　寘第五（支義切·獨用）　五十三户　四百一十四字',
       [22,19,16,15,15,15,14,14,14,13,13,12,12,11,10,10,10,9,9,9,9,9,9,8,8,8,7,7,7,7,6,6,6,5,5,5,5,4,4,3,3,3,3,2,2,2,2,2,1,1,1,1,1],
       9, 118, 78, 45, 33, 8.0, lab=0.04, floor=4.6)
    txt(d, 291, 300, '五十三圓　九列六行　刺为最大', 7.2, FADE)
    txt(d, 520, 90, '户　五十三', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　四百一十四', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '刺　二十二', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '翅　十九', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '止也·置也·廢也', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '置·刺·賜·詈·智·僞', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '止也　置也　廢也　三義共一訓', 7.8, FADE)
    txt(d, 300, 356, '寘者，非棄之謂，乃置而止之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　寘第五')
    seal(d, 688, 322)


def sc_125(d):
    dz(d, '集韻卷七　去聲上　至第六（脂利切·獨用）　五十六户　七百一十一字',
       [46,37,31,30,29,29,27,25,24,24,22,21,21,19,19,19,18,17,17,16,15,13,12,12,11,11,10,10,10,9,9,9,9,7,7,6,6,5,5,5,5,4,3,3,3,3,3,3,3,2,2,1,1,1,1,1],
       8, 120, 74, 50, 32, 7.6, lab=0.02, floor=4.4)
    txt(d, 291, 300, '五十六圓　八列七行　遂为最大　去聲之最大韵', 7.2, FADE)
    txt(d, 520, 90, '户　五十六', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　七百一十一', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '遂　四十六', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '致　三十七', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：鳥飛从鳥下至地', 6.4, ZHE, anchor='lm')
    txt(d, 520, 196, '至·致·鼻·祕·利·媚', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：从鳥下至地，从一，猶地也', 7.6, FADE)
    txt(d, 300, 356, '至者，非到之謂，乃鳥下至地之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　至第六')
    seal(d, 688, 322)



def sc_126(d):
    dz(d, '集韻卷七　去聲上　志第七（職吏切·獨用）　二十六户　二百四十八字',
       [22,21,20,20,16,14,12,11,10,10,10,10,9,8,8,7,7,7,7,6,5,3,2,1,1,1],
       6, 120, 84, 60, 46, 10.0)
    txt(d, 291, 300, '二十六圓　六列五行　熾为最大', 7.2, FADE)
    txt(d, 520, 90, '户　二十六', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二百四十八', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '熾　二十二', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '餌·志·忌　各二十上下', 8.0, INK, anchor='lm')
    txt(d, 520, 174, '說文：意也，从心之聲', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '意·記·字·置·寺', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：意也　古作[ ]　文二十', 7.8, FADE)
    txt(d, 300, 356, '志者，非願之謂，乃意之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　志第七')
    seal(d, 688, 322)


def sc_127(d):
    dz(d, '集韻卷七　去聲上　未第八（無沸切·獨用）　十九户　二百九十一字',
       [49,36,33,29,19,19,17,14,13,10,10,8,7,7,7,5,4,3,1],
       5, 140, 90, 66, 52, 11.0)
    txt(d, 291, 300, '十九圓　五列四行　屝为最大', 7.2, FADE)
    txt(d, 520, 90, '户　十九', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二百九十一', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '屝　四十九', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '沸　三十六', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：味也，木老于未', 6.6, ZHE, anchor='lm')
    txt(d, 520, 196, '味·木·氣·貴·胃', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：味也　象木重枝葉也', 7.8, FADE)
    txt(d, 300, 356, '未者，非「不」之謂，乃木重枝葉之謂也', 11.0, INK)
    caption(d, 690, 46, '集韻卷七　未第八')
    seal(d, 688, 322)


def sc_128(d):
    dz(d, '集韻卷七　去聲上　御第九（牛據切·獨用）　二十四户　二百三十八字',
       [32,22,22,17,14,12,11,11,11,10,10,10,9,9,6,6,5,5,4,4,4,2,1,1],
       6, 120, 88, 60, 56, 10.5)
    txt(d, 291, 300, '二十四圓　六列四行　豫为最大', 7.2, FADE)
    txt(d, 520, 90, '户　二十四', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　二百三十八', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '豫　三十二', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '據·慮　各二十二', 8.0, INK, anchor='lm')
    txt(d, 520, 174, '說文：使馬也，从彳从卸', 6.6, ZHE, anchor='lm')
    txt(d, 520, 196, '使馬·持·謀·食·飛', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：使馬也　徐鍇曰卸解車馬', 7.6, FADE)
    txt(d, 300, 356, '御者，非侍之謂，乃使馬之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　御第九')
    seal(d, 688, 322)


def sc_129(d):
    dz(d, '集韻卷七　去聲上　遇第十（元具切·獨用）　二十七户　三百二十四字',
       [36,26,24,23,17,17,17,16,15,14,14,13,12,10,7,7,7,6,6,6,5,4,3,2,2,2,1],
       7, 110, 82, 52, 44, 9.0)
    txt(d, 291, 300, '二十七圓　七列四行　附为最大', 7.2, FADE)
    txt(d, 520, 90, '户　二十七', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　三百二十四', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '附　三十六', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '敄　二十六', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：逢也', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '逢·附·注·履·樹', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：逢也　遇者不期而會', 7.8, FADE)
    txt(d, 300, 356, '遇者，非合之謂，乃逢之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　遇第十')
    seal(d, 688, 322)


def sc_130(d):
    dz(d, '集韻卷七　去聲上　莫第十一（莫故切·獨用）　二十二户　三百一十六字',
       [39,29,27,25,23,23,22,16,15,14,14,12,11,11,10,9,7,5,1,1,1,1],
       6, 120, 88, 60, 56, 11.0)
    txt(d, 291, 300, '二十二圓　六列四行　護为最大', 7.2, FADE)
    txt(d, 520, 90, '户　二十二', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　三百一十六', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '護　三十九', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '誤　二十九', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：曰且冥也，从日在茻中', 6.2, ZHE, anchor='lm')
    txt(d, 520, 196, '暮·路·白·法·護', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：曰且冥也　从日在茻中　或作暮', 7.4, FADE)
    txt(d, 300, 356, '莫者，非無之謂，乃日且冥之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　莫第十一')
    seal(d, 688, 322)


def sc_131(d):
    dz(d, '集韻卷七　去聲上　霽第十二（子計切·獨用）　二十三户　五百二十四字',
       [59,55,50,45,40,31,27,24,24,21,20,20,18,15,14,13,10,9,9,7,6,5,2],
       6, 120, 88, 60, 56, 11.0)
    txt(d, 291, 300, '二十三圓　六列四行　麗为最大　單户之最大', 7.2, FADE)
    txt(d, 520, 90, '户　二十三', 9.6, ZHE, anchor='lm')
    txt(d, 520, 112, '字　五百二十四', 8.4, INK, anchor='lm')
    txt(d, 520, 134, '麗　五十九', 8.2, INK, anchor='lm')
    txt(d, 520, 152, '帝　五十五', 8.2, INK, anchor='lm')
    txt(d, 520, 174, '說文：雨止也', 6.8, ZHE, anchor='lm')
    txt(d, 520, 196, '雨止·麗·帝·弟·系', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：雨止也　从雨齊聲', 7.8, FADE)
    txt(d, 300, 356, '霽者，非晴之謂，乃雨止之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　霽第十二')
    seal(d, 688, 322)



def sc_132(d):
    dz(d, '集韻卷七　去聲上　祭第十三（子例切·獨用）　三十四户　五百零二字',
       sorted([13,11,15,6,20,30,20,3,27,14,12,6,3,2,1,18,22,15,17,1,6,21,11,54,17,1,65,23,13,6,7,13,6,3], reverse=True),
       7, 108, 78, 50, 42, 10.0, lab=0.05, floor=3.6)
    txt(d, 291, 300, '三十四圆　七列五行　曵为最大', 7.2, FADE)
    txt(d, 500, 88, '户　三十四', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　五百零二', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '曵　六十五', 8.2, INK, anchor='lm')
    txt(d, 500, 150, '例列　五十四', 8.2, INK, anchor='lm')
    txt(d, 500, 172, '說文：祭祀也', 6.6, ZHE, anchor='lm')
    txt(d, 500, 194, '从示从手持肉', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：祭祀也　从示从手持肉　文十三', 7.0, FADE)
    txt(d, 300, 356, '祭者，非祀之謂，乃手持肉以獻之謂也', 10.6, INK)
    caption(d, 690, 46, '集韻卷七　祭第十三')
    seal(d, 688, 322)


def sc_133(d):
    dz(d, '集韻卷七　去聲上　夳第十四（他蓋切·獨用）　二十五户　三百零八字',
       [32,30,26,19,16,16,15,15,15,14,14,11,11,11,11,11,10,10,9,8,8,7,7,4,4],
       5, 140, 92, 66, 52, 11.0)
    txt(d, 291, 300, '二十五圆　五列五行　賴为最大', 7.2, FADE)
    txt(d, 500, 88, '户　二十五', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　三百零八', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '賴　三十二', 8.2, INK, anchor='lm')
    txt(d, 500, 150, '貝　三十', 8.2, INK, anchor='lm')
    txt(d, 500, 172, '說文：滑也，一曰大也通也', 6.0, ZHE, anchor='lm')
    txt(d, 500, 194, '滑·大·通·貝·賴', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：滑也　或省亦作大泰　文十五', 7.0, FADE)
    txt(d, 300, 356, '夳者，非安之謂，乃滑而通之謂也', 10.8, INK)
    caption(d, 690, 46, '集韻卷七　夳第十四')
    seal(d, 688, 322)


def sc_134(d):
    dz(d, '集韻卷七　去聲上　卦第十五（古賣切·獨用）　十三户　九十二字',
       [18,15,11,8,7,7,7,4,2,1,1,1,1],
       5, 140, 110, 66, 56, 12.0)
    txt(d, 291, 300, '十三圆　五列三行　隘为最大', 7.2, FADE)
    txt(d, 500, 88, '户　十三', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　九十二', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '隘　十八', 8.2, INK, anchor='lm')
    txt(d, 500, 150, '畫　十五', 8.2, INK, anchor='lm')
    txt(d, 500, 172, '說文：筮也', 7.0, ZHE, anchor='lm')
    txt(d, 500, 194, '筮·畫·隘·賣·債', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：筮也　从卜圭聲　文十一', 7.4, FADE)
    txt(d, 300, 356, '卦者，非象之謂，乃筮之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷七　卦第十五')
    seal(d, 688, 322)


def sc_135(d):
    dz(d, '集韻卷七　去聲上　怪第十六（古壞切·獨用）　十七户　二百零六字',
       [54,24,17,17,14,13,10,10,10,9,7,7,6,3,3,1,1],
       6, 120, 96, 60, 58, 11.0)
    txt(d, 291, 300, '十七圆　六列三行　戒为最大', 7.2, FADE)
    txt(d, 500, 88, '户　十七', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　二百零六', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '戒　五十四', 8.2, INK, anchor='lm')
    txt(d, 500, 150, '械　二十四', 8.2, INK, anchor='lm')
    txt(d, 500, 172, '說文：異也，俗作恠非是', 6.4, ZHE, anchor='lm')
    txt(d, 500, 194, '異·戒·械·拜·憊', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：異也　或作傀　文十三', 7.4, FADE)
    txt(d, 300, 356, '怪者，非妖之謂，乃異之謂也', 11.4, INK)
    caption(d, 690, 46, '集韻卷七　怪第十六')
    seal(d, 688, 322)


def sc_136(d):
    dz(d, '集韻卷七　去聲上　夬第十七（古邁切·獨用）　十二户　六十九字',
       [11,11,8,7,7,6,5,5,4,3,1,1],
       4, 160, 110, 78, 56, 13.0)
    txt(d, 291, 300, '十二圆　四列三行　去聲中最少之韻之一', 7.2, FADE)
    txt(d, 500, 88, '户　十二', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　六十九', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '敗·嘬　各十一', 8.2, INK, anchor='lm')
    txt(d, 500, 150, '夬·邁　各七', 8.2, INK, anchor='lm')
    txt(d, 500, 172, '說文：分決也，从又中', 6.4, ZHE, anchor='lm')
    txt(d, 500, 194, '象決形', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：分決也　象決形　文七', 7.4, FADE)
    txt(d, 300, 356, '夬者，非斷之謂，乃分而決之謂也', 10.8, INK)
    caption(d, 690, 46, '集韻卷七　夬第十七')
    seal(d, 688, 322)


def sc_137(d):
    dz(d, '集韻卷七　去聲上　隊第十八（徒對切·獨用）　十八户　三百零五字',
       [36,33,31,30,30,21,17,16,16,16,15,10,9,9,8,4,3,1],
       6, 120, 96, 60, 56, 11.5)
    txt(d, 291, 300, '十八圆　六列三行　妹为最大', 7.2, FADE)
    txt(d, 500, 88, '户　十八', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　三百零五', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '妹　三十六', 8.2, INK, anchor='lm')
    txt(d, 500, 150, '纇　三十三', 8.2, INK, anchor='lm')
    txt(d, 500, 172, '說文：從高隊也', 6.8, ZHE, anchor='lm')
    txt(d, 500, 194, '墜·對·退·內·配', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：從高隊也　文三十', 7.4, FADE)
    txt(d, 300, 356, '隊者，非列之謂，乃從高墜之謂也', 11.0, INK)
    caption(d, 690, 46, '集韻卷七　隊第十八')
    seal(d, 688, 322)



def sc_138(d):
    dz(d, '集韻卷七　去聲上　代第十九（待戴切·獨用）　十六户　一百四十七字',
       [31,18,17,15,14,13,10,10,10,7,6,2,1,1,1,1],
       6, 120, 96, 60, 56, 11.0)
    txt(d, 291, 300, '十六圆　六列三行　代为最大', 7.2, FADE)
    txt(d, 500, 88, '户　十六', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　一百四十七', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '代　三十一', 8.2, INK, anchor='lm')
    txt(d, 500, 150, '漑　十八', 8.2, INK, anchor='lm')
    txt(d, 500, 172, '說文：更也，亦州名', 6.6, ZHE, anchor='lm')
    txt(d, 500, 194, '更·貸·戴·塞·愛', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：更也　亦州名　文三十一', 7.2, FADE)
    txt(d, 300, 356, '代者，非世之謂，乃更之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　代第十九')
    seal(d, 688, 322)


def sc_139(d):
    dz(d, '集韻卷七　去聲上　廢第二十（放吠切·獨用）　七户　五十七字',
       [19,12,10,9,5,1,1],
       4, 150, 110, 76, 58, 13.0)
    txt(d, 291, 300, '七圆　四列二行　去聲最少韻之一', 7.2, FADE)
    txt(d, 500, 88, '户　七', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　五十七', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '廢　十九', 8.2, INK, anchor='lm')
    txt(d, 500, 150, '吠　十二', 8.2, INK, anchor='lm')
    txt(d, 500, 172, '說文：屋頓也，一曰置也', 6.2, ZHE, anchor='lm')
    txt(d, 500, 194, '屋頓·吠·穢·喙', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：屋頓也　文十九', 7.4, FADE)
    txt(d, 300, 356, '廢者，非棄之謂，乃屋頓之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　廢第二十')
    seal(d, 688, 322)


def sc_140(d):
    dz(d, '集韻卷七　去聲上　震第二十一（之刃切·獨用）　四户　七十一字',
       [36,20,10,5],
       4, 150, 110, 76, 58, 14.0)
    txt(d, 291, 300, '四圆　一列　震为最大', 7.2, FADE)
    txt(d, 500, 88, '户　四', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　七十一', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '震　三十六', 8.2, INK, anchor='lm')
    txt(d, 500, 150, '刃　二十', 8.2, INK, anchor='lm')
    txt(d, 500, 172, '說文：劈厯振物者', 6.4, ZHE, anchor='lm')
    txt(d, 500, 194, '震·慎·刃·目', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：劈厯振物者　引春秋傳震夷伯之廟', 7.0, FADE)
    txt(d, 300, 356, '震者，非動之謂，乃劈厯振物之謂也', 10.8, INK)
    caption(d, 690, 46, '集韻卷七　震第二十一')
    seal(d, 688, 322)


def sc_141(d):
    dz(d, '集韻卷七　去聲上　稕第二十二（朱閏切·獨用）　三十三户　二百八十一字',
       [46,33,21,20,17,15,13,12,10,9,9,9,8,7,7,6,6,6,5,5,4,3,2,1,1,1,1,1,1,1,1,1,1],
       7, 108, 78, 50, 42, 10.0, lab=0.05, floor=3.4)
    txt(d, 291, 300, '三十三圆　七列五行　吝为最大', 7.2, FADE)
    txt(d, 500, 88, '户　三十三', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　二百八十一', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '吝　四十六', 8.2, INK, anchor='lm')
    txt(d, 500, 150, '信　三十三', 8.2, INK, anchor='lm')
    txt(d, 500, 172, '束稈也，古作[ ]', 6.8, ZHE, anchor='lm')
    txt(d, 500, 194, '束稈·信·晉·俊·吝', 6.8, FADE, anchor='lm')
    txt(d, 300, 330, '束稈也　文十二　二户文數脫', 7.4, FADE)
    txt(d, 300, 356, '稕者，非純之謂，乃束稈之謂也', 11.0, INK)
    caption(d, 690, 46, '集韻卷七　稕第二十二')
    seal(d, 688, 322)


def sc_142(d):
    dz(d, '集韻卷七　去聲上　問第二十三（文運切·獨用）　十一户　一百三十六字',
       [34,27,21,16,13,8,8,6,1,1,1],
       5, 140, 100, 66, 54, 12.0)
    txt(d, 291, 300, '十一圆　五列三行　運为最大　有錯簡', 7.2, FADE)
    txt(d, 500, 88, '户　十一', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　一百三十六', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '運　三十四', 8.2, INK, anchor='lm')
    txt(d, 500, 150, '糞　二十七', 8.2, INK, anchor='lm')
    txt(d, 500, 172, '說文：訊也', 7.0, ZHE, anchor='lm')
    txt(d, 500, 194, '訊·糞·運·訓·分', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：訊也　文二十一　運以下八户錯置', 6.6, FADE)
    txt(d, 300, 356, '問者，非疑之謂，乃訊之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　問第二十三')
    seal(d, 688, 322)


def sc_143(d):
    dz(d, '集韻卷七　去聲上　焮第二十四（香靳切·獨用）　五户　三十九字',
       [16,9,9,3,2],
       5, 140, 116, 66, 58, 14.0)
    txt(d, 291, 300, '五圆　一列　靳为最大　卷七最少之韻', 7.2, FADE)
    txt(d, 500, 88, '户　五', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　三十九', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '靳　十六', 8.2, INK, anchor='lm')
    txt(d, 500, 150, '焮·近　各九', 8.2, INK, anchor='lm')
    txt(d, 500, 172, '炙也，春秋傳行火所焮', 6.0, ZHE, anchor='lm')
    txt(d, 500, 194, '炙·靳·近·垽·掀', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '炙也　一曰熱也　文九', 7.4, FADE)
    txt(d, 300, 356, '焮者，非熱之謂，乃火所炙之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　焮第二十四')
    seal(d, 688, 322)



def sc_144(d):
    dz(d, '集韻卷七　去聲上　願第二十五（虞怨切·獨用）　十二户　九十字',
       [25,14,9,9,8,6,6,6,6,2,2,1],
       6, 120, 108, 60, 56, 13.0)
    txt(d, 291, 300, '十二圆　六列二行　萬为最大', 7.2, FADE)
    txt(d, 500, 92, '户　十二', 9.4, ZHE, anchor='lm')
    txt(d, 500, 114, '字　九十', 8.4, INK, anchor='lm')
    txt(d, 500, 136, '萬　二十五', 8.2, INK, anchor='lm')
    txt(d, 500, 154, '怨　十四', 8.2, INK, anchor='lm')
    txt(d, 500, 176, '說文：犬頭也，一曰每也雖也', 6.0, ZHE, anchor='lm')
    txt(d, 500, 198, '犬頭·遠·怨·萬·獻', 6.8, FADE, anchor='lm')
    txt(d, 300, 330, '說文：犬頭也　或从愿　文八', 7.4, FADE)
    txt(d, 300, 356, '願者，非欲之謂，乃犬頭之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　願第二十五')
    seal(d, 688, 322)


def sc_145(d):
    dz(d, '集韻卷七　去聲上　圂第二十六（胡困切·獨用）　十六户　一百字',
       [18,15,12,9,9,8,8,6,6,6,5,3,2,1,1,1],
       6, 120, 96, 60, 56, 11.0)
    txt(d, 291, 300, '十六圆　六列三行　鈍为最大　十户错置于恨韵头后', 6.8, FADE)
    txt(d, 500, 88, '户　十六', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　一百', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '鈍　十八', 8.2, INK, anchor='lm')
    txt(d, 500, 150, '睔　十五', 8.2, INK, anchor='lm')
    txt(d, 500, 172, '說文：廁也，象豕在囗中', 6.0, ZHE, anchor='lm')
    txt(d, 500, 194, '豕在圈·困·鈍·巽·寸', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：廁也　从囗象豕在囗中也　文六', 6.6, FADE)
    txt(d, 300, 356, '圂者，非混之謂，乃豕在囗中之謂也', 10.8, INK)
    caption(d, 690, 46, '集韻卷七　圂第二十六')
    seal(d, 688, 322)


def sc_146(d):
    dz(d, '集韻卷七　去聲上　恨第二十七（胡艮切·獨用）　五户　十九字　全書最少之韻',
       [8,3,3,2,2],
       5, 140, 112, 66, 54, 13.0)
    txt(d, 291, 300, '五圆　一列　艮为最大　十九字全书最少', 7.2, FADE)
    txt(d, 500, 92, '户　五', 9.4, ZHE, anchor='lm')
    txt(d, 500, 114, '字　十九', 8.4, INK, anchor='lm')
    txt(d, 500, 136, '艮　八', 8.2, INK, anchor='lm')
    txt(d, 500, 154, '恨　三（含拫）', 8.0, INK, anchor='lm')
    txt(d, 500, 176, '說文：怨也，隷作恨', 6.6, ZHE, anchor='lm')
    txt(d, 500, 198, '怨·很·痕', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：怨也　隷作恨　文三', 7.4, FADE)
    txt(d, 300, 356, '恨者，非怒之謂，乃怨之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　恨第二十七')
    seal(d, 688, 322)


def sc_147(d):
    dz(d, '集韻卷七　去聲上　翰第二十八（侯旰切·獨用）　六户　八十四字',
       [27,21,14,10,7,5],
       6, 120, 110, 60, 56, 13.0)
    txt(d, 291, 300, '六圆　一列　倝为最大', 7.2, FADE)
    txt(d, 500, 92, '户　六', 9.4, ZHE, anchor='lm')
    txt(d, 500, 114, '字　八十四', 8.4, INK, anchor='lm')
    txt(d, 500, 136, '倝　二十七', 8.2, INK, anchor='lm')
    txt(d, 500, 154, '岸　二十一', 8.2, INK, anchor='lm')
    txt(d, 500, 176, '說文：天雞赤羽也', 6.6, ZHE, anchor='lm')
    txt(d, 500, 198, '赤羽·漢·看·岸', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：天雞赤羽也　引逸周書大翰若翬雉', 6.6, FADE)
    txt(d, 300, 356, '翰者，非筆之謂，乃天雞赤羽之謂也', 10.8, INK)
    caption(d, 690, 46, '集韻卷七　翰第二十八')
    seal(d, 688, 322)


def sc_148(d):
    dz(d, '集韻卷七　去聲上　換第二十九（胡玩切·獨用）　二十五户　三百五十三字',
       [46,28,23,21,21,20,20,17,16,13,12,12,12,12,12,11,11,10,10,9,9,9,6,3,1],
       5, 132, 78, 66, 42, 11.0)
    txt(d, 291, 300, '二十五圆　五列五行　貫为最大', 7.2, FADE)
    txt(d, 500, 88, '户　二十五', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　三百五十三', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '貫　四十六', 8.2, INK, anchor='lm')
    txt(d, 500, 150, '換　二十八', 8.2, INK, anchor='lm')
    txt(d, 500, 172, '說文：易也', 6.8, ZHE, anchor='lm')
    txt(d, 500, 194, '易·貫·判·半·亂', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：易也　从手奐聲　文二十八', 7.2, FADE)
    txt(d, 300, 356, '換者，非改之謂，乃易之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　換第二十九')
    seal(d, 688, 322)


def sc_149(d):
    dz(d, '集韻卷七　去聲上　諫第三十（居晏切·獨用）　十三户　一百一十四字',
       [24,18,15,14,11,10,6,4,4,3,2,2,1],
       7, 110, 108, 52, 56, 12.0)
    txt(d, 291, 300, '十三圆　七列二行　患为最大', 7.2, FADE)
    txt(d, 500, 92, '户　十三', 9.4, ZHE, anchor='lm')
    txt(d, 500, 114, '字　一百一十四', 8.4, INK, anchor='lm')
    txt(d, 500, 136, '患　二十四', 8.2, INK, anchor='lm')
    txt(d, 500, 154, '訕　十八', 8.2, INK, anchor='lm')
    txt(d, 500, 176, '說文：証也，亦姓', 6.6, ZHE, anchor='lm')
    txt(d, 500, 198, '正·患·慢·訕·篡', 7.2, FADE, anchor='lm')
    txt(d, 300, 330, '說文：証也　从言柬聲　文二', 7.4, FADE)
    txt(d, 300, 356, '諫者，非阻之謂，乃証之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷七　諫第三十')
    seal(d, 688, 322)



def sc_150(d):
    dz(d, '集韻卷七　去聲上　襇第三十一（居蒐切·獨用）　九户　四十六字　卷七收官',
       [15,5,5,3,2,2,11,2,1][0:0] or [15,11,5,5,3,2,2,2,1],
       5, 140, 112, 66, 54, 13.0)
    txt(d, 291, 300, '九圆　五列二行　襇为最大　卷七最少之韻', 7.2, FADE)
    txt(d, 500, 92, '户　九', 9.4, ZHE, anchor='lm')
    txt(d, 500, 114, '字　四十六', 8.4, INK, anchor='lm')
    txt(d, 500, 136, '襇　十五', 8.2, INK, anchor='lm')
    txt(d, 500, 154, '瓣　十一', 8.2, INK, anchor='lm')
    txt(d, 500, 176, '帬幅相厠也', 7.0, ZHE, anchor='lm')
    txt(d, 500, 198, '幅厠·瓣·羼·莧', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '卷七三十一韻　此其末也', 7.4, FADE)
    txt(d, 300, 356, '襇者，非裙之謂，乃幅相厠之謂也', 10.8, INK)
    caption(d, 690, 46, '集韻卷七　襇第三十一')
    seal(d, 688, 322)


def sc_151(d):
    dz(d, '集韻卷八　去聲下　霰第三十二（先見切·獨用）　十六户　二百四十五字',
       [42,32,30,26,22,16,15,14,15,12,11,10,10,7,5,2][:0] or [42,32,30,26,22,16,15,15,14,12,11,10,10,7,5,2],
       6, 120, 96, 60, 56, 11.0)
    txt(d, 291, 300, '十六圆　六列三行　電为最大　卷八起卷', 7.2, FADE)
    txt(d, 500, 88, '户　十六', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　二百四十五', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '電　四十二', 8.2, INK, anchor='lm')
    txt(d, 500, 150, '縣　三十二', 8.2, INK, anchor='lm')
    txt(d, 500, 172, '說文：稷雪也', 6.8, ZHE, anchor='lm')
    txt(d, 500, 194, '稷雪·電·練·縣·宴', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：稷雪也　或从見　文十四', 7.2, FADE)
    txt(d, 300, 356, '霰者，非雪之謂，乃稷雪之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　霰第三十二')
    seal(d, 688, 322)


def sc_152(d):
    dz(d, '集韻卷八　去聲下　綫第三十三（私箭切·獨用）　三十九户　三百一十九字',
       [25,25,22,21,20,18,16,16,12,12,12,11,11,11,10,10,10,9,9,8,8,8,7,7,7,6,6,6,6,6,4,4,3,3,3,2,2,2,1,1][:0] or [25,25,22,21,20,18,16,12,12,12,11,11,11,10,10,10,9,9,8,8,8,7,7,7,6,6,6,6,6,4,4,3,3,3,2,2,2,1,1,13][:0] or [25,25,22,21,20,18,16,12,12,12,11,11,11,10,10,10,9,9,8,8,8,7,7,7,6,6,6,6,6,4,4,3,3,3,2,2,2,1,9],
       7, 108, 72, 50, 34, 9.0, lab=0.05, floor=3.0)
    txt(d, 291, 300, '三十九圆　七列六行　漩·卞为最大', 7.2, FADE)
    txt(d, 500, 78, '户　三十九', 9.4, ZHE, anchor='lm')
    txt(d, 500, 100, '字　三百一十九', 8.4, INK, anchor='lm')
    txt(d, 500, 122, '漩·卞　各二十五', 8.0, INK, anchor='lm')
    txt(d, 500, 144, '箭　二十二　券　二十一', 7.8, INK, anchor='lm')
    txt(d, 500, 166, '說文：縷也，或作線綖絤', 6.0, ZHE, anchor='lm')
    txt(d, 500, 188, '縷·箭·戰·面·變', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：縷也　一字四寫　文九', 7.2, FADE)
    txt(d, 300, 356, '綫者，非絲之謂，乃縷之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　綫第三十三')
    seal(d, 688, 322)


def sc_153(d):
    dz(d, '集韻卷八　去聲下　嘯第三十四（先弔切·獨用）　十户　九十九字',
       [22,22,16,12,10,9,4,2,1,1],
       5, 140, 112, 66, 54, 13.0)
    txt(d, 291, 300, '十圆　五列二行　糶·嫽为最大', 7.2, FADE)
    txt(d, 500, 92, '户　十', 9.4, ZHE, anchor='lm')
    txt(d, 500, 114, '字　九十九', 8.4, INK, anchor='lm')
    txt(d, 500, 136, '糶·嫽　各二十二', 8.0, INK, anchor='lm')
    txt(d, 500, 154, '弔　十六', 8.2, INK, anchor='lm')
    txt(d, 500, 176, '說文：吹聲也', 6.8, ZHE, anchor='lm')
    txt(d, 500, 198, '吹聲·弔·糶·竅·叫', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：吹聲也　籕通作歗　文十', 7.2, FADE)
    txt(d, 300, 356, '嘯者，非呼之謂，乃吹聲之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　嘯第三十四')
    seal(d, 688, 322)


def sc_154(d):
    dz(d, '集韻卷八　去聲下　笑第三十五（仙妙切·獨用）　二十六户　二百一十字',
       [33,26,18,16,16,12,12,11,10,10,10,10,9,9,8,8,8,8,6,6,5,4,4,3,3,3],
       7, 108, 84, 50, 40, 9.5, lab=0.05, floor=3.2)
    txt(d, 291, 300, '二十六圆　七列四行　燿为最大', 7.2, FADE)
    txt(d, 500, 84, '户　二十六', 9.4, ZHE, anchor='lm')
    txt(d, 500, 106, '字　二百一十', 8.4, INK, anchor='lm')
    txt(d, 500, 128, '燿　三十三', 8.2, INK, anchor='lm')
    txt(d, 500, 146, '勡　二十六', 8.2, INK, anchor='lm')
    txt(d, 500, 168, '喜也，古作咲，俗作㗛非是', 5.8, ZHE, anchor='lm')
    txt(d, 500, 190, '喜·妙·廟·燿·少', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '喜也　或省　文十一', 7.4, FADE)
    txt(d, 300, 356, '笑者，非樂之謂，乃喜之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　笑第三十五')
    seal(d, 688, 322)


def sc_155(d):
    dz(d, '集韻卷八　去聲下　效第三十六（後教切·獨用）　十四户　一百七十四字',
       [26,21,20,19,16,15,11,10,9,6,3,2,2,1],
       7, 110, 112, 52, 54, 12.0)
    txt(d, 291, 300, '十四圆　七列二行　敎學为最大', 7.2, FADE)
    txt(d, 500, 92, '户　十四', 9.4, ZHE, anchor='lm')
    txt(d, 500, 114, '字　一百七十四', 8.4, INK, anchor='lm')
    txt(d, 500, 136, '敎學　二十六', 8.2, INK, anchor='lm')
    txt(d, 500, 154, '稍　二十一', 8.2, INK, anchor='lm')
    txt(d, 500, 176, '說文：象也，一曰功也', 6.4, ZHE, anchor='lm')
    txt(d, 500, 198, '象·教·學·貌·孝', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：象也　一曰功也　亦作爻', 7.0, FADE)
    txt(d, 300, 356, '效者，非學之謂，乃象之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　效第三十六')
    seal(d, 688, 322)




def sc_156(d):
    dz(d, '集韻卷八　去聲下　号第三十七（後到切·獨用）　十六户　二百一十三字',
       [37,33,22,21,17,15,11,11,11,11,10,5,5,5,5,2],
       8, 132, 112, 58, 54, 11.5)
    txt(d, 291, 300, '十六圆　八列二行　導道为最大', 7.2, FADE)
    txt(d, 500, 92, '户　十六', 9.4, ZHE, anchor='lm')
    txt(d, 500, 114, '字　二百一十三', 8.4, INK, anchor='lm')
    txt(d, 500, 136, '導道衟　三十七', 8.2, INK, anchor='lm')
    txt(d, 500, 154, '冃帽　三十三', 8.2, INK, anchor='lm')
    txt(d, 500, 176, '說文：痛聲也', 6.8, ZHE, anchor='lm')
    txt(d, 500, 198, '痛聲·道·暴·帽·到', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：痛聲也　文十五', 7.2, FADE)
    txt(d, 300, 356, '号者，非名之謂，乃痛聲之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　号第三十七')
    seal(d, 688, 322)


def sc_157(d):
    dz(d, '集韻卷八　去聲下　箇第三十八（居賀切·獨用）　十二户　六十九字',
       [8,8,7,7,7,7,7,5,4,2,2,5][:0] or [8,8,7,7,7,7,7,5,5,4,2,2],
       6, 140, 116, 66, 58, 12.0)
    txt(d, 291, 300, '十二圆　六列二行　坷·跢为最大', 7.2, FADE)
    txt(d, 500, 96, '户　十二', 9.4, ZHE, anchor='lm')
    txt(d, 500, 118, '字　六十九', 8.4, INK, anchor='lm')
    txt(d, 500, 140, '坷·跢　各八', 8.2, INK, anchor='lm')
    txt(d, 500, 158, '呵·賀·左·邏·柰　各七', 7.4, INK, anchor='lm')
    txt(d, 500, 180, '說文：仿枚也', 6.8, ZHE, anchor='lm')
    txt(d, 500, 202, '枚·賀·佐·他·柰', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：仿枚也　或作个介　文五', 7.2, FADE)
    txt(d, 300, 356, '箇者，非數之謂，乃枚之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　箇第三十八')
    seal(d, 688, 322)


def sc_158(d):
    dz(d, '集韻卷八　去聲下　過第三十九（古卧切·獨用）　十四户　一百零一字',
       [12,12,10,9,9,8,8,7,7,6,3,3,2,1],
       7, 110, 112, 52, 54, 12.0)
    txt(d, 291, 300, '十四圆　七列二行　播·唾为最大', 7.2, FADE)
    txt(d, 500, 92, '户　十四', 9.4, ZHE, anchor='lm')
    txt(d, 500, 114, '字　一百零一', 8.4, INK, anchor='lm')
    txt(d, 500, 136, '播·唾　各十二', 8.2, INK, anchor='lm')
    txt(d, 500, 154, '挫　十　過·桗　各九', 8.0, INK, anchor='lm')
    txt(d, 500, 176, '越也', 7.6, ZHE, anchor='lm')
    txt(d, 500, 198, '越·課·卧·破·唾', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '越也　文九', 7.4, FADE)
    txt(d, 300, 356, '過者，非失之謂，乃越之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　過第三十九')
    seal(d, 688, 322)


def sc_159(d):
    dz(d, '集韻卷八　去聲下　禡第四十（莫駕切·獨用）　二十八户　三百一十四字',
       [27,20,18,16,16,16,16,16,15,15,15,15,13,12,11,11,11,11,11,8,8,8,7,7,6,5,4,3],
       7, 106, 88, 48, 56, 10.5, lab=0.03, floor=3.0)
    txt(d, 291, 300, '二十八圆　七列四行　駕为最大', 7.2, FADE)
    txt(d, 500, 80, '户　二十八', 9.4, ZHE, anchor='lm')
    txt(d, 500, 102, '字　三百一十四', 8.4, INK, anchor='lm')
    txt(d, 500, 124, '駕　二十七', 8.2, INK, anchor='lm')
    txt(d, 500, 142, '吒咤喥　二十', 8.0, INK, anchor='lm')
    txt(d, 500, 164, '師行所止之祭', 7.0, ZHE, anchor='lm')
    txt(d, 500, 186, '祭·駕·夜·化·謝', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：師行所止恐有慢其神下而祀之曰禡', 6.6, FADE)
    txt(d, 300, 356, '禡者，非常祀之謂，乃師止之祭之謂也', 10.6, INK)
    caption(d, 690, 46, '集韻卷八　禡第四十')
    seal(d, 688, 322)


def sc_160(d):
    dz(d, '集韻卷八　去聲下　漾第四十一（弋亮切·獨用）　二十七户　二百二十五字',
       [25,23,18,14,13,12,11,9,9,9,8,8,7,7,7,7,7,5,5,4,3,3,3,2,2,2,3][:0] or
       [25,23,18,14,13,12,11,9,9,9,8,8,7,7,7,7,7,5,5,4,3,3,3,2,2,2,5],
       7, 106, 88, 48, 56, 10.5, lab=0.03, floor=3.0)
    txt(d, 291, 300, '二十七圆　七列四行　諒亮为最大', 7.2, FADE)
    txt(d, 500, 80, '户　二十七', 9.4, ZHE, anchor='lm')
    txt(d, 500, 102, '字　二百二十五', 8.4, INK, anchor='lm')
    txt(d, 500, 124, '諒亮　二十五', 8.2, INK, anchor='lm')
    txt(d, 500, 142, '漾瀁　二十三　餉　十八', 7.8, INK, anchor='lm')
    txt(d, 500, 164, '水出隴西　東至武都為漢', 6.6, ZHE, anchor='lm')
    txt(d, 500, 186, '漢源·諒·餉·悵·匠', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：東至武都為漢　一曰水皃', 7.0, FADE)
    txt(d, 300, 356, '漾者，非泛之謂，乃漢源之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　漾第四十一')
    seal(d, 688, 322)


def sc_161(d):
    dz(d, '集韻卷八　去聲下　宕第四十二（大浪切·獨用）　十二户　一百零四字',
       [18,13,11,9,9,8,8,8,7,5,5,3],
       6, 140, 116, 66, 58, 12.0)
    txt(d, 291, 300, '十二圆　六列二行　亢为最大', 7.2, FADE)
    txt(d, 500, 96, '户　十二', 9.4, ZHE, anchor='lm')
    txt(d, 500, 118, '字　一百零四', 8.4, INK, anchor='lm')
    txt(d, 500, 140, '亢　十八　宕　十三', 8.2, INK, anchor='lm')
    txt(d, 500, 158, '曠爌　十一', 8.2, INK, anchor='lm')
    txt(d, 500, 180, '說文：過也，一曰洞屋', 6.4, ZHE, anchor='lm')
    txt(d, 500, 202, '屋·曠·亢·謗·喪', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：過也　一曰洞屋　文十三', 7.0, FADE)
    txt(d, 300, 356, '宕者，非蕩之謂，乃洞屋之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　宕第四十二')
    seal(d, 688, 322)




def sc_162(d):
    dz(d, '集韻卷八　去聲下　映第四十三（於慶切·獨用）　二十五户　一百四十四字',
       [14,12,12,11,10,9,9,9,9,9,7,7,6,6,6,5,4,4,4,3,3,2,2,2,2][:0] or
       [14,12,12,11,10,9,9,9,9,9,7,7,6,6,6,5,4,4,4,3,3,2,2,2,2],
       7, 106, 80, 48, 40, 10.0, lab=0.03, floor=3.0)
    txt(d, 291, 300, '二十五圆　七列四行　棅枋秉为最大', 7.2, FADE)
    txt(d, 500, 80, '户　二十五', 9.4, ZHE, anchor='lm')
    txt(d, 500, 102, '字　一百四十四', 8.4, INK, anchor='lm')
    txt(d, 500, 124, '棅枋秉　十四', 8.2, INK, anchor='lm')
    txt(d, 500, 142, '競：十二　映暎·詠：十一', 7.8, INK, anchor='lm')
    txt(d, 500, 164, '隱也', 7.6, ZHE, anchor='lm')
    txt(d, 500, 186, '隱·敬·更·病·命·競', 6.9, FADE, anchor='lm')
    txt(d, 300, 330, '於慶切　隱也　或从英　文十一', 7.0, FADE)
    txt(d, 300, 356, '映者，非照之謂，乃隱之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　映第四十三')
    seal(d, 688, 322)


def sc_163(d):
    dz(d, '集韻卷八　去聲下　諍第四十四（側迸切·獨用）　三户　一十四字　逐韻之至簡者',
       [8,4,2], 3, 190, 150, 96, 0, 20.0)
    txt(d, 291, 300, '三圆　三列一行　至㓜韻乃更少', 7.2, FADE)
    txt(d, 500, 120, '户　三', 9.4, ZHE, anchor='lm')
    txt(d, 500, 142, '字　一十四', 8.4, INK, anchor='lm')
    txt(d, 500, 164, '迸跰　八', 8.2, INK, anchor='lm')
    txt(d, 500, 182, '軯　四　諍　二', 8.0, INK, anchor='lm')
    txt(d, 500, 204, '說文：止也，通作争', 6.8, ZHE, anchor='lm')
    txt(d, 500, 226, '卷八第一處錯簡：軯', 6.6, FADE, anchor='lm')
    txt(d, 300, 330, '側迸切　說文：止也　通作争　文二', 7.0, FADE)
    txt(d, 300, 356, '諍者，非爭之謂，乃止之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　諍第四十四')
    seal(d, 688, 322)


def sc_164(d):
    dz(d, '集韻卷八　去聲下　勁第四十五（堅正切·獨用）　十九户　八十八字',
       [12,10,7,6,6,6,6,6,5,5,5,4,3,3,3,3,2,2,2][:0] or
       [12,10,7,6,6,6,6,6,5,5,5,4,3,3,3,3,2,2,1],
       7, 108, 88, 50, 42, 10.0, lab=0.03, floor=3.0)
    txt(d, 291, 300, '十九圆　七列三行　疋·淨为最大', 7.2, FADE)
    txt(d, 500, 88, '户　十九', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　八十八', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '疋　十二　淨　十', 8.2, INK, anchor='lm')
    txt(d, 500, 150, '竀靗：七　性·婧·盛·纓　各六', 6.6, INK, anchor='lm')
    txt(d, 500, 172, '說文：强也', 7.0, ZHE, anchor='lm')
    txt(d, 500, 194, '强·輕·性·聖·盛', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：强也　文五', 7.2, FADE)
    txt(d, 300, 356, '勁者，非力之謂，乃强之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　勁第四十五')
    seal(d, 688, 322)


def sc_165(d):
    dz(d, '集韻卷八　去聲下　徑第四十六（古定切·獨用）　十四户　八十七字',
       [11,11,11,11,8,6,6,6,5,4,4,3,3,2],
       7, 110, 112, 52, 54, 12.0)
    txt(d, 291, 300, '十四圆　七列二行　四户并列十一', 7.2, FADE)
    txt(d, 500, 92, '户　十四', 9.4, ZHE, anchor='lm')
    txt(d, 500, 114, '字　八十七', 8.4, INK, anchor='lm')
    txt(d, 500, 136, '徑·罄·聽·寗　各十一', 7.6, INK, anchor='lm')
    txt(d, 500, 154, '鎣：八　腥·零：六', 8.0, INK, anchor='lm')
    txt(d, 500, 176, '歩道，一曰直也', 6.8, ZHE, anchor='lm')
    txt(d, 500, 198, '路·罄·脛·聽·零', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：歩道　一曰直也　亦从辵', 6.9, FADE)
    txt(d, 300, 356, '徑者，非塗之謂，乃直之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　徑第四十六')
    seal(d, 688, 322)


def sc_166(d):
    dz(d, '集韻卷八　去聲下　證第四十七（諸應切·獨用）　十一户　六十二字',
       [16,10,8,6,5,5,4,4,2,1,1],
       6, 148, 116, 62, 58, 11.5)
    txt(d, 291, 300, '十一圆　六列二行　乘椉为最大', 7.2, FADE)
    txt(d, 500, 86, '户　十一', 9.4, ZHE, anchor='lm')
    txt(d, 500, 108, '字　六十二', 8.4, INK, anchor='lm')
    txt(d, 500, 130, '乘椉　十六', 8.2, INK, anchor='lm')
    txt(d, 500, 148, '證十·憑八·認六·丞五·甑五', 6.4, INK, anchor='lm')
    txt(d, 500, 170, '說文：告也，唐武后作', 6.6, ZHE, anchor='lm')
    txt(d, 500, 192, '告·丞·乘·認·甑', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：告也　唐武后作　文十', 7.0, FADE)
    txt(d, 300, 356, '證者，非據之謂，乃告之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　證第四十七')
    seal(d, 688, 322)


def sc_167(d):
    dz(d, '集韻卷八　去聲下　隥第四十八（丁鄧切·獨用）　九户　六十七字',
       [13,12,12,11,7,5,3,3,1],
       5, 148, 116, 76, 62, 13.0)
    txt(d, 291, 300, '九圆　五列二行　隥为最大', 7.2, FADE)
    txt(d, 500, 96, '户　九', 9.4, ZHE, anchor='lm')
    txt(d, 500, 118, '字　六十七', 8.4, INK, anchor='lm')
    txt(d, 500, 140, '隥嶝磴　十三', 8.2, INK, anchor='lm')
    txt(d, 500, 158, '亘·懵　各十二', 8.0, INK, anchor='lm')
    txt(d, 500, 180, '說文：仰也', 7.0, ZHE, anchor='lm')
    txt(d, 500, 202, '仰·鄧·贈·懵·亘', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：仰也　或从山从石　文十三', 6.9, FADE)
    txt(d, 300, 356, '隥者，非山之謂，乃仰之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　隥第四十八')
    seal(d, 688, 322)




def sc_168(d):
    dz(d, '集韻卷八　去聲下　宥第四十九（尤救切·獨用）　二十一户　二百六十四字',
       [33,28,27,22,15,14,12,12,12,11,11,11,9,8,8,7,7,7,4,3,3],
       7, 106, 80, 48, 40, 10.0, lab=0.03, floor=3.0)
    txt(d, 291, 300, '二十一圆　七列三行　溜为最大', 7.2, FADE)
    txt(d, 500, 84, '户　二十一', 9.4, ZHE, anchor='lm')
    txt(d, 500, 106, '字　二百六十四', 8.4, INK, anchor='lm')
    txt(d, 500, 128, '溜　三十三', 8.2, INK, anchor='lm')
    txt(d, 500, 146, '胄育·宥·救　各廿八至廿二', 6.8, INK, anchor='lm')
    txt(d, 500, 168, '說文：寬也', 7.0, ZHE, anchor='lm')
    txt(d, 500, 190, '寬·救·舊·富·秀·就', 6.9, FADE, anchor='lm')
    txt(d, 300, 330, '說文：寬也　文二十七', 7.2, FADE)
    txt(d, 300, 356, '宥者，非赦之謂，乃寬之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　宥第四十九')
    seal(d, 688, 322)


def sc_169(d):
    dz(d, '集韻卷八　去聲下　候第五十（下遘切·獨用）　十户　二百二十五字',
       [56,40,28,20,20,18,17,13,12,1],
       5, 148, 112, 74, 54, 14.0)
    txt(d, 291, 300, '十圆　五列二行　冓五十六字为巨户', 7.2, FADE)
    txt(d, 500, 92, '户　十', 9.4, ZHE, anchor='lm')
    txt(d, 500, 114, '字　二百二十五', 8.4, INK, anchor='lm')
    txt(d, 500, 136, '冓　五十六', 8.2, INK, anchor='lm')
    txt(d, 500, 154, '戊　四十　候　二十八', 8.0, INK, anchor='lm')
    txt(d, 500, 176, '說文：伺望也', 6.8, ZHE, anchor='lm')
    txt(d, 500, 198, '伺望·冓·戊·斗·耨', 6.9, FADE, anchor='lm')
    txt(d, 300, 330, '說文：伺望也　文二十八', 7.2, FADE)
    txt(d, 300, 356, '候者，非時之謂，乃伺望之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　候第五十')
    seal(d, 688, 322)


def sc_170(d):
    dz(d, '集韻卷八　去聲下　㓜第五十一（伊謬切·獨用）　六户　一十七字　全書最少之韻',
       [4,4,4,2,2,1], 6, 126, 150, 62, 0, 13.0)
    txt(d, 291, 300, '六圆　六列一行　全書最少', 7.2, FADE)
    txt(d, 500, 112, '户　六', 9.4, ZHE, anchor='lm')
    txt(d, 500, 134, '字　一十七', 8.4, INK, anchor='lm')
    txt(d, 500, 156, '㓜·祁幼·赳　各四', 7.8, INK, anchor='lm')
    txt(d, 500, 174, '䡂·䠗　各二　螑　一', 7.8, INK, anchor='lm')
    txt(d, 500, 196, '說文：少也', 7.0, ZHE, anchor='lm')
    txt(d, 500, 218, '祁幼切一户，首字闕', 6.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：少也　文四　六户十七字', 7.0, FADE)
    txt(d, 300, 356, '㓜者，非小之謂，乃少之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　㓜第五十一')
    seal(d, 688, 322)


def sc_171(d):
    dz(d, '集韻卷八　去聲下　沁第五十二（七鴆切·獨用）　十八户　九十一字',
       [15,15,8,8,7,7,6,5,4,3,3,2,2,2,1,1,1,1],
       6, 130, 96, 62, 56, 11.0)
    txt(d, 291, 300, '十八圆　六列三行　沁·浸并列', 7.2, FADE)
    txt(d, 500, 88, '户　十八', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　九十一', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '沁·浸湛　各十五', 8.0, INK, anchor='lm')
    txt(d, 500, 150, '甚·滲　各八　揕·禁　各七', 7.2, INK, anchor='lm')
    txt(d, 500, 172, '水出上黨羊頭山，東南入河', 6.2, ZHE, anchor='lm')
    txt(d, 500, 194, '水名·浸·譖·禁·深', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：東南入河　文十五', 7.0, FADE)
    txt(d, 300, 356, '沁者，非浸之謂，乃水名之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　沁第五十二')
    seal(d, 688, 322)


def sc_172(d):
    dz(d, '集韻卷八　去聲下　勘第五十三（苦紺切·獨用）　十二户　一百一十六字',
       [22,15,15,13,12,10,10,10,3,3,2,1],
       6, 140, 116, 66, 58, 12.0)
    txt(d, 291, 300, '十二圆　六列二行　勘为最大', 7.2, FADE)
    txt(d, 500, 96, '户　十二', 9.4, ZHE, anchor='lm')
    txt(d, 500, 118, '字　一百一十六', 8.4, INK, anchor='lm')
    txt(d, 500, 140, '勘　二十二', 8.2, INK, anchor='lm')
    txt(d, 500, 158, '憾·醰　各十五　僋　十三', 7.6, INK, anchor='lm')
    txt(d, 500, 180, '校也', 7.6, ZHE, anchor='lm')
    txt(d, 500, 202, '校·憾·紺·暗·醰', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '苦紺切　校也　文二十二', 7.0, FADE)
    txt(d, 300, 356, '勘者，非問之謂，乃校之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　勘第五十三')
    seal(d, 688, 322)


def sc_173(d):
    dz(d, '集韻卷八　去聲下　闞第五十四（苦濫切·獨用）　七户　六十二字',
       [17,14,12,6,5,4,4],
       4, 152, 122, 86, 62, 15.0)
    txt(d, 291, 300, '七圆　四列二行　憺为最大', 7.2, FADE)
    txt(d, 500, 100, '户　七', 9.4, ZHE, anchor='lm')
    txt(d, 500, 122, '字　六十二', 8.4, INK, anchor='lm')
    txt(d, 500, 144, '憺惔倓　十七　闞　十四', 7.6, INK, anchor='lm')
    txt(d, 500, 162, '歛　十二　檐　六', 7.8, INK, anchor='lm')
    txt(d, 500, 184, '望也，一曰邑名在魯，又姓', 6.0, ZHE, anchor='lm')
    txt(d, 500, 206, '望·憨·歛·三·暫', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：望也　邑名在魯　又姓　文十四', 6.6, FADE)
    txt(d, 300, 356, '闞者，非喊之謂，乃望之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　闞第五十四')
    seal(d, 688, 322)




def sc_174(d):
    dz(d, '集韻卷八　去聲下　豔第五十五（以贍切·獨用）　七户　四十八字',
       [10,10,9,8,5,4,2], 4, 152, 122, 86, 62, 15.0)
    txt(d, 291, 300, '七圆　四列二行　豔·厭并列', 7.2, FADE)
    txt(d, 500, 100, '户　七', 9.4, ZHE, anchor='lm')
    txt(d, 500, 122, '字　四十八', 8.4, INK, anchor='lm')
    txt(d, 500, 144, '豔艷·厭猒　各十', 7.8, INK, anchor='lm')
    txt(d, 500, 162, '閃　九　贍　八　占　五', 7.6, INK, anchor='lm')
    txt(d, 500, 184, '說文：好而長也，从豐', 6.6, ZHE, anchor='lm')
    txt(d, 500, 206, '好長·厭·閃·贍·染', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：好而長也　引春秋傳美而豔　文十', 6.4, FADE)
    txt(d, 300, 356, '豔者，非色之謂，乃好而長之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　豔第五十五')
    seal(d, 688, 322)


def sc_175(d):
    dz(d, '集韻卷八　去聲下　栝第五十六（他念切·獨用）　八户　七十二字',
       [23,15,7,7,7,7,4,2], 4, 152, 122, 86, 62, 15.0)
    txt(d, 291, 300, '八圆　四列二行　店为最大', 7.2, FADE)
    txt(d, 500, 100, '户　八', 9.4, ZHE, anchor='lm')
    txt(d, 500, 122, '字　七十二', 8.4, INK, anchor='lm')
    txt(d, 500, 144, '店　二十三　栝柄㮇　十五', 7.4, INK, anchor='lm')
    txt(d, 500, 162, '磹·稴·念·兼　各七', 7.6, INK, anchor='lm')
    txt(d, 500, 184, '說文：炊竈木', 7.0, ZHE, anchor='lm')
    txt(d, 500, 206, '灶木·店·磹·念·兼', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：炊竈木　或从㐁从沗　文十五', 6.8, FADE)
    txt(d, 300, 356, '栝者，非筆之謂，乃炊竈木之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　栝第五十六')
    seal(d, 688, 322)


def sc_176(d):
    dz(d, '集韻卷八　去聲下　驗第五十七（魚窆切·獨用）　八户　四十一字',
       [12,12,6,5,3,3,1,1], 4, 152, 122, 86, 62, 15.0)
    txt(d, 291, 300, '八圆　四列二行　驗·斂并列', 7.2, FADE)
    txt(d, 500, 100, '户　八', 9.4, ZHE, anchor='lm')
    txt(d, 500, 122, '字　四十一', 8.4, INK, anchor='lm')
    txt(d, 500, 144, '驗·斂　各十二', 7.8, INK, anchor='lm')
    txt(d, 500, 162, '脅　六　窆封·劍　各五至三', 7.2, INK, anchor='lm')
    txt(d, 500, 184, '說文：馬名也', 7.0, ZHE, anchor='lm')
    txt(d, 500, 206, '馬名·窆·斂·劍·僉', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：馬名也　文十二', 7.2, FADE)
    txt(d, 300, 356, '驗者，非證之謂，乃馬名之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　驗第五十七')
    seal(d, 688, 322)


def sc_177(d):
    dz(d, '集韻卷八　去聲下　陷第五十八（乎韽切·獨用）　五户　三十二字',
       [17,5,5,3,2], 3, 190, 150, 96, 74, 15.0)
    txt(d, 291, 300, '五圆　三列二行　陷为最大', 7.2, FADE)
    txt(d, 500, 112, '户　五', 9.4, ZHE, anchor='lm')
    txt(d, 500, 134, '字　三十二', 8.4, INK, anchor='lm')
    txt(d, 500, 156, '陷埳　十七', 7.8, INK, anchor='lm')
    txt(d, 500, 174, '歉·韽　各五　賺　三', 7.6, INK, anchor='lm')
    txt(d, 500, 196, '說文：髙下也，一曰陊也', 6.4, ZHE, anchor='lm')
    txt(d, 500, 218, '高下·歉·韽·賺', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：髙下也　一曰陊也　文十七', 6.8, FADE)
    txt(d, 300, 356, '陷者，非坑之謂，乃高下之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷八　陷第五十八')
    seal(d, 688, 322)


def sc_178(d):
    dz(d, '集韻卷八　去聲下　㽉第五十九（胡懺切·獨用）　九户　六十三字',
       [20,13,7,6,5,3,3,5,1][:0] or [20,13,7,6,5,5,3,3,1],
       5, 148, 116, 76, 58, 14.0)
    txt(d, 291, 300, '九圆　五列二行　鑱为最大', 7.2, FADE)
    txt(d, 500, 96, '户　九', 9.4, ZHE, anchor='lm')
    txt(d, 500, 118, '字　六十三', 8.4, INK, anchor='lm')
    txt(d, 500, 140, '鑱　二十　懺讖　十三', 7.8, INK, anchor='lm')
    txt(d, 500, 158, '釤　七　鑑　各五至六', 7.6, INK, anchor='lm')
    txt(d, 500, 180, '博雅：瓽㽉也，可以盛氷', 6.4, ZHE, anchor='lm')
    txt(d, 500, 202, '盛冰·鑑·懺·鑱·釤', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '博雅：可以盛氷　或从金　文五', 6.8, FADE)
    txt(d, 300, 356, '㽉者，非鑑之謂，乃盛氷之器之謂也', 10.8, INK)
    caption(d, 690, 46, '集韻卷八　㽉第五十九')
    seal(d, 688, 322)


def sc_179(d):
    dz(d, '集韻卷八　去聲下　梵第六十（扶泛切·獨用）　二户　一十九字　去聲收官',
       [13,6], 2, 210, 150, 96, 0, 16.0)
    txt(d, 291, 300, '二圆　二列一行　泛大而梵小', 7.2, FADE)
    txt(d, 500, 112, '户　二', 9.4, ZHE, anchor='lm')
    txt(d, 500, 134, '字　一十九', 8.4, INK, anchor='lm')
    txt(d, 500, 156, '泛　十三　梵　六', 7.8, INK, anchor='lm')
    txt(d, 500, 178, '西域種號，出浮圖書', 6.6, ZHE, anchor='lm')
    txt(d, 500, 200, '去聲六十韻　至此而盡', 6.8, FADE, anchor='lm')
    txt(d, 300, 330, '扶泛切　西域種號　出浮圖書　文六', 6.8, FADE)
    txt(d, 300, 356, '梵者，非淨之謂，乃西域種號之謂也', 10.6, INK)
    caption(d, 690, 46, '集韻卷八　梵第六十')
    seal(d, 688, 322)




def sc_180(d):
    dz(d, '集韻卷九　入聲上　屋第一（烏谷切·獨用）　四十户　八百九十四字　入聲之始',
       [88,64,57,50,37,36,36,33,31,29,28,25,24,24,23,21,21,20,19,19,18,18,17,17,16,17,15,15,15,14,13,13,13,13,13,13,10,9,9,8],
       8, 100, 74, 42, 33, 8.2, lab=0.0, floor=2.6)
    txt(d, 291, 300, '四十圆　八列五行　禄八十八字为最大', 7.2, FADE)
    txt(d, 500, 66, '户　四十', 9.4, ZHE, anchor='lm')
    txt(d, 500, 88, '字　八百九十四', 8.4, INK, anchor='lm')
    txt(d, 500, 110, '禄　八十八', 8.2, INK, anchor='lm')
    txt(d, 500, 128, '匊掬　六十四　牘　五十七', 7.4, INK, anchor='lm')
    txt(d, 500, 150, '說文：居也，从尸，至所至止', 6.0, ZHE, anchor='lm')
    txt(d, 500, 172, '居·谷·木·福·目·竹', 6.9, FADE, anchor='lm')
    txt(d, 300, 330, '說文：居也　从尸　一曰具也　文十三', 6.7, FADE)
    txt(d, 300, 356, '屋者，非室之謂，乃至所止之謂也', 11.0, INK)
    caption(d, 690, 46, '集韻卷九　屋第一')
    seal(d, 688, 322)


def sc_181(d):
    dz(d, '集韻卷九　入聲上　沃第二（烏酷切·獨用）　十一户　九十一字',
       [17,16,15,12,8,8,4,4,2,2,1], 6, 148, 122, 62, 58, 11.5)
    txt(d, 291, 300, '十一圆　六列二行　篤·告为最大', 7.2, FADE)
    txt(d, 500, 96, '户　十一', 9.4, ZHE, anchor='lm')
    txt(d, 500, 118, '字　九十一', 8.4, INK, anchor='lm')
    txt(d, 500, 140, '篤　十七　告誥　十六', 7.8, INK, anchor='lm')
    txt(d, 500, 158, '沃·酷　各十二至十五', 7.6, INK, anchor='lm')
    txt(d, 500, 180, '說文：溉灌也', 7.0, ZHE, anchor='lm')
    txt(d, 500, 202, '灌·酷·告·篤·儥', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：溉灌也　亦姓　文十五', 7.0, FADE)
    txt(d, 300, 356, '沃者，非肥之謂，乃溉灌之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷九　沃第二')
    seal(d, 688, 322)


def sc_182(d):
    dz(d, '集韻卷九　入聲上　燭第三（朱欲切·獨用）　二十二户　二百零一字',
       [22,20,16,16,15,14,14,14,11,10,8,8,8,5,5,4,3,3,2,2,1,1],
       7, 106, 84, 48, 40, 10.0, lab=0.03, floor=3.0)
    txt(d, 291, 300, '二十二圆　七列四行　蜀为最大', 7.2, FADE)
    txt(d, 500, 84, '户　二十二', 9.4, ZHE, anchor='lm')
    txt(d, 500, 106, '字　二百零一', 8.4, INK, anchor='lm')
    txt(d, 500, 128, '蜀蠋蠾　二十二　燭　二十', 7.2, INK, anchor='lm')
    txt(d, 500, 146, '辱·促·曲　各十四至十六', 7.2, INK, anchor='lm')
    txt(d, 500, 168, '說文：燎火燭也', 7.0, ZHE, anchor='lm')
    txt(d, 500, 190, '燎火·蜀·辱·粟·曲', 6.9, FADE, anchor='lm')
    txt(d, 300, 330, '說文：燎火燭也　亦姓　文二十', 6.9, FADE)
    txt(d, 300, 356, '燭者，非燈之謂，乃燎火之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷九　燭第三')
    seal(d, 688, 322)


def sc_183(d):
    dz(d, '集韻卷九　入聲上　覺第四（訖岳切·獨用）　十五户　三百六十二字',
       [45,35,32,30,29,28,28,24,22,18,18,16,15,12,10], 5, 148, 104, 74, 62, 14.0)
    txt(d, 291, 300, '十五圆　五列三行　雹为最大', 7.2, FADE)
    txt(d, 500, 84, '户　十五', 9.4, ZHE, anchor='lm')
    txt(d, 500, 106, '字　三百六十二', 8.4, INK, anchor='lm')
    txt(d, 500, 128, '雹　四十五　覺覐　三十五', 7.4, INK, anchor='lm')
    txt(d, 500, 146, '渥　三十二　剥·朔　各廿九至三十', 6.4, INK, anchor='lm')
    txt(d, 500, 168, '說文：寤也，古作覐', 6.8, ZHE, anchor='lm')
    txt(d, 500, 190, '寤·學·岳·雹·濁', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：寤也　古作覐　文三十五', 6.9, FADE)
    txt(d, 300, 356, '覺者，非知之謂，乃寤之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷九　覺第四')
    seal(d, 688, 322)


def sc_184(d):
    dz(d, '集韻卷九　入聲上　質第五（職曰切·獨用）　四十户　四百零八之字',
       [30,28,27,27,26,21,19,18,18,17,16,16,15,13,13,13,12,11,10,9,8,8,8,7,7,7,5,4,4,4,3,3,3,2,2,1,1,1,1,1],
       8, 100, 74, 42, 33, 8.2, lab=0.0, floor=2.6)
    txt(d, 291, 300, '四十圆　八列五行　邲为最大', 7.2, FADE)
    txt(d, 500, 66, '户　四十', 9.4, ZHE, anchor='lm')
    txt(d, 500, 88, '字　四百零八', 8.4, INK, anchor='lm')
    txt(d, 500, 110, '邲　三十　栗·窒　各廿七至廿八', 6.6, INK, anchor='lm')
    txt(d, 500, 128, '質·窒　各二十七', 7.2, INK, anchor='lm')
    txt(d, 500, 150, '說文：以物相贅', 7.0, ZHE, anchor='lm')
    txt(d, 500, 172, '相赘·朴·成·正·形', 6.9, FADE, anchor='lm')
    txt(d, 300, 330, '說文：以物相贅　一曰朴也成也正也形也', 6.0, FADE)
    txt(d, 300, 356, '質者，非實之謂，乃以物相贅之謂也', 10.4, INK)
    caption(d, 690, 46, '集韻卷九　質第五')
    seal(d, 688, 322)


def sc_185(d):
    dz(d, '集韻卷九　入聲上　術第六（食律切·獨用）　十户　一百四十三字',
       [32,29,28,13,12,9,8,8,3,1], 5, 148, 112, 74, 54, 14.0)
    txt(d, 291, 300, '十圆　五列二行　聿为最大', 7.2, FADE)
    txt(d, 500, 92, '户　十', 9.4, ZHE, anchor='lm')
    txt(d, 500, 114, '字　一百四十三', 8.4, INK, anchor='lm')
    txt(d, 500, 136, '聿　三十二　律　二十九', 7.6, INK, anchor='lm')
    txt(d, 500, 154, '術　二十八　黜　十三', 7.6, INK, anchor='lm')
    txt(d, 500, 176, '說文：邑中道也，一曰技也', 6.4, ZHE, anchor='lm')
    txt(d, 500, 198, '邑道·出·卒·律·橘', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：邑中道也　一曰技也　文二十八', 6.4, FADE)
    txt(d, 300, 356, '術者，非技之謂，乃邑中道之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷九　術第六')
    seal(d, 688, 322)




def sc_186(d):
    dz(d, '集韻卷九　入聲上　櫛第七（側瑟切·獨用）　四户　三十九字　底本跨頁割裂，逐行校讀',
       [17,11,10,1], 4, 152, 122, 86, 62, 15.0)
    txt(d, 291, 300, '四圆　四列一行　瑟为最大', 7.2, FADE)
    txt(d, 500, 100, '户　四', 9.4, ZHE, anchor='lm')
    txt(d, 500, 122, '字　三十九', 8.4, INK, anchor='lm')
    txt(d, 500, 144, '瑟㻎　十七　櫛楖扻　十一', 7.2, INK, anchor='lm')
    txt(d, 500, 162, '㓼㔑　十　闕首　一', 7.6, INK, anchor='lm')
    txt(d, 500, 184, '說文：梳枇之總名也', 6.6, ZHE, anchor='lm')
    txt(d, 500, 206, '梳篦·瑟·割·齚', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '側瑟切　梳枇之總名　或作楖扻　文十一', 6.4, FADE)
    txt(d, 300, 356, '櫛者，非梳之謂，乃梳枇總名之謂也', 10.8, INK)
    caption(d, 690, 46, '集韻卷九　櫛第七')
    seal(d, 688, 322)


def sc_187(d):
    dz(d, '集韻卷九　入聲上　勿第八（文拂切·獨用）　三户　六十六字',
       [33,21,12], 3, 190, 150, 96, 0, 17.0)
    txt(d, 291, 300, '三圆　三列一行　拂为最大', 7.2, FADE)
    txt(d, 500, 112, '户　三', 9.4, ZHE, anchor='lm')
    txt(d, 500, 134, '字　六十六', 8.4, INK, anchor='lm')
    txt(d, 500, 156, '拂　三十三', 8.0, INK, anchor='lm')
    txt(d, 500, 174, '佛拂　二十一　勿　十二', 7.4, INK, anchor='lm')
    txt(d, 500, 196, '說文：州里所建旗也，三㳺', 6.2, ZHE, anchor='lm')
    txt(d, 500, 218, '旗→促→禁，一字三義', 6.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：州里所建旗　所以趣民　文十二', 6.2, FADE)
    txt(d, 300, 356, '勿者，非禁之謂，乃州里之旗之謂也', 10.8, INK)
    caption(d, 690, 46, '集韻卷九　勿第八')
    seal(d, 688, 322)


def sc_188(d):
    dz(d, '集韻卷九　入聲上　迄第九（許訖切·獨用）　十户　一百三十八字',
       [32,20,19,19,15,12,8,6,5,2], 5, 148, 112, 74, 54, 14.0)
    txt(d, 291, 300, '十圆　五列二行　鬱為最大', 7.2, FADE)
    txt(d, 500, 92, '户　十', 9.4, ZHE, anchor='lm')
    txt(d, 500, 114, '字　一百三十八', 8.4, INK, anchor='lm')
    txt(d, 500, 136, '鬱欝　三十二　倔誳　二十', 7.2, INK, anchor='lm')
    txt(d, 500, 154, '迄愾訖·孒亥　各十九', 7.6, INK, anchor='lm')
    txt(d, 500, 176, '爾雅：至也', 7.0, ZHE, anchor='lm')
    txt(d, 500, 198, '至·气·乙·屈·郁', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '許訖切　爾雅至也　或作愾訖　文十九', 6.4, FADE)
    txt(d, 300, 356, '迄者，非止之謂，乃至之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷九　迄第九')
    seal(d, 688, 322)


def sc_189(d):
    dz(d, '集韻卷九　入聲上　月第十（魚厥切·獨用）　十五户　一百八十六字',
       [33,24,19,13,19,11,10,9,9,5,5,5,5,18,1][:0] or
       [33,24,19,18,13,11,10,9,9,5,5,5,5,10,1],
       5, 148, 100, 74, 62, 14.0)
    txt(d, 291, 300, '十五圆　五列三行　厥為最大', 7.2, FADE)
    txt(d, 500, 84, '户　十五', 9.4, ZHE, anchor='lm')
    txt(d, 500, 106, '字　一百八十六', 8.4, INK, anchor='lm')
    txt(d, 500, 128, '厥　三十三　越　二十四', 7.4, INK, anchor='lm')
    txt(d, 500, 146, '伐傠·訐　各十九至二十', 7.0, INK, anchor='lm')
    txt(d, 500, 168, '說文：厥也，太隂之精，象形', 6.0, ZHE, anchor='lm')
    txt(d, 500, 190, '唐武后作囝', 6.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：太隂之精　象形　文十八', 6.8, FADE)
    txt(d, 300, 356, '月者，非時之謂，乃太隂之精之謂也', 10.6, INK)
    caption(d, 690, 46, '集韻卷九　月第十')
    seal(d, 688, 322)


def sc_190(d):
    dz(d, '集韻卷九　入聲上　沒第十一（莫勃切·獨用）　十三户　二百三十四字',
       [46,35,27,27,25,21,12,9,9,9,6,4,1], 5, 148, 104, 74, 62, 14.0)
    txt(d, 291, 300, '十三圆　五列三行　孛為最大', 7.2, FADE)
    txt(d, 500, 84, '户　十三', 9.4, ZHE, anchor='lm')
    txt(d, 500, 106, '字　二百三十四', 8.4, INK, anchor='lm')
    txt(d, 500, 128, '孛　四十六　忽　三十五', 7.4, INK, anchor='lm')
    txt(d, 500, 146, '搰·骨　各二十七　揬　二十五', 6.8, INK, anchor='lm')
    txt(d, 500, 168, '說文：沈也', 7.0, ZHE, anchor='lm')
    txt(d, 500, 190, '沉·孛·窣·忽·骨', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：沈也　文九', 7.1, FADE)
    txt(d, 300, 356, '沒者，非亡之謂，乃沈之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷九　沒第十一')
    seal(d, 688, 322)


def sc_191(d):
    dz(d, '集韻卷九　入聲上　曷第十二（何葛切·獨用）　十二户　二百四十四字',
       [36,34,33,31,25,24,20,15,9,6,6,5], 6, 148, 112, 62, 58, 12.5)
    txt(d, 291, 300, '十二圆　六列二行　葛·剌為最大', 7.2, FADE)
    txt(d, 500, 92, '户　十二', 9.4, ZHE, anchor='lm')
    txt(d, 500, 114, '字　二百四十四', 8.4, INK, anchor='lm')
    txt(d, 500, 136, '葛　三十六　剌　三十四', 7.4, INK, anchor='lm')
    txt(d, 500, 154, '曷害　三十三　闥　三十一', 6.8, INK, anchor='lm')
    txt(d, 500, 176, '說文：何也', 7.0, ZHE, anchor='lm')
    txt(d, 500, 198, '何·渴·葛·遏·達', 7.0, FADE, anchor='lm')
    txt(d, 300, 330, '說文：何也　或作害　文三十三', 6.8, FADE)
    txt(d, 300, 356, '曷者，非時之謂，乃何之謂也', 11.2, INK)
    caption(d, 690, 46, '集韻卷九　曷第十二')
    seal(d, 688, 322)




def sc_192(d):
    dz(d, '集韻卷九　入聲上　末第十三（莫葛切·獨用）　十三户　一百五十字',
       [40,30,20,20,12,8,7,6,3,1,1,1,1], 5, 148, 108, 74, 60, 14.0)
    txt(d, 291, 300, '十三圆　五列三行　末為最大', 7.2, FADE)
    txt(d, 500, 88, '户　十三', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　一百五十', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '末　四十　撥　三十', 7.4, INK, anchor='lm')
    txt(d, 500, 150, '活·㔇　各二十　掇　十二', 6.6, INK, anchor='lm')
    txt(d, 500, 172, '說文：木上曰末，从木，一在其上', 5.8, ZHE, anchor='lm')
    txt(d, 500, 194, '括為全韻之樞', 6.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：木上曰末　一曰木上也　文四十', 6.2, FADE)
    txt(d, 300, 356, '末者，非終之謂，乃木上之謂也', 11.0, INK)
    caption(d, 690, 46, '集韻卷九　末第十三')
    seal(d, 688, 322)


def sc_193(d):
    dz(d, '集韻卷九　入聲上　黠第十四（下八切·獨用）　二十户　七十三字',
       [12,11,9,9,6,6,4,4,2,1,1,1,1,1,1,1,1,1,1,1], 5, 148, 100, 72, 46, 11.0, lab=0.10, floor=2.6)
    txt(d, 291, 300, '二十圆　五列四行　户多而字少', 7.2, FADE)
    txt(d, 500, 88, '户　二十', 9.4, ZHE, anchor='lm')
    txt(d, 500, 110, '字　七十三', 8.4, INK, anchor='lm')
    txt(d, 500, 132, '㑻　十二　察　十一', 7.4, INK, anchor='lm')
    txt(d, 500, 150, '傄·札　各九　黠·汃　各六', 6.4, INK, anchor='lm')
    txt(d, 500, 172, '說文：堅固也，一曰慧也', 6.4, ZHE, anchor='lm')
    txt(d, 500, 194, '坚·慧·八·殺·察', 6.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：堅固也　一曰慧也　文六', 6.6, FADE)
    txt(d, 300, 356, '黠者，非狡之謂，乃堅而慧之謂也', 10.8, INK)
    caption(d, 690, 46, '集韻卷九　黠第十四')
    seal(d, 688, 322)


def sc_194(d):
    dz(d, '集韻卷九　入聲上　舝第十五（下轄切·獨用）　十二户　七十四字',
       [20,19,9,7,5,4,3,2,2,1,1,1], 6, 148, 112, 62, 56, 12.0)
    txt(d, 291, 300, '十二圆　六列二行　舝為最大', 7.2, FADE)
    txt(d, 500, 92, '户　十二', 9.4, ZHE, anchor='lm')
    txt(d, 500, 114, '字　七十四', 8.4, INK, anchor='lm')
    txt(d, 500, 136, '舝　二十　頢　十九', 7.4, INK, anchor='lm')
    txt(d, 500, 154, '刮　九　瞎　七　鵽　五', 6.6, INK, anchor='lm')
    txt(d, 500, 176, '說文：車軸耑鍵也，兩穿相背', 5.6, ZHE, anchor='lm')
    txt(d, 500, 198, '键制轴而后车行', 6.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：車軸耑鍵也　从舛省　文二十', 6.2, FADE)
    txt(d, 300, 356, '舝者，非轄之謂，乃軸端之鍵之謂也', 10.4, INK)
    caption(d, 690, 46, '集韻卷九　舝第十五')
    seal(d, 688, 322)


def sc_195(d):
    dz(d, '集韻卷九　入聲上　㞕第十六（先結切·獨用）　二十户　三百七十二字',
       [70,50,30,30,30,30,20,20,19,18,16,13,8,7,6,2,1,1,1,1], 5, 148, 96, 74, 48, 11.5, lab=0.10, floor=2.8)
    txt(d, 291, 300, '二十圆　五列四行　姪為最大', 7.2, FADE)
    txt(d, 500, 84, '户　二十', 9.4, ZHE, anchor='lm')
    txt(d, 500, 106, '字　三百七十二', 8.2, INK, anchor='lm')
    txt(d, 500, 128, '姪㜼　七十　玦璚　五十', 6.8, INK, anchor='lm')
    txt(d, 500, 146, '纈·結·蹩·蔑　各三十', 6.4, INK, anchor='lm')
    txt(d, 500, 168, '說文：動作切切也，一曰敬也', 5.8, ZHE, anchor='lm')
    txt(d, 500, 190, '屑：细而不苟，非碎末', 6.6, FADE, anchor='lm')
    txt(d, 300, 330, '說文：動作切切　一曰敬也勞也　文十九', 5.8, FADE)
    txt(d, 300, 356, '㞕者，非碎之謂，乃動作切切之謂也', 10.4, INK)
    caption(d, 690, 46, '集韻卷九　㞕第十六')
    seal(d, 688, 322)


def sc_196(d):
    dz(d, '集韻卷九　入聲上　薛第十七（私列切·獨用）　四十三户　三百一十三字',
       [40,30,20,20,18,17,16,14,14,12,11,8,8,7,7,6,5,5,5,5,5,4,4,4,3,2,2,2,2,2,2,2,1,1,1,1,1,1,1,1,1,1,1],
       8, 128, 74, 42, 33, 8.2, lab=0.06, floor=3.0)
    txt(d, 291, 300, '四十三圆　八列六行　薛為最大', 7.2, FADE)
    txt(d, 500, 84, '户　四十三', 9.0, ZHE, anchor='lm')
    txt(d, 500, 106, '字　三百一十三', 8.0, INK, anchor='lm')
    txt(d, 500, 128, '薛　四十　孽　三十', 6.8, INK, anchor='lm')
    txt(d, 500, 146, '叕·傑　各二十　拙·劣　各十八', 5.8, INK, anchor='lm')
    txt(d, 500, 168, '說文：艸也，一曰國名，亦姓', 5.6, ZHE, anchor='lm')
    txt(d, 500, 190, '草→国→姓，一草为根', 6.4, FADE, anchor='lm')
    txt(d, 300, 330, '說文：艸也　或省　一曰國名亦姓　文四十', 5.6, FADE)
    txt(d, 300, 356, '薛者，非姓之謂，乃草之謂也', 11.0, INK)
    caption(d, 690, 46, '集韻卷九　薛第十七')
    seal(d, 688, 322)




def sc_std(d, head, cap, sizes, cols, cx0, cy0, dx, dy, rmax, note, hux, zixing,
           mids, gloss, pale, foot, quote, lab=0.10, floor=2.8):
    rows = (len(sizes) + cols - 1) // cols
    cx0, cy0 = 132, (160 if rows == 1 else 88)
    dx = (444 - cx0) / float(cols - 1) if cols > 1 else 0
    dy = (274 - cy0) / float(rows - 1) if rows > 1 else 0
    rmax = min(13.0, min(dx, dy * 0.92) * 0.31)
    dz(d, head, sizes, cols, cx0, cy0, dx, dy, rmax, lab=lab, floor=max(2.2, rmax * 0.22))
    txt(d, 291, 300, note, 7.2, FADE)
    txt(d, 512, 84, hux, 9.0, ZHE, anchor='lm')
    txt(d, 512, 106, zixing, 8.0, INK, anchor='lm')
    y = 128
    for m in mids:
        txt(d, 512, y, m, 6.6, INK, anchor='lm')
        y += 18
    txt(d, 512, y + 4, gloss, 5.8, ZHE, anchor='lm')
    txt(d, 512, y + 24, pale, 6.4, FADE, anchor='lm')
    txt(d, 300, 330, foot, 6.0, FADE)
    txt(d, 300, 356, quote, 10.8, INK)
    caption(d, 690, 46, cap)
    seal(d, 688, 322)



def sc_197(d):
    sc_std(d, '卷十\u3000藥第十八（弋灼切·與鐸通）\u3000二十九户\u3000二百四十字', '集韻卷十\u3000藥第十八', [40, 20, 20, 20, 20, 16, 16, 14, 11, 9, 9, 7, 5, 4, 4, 4, 3, 3, 3, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1], 6, 148, 104, 74, 58, 12.5,
        '二十九圆\u3000六列五行\u3000藥為最大', '户\u3000二十九', '字\u3000二百四十', ['藥\u3000四十\u3000碏·鑠·灼·弱\u3000各二十', '略·噱\u3000各十六\u3000辵\u3000十四', '籰\u3000十一\u3000約·矆\u3000各九'],
        '說文：治病艸', '草·火·光·樂·弱', '說文：治病艸\u3000文四十八', '藥者，非方之謂，乃治病之艸之謂也')


def sc_198(d):
    sc_std(d, '卷十\u3000鐸第十九（達各切·與藥通）\u3000二十五户\u3000一百八十七字', '集韻卷十\u3000鐸第十九', [40, 40, 30, 20, 15, 13, 5, 4, 3, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 5, 148, 104, 74, 60, 13.0,
        '二十五圆\u3000五列五行\u3000託與㖾為最大', '户\u3000二十五', '字\u3000一百八十七', ['託·㖾咢\u3000各四十\u3000昨\u3000三十', '鐸\u3000二十\u3000錯\u3000十五\u3000作\u3000十三'],
        '說文：大鈴也，司馬執鐸', '鈴·託·昨·作·索', '大鈴也，軍法兩有司馬執鐸', '鐸者，非鈴之謂，乃軍令之器之謂也')


def sc_199(d):
    sc_std(d, '卷十\u3000陌第二十（莫白切·與麥㫺通）\u3000二十六户\u3000二百八字', '集韻卷十\u3000陌第二十', [20, 20, 20, 20, 20, 20, 14, 14, 13, 11, 9, 6, 4, 3, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 6, 148, 104, 74, 55, 12.0,
        '二十六圆\u3000六列五行\u3000六户並峙', '户\u3000二十六', '字\u3000二百八', ['陌·拍·度·謋·索·迮\u3000各二十', '㦸·齰\u3000各十四\u3000垎\u3000十三'],
        '阡陌田間道，南北曰阡，東西曰陌', '界·拍·客·㦸', '阡陌田間道\u3000文二十七', '陌者，非路之謂，乃田界之謂也')


def sc_200(d):
    sc_std(d, '卷十\u3000麥第二十一（莫獲切·與陌㫺通）\u3000二十户\u3000二百一十八字', '集韻卷十\u3000麥第二十一', [30, 20, 20, 20, 20, 20, 20, 16, 15, 12, 11, 4, 2, 2, 1, 1, 1, 1, 1, 1], 5, 148, 104, 72, 62, 13.5,
        '二十圆\u3000五列四行\u3000莿為最大', '户\u3000二十', '字\u3000二百一十八', ['莿\u3000三十\u3000六户各二十', '薜\u3000十六\u3000賾\u3000十五\u3000蹢\u3000十二'],
        '秋種厚薶，金王而生，火王而死', '麥·責·隔·戹·馘', '芒穀，秋種厚薶\u3000文佚', '麥者，非穀之謂，乃時令之器之謂也')


def sc_201(d):
    sc_std(d, '卷十\u3000㫺第二十二（思積切·與陌麥通）\u3000二十七户\u3000一百八十九字', '集韻卷十\u3000㫺第二十二', [50, 30, 30, 18, 17, 13, 4, 3, 3, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 6, 148, 104, 74, 56, 12.0,
        '二十七圆\u3000六列五行\u3000睪為最大', '户\u3000二十七', '字\u3000一百八十九', ['睪\u3000五十\u3000積·澤繹\u3000各三十', '擗\u3000十八\u3000辟\u3000十七\u3000擿\u3000十三'],
        '乾肉也，日以晞之', '乾肉·積·澤·辟·石', '乾肉也，从殘肉，日以晞之', '㫺者，非往之謂，乃乾肉之謂也')


def sc_202(d):
    sc_std(d, '卷十\u3000錫第二十三（先的切·獨用）\u3000二十户\u3000一百七十四字', '集韻卷十\u3000錫第二十三', [40, 20, 18, 16, 14, 13, 13, 12, 12, 3, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1], 5, 148, 104, 72, 62, 13.5,
        '二十圆\u3000五列四行\u3000覓為最大', '户\u3000二十', '字\u3000一百七十四', ['覓\u3000四十\u3000錫\u3000二十\u3000䦧\u3000十八', '戚\u3000十六\u3000霹\u3000十四\u3000殈·喫\u3000各十三'],
        '銀鉛之間也，一曰與也', '金·覓·戚·壁·檄', '銀鉛之間也\u3000文二十七', '錫者，非賜之謂，乃銀鉛之間之謂也')


def sc_203(d):
    sc_std(d, '卷十\u3000職第二十四（質力切·與德通）\u3000二十五户\u3000二百七十字', '集韻卷十\u3000職第二十四', [40, 30, 20, 20, 20, 20, 18, 17, 13, 12, 11, 9, 8, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 5, 148, 104, 74, 60, 13.0,
        '二十五圆\u3000五列五行\u3000弋為最大', '户\u3000二十五', '字\u3000二百七十', ['弋\u3000四十\u3000億\u3000三十', '職·即·㽣·堛·愎\u3000各二十'],
        '記微也，一曰主也、業也', '記·弋·億·即·力', '記微也，一曰主也業也\u3000文二十一', '職者，非官之謂，乃記微而主之之謂也')


def sc_204(d):
    sc_std(d, '卷十\u3000德第二十五（的則切·與職通）\u3000十七户\u3000七十二字', '集韻卷十\u3000德第二十五', [15, 13, 13, 7, 6, 4, 3, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1], 6, 148, 112, 62, 54, 11.0,
        '十七圆\u3000六列三行\u3000字少而字重', '户\u3000十七', '字\u3000七十二', ['特\u3000十五\u3000德·忒\u3000各十三', '或\u3000七\u3000國戜圀\u3000六\u3000裓\u3000四'],
        '升也，一曰行之得也', '升·得·特·墨·國', '升也，一曰行之得也\u3000文十三', '德者，非道之謂，乃升與得之謂也')


def sc_205(d):
    sc_std(d, '卷十\u3000緝第二十六（七入切·獨用）\u3000二十二户\u3000一百四十六字', '集韻卷十\u3000緝第二十六', [20, 16, 18, 15, 15, 14, 12, 12, 4, 4, 4, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 5, 148, 104, 74, 58, 12.5,
        '二十二圆\u3000五列五行\u3000習為最大', '户\u3000二十二', '字\u3000一百四十六', ['習\u3000二十\u3000急·緝\u3000各十六至十八', '邑·岌\u3000各十五\u3000泣\u3000十四'],
        '說文：績也', '績·習·急·邑·立', '說文：績也\u3000文十六', '緝者，非捕之謂，乃績之謂也')


def sc_206(d):
    sc_std(d, '卷十\u3000合第二十七（曷閣切·與盇通）\u3000十二户\u3000一百八十五字', '集韻卷十\u3000合第二十七', [40, 40, 20, 20, 20, 19, 18, 4, 1, 1, 1, 1], 6, 148, 112, 62, 56, 12.0,
        '十二圆\u3000六列二行\u3000錔與沓並峙', '户\u3000十二', '字\u3000一百八十五', ['錔·沓\u3000各四十\u3000合·閤·拹\u3000各二十', '答\u3000十九\u3000趿\u3000十八'],
        '合口也，又州名，亦姓', '合·門·覆·沓', '說文：合口也\u3000文二十', '合者，非聚之謂，乃口之合之謂也')


def sc_207(d):
    sc_std(d, '卷十\u3000盇第二十八（轄臘切·與合通）\u3000十三户\u3000一百八字', '集韻卷十\u3000盇第二十八', [20, 20, 17, 14, 8, 4, 4, 2, 1, 1, 1, 1, 1], 5, 148, 108, 72, 54, 11.5,
        '十三圆\u3000五列三行\u3000榻與臘並峙', '户\u3000十三', '字\u3000一百八', ['榻·臘\u3000各二十\u3000醘\u3000十七', '䨿\u3000十四\u3000鰪\u3000八'],
        '覆也，一曰何不也，亦姓', '覆·醘·榻·臘', '說文：覆也\u3000文十五', '盇者，非蓋之謂，乃覆而合之之謂也')


def sc_208(d):
    sc_std(d, '卷十\u3000葉第二十九（弋涉切·與帖業通）\u3000二十五户\u3000一百九十二字', '集韻卷十\u3000葉第二十九', [30, 20, 20, 20, 20, 14, 12, 11, 9, 9, 8, 4, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 5, 148, 104, 74, 60, 13.0,
        '二十五圆\u3000五列五行\u3000巤為最大', '户\u3000二十五', '字\u3000一百九十二', ['巤\u3000三十\u3000葉·魘·接·讋\u3000各二十', '謵\u3000十四\u3000輒\u3000十二'],
        '艸木之葉也，亦姓', '葉·魘·接·讋·巤', '艸木之葉也\u3000文二十四', '葉者，非頁之謂，乃艸木之葉之謂也')


def sc_209(d):
    sc_std(d, '卷十\u3000帖第三十（託協切·與葉業通）\u3000十三户\u3000一百三十字', '集韻卷十\u3000帖第三十', [40, 20, 20, 19, 13, 8, 3, 2, 1, 1, 1, 1, 1], 5, 148, 108, 72, 58, 12.5,
        '十三圆\u3000五列三行\u3000牒為最大', '户\u3000十三', '字\u3000一百三十', ['牒\u3000四十\u3000帖·㼲\u3000各二十', '劦\u3000十九\u3000頰\u3000十三'],
        '帛書署也', '帖·牒·劦·頰·燮', '說文：帛書署也\u3000文二十六', '帖者，非紙之謂，乃帛書之署之謂也')


def sc_210(d):
    sc_std(d, '卷十\u3000業第三十一（逆怯切·與葉帖通）\u3000八户\u3000三十九字', '集韻卷十\u3000業第三十一', [18, 13, 3, 1, 1, 1, 1, 1], 4, 190, 132, 96, 56, 16.0,
        '八圆\u3000四列二行\u3000劫為最大', '户\u3000八', '字\u3000三十九', ['劫\u3000十八\u3000業（首户）\u3000十九', '怯\u3000十三\u3000殜\u3000三'],
        '大板也，懸鍾鼓', '板·劫·怯·脅', '大板也，捷業如鋸齒\u3000文佚', '業者，非事之謂，乃懸鍾鼓之大板之謂也')


def sc_211(d):
    sc_std(d, '卷十\u3000洽第三十二（轄夾切·與狎乏通）\u3000十二户\u3000一百六字', '集韻卷十\u3000洽第三十二', [20, 19, 16, 15, 13, 9, 8, 2, 1, 1, 1, 1], 6, 148, 112, 62, 54, 11.5,
        '十二圆\u3000六列二行\u3000洽為最大', '户\u3000十二', '字\u3000一百六', ['洽\u3000二十\u3000恰\u3000十九\u3000萐\u3000十六', '眨\u3000十五\u3000㘝\u3000十三'],
        '霑也，一曰和也、徧也', '霑·恰·萐·眨·狹', '霑也，一曰和也徧也\u3000文二十七', '洽者，非談之謂，乃霑而徧之謂也')


def sc_212(d):
    sc_std(d, '卷十\u3000狎第三十三（轄甲切·與洽乏通）\u3000七户\u3000三十七字', '集韻卷十\u3000狎第三十三', [18, 9, 6, 1, 1, 1, 1], 4, 180, 126, 92, 60, 15.0,
        '七圆\u3000四列二行\u3000狎為最大', '户\u3000七', '字\u3000三十七', ['狎\u3000十八\u3000霅\u3000九\u3000呷\u3000六', '甲·攝·霅·挾\u3000各一'],
        '犬可習也，一曰近也', '習·霅·呷·甲', '犬可習也，一曰近也\u3000文十八', '狎者，非褻之謂，乃犬可習之謂也')


def sc_213(d):
    sc_std(d, '卷十\u3000乏第三十四（扶法切·與洽狎通）\u3000四户\u3000十一字', '集韻卷十\u3000乏第三十四', [6, 3, 1, 1], 4, 150, 150, 96, 0, 20.0,
        '四圆\u3000四列一行\u3000全書末韻', '户\u3000四', '字\u3000十一', ['乏\u3000六\u3000䎎\u3000三', '灋法佱·饁\u3000各一'],
        '引春秋傳：反正為乏', '反正·法·匱', '反正為乏，一曰匱也\u3000文六', '乏者，非貧之謂，乃反正之謂也')
SCENES = {1: sc_001, 2: sc_002, 3: sc_003, 4: sc_004, 5: sc_005, 6: sc_006, 7: sc_007, 8: sc_008, 9: sc_009, 10: sc_010, 11: sc_011, 12: sc_012, 13: sc_013, 14: sc_014, 15: sc_015, 16: sc_016, 17: sc_017, 18: sc_018, 19: sc_019, 20: sc_020, 21: sc_021, 22: sc_022, 23: sc_023, 24: sc_024, 25: sc_025, 26: sc_026, 27: sc_027, 28: sc_028, 29: sc_029, 30: sc_030, 31: sc_031, 32: sc_032, 33: sc_033, 34: sc_034, 35: sc_035, 36: sc_036, 37: sc_037, 38: sc_038, 39: sc_039, 40: sc_040, 41: sc_041, 42: sc_042, 43: sc_043, 44: sc_044, 45: sc_045, 46: sc_046, 47: sc_047, 48: sc_048, 49: sc_049, 50: sc_050, 51: sc_051, 52: sc_052, 53: sc_053, 54: sc_054, 55: sc_055, 56: sc_056, 57: sc_057, 58: sc_058, 59: sc_059, 60: sc_060, 61: sc_061, 62: sc_062, 63: sc_063, 64: sc_064, 65: sc_065, 66: sc_066, 67: sc_067, 68: sc_068, 69: sc_069, 70: sc_070, 71: sc_071, 72: sc_072, 73: sc_073, 74: sc_074, 75: sc_075, 76: sc_076, 77: sc_077, 78: sc_078, 79: sc_079, 80: sc_080, 81: sc_081, 82: sc_082, 83: sc_083, 84: sc_084, 85: sc_085, 86: sc_086, 87: sc_087, 88: sc_088, 89: sc_089, 90: sc_090,
 91: sc_091, 92: sc_092, 93: sc_093, 94: sc_094, 95: sc_095, 96: sc_096,
 97: sc_097, 98: sc_098, 99: sc_099, 100: sc_100, 101: sc_101, 102: sc_102,
 103: sc_103, 104: sc_104, 105: sc_105, 106: sc_106, 107: sc_107, 108: sc_108,
 109: sc_109, 110: sc_110, 111: sc_111, 112: sc_112, 113: sc_113, 114: sc_114,
 115: sc_115, 116: sc_116, 117: sc_117, 118: sc_118, 119: sc_119,
 120: sc_120, 121: sc_121, 122: sc_122, 123: sc_123, 124: sc_124, 125: sc_125,
 126: sc_126, 127: sc_127, 128: sc_128, 129: sc_129, 130: sc_130, 131: sc_131,
 132: sc_132, 133: sc_133, 134: sc_134, 135: sc_135, 136: sc_136, 137: sc_137,
 138: sc_138, 139: sc_139, 140: sc_140, 141: sc_141, 142: sc_142, 143: sc_143,
 144: sc_144, 145: sc_145, 146: sc_146, 147: sc_147, 148: sc_148, 149: sc_149,
 150: sc_150, 151: sc_151, 152: sc_152, 153: sc_153, 154: sc_154, 155: sc_155,
 156: sc_156, 157: sc_157, 158: sc_158, 159: sc_159, 160: sc_160, 161: sc_161,
 162: sc_162, 163: sc_163, 164: sc_164, 165: sc_165, 166: sc_166, 167: sc_167,
 168: sc_168, 169: sc_169, 170: sc_170, 171: sc_171, 172: sc_172, 173: sc_173,
 174: sc_174, 175: sc_175, 176: sc_176, 177: sc_177, 178: sc_178, 179: sc_179,
 180: sc_180, 181: sc_181, 182: sc_182, 183: sc_183, 184: sc_184, 185: sc_185,
 186: sc_186, 187: sc_187, 188: sc_188, 189: sc_189, 190: sc_190, 191: sc_191,
 192: sc_192, 193: sc_193, 194: sc_194, 195: sc_195, 196: sc_196,
 197: sc_197, 198: sc_198, 199: sc_199, 200: sc_200, 201: sc_201, 202: sc_202, 203: sc_203, 204: sc_204, 205: sc_205, 206: sc_206, 207: sc_207, 208: sc_208, 209: sc_209, 210: sc_210, 211: sc_211, 212: sc_212, 213: sc_213}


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
