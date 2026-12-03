#!/usr/bin/env python3
"""Draft text from the 1924 Breviary text layer (OCR, unchecked) for eye-checking against the page.

python3 draft.py FIRST_DJVU [LAST_DJVU] [--from REGEX] [--to REGEX] [--acc]
Joins the column lines, mends hyphenation, starts a new paragraph at headings (Lectio, R., V., Ant., Oratio, Hymnus,
Capitulum, IN .. NOCTURNO, AD ..), drops running heads and page numbers. --acc adds accents from the Office data (accent.py),
which the eye-check must confirm on the page.
Per-page text: /tmp/b24p/NNNN.txt (restore: see tools/handoff/state/office1954.md)."""
import re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
HEAD = re.compile(r'^(Lectio\b|R\.|R\.br|V\.|y\.|Ant\.|Oratio\b|Hymnus\b|Capitulum\b|IN [IV]+ NOCTURNO|AD [A-Z]|Ad [A-Z][a-z]+ |Psalmus\b|Psalmi\b|Invitatorium\b|Homilia\b|De [A-Z]|Ex [A-Z]|Sermo\b|Benedictio|Absolutio|Versus|Ad Bened|Ad Magnif|Ad Nonam|Ad Tertiam|Ad Sextam|Ad Primam|Die \d|In [IV]+ Nocturno|Lectio j|\* |[A-Z]{4,})')
RUN = re.compile(r'^(\d+\*?|\[\d+\]|Die \d+ \w+\.?.*—.*|.*Commune .*|Feria .* ad \w+.*|Infra Hebd.*|Dominica .* \d+)\s*$')

def lines(a, b):
    out = []
    for p in range(a, b + 1):
        f = '/tmp/b24p/%04d.txt' % p
        if not os.path.exists(f): continue
        ls = open(f, encoding='utf-8').read().split('\n')
        out.append('@@ djvu %d' % p)
        out += ls
    return out

def join(ls):
    paras, cur = [], ''
    for l in ls:
        l = l.rstrip()
        if l.startswith('@@'):
            if cur: paras.append(cur); cur = ''
            paras.append(l); continue
        s = l.strip()
        if not s or re.fullmatch(r'[—\-|.,\'"‘’`^~_:;]+', s) or re.fullmatch(r'\d{1,4}\*?', s): continue
        if HEAD.match(s) and cur:
            paras.append(cur); cur = ''
        if cur.endswith('-'): cur = cur[:-1] + s
        else: cur = (cur + ' ' + s).strip()
    if cur: paras.append(cur)
    return paras

if __name__ == '__main__':
    args = sys.argv[1:]; fr = to = None; acc = '--acc' in args
    if '--from' in args: i = args.index('--from'); fr = args[i + 1]; del args[i:i + 2]
    if '--to' in args: i = args.index('--to'); to = args[i + 1]; del args[i:i + 2]
    args = [a for a in args if a != '--acc']
    a = int(args[0]); b = int(args[1]) if len(args) > 1 else a
    ps = join(lines(a, b))
    on = fr is None
    if acc:
        from accent import accent
    for p in ps:
        if not on and fr and re.search(fr, p): on = True
        if on:
            print(accent(p) if acc and not p.startswith('@@') else p)
        if on and to and re.search(to, p): break
