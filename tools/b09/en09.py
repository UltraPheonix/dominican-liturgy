#!/usr/bin/env python3
"""The English of the lines in fix/en_lines09.json into the 1909 days: python3 tools/b09/en09.py   (last step of tools/office/after.sh 1909; a second run changes nothing)
finish09.py gives a line the English of the same Latin line in the 1954 Office; where that is wrong or is Latin itself, the file here wins. Also the
headings of the Gospel at the Pretiosa ("Secúndum Lucam. Cap. 1."), which stood in Latin in the English column, and the answer Deo grátias after it.
Only the English column is touched."""
import glob, hashlib, json, os, re
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); D9 = os.environ.get('D9') or R + '/data/office1909'
T = dict({k: v for k, v in json.load(open(R + '/tools/b09/fix/r2_rules.json', encoding='utf-8')).get('_en', {}).items() if k != '_about'}, **json.load(open(R + '/tools/b09/fix/en_lines09.json', encoding='utf-8'))['lines'])      # the lines the rules of the second round add, then the corrections
U = json.load(open(R + '/tools/b09/fix/r2_rules.json', encoding='utf-8')).get('_en_fill', {})      # only where the line stands without English
import sys; sys.path.insert(0, R + '/tools/b09'); import acc09, finish09, obitus09
for _l, _e, _n, _p in obitus09.OBITS.values(): T.setdefault(_l, _e); T.setdefault('Item ' + _l, 'Also ' + _e[0].lower() + _e[1:])      # the Obits of the Masters at Prime (vol. 1 pp. xxxiv-xxxvj)
for _l, _e in obitus09.ANNIV.items(): T.setdefault(_l, _e)
TT = {k: v for k, v in finish09.TT.items()}
T = {acc09.acc(k): v for k, v in T.items()}; U = {acc09.acc(k): v for k, v in U.items()}      # the keys as the texts stand after acc09.py
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
EV = {'Matthæum': 'Matthew', 'Matthǽum': 'Matthew', 'Marcum': 'Mark', 'Lucam': 'Luke', 'Joánnem': 'John'}
PRE = re.compile(r'^((?:⟦\w*⟧)*)(<[nhr]>)?(.*?)(</[nhr]>)?$')
def body(x):
    """a line's marks before, its text without tags, its marks after"""
    m = re.match(r'^((?:⟦\w*⟧)*(?:<r>(?:[℣℟]\.(?:br\.)?|Ant\.)</r> |<[nhr]>(?!.*</[nhr]> ))?)(.*?)(</[nhr]>)?$', x)
    return m.group(1), re.sub(r'\s+', ' ', re.sub(r'<br> ?', ' ', re.sub(r'</?[nhrc]>', '', m.group(2)))).strip(), m.group(3) or ''
def english(x, y):
    a, t, z = body(acc09.acc(x))
    if t in T: return a + T[t] + z
    if t in U and 'English in preparation' in y: return a + U[t] + z
    m = re.match(r'^Secúndum (Matth[æǽ]um|Marcum|Lucam|Joánnem)\. Cap\. (\d+)\.$', t)
    if m and re.search(r'Sec[uú]ndum|English in prep', y): return '%sAccording to %s. Chapter %s%s' % (a, EV[m.group(1)], m.group(2), z)
    # 'A capítulo de sequénti: ...', the note at the divided Vespers, stood in Latin in the English column
    m = re.match(r'^A capítulo de sequénti: (.*?)( \(translatum\))?\.$', t)
    if m: return a + 'From the chapter, of the following: %s%s.' % (re.sub(r'^the ', 'the ', finish09.title_en(m.group(1)) or finish09.title_en(m.group(1) + '.') or m.group(1)), ' (transferred)' if m.group(2) else '') + z
    if t == 'A capítulo de Dominica.': return a + 'From the chapter, of the Sunday.' + z
    m = re.match(r'^(Martyrologium Ordinis Prædicatorum, 1890|Constitutiones, in Martyrologio O\.P\. 1890)([:,] (?:IA copy )?pdf .*)$', t)          # the source line under the Martyrology and the Constitutions
    if m: return a + ('Martyrology of the Order of Preachers, 1890' if m.group(1)[0] == 'M' else 'Constitutions, in the Martyrology O.P. 1890') + m.group(2) + z
    if t == 'Deo grátias.' and y == x: return a + 'Thanks be to God.' + z
    return y
def main():
    cp = D9 + '/common.json'; C = json.load(open(cp, encoding='utf-8')); n = days = 0
    for f in sorted(glob.glob(D9 + '/20??/*.json')):
        d = json.load(open(f, encoding='utf-8')); B = d.setdefault('b', {}); ch = False
        for rows in d['h'].values():
            for r in rows:
                if len(r) < 2 or not r[1]: continue
                la, en = B.get(r[0]) or C.get(r[0], ''), B.get(r[1]) or C.get(r[1], ''); A, E = la.split('\n'), en.split('\n')
                if len(A) != len(E): continue
                G = [english(x, y) for x, y in zip(A, E)]
                if G != E:
                    n += sum(p != q for p, q in zip(G, E)); t = '\n'.join(G); r[1] = hid('en' + t); B[r[1]] = t; ch = True
        if ch: days += 1; json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('en09: %d lines, %d days' % (n, days))
if __name__ == '__main__': main()
