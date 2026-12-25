"""gen.py: the notes for the Little Offices from the Order's books as they stand on the site -> /tmp/loch_plan.json (hymns to be set by js/chant.js) and pieces.json (antiphons, responsories)"""
import os,re,json,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from match import *
def body(i):
    i=i.split('~')[0]
    f=W+'data/chant/op/%s.gabc'%i
    if not os.path.exists(f): f=W+'gabc/%s.gabc'%i
    t=open(f,encoding='utf-8').read(); return t.split('%%')[-1].strip().replace('\n',' ')
def head(i):
    f=W+'data/chant/op/%s.gabc'%i
    if not os.path.exists(f): f=W+'gabc/%s.gabc'%i
    t=open(f,encoding='utf-8').read().split('%%')[0] if '%%' in open(f,encoding='utf-8').read() else ''
    return dict(re.findall(r'^([a-z-]+):\s*(.*?);?;?\s*$',t,flags=re.M))
SP=lambda t: t.replace('coelib','caelib').replace('coetu','caetu').replace('exst','ext').replace('xs','x')
def letters(s):
    s=re.sub(r'<v>.*?</v>|<i>.*?</i>|<sp>[VR]/</sp>','',s)
    return nz(re.sub(r"<sp>'?ae</sp>|<sp>'æ</sp>",'ae',re.sub(r"<sp>'?oe</sp>",'oe',s)))
SY=re.compile(r'([^()]*)\(([^()]*)\)')
def cut(g,key,start=0,endcheck=True):
    """from syllable `start` on, as many syllables as make up key; returns (gabc, next syllable) or None"""
    S=list(SY.finditer(g)); acc='';out=[];i=start
    while i<len(S):
        t,n=S[i][1],S[i][2]; w=letters(re.sub(r'<v>.*?</v>|<i>.*?</i>|<sp>[VR]/</sp>','',t)) if '<i>T' not in t else ''
        if not acc and not w: i+=1; continue
        if SP(acc)==key: break
        acc+=w; out.append((t,n)); i+=1
        if not key.startswith(SP(acc)): return None
    if SP(acc)!=key: return None
    # the melody must end there too: a double bar, the star, the end, or an Easter alleluia
    ok=not any(letters(x[1]) for x in S[i:]) or '::' in S[i-1][2] or any(('::' in x[2] or '<sp>V/' in x[1] or '<sp>R/' in x[1]) and not letters(x[1]) for x in S[i:i+1])
    if endcheck and not ok: return None
    # the closing: no bar inside is lost; the piece ends with a double bar
    while out and not letters(re.sub(r'<v>.*?</v>|<i>.*?</i>|<sp>[VR]/</sp>','',out[-1][0])) : out.pop()
    out[-1]=(out[-1][0],re.sub(r'\s*::.*$','',out[-1][1])); s=''.join('%s(%s)'%x for x in out).strip(); s=re.sub(r'<v>[^<]*</v>','',s); s=re.sub(r'<sp>[VR]/</sp>\.?(\(\))?','',s)
    return re.sub(r'\s+',' ',s).strip()+' (::)', i
def clef(g): return re.match(r'\s*(\([cf]b?\d\))',g)[1]
if __name__=='__main__':
    P={};plan=[];log=[]
    for r in o.RITES:
        for p in r['editions']['1895']['parts']:
            L=p['lines']; hs=[]
            i=0
            while i<len(L):
                l=L[i]; la=re.sub(r'\[\+|\]','',l['la']); K=nz(SP(nz(la)))
                if l.get('hy'): hs.append(la)
                elif l.get('lab')=='Ant.' or l.get('lab')=='℟.':
                    if l['lab']=='Ant.': c=[k for k in N if SP(k)==K and O[N[k]][0]]
                    else: a=nz(la.split(' ⁎ ')[0]); c=[k for k in N if k.startswith('re') and k[2:][:min(len(a),40)]==a[:40]]
                    c.sort(key=lambda k:(k!=K,len(k))); got=None
                    for k in c:
                        g=body(O[N[k]][0]); q=cut(g,K)
                        if q: got=(O[N[k]][0],O[N[k]][1],clef(g),q,g); break
                    if got:
                        idn,mode,cl,(piece,nx),g=got; e=dict(id=idn,mode=str(mode if not isinstance(mode,list) else mode[0]),v=[cl+' '+piece],lines=[(p['id'],i)])
                        if l['lab']=='℟.':
                            S=list(SY.finditer(g)); y=nz(SP(nz(la.split(' ⁎ ')[1]))); xk=nz(SP(nz(la.split(' ⁎ ')[0]))); z=cut(g,xk,0,False); yq=cut(g,y,z[1])
                            star='*' in g[:S[nx-1].end()][S[z[1]-1].start():S[min(z[1]+1,len(S)-1)].end()]
                            e['star']=star; j=i+1; vs=nx
                            while j<len(L) and j<i+7:
                                a=nz(SP(nz(re.sub(r'\[\+|\]|⁎','',L[j]['la']))))
                                if L[j]['k']=='T' and not L[j].get('lab') and a==K: e['lines'].append((p['id'],j)); e['v'].append(e['v'][0])
                                elif L[j]['k']=='T' and not L[j].get('lab') and a==y and yq: e['lines'].append((p['id'],j)); e['v'].append(cl+' '+yq[0])
                                elif L[j]['k']=='V' and (j<=i+2 or L[j]['la']==o.GP):
                                    for st in range(vs,len(S)):
                                        if letters(S[st][1])[:1]==a[:1]:
                                            q=cut(g,a,st,False)
                                            if q: e['v'].append(cl+' '+q[0]); e['lines'].append((p['id'],j)); vs=q[1]; break
                                elif L[j]['k']=='T' and not L[j].get('lab'): pass
                                else: break
                                j+=1
                        P.setdefault(r['id'],[]).append(e); log.append((r['id'],p['id'],l['lab'],la[:40],idn,mode,len(e['v']),e.get('star','')))
                    else: log.append((r['id'],p['id'],l['lab'],la[:40],'-',[k[:40] for k in c][:3]))
                i+=1
            if hs:
                cnt=collections.Counter(w for h in hs for w in WHERE.get(re.sub('amen$','',nz(h)),())); k=cnt.most_common(1)[0][0] if cnt else None
                note=''
                if r['id']=='losapientia' and p['id'] in('sex','non','ves','com'): k=[x for x in HY if x.startswith('iesudulcismemoria')][0]; note='poem'
                t=tune2(k,HY[k][0]); t=('J2-205-2','7') if t[0]=='P13-hy-sacris' else t; plan.append(dict(rite=r['id'],part=p['id'],id=t[0],mode=str(t[1]),g=body(t[0]),first=re.sub(r'\s*<br>\s*','<br>',(HY[k] if t[0]!='J2-205-2' else HY[[x for x in HY if x.startswith('sacrissolemniis')][0]])[0][0]),S=[re.sub(r'\s*/\s*','<br>',h.strip()) for h in hs],note=note,cnt=cnt.most_common(2)))
    json.dump(plan,open('/tmp/loch_plan.json','w'),ensure_ascii=False); json.dump(P,open('/tmp/loch_pieces.json','w'),ensure_ascii=False)
    for x in log: print(*x)
    for x in plan: print(x['rite'],x['part'],x['id'],x['mode'],[(a[:14],b) for a,b in x['cnt']],len(x['S']))
