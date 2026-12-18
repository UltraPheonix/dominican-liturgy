"""mk.py: the Paschal forms of vol. 1 (20 Apr - 14 May) -> tools/b09/fix/pasch09.json 'forms' and 'rules'.
Letters and accents from the eye-read texts of the same pieces (other printing); punctuation and every word the Paschal form adds from the page;
words where the two differ read on the page image (KEEP: the page's form)."""
import json,re,sys
sys.path.insert(0,'/tmp/p9'); sys.path.insert(0,'/tmp/w09'); from cmp import P,C,n
from al import cleanrd
import asm
from asm import take,stream
asm.KEEP|={('quintumdécimum','quintum décimum'),('Selímum','Selymum'),('aspéxit,','adspéxit,'),('','est.'),('','salútis')}
D=json.load(open('/tmp/p9/parsed.json'))
TC=lambda c:C[c]['mat']
def eyepool(title):
    E=P.get(title,{}); out=[]
    def walk(x):
        if isinstance(x,str): out.append(x)
        elif isinstance(x,dict): [walk(v) for v in x.values()]
        elif isinstance(x,list): [walk(v) for v in x]
    walk(E); return out
def fix(t,pool):
    """t (page) in the letters of the best eye text"""
    t=cleanrd(t); best=max(pool,key=lambda s:len(set(n(s)[i:i+6] for i in range(0,len(n(s))-6,3))&set(n(t)[i:i+6] for i in range(0,len(n(t))-6,3)))) if pool else None
    if not best: return t,[('w',t,'(no eye text)')]
    r,df=take(t,stream([('x',best)]))
    return (r or t),(df or [])
GP=None
def gpool():
    global GP
    if GP is None:
        import glob
        L=[]
        def walk(x):
            if isinstance(x,str):
                if len(x)>150: L.append(x)
            elif isinstance(x,dict): [walk(v) for v in x.values()]
            elif isinstance(x,list): [walk(v) for v in x]
        walk(P); walk(C)
        for f in glob.glob('/tmp/wt-push2/data/office/20*/*.json'):
            for v in json.load(open(f)).get('b',{}).values():
                for l in v.split('\n'):
                    if len(l)>150 and not l.startswith('<'): L.append(re.sub(r'<[^>]+>','',l))
        GP=[(x,set(n(x)[i:i+8] for i in range(0,max(1,len(n(x))-8),4))) for x in set(L)]
    return GP
def lesson(t,pool):
    t=cleanrd(t); q=n(t); Q=set(q[i:i+8] for i in range(0,max(1,len(q)-8),2))
    r,df=take(t,stream([('L',x) for x in pool])) if pool else (None,None)
    if r is None or len([z for z in df if z[0]=='w'])>6:
        G=gpool(); best=sorted(G,key=lambda g:-len(g[1]&Q))[:3]
        S=stream([('G',b[0]) for b in best if len(b[1]&Q)>3])
        r2,df2=take(t,S) if S else (None,None)
        if r2 is not None and (r is None or len([z for z in df2 if z[0]=='w'])<len([z for z in df if z[0]=='w'])): r,df=r2,df2+[('src','other eye text or 1954','')]
    return (r or t),(df if r is not None else [('w','(whole)','(no eye text)')])
def resp(t,pool):
    t=cleanrd(t); t=re.sub(r'^\s*[RK]\.\s*(?:j|ij|iij)\.\s*','',t)
    m=re.match(r'^(.*?)\s*\*\s*(.*?)\s+[VYX]\.\s+(.*)$',t)
    if not m: return None,[('resp','cannot split',t[:80])]
    a,b,rest=m.groups(); vs,cue=[x.strip() for x in re.split(r'\s*—\s*',rest,1)] if '—' in rest else (rest,'')
    gl=None; m2=re.match(r'^(.*?)\s*Glória\.\s*(.*)$',cue)
    if m2: cue,gl=m2.group(1),m2.group(2)
    out=[];dif=[]
    for part in (a,b,vs):
        x,d=fix(part,pool); out.append(x); dif+=d
    cue=cue.strip(); rv=cue if cue else None
    return [out[0],out[1],[out[2]],[rv,gl.strip() if gl else False]],dif
