"""prod62.py: the pieces of both Offices that have no notes -> from the Antiphonary of 1862, with the checks -> /tmp/r3/prod.json"""
import sys,json,re,unicodedata,collections; sys.path.insert(0,'/tmp/omr36')
import al62; from al62 import *
def KJ(s): return re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)).replace('æ','ae').replace('œ','oe').replace('j','i'))
B={1:Book(1),2:Book(2)}; VAR=[dict(off=8),dict(off=22),dict(tc=.3,l=.5),dict(r=.7),dict(wide=.1,bar=2)]
def vis(t,p):
    try: s=open('/tmp/r3/vis/antiphonarium_1862_t%d/p%04d.json'%(t,p)).read(); d=json.loads(s,strict=False); return d if isinstance(d,list) else d.get('lines',[])
    except Exception: return []
def label(t,r):
    """the tone printed beside the staff"""
    k=1.331; y0,y1=r['y']-40,r['y']+3*r['sp']+60; c=[]
    for q in vis(t,r['at'][1]):
        x=q.get('text') or ''; b=q['bbox']; m=re.search(r'\bt\. ?([1-8])\.? ?([a-d]?)\b',x)
        if m and b[0]*k<r['x0']+30 and b[1]*k<y1 and b[3]*k>y0: c.append((abs((b[1]+b[3])/2*k-(r['y']+50)),m[1],'an' if re.search(r'(?i)ant\.',x) else 'iv' if re.search(r'(?i)nvit',x) else 'hy' if re.search(r'(?i)hym',x) else 're' if re.search(r'^\W*R',x) else ''))
    return min(c)[1:] if c else ('','')
VS={}
def vislet(t,p):
    if (t,p) not in VS: VS[t,p]=nfd(' '.join(q.get('text') or '' for q in sorted(vis(t,p),key=lambda q:0) if q.get('category') not in('Page-header','Page-footer') and '<table' not in (q.get('text') or '')))
    return VS[t,p]
def viscmp(T,t,p0,p1):
    """the words of the piece against the other reading of the page (an AI text reader, the laptop's, Dec 2026): (letters that differ, [(book, site)])"""
    w=''.join(vislet(t,p) for p in range(p0,p1+1)); sm=difflib.SequenceMatcher(None,T,w,autojunk=False); m=sm.find_longest_match(0,len(T),0,len(w))
    if m.size<6: return 99,[]
    a=max(0,m.b-m.a-12); w=w[a:a+len(T)+60]; sm=difflib.SequenceMatcher(None,T,w,autojunk=False); mb=[x for x in sm.get_matching_blocks() if x.size>1]; D=[]; n=mb[0].a+len(T)-mb[-1].a-mb[-1].size
    if mb[0].a>1: D.append(('?',T[:mb[0].a]))
    for u,v in zip(mb,mb[1:]):
        x,y=w[u.b+u.size:v.b],T[u.a+u.size:v.a]
        if x or y: n+=max(len(x),len(y)); D.append((x,y))
    if len(T)-mb[-1].a-mb[-1].size>1: D.append(('?',T[mb[-1].a+mb[-1].size:]))
    return n,D
def custos(Bk,rows):
    """every line's custos against the next line's first note"""
    bad=0;n=0
    for a,b in zip(rows,rows[1:]):
        x,y=Bk.rows[a],Bk.rows[b]
        if x.get('eye'): n+=1; continue
        if not x['custos'] and x['bars'] and x['x1']-x['bars'][-1][0]<45 and x['bars'][-1][1]>2.5: continue
        if not x['custos'] or not y['H']: bad+=1; continue
        st=lambda r,q:q-(r['clef'][1]-1)*2+(0 if r['clef'][0]=='c' else 4); n+=1; bad+=st(x,x['custos'][0])!=st(y,min(y['H'],key=lambda h:h['x'])['r'])
    return bad
