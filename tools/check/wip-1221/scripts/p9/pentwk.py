import sys,re,json;sys.path.insert(0,'/tmp/p9/pf');from pfparse import *
R=flat(raw(1,656,667)); starts=[m.start() for m in re.finditer(r'AD MATUTINUM',R)]; ends=[m.start() for m in re.finditer(r'AD LAUDES',R)]
out={}
for i,key in enumerate(['pent50','pent51','pent52','pent53','pent54','pent55']):
    T=R[starts[i]:[e for e in ends if e>starts[i]][0]]
    a=re.search(r'sola Aña\.\s*(.+?)\s+Psalmi ut',T).group(1)
    L1=re.search(r'Lectio j\.\s*(Cap\. \S+?\.)?\s*(IN illo.+?Et réliqua\.)\s+(Homil\S+ .+?\))\s+(.+?)\s+R\. j\.',T)
    head=re.search(r'(Léctio sancti Evangélii secúndum \w+\.)\s+Lectio j\.\s*(Cap\. \S+?\.)?',T)
    les=re.split(r'\s(R\. (?:j|ij|iij)\.|Lectio (?:ij|iij)\.)\s',T[L1.end(4):] if False else T)
    # simple split after lesson 1 text
    t1=L1.group(4); rest=T[L1.end(4):]
    parts=re.split(r'\s(R\. (?:j|ij|iij)\.|Lectio (?:ij|iij)\.)\s',' '+rest)
    p=[x for x in parts if x.strip()]
    # p: ['R. j.', r1, 'Lectio ij.', l2, 'R. ij.', r2, 'Lectio iij.', l3, 'R. ..', r3]
    d={'nants':[tidy(a)],'gospel1':tidy(L1.group(2)),'homily1':tidy(L1.group(3)),'lesson_heads':{'1':(head.group(1)+' Lectio j.'+(' '+head.group(2) if head.group(2) else '')).replace('Léctio sancti','Lectio sancti')},
       'lessons':{'1':tidy(t1),'2':tidy(p[3]),'3':tidy(p[7])},'resp':{}}
    for n,ri in (('1',1),('2',5),('3',9)):
        try: d['resp'][n]=resp(re.sub(r'\s*(Non dicatur|Dicatur) Te Deum.*$','',p[ri]))
        except Exception as e: d['resp'][n]=('ERR',p[ri][:200])
    out[key]=d
json.dump(out,open('/tmp/p9/pf/pentwk.json','w'),ensure_ascii=False,indent=1)
for k,v in out.items(): print(k, v['nants'][0][:40], v['lesson_heads']['1'], v['homily1'][:50], [str(r)[:70] for r in v['resp'].values()])
