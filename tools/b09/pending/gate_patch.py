# apply to tools/b09/build.py AFTER main confirms the push: machine (unchecked) text is shown only when clean
import os; p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'build.py'); s = open(p).read()
anchor = "import names1909 as NM\n"
gate = '''import names1909 as NM
# ---------- quality gate for machine (OCR) text not yet read by eye (Joseph 26-27 Nov: never show doubtful text) ----------
_KNOWN = None
def _known():
    global _KNOWN
    if _KNOWN is None:
        import latcount as LC
        k = {w for w, n in LC.N.items() if n > 0}
        for _l in open(os.path.join(HERE, 'calendar1909.txt'), encoding='utf-8'):
            k |= {LD.base(w)[:4] + '*' for w in re.findall(r"[A-ZÀ-ÝÆŒ][a-zà-ÿæœǽ]+", _l)}
        for _f in [os.path.join(HERE, 'propers_fix.json')] + sorted(glob.glob(os.path.join(HERE, 'fix', '*.json'))):
            k |= {LD.base(w) for w in re.findall(r"[A-Za-zÀ-ÿæœǽÆŒ]+", open(_f, encoding='utf-8').read())}
        _KNOWN = k
    return _KNOWN
STRAY = re.compile(r'[\\^•£$|\\\\\\[\\]{}<>@#=~_«»]|\\b\\w*\\d\\w*[A-Za-z]|\\b[A-Za-z]+\\d')
def machine_ok(t):
    """True when a machine-read text has no stray OCR character and no word unknown to the reference corpora (saints' names allowed)"""
    if not t: return False
    if isinstance(t, (list, tuple)): return all(machine_ok(x) for x in t if isinstance(x, str))
    p = re.sub(r'<([ch])>(\\w)</\\1>', r'\\2', str(t)); p = re.sub(r'</?[rchnk]>', ' ', p)
    if STRAY.search(p): return False
    K = _known()
    for w in re.findall(r"[A-Za-zÀ-ÿæœǽÆŒ]+", p):
        if len(w) < 3: continue
        b = LD.base(w)
        if b in K or (w[0].isupper() and b[:4] + '*' in K): continue
        return False
    return True
'''
assert anchor in s; s = s.replace(anchor, gate, 1)
# 1. Temporale lessons and their responsories
old = "        t = cut_lesson(x['la']); la.append('<c>%s</c>%s' % (t[0], t[1:])); en_.append(x.get('en') or t)\n"
new = ("        t = cut_lesson(x['la'])\n"
       "        if 'verified' in str(x.get('src', '')) or machine_ok([t, x.get('gospel') or '']): la.append('<c>%s</c>%s' % (t[0], t[1:])); en_.append(x.get('en') or t)\n"
       "        else: la.append('<n>Lectio (in præparatione).</n>'); en_.append('<n>Lesson (in preparation).</n>')\n")
assert old in s; s = s.replace(old, new)
old = "        if x.get('resp'):\n            la.append('\\n<h>Responsorium %s</h>\\n' % ROMN[x['n']] + resp_block"
new = "        if x.get('resp') and not machine_ok([v for v in x['resp'].values() if isinstance(v, str)] + [v for v in x['resp'].get('v', []) if isinstance(v, str)]):\n            la.append('\\n<h>Responsorium %s</h>\\n<n>Responsorium (in præparatione).</n>' % ROMN[x['n']]); en_.append('\\n<h>Responsory</h>\\n<n>Responsory (in preparation).</n>')\n        elif x.get('resp'):\n            la.append('\\n<h>Responsorium %s</h>\\n' % ROMN[x['n']] + resp_block"
assert old in s; s = s.replace(old, new)
# 2. lessons of the Commons / feasts (lesson9): unverified machine text only when clean
old = "        t = x['la']; la.append('<c>%s</c>%s' % (t[0], t[1:])); en_.append(x.get('en') or t)\n    else:"
new = ("        t = x['la']\n"
       "        if 'verified' in str(x.get('src', '')) or machine_ok([t, x.get('gospel') or '']): la.append('<c>%s</c>%s' % (t[0], t[1:])); en_.append(x.get('en') or t)\n"
       "        else: la.append('<n>%s</n>' % lang_note[0]); en_.append('<n>%s</n>' % lang_note[1])\n    else:")
assert old in s; s = s.replace(old, new)
# 3. Temporale short propers from the machine reading (TP)
old = "def TP(d, k):\n    x = T['days'].get(tkey(d) or '', {})\n    if k in x: return x.get(k)\n"
new = "def TP(d, k):\n    v = TP0(d, k)\n    return v if v is None or machine_ok(v) else None\ndef TP0(d, k):\n    x = T['days'].get(tkey(d) or '', {})\n    if k in x: return x.get(k)\n"
assert old in s; s = s.replace(old, new)
# 4. saints' prayers from the machine reading
old = "    return final_prayer(best) if best and br >= 0.45 else None"
new = "    o = final_prayer(best) if best and br >= 0.45 else None\n    return o if o and machine_ok(o) else None"
assert old in s; s = s.replace(old, new)
# 5. commemoration antiphons from the machine reading
old = "        if not a or not v: return None\n        if F.get('_tp')"
new = "        if not a or not v: return None\n        if not machine_ok(a): a = F['laud'].get('bened') if hour == 'Laudes' else (F['v1'].get('magn') if c.get('_v1') else (F.get('v2', {}).get('magn') or F['v1'].get('magn')))\n        if not a: return None\n        if F.get('_tp')"
assert old in s; s = s.replace(old, new)
open(p, 'w').write(s); print('patched')
# 6. a machine lesson set with a lesson number twice (two Offices merged by the OCR parse) is not used
s = open(p).read()
old = "def day_lessons(d):\n    k = tkey(d)\n    if k and k in LES: return LES[k]\n    ok = okey(d)\n    return OFF.get(ok, {}).get('lessons', []) if ok else []\n"
new = ("def day_lessons(d):\n    ls = day_lessons0(d); ns = [x.get('n') for x in ls]\n"
       "    return [] if len(ns) != len(set(ns)) else ls\n"
       "def day_lessons0(d):\n    k = tkey(d)\n    if k and k in LES: return LES[k]\n    ok = okey(d)\n    return OFF.get(ok, {}).get('lessons', []) if ok else []\n")
assert old in s; s = s.replace(old, new); open(p, 'w').write(s); print('patched 6')