def one(text):
    T=nfd(re.sub(r'℟\.br\.|[℟℣]\.?','',text)); txt=re.sub(r'℟\.(?:br\.)?','',text); h=sorted([(q,b) for b in B for q in B[b].find(T,3)],key=lambda q:-q[0][0]); out=[]
    for q,t in h[:4]:
        if q[0]<.8 or q[0]<h[0][0][0]-.04: continue
        base=dict(al62.PA); r=build(B[t],txt,q)
        if 'err' in r: out.append({'err':r['err'],'score':round(q[0],3),'t':t}); continue
        dis=0
        for v in VAR:
            al62.PA.update(base); al62.PA.update(v); z=build(B[t],txt,q)
            if 'err' not in z: dis+=sum(a!=b for u,w in zip(r['cuts'],z['cuts']) if u and w for a,b in zip(u[0],w[0]))
        al62.PA.update(base); lb=None; ri=[next(i for i,x in enumerate(B[t].rows) if x['at']==a) for a,_ in r['rows']]
        lb=label(t,B[t].rows[ri[0]]); a0=min(m[1] for m in q[2]); a1=max(m[1]+m[2] for m in q[2]); extra=a1-a0-len(T); mb=sorted(q[2]); xs=[B[t].S[u[1]+u[2]:v[1]] for u,v in zip(mb,mb[1:]) if v[1]-u[1]-u[2]>3]; ms=[T[u[0]+u[2]:v[0]] for u,v in zip(mb,mb[1:]) if v[0]-u[0]-u[2]>3]; ow=[w for w in r['warn'] if w.startswith('word?')]
        vn,vd=viscmp(T,t,r['rows'][0][0][1],r['rows'][-1][0][1]); out.append({'v':vn,'vd':vd[:6],'n':len(T),'g':r['g'],'t':t,'at':r['rows'][0][0],'rows':len(ri),'score':round(q[0],3),'custos':custos(B[t],ri),'extra':extra,'xs':xs,'ms':ms,'words':len(ow),'syl':len(r['SY']),'cost':round(sum(c for _,c in r['rows'])/len(r['SY']),3),'dis':dis,'warn':[w for w in r['warn'] if not w.startswith('word?')],'mode':lb[0],'lab':lb[1],'start':a0<4 or B[t].R[a0-4]!=ri[0] or (B[t].rows[ri[0]]['ind']>70 and B[t].R[max(0,a0-11)]!=ri[0]),'gap':ri!=list(range(ri[0],ri[-1]+1)),'same':sum(not B[t].rows[i].get('same') for i in ri)})
    return out
def good(x,kd=''): return x['start'] and (not x['lab'] or not kd or x['lab']==kd or kd=='rb' and x['lab']=='re') and x['custos']==0 and not [w for w in x['warn'] if w!='height'] and (x['v']<=max(2,.012*x['n']) and x['words']<=.15*x['syl'] or abs(x['extra'])<=6 and not x['xs'] and not x['ms'] and x['words']<=max(2,.06*x['syl']) and x['score']>=.9)
def job(a):
    k,o=a; t=o['txt']; t=t.replace('*',' ') if o['kind']=='an' else t; r=one(t); g=[x for x in r if 'g' in x]; g.sort(key=lambda x:(not good(x,o['kind']),-x['score'])); part='all'
    if o['kind']=='re' and not(g and good(g[0],o['kind'])) and '℣' in t:
        u=[x for x in one(t.split('℣')[0]) if 'g' in x]; u.sort(key=lambda x:(not good(x,o['kind']),-x['score']))
        if u and good(u[0],o['kind']): g=u; part='R'
    return k,{'kind':o['kind'],'part':part,'h':sum(w=='height' for w in g[0]['warn']) if g else 0,'good':bool(g and good(g[0],o['kind'])),'alt':g[1:3],'best':g[0] if g else None,'days':{r_:len(v) for r_,v in o['d'].items()},'txt':t}
if __name__=='__main__':
    from multiprocessing import Pool
    d=json.load(open('/tmp/qc/miss.json')); J=[(k,o) for k,o in d.items() if o['kind']!='hy' and len(nfd(o['txt']))>=12]
    with Pool(2) as P: R=dict(P.map(job,J,chunksize=20))
    json.dump(R,open('/tmp/r3/prod.json','w'),ensure_ascii=False); C=collections.Counter((r['kind'],'good' if r['good'] and r['h']==0 else 'look' if r['good'] else 'bad' if r['best'] else 'none',r['part']) for r in R.values())
    for x in sorted(C.items()): print(*x)
