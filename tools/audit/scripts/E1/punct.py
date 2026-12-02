"""where Tesseract and the PDF text layer disagree on a punctuation mark of the DM English -> list (to check on the scan)"""
import json, re, pickle, difflib
pairs, _, _ = pickle.load(open('/home/claude/dominican-liturgy/tools/orat39/dm1959/work/pairs.pkl', 'rb'))
P = json.load(open('/tmp/E1/plan.json'))
def toks(s): return re.findall(r"[A-Za-z]+|[,;:.]", s.replace('0 ', 'O '))
def pdiff(dm, layer):
    a, b = toks(dm), toks(re.sub(r'\s+', ' ', layer))
    out = []
    sm = difflib.SequenceMatcher(None, [x.lower() for x in a], [x.lower() for x in b[:len(a) + 15]], autojunk=False)
    for t, i1, i2, j1, j2 in sm.get_opcodes():
        if t == 'equal': continue
        A, B = a[i1:i2], b[j1:j2]
        pa = [x for x in A if x in ',;:.']; pb = [x for x in B if x in ',;:.']
        wa = [x.lower() for x in A if x not in ',;:.']; wb = [x.lower() for x in B if x not in ',;:.']
        if (pa or pb) and pa != pb and (wa == wb or not wa and not wb):
            out.append((' '.join(a[max(0, i1 - 2):i2 + 1]), ''.join(pa), ''.join(pb), i1))
    return out
if __name__ == '__main__':
    res = {}
    for k, x in P.items():
        if x['s'] != 'dm': continue
        d = pdiff(x['dm'], pairs[x['i']]['en'])
        if d: res[k] = d
    json.dump(res, open('/tmp/E1/punct.json', 'w'), ensure_ascii=False, indent=0)
    print(len(res), sum(len(v) for v in res.values()))
    import collections; print(collections.Counter((a, b) for v in res.values() for _, a, b, _ in v).most_common(12))
    print(res.get('orations|S1208|or'))
