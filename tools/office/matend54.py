#!/usr/bin/env python3
"""matend54.py: Matins said apart from Lauds by one who prays alone, in the 1954 Office (24 Dec. 2026).

"In privata recitatione Matutinum a Laudibus separari potest, quo in casu, post Hymnum Te Deum, vel post ultimum Responsorium, dicitur:
V. Dóminus vobíscum. R. Et cum spíritu tuo. Orémus. Et dicitur Oratio ut ad Laudes. Post Orationem additur: V. Dóminus vobíscum. R. Et cum
spíritu tuo. V. Benedicámus Dómino. R. Deo grátias. V. Fidélium ánimæ ... R. Amen. Deinde dicitur Pater noster totum secreto. In publica vero
recitatione Matutinum in Choro a Laudibus separari non potest, nisi in nocte Nativitatis Domini" (Breviarium S.O.P. 1924, p. 394, pdf 472, seen).
So the ending stands after Matins of every day, with the prayer of that day's Lauds, for one alone (a) when no other Hour follows at once (n);
V. Dómine exáudi for one who is neither priest nor deacon, as in the other Hours. Not in the three days before Easter and on All Souls, whose
Matins and Lauds end in their own way ("Hoc triduo, finito ix. R., non dicatur V. ante Laudes, sed statim inchoetur": Maundy Thursday). The breviary of 1909
has no such rubric.
Two rubrics for Full rubrics (f), that stood on no day: before the Fidélium of Vespers, "Quando vero plures Horæ simul sunt dicendæ, tunc solum in
fine ultimæ Horæ dicatur Fidélium, nisi aliter notetur" (p. 387, pdf 465, seen); at the head of the Pretiosa, "Quando Matutinæ cum Laudibus in sero
dicuntur, tunc Pretiósa reservetur in crastinum, et dicatur immediate post Primam" (p. 396, pdf 474). Run in after.sh after posture.py; a second run changes nothing.   --check counts only."""
import glob, hashlib, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
H = ('<h>In privata recitatione</h>', '<h>In private recitation</h>')
A = [('⟦an⟧<n>In privata recitatione Matutinum a Laudibus separari potest, quo in casu, post Hymnum Te Deum, vel post ultimum Responsorium, dicitur:</n>',
      '⟦an⟧<n>In private recitation Matins may be separated from Lauds; in that case, after the Hymn Te Deum, or after the last Responsory, there is said:</n>')]
DV = [('⟦ans⟧<r>℣.</r> Dóminus vobíscum.', '⟦ans⟧<r>℣.</r> The Lord be with you.'), ('⟦ans⟧<r>℟.</r> Et cum spíritu tuo.', '⟦ans⟧<r>℟.</r> And with thy spirit.'),
      ('⟦anl⟧<r>℣.</r> Dómine exáudi oratiónem meam.', '⟦anl⟧<r>℣.</r> O Lord, hear my prayer.'), ('⟦anl⟧<r>℟.</r> Et clamor meus ad te véniat.', '⟦anl⟧<r>℟.</r> And let my cry come unto thee.')]
O = [('⟦an⟧Orémus.', '⟦an⟧Let us pray.'), ('⟦an⟧<n>Et dicitur Oratio ut ad Laudes.</n>', '⟦an⟧<n>And the Prayer is said as at Lauds.</n>')]
Z = [('⟦an⟧<r>℟.</r> Amen.', '⟦an⟧<r>℟.</r> Amen.'), ('⟦an⟧<n>Post Orationem additur:</n>', '⟦an⟧<n>After the Prayer there is added:</n>')]
E = [('⟦an⟧<r>℣.</r> Benedicámus Dómino.', '⟦an⟧<r>℣.</r> Let us bless the Lord.'), ('⟦an⟧<r>℟.</r> Deo grátias.', '⟦an⟧<r>℟.</r> Thanks be to God.'),
     ('⟦an⟧<r>℣.</r> Fidélium ánimæ per misericórdiam Dei requiéscant in pace.', '⟦an⟧<r>℣.</r> May the souls of the faithful departed, through the mercy of God, rest in peace.'),
     ('⟦an⟧<r>℟.</r> Amen.', '⟦an⟧<r>℟.</r> Amen.'), ('⟦an⟧<n>Deinde dicitur Pater noster totum secreto.</n>', '⟦an⟧<n>Then the whole Our Father is said silently.</n>')]
