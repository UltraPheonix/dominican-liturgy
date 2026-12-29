"""The Latin psalter and canticles for the psalm-tone tool (psalms.html, js/psalmtool.js) -> data/psalter_all.js.
Text: Divinum Officium, horas/Latin/Psalterium/Psalmorum (MIT licence, data/office/LICENSE-DivinumOfficium.txt), the
Vulgate (Gallican) psalter with its accents. The flex marks (†) and the sign of the cross (+) are left out: the flex is
placed by js/psalm.js after the Regulae (1965). Each item: [id, title, ref, [[num, text], ...]]."""
import json, os, re, sys
DO = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/divinumofficium/divinum-officium/web/www/horas'
def clean(t):
    t = t.replace('†', ' ').replace('‡', ' ').replace(' + ', ' ').replace('+', '')
    return re.sub(r'\s+', ' ', t).strip()
def build(D, lang):
    out = []
    names = sorted([f[5:-4] for f in os.listdir(D) if re.match(r'Psalm\d+\.txt$', f)], key=int)
    for n in names:
        lines = open(os.path.join(D, 'Psalm%s.txt' % n), encoding='utf-8').read().splitlines()
        title, ref, vv = '', '', []
        for l in lines:
            l = l.strip()
            if not l or l.startswith('$') or l.startswith('&'): continue
            l = re.sub(r'\s*\$ant\b.*$', '', l)
            if not l: continue
            m = re.match(r'^\((.*)\)$', l)
            if m and not vv:
                p = [x.strip() for x in m.group(1).split('*')]
                title, ref = p[0].replace('_', ' '), (p[1] if len(p) > 1 else '')
                continue
            m = re.match(r'^(\d+:\d+[a-z]?)\s+(.*)$', l)
            if m: vv.append([m.group(1), clean(m.group(2))])
            elif vv or int(n) > 200: vv.append(['', clean(l)])
        if not vv: continue
        k = int(n)
        if k <= 150: title, ref = ('Psalmus %d' if lang == 'la' else 'Psalm %d') % k, ''
        # an English verse printed without its asterisk (Psalms 94, 148 and some canticles in this edition): the
        # mediation is put at the stop nearest the middle of the verse, or failing one at the middle word
        if lang == 'en':
            for v in vv:
                if '*' in v[1]: continue
                t = v[1]; mid = len(t) / 2
                stops = [m.end() for m in re.finditer(r'[,;:](?=\s)', t)]
                cut = min(stops, key=lambda c: abs(c - mid)) if stops else None
                if cut is None or abs(cut - mid) > len(t) * 0.35:
                    sp = [m.start() for m in re.finditer(r'\s', t)]
                    cut = min(sp, key=lambda c: abs(c - mid)) if sp else len(t)
                v[1] = (t[:cut].rstrip() + ' * ' + t[cut:].lstrip()).strip()
        # Psalm 94, verse 6: left out by the source's file for this psalm; as the Breviary has it at Matins of the Epiphany (data/office1909/psalter/09.json)
        if n == '94' and not any(v[0] == '94:6' for v in vv):
            k6 = next(i for i, v in enumerate(vv) if v[0] == '94:7')
            vv.insert(k6, ['94:6', 'Veníte adorémus, et procidámus: et plorémus ante Dóminum, qui fecit nos. * Quia ipse est Dóminus Deus noster:' if lang == 'la' else
                           'Come let us adore and fall down: and weep before the Lord that made us. * For he is the Lord our God:'])
        out.append([n, title, ref, vv])
    return out
out = build(DO + '/Latin/Psalterium/Psalmorum', 'la')
js = ('/* The psalter and canticles (Vulgate), from Divinum Officium (MIT licence): tools/psalms/build_psalter.py */\n'
      'window.PSALTER_ALL = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
open('data/psalter_all.js', 'w', encoding='utf-8').write(js)
en = build(DO + '/English/Psalterium/Psalmorum', 'en')
open('data/psalter_en.js', 'w', encoding='utf-8').write('/* The psalter and canticles in English (Douay-Rheims, as in Divinum Officium, MIT licence): tools/psalms/build_psalter.py */\n'
      'window.PSALTER_EN = ' + json.dumps(en, ensure_ascii=False, separators=(',', ':')) + ';\n')
print(len(out), 'Latin', len(js) // 1024, 'KB;', len(en), 'English', os.path.getsize('data/psalter_en.js') // 1024, 'KB')
print('English missing:', sorted(set(x[0] for x in out) - set(x[0] for x in en), key=int))
