"""the machine text of the 1909 Breviary cut into pieces: volume, page, day of the feast, Hour, kind, text"""
import json, re, os, unicodedata, pickle
B = '/tmp/w09/breviarium_1909_v%d/p%04d.json'
def na(s):
    s = s.replace('æ', 'ae').replace('ǽ', 'ae').replace('Æ', 'Ae').replace('Ǽ', 'Ae').replace('œ', 'oe').replace('Œ', 'Oe')
    return ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))
def key(s): return re.sub(r'[^a-z]', '', na(re.sub(r'<[^>]*>|⟦[^⟧]*⟧|⟨[^⟩]*⟩', '', s)).lower().replace('j', 'i').replace('v', 'u'))
def lj(p):
    if not os.path.exists(p): return []
    s = open(p, encoding='utf-8').read()
    try: x = json.loads(s, strict=False)
    except Exception: x = [dict(category=m.group(1), text=m.group(2).replace('\\n', '\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"', s)]
    return [z for z in x if isinstance(z, dict)]
MO = {m[:4]: i + 1 for i, m in enumerate('JANUARII FEBRUARII MARTII APRILIS MAJI JUNII JULII AUGUSTI SEPTEMBRIS OCTOBRIS NOVEMBRIS DECEMBRIS'.split())}; MO.update({'MAII': 5, 'MAI': 5, 'FEBR': 2, 'SEPT': 9})
def rom(s):
    v = {'i': 1, 'v': 5, 'x': 10, 'l': 50, 'c': 100}; s = s.lower().replace('j', 'i'); t = 0
    for a, b in zip(s, s[1:] + ' '): t += -v[a] if b in v and v[b] > v[a] else v[a]
    return t
def pages(v, a, b):
    for n in range(a, b + 1): yield n, lj(B % (v, n))
def heads(v, a, b):
    out = []
    for n, L in pages(v, a, b):
        for x in L:
            t = na(x.get('text') or ''); 
            if x.get('category') == 'Page-header': continue
            m = re.match(r'[#\s]*(?:EADEM )?DIE ([IVXLCJivxlcj]+)\.? *([A-Z]{3,10})', t.replace('\n', ' '))
            if m and m.group(2)[:4] in MO or m and m.group(2)[:3] == 'MAJ':
                out.append((v, n, MO.get(m.group(2)[:4], 5), rom(m.group(1)), t.replace('\n', ' ')[:110]))
    return out
