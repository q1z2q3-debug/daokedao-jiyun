#!/usr/bin/env python3
"""一键推进一课：田字格 + 章节数据 + VERSION + CHANGELOG + 构建 + 推送。

用法: python3 scripts/advance.py <no> <title> <char> <vol> <cname> <changelog正文>
"""
import json, os, re, subprocess, sys

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
no = int(sys.argv[1]); title = sys.argv[2]; ch = sys.argv[3]
vol = sys.argv[4]; cname = sys.argv[5]; note = sys.argv[6]

# 田字格键位
p = 'scripts/fig/grid.py'
s = open(p, encoding='utf-8').read()
chars_zone = s[s.index('CHARS'):]
if (": '%s'" % ch) not in chars_zone:
    idx = s.index('}', s.index('CHARS'))
    s = s[:idx] + ", %d: '%s'" % (no, ch) + s[idx:]
    open(p, 'w', encoding='utf-8').write(s)
subprocess.run(['python3', 'scripts/fig/grid.py', str(no)], check=True)

# 章节数据
d = json.load(open('book/chapters.json', encoding='utf-8'))
if not any(i['no'] == no for i in d['items']):
    d['items'].append({'no': no, 'file': '%03d.md' % no, 'title': title, 'char': ch})
json.dump(d, open('book/chapters.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

prev = json.load(open('book/%d.json' % (no - 1), encoding='utf-8'))
prev['items'].append({'no': no, 'name': cname, 'char': ch, 'vol': vol})
json.dump(prev, open('book/%d.json' % no, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# VERSION
ver = open('VERSION').read().strip()
a, b = ver.rsplit('.', 1)
nv = '%s.%d' % (a, int(b) + 1)
open('VERSION', 'w').write(nv + '\n')

# CHANGELOG
s = open('CHANGELOG.md', encoding='utf-8').read()
sec = '## v%s　%03d %s（2026-12-11）\n\n%s\n\n' % (nv, no, title, note)
open('CHANGELOG.md', 'w', encoding='utf-8').write(sec + s)

subprocess.run(['python3', 'scripts/build_site.py'], check=True, capture_output=True)
r = subprocess.run(['python3', 'scripts/mkfont.py'], check=True, capture_output=True, text=True)
print(r.stdout.strip())
subprocess.run(['git', 'add', '-A'], check=True)
subprocess.run(['git', 'commit', '-q', '-m', '%03d %s v%s' % (no, title, nv)], check=True)
subprocess.run(['git', 'push', '-q', 'origin', 'main'], check=True)
print('v' + nv, subprocess.run(['git', 'log', '--oneline', '-1'],
                              capture_output=True, text=True).stdout.strip())
