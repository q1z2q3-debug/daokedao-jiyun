# -*- coding: utf-8 -*-
"""田字格：300×300，楷字一格。用法 python3 scripts/fig/grid.py [n...]"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

SERIF = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
PAPER = (247, 244, 238)
INK = (37, 33, 29)
LINE = (150, 140, 126)

CHARS = {1: '集', 2: '卷', 3: '平', 4: '上', 5: '去', 6: '入', 7: '同', 8: '東', 9: '冬', 10: '鍾', 11: '江', 12: '支', 13: '脂', 14: '之', 15: '微', 16: '魚', 17: '虞', 18: '模', 19: '齊', 20: '佳', 21: '皆', 22: '灰', 23: '咍', 24: '眞', 25: '諄', 26: '臻', 27: '文', 28: '欣', 29: '元', 30: '魂', 31: '痕', 32: '寒', 33: '桓', 34: '刪', 35: '山', 36: '先', 37: '僊', 38: '蕭', 39: '宵', 40: '爻', 41: '豪', 42: '歌', 43: '戈', 44: '麻', 45: '陽', 46: '唐', 47: '庚', 48: '耕', 49: '清', 50: '青', 51: '蒸', 52: '登', 53: '尤', 54: '侯', 55: '幽', 56: '侵', 57: '覃', 58: '談', 59: '鹽', 60: '沾', 61: '嚴', 62: '咸', 63: '銜', 64: '凡', 65: '蕫', 66: '腫', 67: '講', 68: '紙', 69: '㫖', 70: '止', 71: '尾', 72: '語', 73: '噳', 74: '姥', 75: '薺', 76: '蟹', 77: '駭', 78: '賄', 79: '海', 80: '軫', 81: '準', 82: '吻', 83: '隱', 84: '阮', 85: '混', 86: '很', 87: '旱', 88: '緩', 89: '潸', 90: '産', 91: '銑', 92: '獮', 93: '篠', 94: '小', 95: '巧', 96: '晧', 97: '哿', 98: '果', 99: '馬', 100: '養', 101: '蕩', 102: '梗', 103: '耿', 104: '靜', 105: '迥', 106: '拯', 107: '等', 108: '有', 109: '厚', 110: '黝', 111: '寢', 112: '感', 113: '敢', 114: '琰', 115: '忝', 116: '儼', 117: '豏', 118: '檻', 119: '范', 120: '送', 121: '宋', 122: '用', 123: '絳', 124: '寘', 125: '至', 126: '志', 127: '未', 128: '御', 129: '遇', 130: '莫', 131: '霽', 132: '祭', 133: '夳', 134: '卦', 135: '怪', 136: '夬', 137: '隊'}
SS = 2

def build(n):
    ch = CHARS[n]
    S = 300 * SS
    img = Image.new('RGB', (S, S), PAPER)
    d = ImageDraw.Draw(img)
    m = 24 * SS
    d.rectangle([m, m, S - m, S - m], outline=INK, width=SS)
    cx, cy = S // 2, S // 2
    for i in range(0, S - 2 * m, 6 * SS):
        d.line([m + i, cy, m + i + 3 * SS, cy], fill=LINE, width=max(1, SS // 2))
        d.line([cx, m + i, cx, m + i + 3 * SS], fill=LINE, width=max(1, SS // 2))
    f = ImageFont.truetype(SERIF, int(S * 0.46))
    bb = d.textbbox((0, 0), ch, font=f)
    d.text((cx - (bb[2] - bb[0]) / 2 - bb[0], cy - (bb[3] - bb[1]) / 2 - bb[1]), ch, font=f, fill=INK)
    out = os.path.join(os.path.dirname(__file__), '..', '..', 'docs', 'assets', 'tian')
    os.makedirs(out, exist_ok=True)
    img.resize((300, 300), Image.LANCZOS).save(os.path.join(out, '%03d.png' % n))
    print('grid', n, ch)

if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or list(CHARS)
    for n in ns:
        build(n)
