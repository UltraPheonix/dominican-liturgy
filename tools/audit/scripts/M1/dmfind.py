"""dmfind.py: the 1959 English records whose Latin matches a given Latin prayer (strict compare, OCR tolerant)"""
import sys, pickle, collections, difflib
sys.path.insert(0, '/home/claude/dominican-liturgy/tools/orat39'); sys.path.insert(0, '/home/claude/dominican-liturgy/tools/orat39/dm1959')
import dm_verbatim as V, cmp as C
recs = [r for r in pickle.load(open('/home/claude/dominican-liturgy/tools/orat39/dm1959/work/dmrec.pkl', 'rb')) if r]
def find(la, n=3):
    f = V.F(la); out = []
    for r in recs:
        for L in (r['la'], r['la_l']):
            g = V.F(V.dm_body(L))
            if abs(len(g) - len(f)) > 0.5 * len(f): continue
            ratio = difflib.SequenceMatcher(None, f, g, autojunk=False).ratio()
            if ratio > 0.7: out.append((ratio, r, C.compare(la, V.dm_body(L))[0])); break
    out.sort(key=lambda t: -t[0]); return out[:n]
if __name__ == '__main__':
    Q = {
     'C33 or': "Deus, qui inter cetera potentiae tuae miracula, etiam in sexu fragili victoriam martyrii contulisti: concede propitius, ut qui beatae N. Martyris tuae natalitia colimus; per ejus ad te exempla gradiamur",
     'C33 se': "Suscipe, Domine, munera, quae in beatae N. Martyris tuae solemnitate deferimus: cujus nos confidimus patrocinio liberari",
     'C33 pc': "Auxilientur nobis, Domine, sumpta mysteria; et intercedente beata N. Martyre tua, sempiterna faciant protectione gaudere",
     'C36 or': "Tuorum corda fidelium Deus miserator illustra: et beatae N. precibus gloriosis, fac nos prospera mundi despicere; et caelesti semper consolatione gaudere",
     'C36 se': "Munera, Domine, nostrae devotionis offerimus: ut tibi grata, et nobis salutaria, beatae N. pia supplicatione reddantur",
     'C36 pc': "Quaesumus omnipotens Deus: ut quos salutaribus dignatus es erudire mysteriis; beatae N. intercessione gloriosa, caelestibus reficias alimentis",
     'A or1': "Deus indulgentiarum Domine, da animae famuli tui vel famulae tuae, cujus anniversarium depositionis diem commemoramus; refrigerii sedem, quietis beatitudinem, et luminis claritatem",
     'A se1': "Propitiare Domine supplicationibus nostris pro anima famuli tui vel famulae tuae, cujus hodie annua dies agitur, pro qua tibi offerimus sacrificium laudis: ut eam Sanctorum tuorum consortio sociare digneris",
     'A pc1': "Praesta, quaesumus Domine, ut anima famuli tui vel famulae tuae, cujus anniversarium depositionis diem commemoramus; his purgata sacrificiis, indulgentiam pariter, et requiem capiat sempiternam",
    }
    for k, la in Q.items():
        print('##', k)
        for ratio, r, real in find(la):
            print('   %.2f pdf%d i%d %s | %s' % (ratio, r['p'] + 1, r['i'], real[:3], r['en'][:230]))
