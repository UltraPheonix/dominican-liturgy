"""add.py 'TITLE' VOL PDF 'ORATIO' ['note'] ['at,at'] : add a prayer read by eye to tools/b09/fix/h01.json"""
import json, sys, collections, os, re
p = os.environ.get('FIXOUT', '/home/claude/dominican-liturgy/tools/b09/fix/h01.json')
d = json.load(open(p), object_pairs_hook=collections.OrderedDict) if os.path.exists(p) else collections.OrderedDict(
    _about='Office helper, 2026-12-03 (session 2): saints\' prayers read by eye on the Breviarium S.O.P. 1909 scans, calendar order from 02-25 '
           '(vol. 1 book page = pdf - 86; vol. 2 = pdf - 82). Key = calendar1909.txt title.')
title, vol, pdf, orat = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
cal = {l.split('|')[1] for l in open('/home/claude/dominican-liturgy/tools/b09/calendar1909.txt', encoding='utf-8') if re.match(r'\d\d-\d\d\|', l)}
assert title in cal, 'not a calendar title: ' + title
assert re.search(r'(Per Dóminum|Per eúmdem|Qui vivis|Qui tecum vivit|Qui vivis et regnas|Per eúndem)\.$', orat), 'conclusion?'
off = {'v1': 86, 'v2': 82}[vol]
e = collections.OrderedDict(pages='%s pdf %d (book p. %d)' % (vol, pdf, pdf - off), oratio=orat)
if len(sys.argv) > 5 and sys.argv[5]: e['note'] = sys.argv[5]
if len(sys.argv) > 6 and sys.argv[6]: e['at'] = sys.argv[6].split(',')
d[title] = e
open(p, 'w').write(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
print(len(d) - 1, 'entries;', title)
