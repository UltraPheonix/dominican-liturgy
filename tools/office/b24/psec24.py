"""The Psalter of the Breviarium S.O.P. 1924 (pdf 77-287) cut into its Hours: every block of the raw page stream (stream24)
gets the feria and the Hour it is printed under, by the printed headings ("FERIA QUINTA", "AD MATUTINUM", "AD LAUDES II.",
"VERSICULI ANTE LAUDES", "AD PRETIOSA", ...). sections()[(feria, hour)] = [blocks]."""
import re
import stream24 as S
FER = [('DOMINICA', 'dom'), ('FERIA SECUNDA', 'f2'), ('FERIA TERTIA', 'f3'), ('FERIA QUARTA', 'f4'), ('FERIA QUINTA', 'f5'),
       ('FERIA SEXTA', 'f6'), ('SABBATO', 'sab')]
HRS = [(r'^AD MATUTINUM', 'mat'), (r'^VERSICULI ANTE LAUDES', 'vante'), (r'^AD LAUDES\W*(II|2)\b', 'laud2'), (r'^AD LAUDES\W*(I|1)\b', 'laud1'),
       (r'^AD LAUDES', 'laud'), (r'^AD PRETIOSA', 'pret'), (r'^AD PRIMAM', 'prim'), (r'^AD TERTIAM', 'tert'), (r'^AD SEXTAM', 'sext'),
       (r'^AD NONAM', 'non'), (r'^IN TOTIS DUPLICIBUS', 'vesp1td'), (r'^AD VESPERAS', 'vesp'), (r'^MODUS TERMINANDI', 'term'),
       (r'^AD COMPLETORIUM', 'comp'), (r'^APPENDIX', 'app')]
_SEC = None
def sections():
    global _SEC
    if _SEC is not None: return _SEC
    out = {}; fer = 'dom'; hr = 'mat'
    BL = S.blocks(77, 287)
    for i, b in enumerate(BL):
        t = b['t'].strip()
        if b['cat'] == 'Section-header' or (len(t) < 40 and t.isupper()):
            u = t.upper()
            for name, k in FER:
                if re.match('^' + name + r'\W*$', u): fer = k; hr = 'head'
            for pat, k in HRS:
                if re.match(pat, u):
                    if k == 'laud':   # "AD LAUDES" and then "I." / "II." as its own heading
                        nx = BL[i + 1]['t'].strip() if i + 1 < len(BL) else ''
                        k = 'laud2' if re.match(r'^II\W*$', nx) else ('laud1' if re.match(r'^I\W*$', nx) else 'laud')
                    hr = k; break
        out.setdefault((fer, hr), []).append(b)
    _SEC = out
    return out

if __name__ == '__main__':
    for k, v in sections().items(): print(k, len(v), 'pdf %d-%d' % (v[0]['pg'], v[-1]['pg']), v[0]['t'][:40])
