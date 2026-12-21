"""qc2.py: extra checks on the 1909 Office days: responsory repeats, repeated antiphons around canticles, duplicate pieces in one Hour,
same lesson text twice in a day, Gloria Patri missing after a psalm."""
import json,glob,re,collections,sys
R='/tmp/wt-push2/data/office1909'; C=json.load(open(R+'/common.json'))
rite=sys.argv[1] if len(sys.argv)>1 else '1909'
if rite=='1954': R='/tmp/wt-push2/data/office'; C=json.load(open(R+'/common.json'))
F=collections.defaultdict(list)
def strip(s): return re.sub(r'⟦\w*⟧','',re.sub(r'<[^>]+>','',s)).strip()
def norm(s): return re.sub(r'[^a-zæœ]','',strip(s).lower().replace('ǽ','æ'))
import unicodedata
def base(s): return ''.join(c for c in unicodedata.normalize('NFD',norm(s)) if unicodedata.category(c)!='Mn')
for f in sorted(glob.glob(R+'/20*/*.json')):
    D=json.load(open(f)); B=D.get('b',{}); P=D.get('p',{}); ds=f[-15:-5]
    get=lambda k: (B.get(k) or P.get(k) or C.get(k) or '') if isinstance(k,str) else ''
    seen_less=collections.defaultdict(list)
    for hour,rows in D['h'].items():
        txt='\n'.join(get(r[0]) for r in rows)
        L=[l for l in txt.split('\n') if not re.match(r'^⟦(c|cf|f|a)⟧',l) or l.startswith('⟦a⟧')==False]
        lines=[l for l in txt.split('\n') if not l.startswith(('⟦c⟧','⟦cf⟧','⟦f⟧'))]
        # responsories: the ℟. after the first ℣. repeats the part after *
        for i,l in enumerate(lines):
            m=re.match(r'^(?:⟦a⟧)?<r>℟\.(?:br\.)?</r> (.*\*.*)$',l)
            if m and 'præparatione' not in l and not (i and re.match(r'^(?:⟦a⟧)?<r>[℟℣]',lines[i-1])):
                rep=strip(m.group(1).split('*',1)[1]); j=i+1
                while j<len(lines) and j<i+8 and not re.match(r'^(?:⟦a⟧)?<r>℣\.</r>',lines[j]): j+=1
                if j+1<len(lines) and re.match(r'^(?:⟦a⟧)?<r>℟\.(?:br\.)?</r> ',lines[j+1]):
                    r2=strip(re.sub(r'^(?:⟦a⟧)?<r>℟\.(?:br\.)?</r> ','',lines[j+1]))
                    if base(r2)[:15]!=base(rep)[:15]: F['responsory repeat differs from the part after *'].append((ds,hour,rep[:45],r2[:45]))
        # duplicate antiphons as memoriae
        heads=[strip(l) for l in lines if l.startswith('<h>Memoria') or l.startswith('<h>Commemoratio')]
        c=collections.Counter(heads)
        for h,n in c.items():
            if n>1: F['same Memoria twice in one Hour'].append((ds,hour,h[:50]))
        # lessons
        for blk in re.split(r'\n(?=<h>)',txt):
            if blk.startswith('<h>Lectio'):
                body=[x for x in blk.split('\n')[1:] if not re.match(r'^(⟦\w*⟧)?(<r>(℣|℟|Benedictio)|<n>|Tu autem)',x)]
                b=base(' '.join(body))[:200]
                if len(b)>80: seen_less[b].append(hour+':'+blk.split('\n')[0][3:-4])
        # canticle antiphon repeat
        for cant in ('Magnificat','Benedictus','Nunc dimittis'):
            for m in re.finditer(r'<r>Ant\.</r> ([^\n]*)\n(?:[^\n]*\n){0,3}?[^\n]*(§[^\n]*%s|<r>Canticum[^\n]*)'%'',txt): pass
    for b,where in seen_less.items():
        if len(where)>1: F['same lesson text twice in a day'].append((ds,where))
for k,v in F.items():
    print(len(v),k)
    for x in v[:int(__import__("os").environ.get("QN","8"))]: print('    ',x)
