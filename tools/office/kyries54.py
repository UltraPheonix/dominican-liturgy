#!/usr/bin/env python3
"""kyries54.py: the Kyrie eléison with its verses after the Benedictus on Maundy Thursday, Good Friday and Holy Saturday, in the 1954 Office (26 Dec. 2026).
The Breviary of 1924 prints them inside its rubric ("duo Fratres stantes ante gradus Altaris dicant: Kyrie eléison. Et Choro respondente ..."), so they stood on the page
as red lines without notes. They stand now as the 1909 Office has them: who sings, and then what is sung, with its notes (Triduum 1927). The words are taken out of the rubric itself;
the rubric stays, for "Rubrics: full" (f). The two rubrics that follow (turned towards the altar; the prostration) stay as they are. Run in after.sh; a second run changes nothing."""
import glob, hashlib, json, os, re
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
W = {'a': ('Duo Fratres ante gradus Altaris:', 'Two friars before the steps of the altar:'), 'c': ('Chorus:', 'The choir:'),
     'm': ('Alii duo Fratres in medio Chori:', 'Two other friars in the middle of the choir:'), 'z': ('Fratres ante gradus, alta voce:', 'The friars before the steps, in a loud voice:')}
KY, DM = ('Kyrie eléison.', 'Lord, have mercy.'), ('Dómine miserére.', 'Lord, have mercy.')
KY = ('Kyrie eléison.', 'Kyrie eleison.'); CH = ('Christe eléison.', 'Christe eleison.')
XP = ('Christus Dóminus factus est obédiens usque ad mortem.', 'Christ the Lord became obedient unto death.'); MO = ('Mortem autem crucis.', 'Even the death of the cross.')
VEN = {'Qui passúrus': 'Who didst come to suffer for our sake.', 'Agno miti': 'The meek Lamb, to whom the wolf gave venomous kisses.',
       'Qui expánsis': 'Who with hands outstretched upon the cross didst draw all ages unto thee.', 'Vita in ligno': 'Life dies upon the tree: hell and mourning death are despoiled.',
       'Qui prophétice': 'Who by the prophet didst say: O death, I will be thy death.', 'Te qui vincíri': 'Thee, who wast willing to be bound, and hast delivered us from the bonds of death.'}
def lay(t):
    """the rubric's own words -> the section laid out; stops when the rubric is not the one expected"""
    p = re.sub(r'\s+', ' ', re.sub(r'</?n>|⟦\w*⟧', ' ', t)).strip()
    v = re.search(r'cantent Versum: (.+?) Et Chorus dicat: Christe', p)[1]; w = re.findall(r'ante gradus ℣\. (.+?) Item Chorus: Christe', p); assert len(w) == 2, p
    assert p.count('Kyrie eléison') == 6 and p.count('Christe eléison.') == 3 and p.count('Dómine miserére.') == 3 and p.count(XP[0]) == 3 and p.endswith('alta voce: Mortem autem crucis.'), p
    en = lambda x: next(b for a, b in VEN.items() if x.startswith(a)); S = '<r>℣.</r> '
    L = [('a', *KY), ('c', *KY), ('a', *KY), ('m', *DM), ('c', *XP), ('a', v, en(v)), ('c', *CH), ('a', S + w[0], S + en(w[0])), ('c', *CH), ('a', S + w[1], S + en(w[1])), ('c', *CH),
         ('m', *DM), ('c', *XP), ('a', *KY), ('c', *KY), ('a', *KY), ('m', *DM), ('c', *XP), ('z', *MO)]
    la, eng = ['<h>Post Benedictus</h>'], ['<h>After the Benedictus</h>']
    for k, a, b in L: la += ['⟦c⟧<n>%s</n>' % W[k][0], a]; eng += ['⟦c⟧<n>%s</n>' % W[k][1], b]
    return '\n'.join(la), '\n'.join(eng)
def main():
    C = json.load(open(R + '/data/office/common.json', encoding='utf-8')); C = C.get('b', C); n = m = 0
    for f in sorted(glob.glob(R + '/data/office/20??/*.json')):
        d = json.load(open(f, encoding='utf-8')); L = d['h'].get('Laudes') or []; B = d.setdefault('b', {}); g = lambda k: B.get(k) or C.get(k) or ''
        i = next((i for i, r in enumerate(L) if 'duo Fratres stantes ante gradus Altaris dicant' in g(r[0])), None)
        if i is None: continue
        n += 1; la, en = g(L[i][0]).split('\n'), g(L[i][1]).split('\n'); assert len(la) == len(en), f
        e = next(j for j, x in enumerate(la) if 'alta voce: Mortem autem crucis.' in x) + 1; ka, kb = lay('\n'.join(la[:e]))
        if la[0].startswith('⟦f⟧'): continue
        for x in (la, en):
            for j in range(e): x[j] = '⟦f⟧' + x[j]
        rows = [('\n'.join(la[:e]), '\n'.join(en[:e])), (ka, kb)] + ([('\n'.join(la[e:]), '\n'.join(en[e:]))] if len(la) > e else [])
        out = []
        for a, b in rows: x, y = hid(a), hid('en' + b); B[x] = a; B[y] = b; out.append([x, y] + L[i][2:])
        L[i:i + 1] = out; use = {k for H in d['h'].values() for r in H for k in r if isinstance(k, str)}; d['b'] = {k: v for k, v in B.items() if k in use}; m += 1
        open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
    print('kyries54: days %d, laid out now %d' % (n, m))
if __name__ == '__main__': main()
