import sys,json,re
W='/tmp/wt-qc'
C=json.load(open(W+'/data/office/common.json'))
P={}
import glob
for f in glob.glob(W+'/data/office/psalter*.json'):
    P.update(json.load(open(f)) if isinstance(json.load(open(f)),dict) else {})
seen={}
days=sys.argv[1].split(','); hrs=sys.argv[2].split(','); lang=sys.argv[3]; out=sys.argv[4]
f=open(out,'w')
S=json.load(open('/tmp/qc/out/xmas54/w/seen.json')) if len(sys.argv)>5 else {}
SEENL=set(json.load(open('/tmp/qc/out/xmas54/w/seenl.json')))
def fmt(t):
    t=t.replace('<br>',' /')
    R=json.load(open('/tmp/qc/out/xmas54/w/pref.json')); t=re.sub(r'§(\d+\.\w+)',lambda m:'§'+m[1]+' '+R.get(m[1],'??MISSING'),t)
    L=[]
    for x in t.split('\n'):
        m=re.match(r'^((?:⟦\w+⟧)*)',x)
        k=re.search(r'⟨(\w+)⟩',x)
        if k and x in SEENL:
            if L and L[-1].startswith('~'): L[-1]+=' '+k[1]
            else: L.append('~'+k[1])
            continue
        if x in SEENL and (x.startswith('Glória Patri,') or x.startswith('Sicut erat') or x.startswith('Glory be to the Father') or x.startswith('As it was') or 'Jube' in x or 'Pray, sir' in x or 'Grant, Lord, a bless' in x):
            continue
        if x in SEENL and re.search(r'vobíscum|spíritu tuo|exáudi oratiónem|clamor meus|be with you|thy spirit|hear my prayer|my cry come',x) and '⟦' in x: continue
        SEENL.add(x)
        L.append(x if len(x)<330 else x[:130]+' [...] '+x[-110:])
    return L
H={'M':'Matutinum','L':'Laudes','P':'Prima','T':'Tertia','S':'Sexta','N':'Nona','V':'Vespera','C':'Completorium'}
for d in days:
    D=json.load(open('%s/data/office/%s/%s.json'%(W,d[:4],d[5:]))); B=D.get('b') or {}; PP=D.get('p') or {}
    g=lambda i:B.get(i) or PP.get(i) or C.get(i) or '?%s'%i
    f.write('=== %s %s\n'%(d,D['t']))
    for h in hrs:
        h=H.get(h,h); f.write('## %s\n'%h)
        for i,r in enumerate(D['h'].get(h,[])):
            for k,l in ((0,'la'),(1,'en')):
                if lang not in (l,'both') or len(r)<=k: continue
                t=g(r[k]); key=l+t
                w='%s %s'%(d[5:],h[:4]+str(i))
                if key in S:
                    first=[x for x in t.split('\n') if x and not x.startswith('⟦')]
                    f.write('[%d%s] =%s | %s\n'%(i,'' if l=='la' else ' EN',S[key],' | '.join(re.sub(r'<[^>]+>','',x)[:60] for x in first[:3]))) if l=='la' else None
                else:
                    S[key]=w
                    L=fmt(t); o=[]
                    f.write('[%d%s] '%(i,'' if l=='la' else ' EN')+'\n   '.join(L)+'\n')
json.dump(S,open('/tmp/qc/out/xmas54/w/seen.json','w'),ensure_ascii=False)
json.dump(list(SEENL),open('/tmp/qc/out/xmas54/w/seenl.json','w'),ensure_ascii=False)
