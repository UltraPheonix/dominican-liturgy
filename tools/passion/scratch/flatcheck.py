import re,sys,glob
bad=0
for f in sorted(glob.glob(sys.argv[1])):
    body=open(f).read().split('%%',1)[1]
    clef=None
    # tokenize into notes groups and bars keeping clef
    for seg in re.split(r'\((?:;|:|::|,)\)', body):
        m=re.findall(r'\((c[b]?\d)\)',seg)
        if m: clef=m[-1]
        notes=re.findall(r'[^\s()]*\(([^)]*)\)',seg)
        notes=[n for n in notes if not re.fullmatch(r'cb?\d',n)]
        s=' '.join(notes)
        if clef=='c3':
            # B in c3 = g. Any g after a cadence figure must be flat-marked in the segment
            fin = re.search(r'\bgf\b|gFE|gxgh|gxg\b|gFED',s)
            if fin and 'gx' not in s[:fin.end()]:
                print('NO FLAT', f.split('/')[-1], s[-80:]); bad+=1
            # a mediation g followed by f with a flat earlier in the same segment would be wrong
            if re.search(r'gx.*\bg f h',s): print('FLAT LEAKS INTO MEDIATION', f, s[-80:]); bad+=1
        if clef=='c4':
            if re.search(r'\bi\b|ixi|hi',s) and 'lápidem' not in seg:
                for mm in re.finditer(r'(\S*i\S*)',s):
                    pass
print('problems:',bad)