TIT={'04-20':'S. Agnétis de Monte Politiáno Virg. O.P.','04-29':'S. Petri Mártyris O.P.','04-30':'S. Catharínæ Senénsis Virg. O.P.','05-05':'S. Pii Quinti Papæ et Conf. O.P.','05-10':'S. Antoníni Ep. Conf. O.P.','05-03':'Invéntio sanctæ Crucis','05-01':'SS. Philíppi et Jacóbi Apostolórum'}
PS={'virg':[8,18,23],'mart':[1,2,3],'conf':[1,2,3]}
F={};REP=[]
def put(day,title,cn=None,psalms=None,ants=True,vr=None,heads=None,resp_override=None,pages=''):
    from dec import DEC
    asm.ACC.clear(); asm.ACC.update({'__day':day}); asm.DECD=DEC.get(day,{})
    X=D[day]; pool=eyepool(title)+[s for k,v in C.items() for s in eyepool(k)] if False else eyepool(title)
    poolC=[s for k,v in C.items() for s in (lambda E: [x for x in json.dumps(E,ensure_ascii=False) and []])(v)]
    f={'cite':pages}
    if X.get('invit'):
        iv=re.sub(r'^Invitatorium\.\s*','',cleanrd(X['invit'])); x,d=fix(iv,pool); f['invit']=x; REP.extend((day,'invit')+z for z in d)
    if ants:
        A=[]
        for i,a in enumerate(X['ants']):
            x,d=fix(a,pool); A.append(x); REP.extend((day,'ant%d'%(i+1))+z for z in d)
        f['ants']=A
    if psalms: f['psalms']=psalms
    if vr: f['vr']=vr
    elif X.get('vr'):
        m=re.match(r'^[VY]\.\s*(.*?)\s+[RK]\.\s*(.*)$',cleanrd(X['vr']))
        if m: f['vr']=[fix(m.group(1),pool)[0],fix(m.group(2),pool)[0]]
    L={};H={}
    LP=[P.get(title,{}).get('lessons',{})[k] for k in sorted(P.get(title,{}).get('lessons',{}),key=int)]
    for k,t in X['lessons'].items():
        if not t.strip(): continue
        x,d=lesson(t,LP); L[k]=x; REP.extend((day,'L'+k)+z for z in d)
    f['lessons']=L
    f['lesson_heads']={k:re.sub(r'\s+',' ',v).strip() for k,v in (heads or X['heads']).items()}
    R={}
    for k,t in X['resp'].items():
        r,d=resp(t,pool); R[str(k)]=r; REP.extend((day,'R%s'%k)+z for z in d)
    if resp_override: R.update(resp_override)
    f['resp']=R
    F[title]=f
D['05-10']['ants'][0]=D['05-10']['ants'][0]+' sanctitátis et doctrínæ dedit, allelúia.'
D['05-10']['resp']['3']=D['05-10']['resp']['3']+' regnáre est, Allelúia. Glória. Allelúia.'
D['05-10']['heads']['1']='De libro Job. Lectio j. Cap. 29.'
put('04-20',TIT['04-20'],psalms=PS['virg'],pages='v1 pdf 1178-1180 (book pp. 1092-1094)')
put('04-29',TIT['04-29'],psalms=PS['mart'],pages='v1 pdf 1200-1202 (book pp. 1114-1116)')
put('04-30',TIT['04-30'],psalms=PS['virg'],pages='v1 pdf 1205-1207 (book pp. 1119-1121)')
put('05-05',TIT['05-05'],psalms=PS['conf'],vr=['Amávit eum Dóminus, et ornávit eum, allelúia.','Stolam glóriæ índuit eum, allelúia.'],pages='v1 pdf 1222-1224 (book pp. 1136-1138)')
put('05-10',TIT['05-10'],psalms=PS['conf'],pages='v1 pdf 1239-1241 (book pp. 1153-1155)')
put('05-03',TIT['05-03'],psalms=[8,20,23],pages='v1 pdf 1216-1218 (book pp. 1130-1132)')
F[TIT['05-03']]['ants']=F[TIT['05-03']]['ants'][0]          # 'IN NOCTURNO.' one antiphon over the three psalms printed there
put('05-01',TIT['05-01'],ants=False,pages='v1 pdf 1212-1214 (book pp. 1126-1128)')
import rd as _rd
_B=[re.sub(r'\s+',' ',b['text']) for b in _rd.page(1,1221)]
_i=next(i for i,t in enumerate(_B) if t.startswith('MONICA')); _j=next(i for i,t in enumerate(_B) if t.startswith('MOX in Africam')); _e=next(i for i,t in enumerate(_B) if t.startswith('AD PRETIOSA'))
D['05-04']={'ants':[],'lessons':{'2':' '.join(_B[_i:_j-1]),'3':' '.join(_B[_j:_e])},'heads':{'2':'Lectio ij.','3':'Lectio iij.'},'resp':{}}
for d_,t_,pg in (('05-02','S. Athanásii Ep. Conf. et Eccl. Doct.','v1 pdf 1214-1215 (book pp. 1128-1129)'),('05-09','S. Gregórii Nazianzéni Ep. Conf. et Eccl. Doct.','v1 pdf 1237 (book p. 1151)'),
              ('05-04','S. Mónicæ Vid.','v1 pdf 1221 (book p. 1135)'),('05-11','S. Stanislái Ep. Mart.','v1 pdf 1243 (book p. 1157)'),('05-12','B. Joánnæ de Lusitánia Virg. O.P.','v1 pdf 1244-1245 (book pp. 1158-1159)'),
              ('05-14','B. Ægídii Conf. O.P.','v1 pdf 1247 (book p. 1161)'),('05-07','Octava S. Catharínæ Senénsis O.P.','v1 pdf 1228-1229 (book pp. 1142-1143)')):
    D[d_]['ants']=[]; D[d_].pop('invit',None)
    if d_!='05-07': D[d_]['resp']={}; D[d_].pop('vr',None)
    put(d_,t_,ants=False,pages=pg)
    F[t_]['lessons']={k:v for k,v in F[t_]['lessons'].items() if v.strip()}
    F[t_]['lesson_heads']={k:v for k,v in F[t_]['lesson_heads'].items() if k in F[t_]['lessons']}