FID = ('⟦f⟧<n>Quando vero plures Horæ simul sunt dicendæ, tunc solum in fine ultimæ Horæ dicatur Fidélium, nisi aliter notetur.</n>',
       '⟦f⟧<n>But when several Hours are to be said together, the Fidélium is said only at the end of the last Hour, unless it is otherwise noted.</n>')
PRE = ('⟦f⟧<n>Quando Matutinæ cum Laudibus in sero dicuntur, tunc Pretiósa reservetur in crastinum, et dicatur immediate post Primam.</n>',
       '⟦f⟧<n>When Matins with Lauds are said in the evening, the Pretiósa is kept for the next day, and is said immediately after Prime.</n>')
def put(rows, B, g, at, line):
    """line = (Latin, English) before the first line where at() is true, or after the heading (at None)"""
    for r in rows:
        la, en = g(r[0]).split('\n'), g(r[1]).split('\n')
        if at is None: k = 1 if la[0] == '<h>Ad Pretiosa</h>' else None
        else: k = next((i for i, x in enumerate(la) if at(x)), None)
        if k is None: continue
        if line[0] in la or len(la) != len(en): return 0
        la.insert(k, line[0]); en.insert(k, line[1]); a, b = '\n'.join(la), '\n'.join(en); r[0], r[1] = hid(a), hid('en' + b); B[r[0]] = a; B[r[1]] = b; return 1
    return 0
NOT = re.compile(r'Cena Domini|Parasceve|Sabbat\w+ Sanct|Fidelium Defunctorum', re.I)

def main():
    base = R + '/data/office'; C = json.load(open(base + '/common.json', encoding='utf-8')); C = C.get('b', C); n = ch = 0; no = []
    for f in sorted(glob.glob(base + '/20??/*.json')):
        d = json.load(open(f, encoding='utf-8')); B = d.setdefault('b', {}); g = lambda k: B.get(k) or C.get(k) or ''; M = d['h'].get('Matutinum'); L = d['h'].get('Laudes')
        if not M or not L or not d.get('t') or NOT.search(d['t'][0].split(' ~ ')[0]): continue
        old = [r for r in M if g(r[0]).startswith(H[0])]; r = next((r for r in L if re.match(r'<h>Oratio', g(r[0])) and 'Orémus' in g(r[0])), None)
        if not r: no.append((f[-15:-5], 'no prayer at Lauds')); continue
        la, en = g(r[0]).split('\n'), g(r[1]).split('\n')
        i = next(i for i, x in enumerate(la) if re.sub(r'<[^>]+>|⟦\w*⟧', '', x).strip() == 'Orémus.'); j = next((j for j in range(i + 1, len(la)) if 'Amen.' in la[j]), None)
        if j is None or len(la) != len(en) or not 1 <= j - i <= 4: no.append((f[-15:-5], 'the lines of the prayer', len(la), len(en), i, j)); continue
        P = [('⟦an⟧' + a, '⟦an⟧' + b) for a, b in zip(la[i + 1:j], en[i + 1:j]) if not re.match(r'^(?:⟦\w*⟧)?<n>', a)]
        if any('⟦' in a[4:] for a, _ in P): no.append((f[-15:-5], 'a flag in the prayer', P[0][0][:80])); continue
        T = A + DV + O + P + Z + DV + E; a, b = (H[k] + '\n' + '\n'.join(x[k] for x in T) for k in (0, 1)); ka, kb = hid(a), hid('en' + b); n += 1
        two = put(d['h'].get('Vespera', []), B, g, lambda x: 'Fidélium ánimæ per misericórdiam' in x, FID) + put(d['h'].get('Prima', []), B, g, None, PRE)
        if old and old == [[ka, kb]] and M[-1] == [ka, kb]:
            if not two: continue
        else: d['h']['Matutinum'] = [x for x in M if x not in old] + [[ka, kb]]; B[ka] = a; B[kb] = b
        ch += 1
        use = {x for rows in d['h'].values() for q in rows for x in q if x}; d['b'] = {k: v for k, v in B.items() if k in use}
        if '--check' not in sys.argv: json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('matend54: %d days have it, %d changed; without it: %s' % (n, ch, no[:12]))
if __name__ == '__main__': main()
