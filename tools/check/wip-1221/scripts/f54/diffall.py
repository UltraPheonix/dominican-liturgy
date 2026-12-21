# line diff of every 1954 day (Latin and English) of tree B against tree A or git HEAD of the worktree; grouped by the changed lines
import json,glob,re,sys,difflib,collections,subprocess,io,tarfile
A,B=sys.argv[1],sys.argv[2]; only=set(sys.argv[3].split(',')) if len(sys.argv)>3 and sys.argv[3] else None
def load(root):
    out={}
    if root=='HEAD':
        t=tarfile.open(fileobj=io.BytesIO(subprocess.check_output(['git','-C','/tmp/wt-f54','archive','HEAD','data/office'])))
        for m in t.getmembers():
            if m.name.endswith('.json'): out[m.name[len('data/office/'):]]=json.load(t.extractfile(m))
    else:
        for f in glob.glob(root+'/data/office/**/*.json',recursive=True): out[f.split('data/office/')[1]]=json.load(open(f))
    return out
a,b=load(A),load(B); Ca,Cb=a['common.json'],b['common.json']; G=collections.OrderedDict()
def txt(d,C,h,c): return [l for r in d['h'].get(h,[]) for l in ((d.get('b') or {}).get(r[c]) or C.get(r[c]) or '?').split('\n')] if h in d['h'] else []
nd=0
for k in sorted(set(a)|set(b)):
    if not re.match(r'20\d\d/',k): continue
    x=k[:4]+'-'+k[5:10]
    if only and x not in only: continue
    if k not in a or k not in b: print('FILE',k); continue
    ch=False
    for h in sorted(set(a[k]['h'])|set(b[k]['h'])):
        for c in (0,1):
            p,q=txt(a[k],Ca,h,c),txt(b[k],Cb,h,c)
            if p==q: continue
            ch=True
            sm=difflib.SequenceMatcher(None,p,q,autojunk=False)
            for op,i1,i2,j1,j2 in sm.get_opcodes():
                if op!='equal': G.setdefault(('LA' if c==0 else 'EN','\n'.join(p[i1:i2]),'\n'.join(q[j1:j2])),[]).append(x+' '+h[:4])
    nd+=ch
print(nd,'days changed;',len(G),'kinds of change')
json.dump([[list(k),v] for k,v in G.items()],open('/tmp/f54/last_diff.json','w'),ensure_ascii=False)
if '--quiet' not in sys.argv:
    for (c,p,q),v in G.items(): print('##',c,len(v),v[0],'..',v[-1],'\n  -',p[:300].replace('\n','\n    '),'\n  +',q[:300].replace('\n','\n    '))