F['Octava S. Catharínæ Senénsis O.P.']['ants']=F[TIT['04-30']]['ants']; F['Octava S. Catharínæ Senénsis O.P.']['psalms']=PS['virg']
# read on the page images
def sub(title,path,a,b):
    f=F[title]; x=f
    for k in path[:-1]: x=x[k]
    assert a in x[path[-1]], (title,path,a); x[path[-1]]=x[path[-1]].replace(a,b)
sub(TIT['05-10'],['ants',2],'capute ejus','caput ejus') if 'capute' in F[TIT['05-10']]['ants'][2] else None
F[TIT['05-05']]['resp']['2'][0]='Priscos agónes Mártyrum osténtans Romanórum, ingens edit miráculum'
F[TIT['05-01']]['resp']['3']=['Tanto témpore vobíscum sum: et non cognovístis me!','Philíppe, qui videt me videt et Patrem, allelúia: non credis quia ego in Patre, et Pater in me est? Allelúia, allelúia.',['Dómine osténde nobis Patrem, et súfficit nobis.'],['Philíppe.','Allelúia, allelúia.']]
ECCE=('Ecce sacérdos magnus, qui in vita sua suffúlsit domum, et in diébus suis corroborávit templum. Templi étiam altitúdo ab ipso fundáta est, duplex ædificátio et excélsi paríetes templi. '
      'In diébus ipsíus emanavérunt pútei aquárum, et quasi mare adimpléti sunt supra modum. Qui curávit gentem suam, et liberávit eam a perditióne. Qui præváluit amplificáre civitátem, qui adéptus est glóriam '
      'in conversatióne gentis: et ingréssum domus, et átrii amplificávit. Quasi stella matutína in médio nébulæ, et quasi luna plena in diébus suis lucet. Et quasi sol refúlgens, sic ille effúlsit in templo Dei.')
F['S. Athanásii Ep. Conf. et Eccl. Doct.']['lessons']['1']=ECCE.replace('ipsíus','ipsius')
F['S. Gregórii Nazianzéni Ep. Conf. et Eccl. Doct.']['lessons']['1']=ECCE.replace('ingréssum domus, et átrii','ingréssum domus et átrii')
for t_,h2 in (('S. Athanásii Ep. Conf. et Eccl. Doct.','(Ex ipsius scriptis, et ex sancto Gregorio Nanzianz., antiq. ecclesiast. Histor. atque ex Rom. Brev.) Lectio ij.'),('S. Gregórii Nazianzéni Ep. Conf. et Eccl. Doct.','(Ex ejus scriptis, ex Gregorio Presbyt. aliisque antiquis Auctor. et Rom. Brev.) Lectio ij.')):
    F[t_]['lesson_heads']={'1':'De libro Ecclesiástici. Lectio j. Cap. 50.','2':h2,'3':'Lectio iij.'}
json.dump(F,open('/tmp/p9/forms.json','w'),ensure_ascii=False,indent=1)
for r in REP: print(r)
