"""dump.py: the Matins of a Paschal-form feast in the 1909 book (vol. 1), as the page reader has it, from AD MATUTINUM to Ante Laudes"""
import sys,re,json; sys.path.insert(0,'/tmp/w09'); import rd
def blocks(a,b):
    out=[]
    for p in range(a,b+1):
        for x in rd.page(1,p): out.append((p,re.sub(r'\s+',' ',x['text']).strip()))
    return out
DAYS={'04-20':(1178,1180,'AGNETIS'),'04-29':(1199,1204,'PETRI'),'04-30':(1204,1211,'CATHARIN'),'05-01':(1212,1214,'PHILIPPI'),'05-02':(1214,1215,'ATHANASII'),
'05-03':(1215,1220,'INVENTIONE'),'05-04':(1220,1221,'MONICÆ'),'05-05':(1221,1226,'PII'),'05-07':(1228,1230,'VII. MAII'),'05-09':(1237,1238,'IX. MAII'),'05-10':(1238,1243,'ANTONINI'),'05-11':(1243,1243,'STANISLAI'),'05-12':(1244,1245,'XII. MAII'),'05-14':(1246,1247,'XIV. MAII')}
if __name__=='__main__':
    R={}
    for k,(a,b,key) in DAYS.items():
        B=blocks(a,b); i=next((j for j,(p,t) in enumerate(B) if key in t.upper()),0)
        B=B[i:]; s=next((j for j,(p,t) in enumerate(B) if re.match(r'(#+ )?(AD MATUTINUM|IN NOCTURNO)',t)),None)
        e=next((j for j,(p,t) in enumerate(B) if j>(s or 0) and re.match(r'(Ante Laudes|#* ?AD LAUDES|In Laudibus)',t)),len(B))
        R[k]=B[s:e] if s is not None else []
        print('=====',k,a,b,len(R[k]))
        for p,t in R[k]: print(p,'|',t[:160])
    json.dump(R,open('/tmp/p9/raw.json','w'),ensure_ascii=False)
