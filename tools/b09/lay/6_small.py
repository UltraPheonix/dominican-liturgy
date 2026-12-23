"""6_small.py TREE [--write]: 30 Dec. 2027, Vespers: the Magnificat antiphon of S. Silvester stood only before the canticle; it is said again after it (Rubr. gen.; so already on 30 Dec. 2026). Every canticle
of the Gospel of 2027 with one single antiphon is looked at; only this one is found. The Invitatory 'Regem sempitérnum' has its asterisk in the English too. A second run changes nothing."""
import json,sys,hashlib,glob,re
T=sys.argv[1]+'/data/office1909'; W='--write' in sys.argv; C=json.load(open(T+'/common.json')); n=[]; v=v2=v3=0
for f in sorted(glob.glob(T+'/20??/*.json')):
    s=open(f).read(); X=json.loads(s); b=X.setdefault('b',{}); m=0
    for h in X['h']:
        for r in X['h'][h]:
            la,en=[b.get(k,C.get(k,'')) for k in r[:2]]
            if 'adorémus, * Qui Mártyrem suum' in la and 'everlasting King, Who hath' in en: t=en.replace('everlasting King, Who hath','everlasting King, * Who hath'); k=hashlib.sha1(('en'+t).encode()).hexdigest()[:10]; b[k]=t; r[1]=k; m+=1; v+=1; continue
            if h=='Prima' and re.search(r'(?m)^Anniversárium .*\. Novem Lectiones\.$',la):      # a rubric, not words of the Lector (vol. 1 p. xxxiv, pdf 38)
                for i,t in ((0,la.replace('. Novem Lectiones.','. <n>Novem Lectiones.</n>')),(1,en.replace('. Nine lessons.','. <n>Nine lessons.</n>'))): k=hashlib.sha1((('en' if i else '')+t).encode()).hexdigest()[:10]; b[k]=t; r[i]=k
                m+=1; v2+=1; continue
            if h=='Prima' and la.startswith('<h>Martyrologium') and la.endswith('<r>℟.</r> Deo grátias.') and en.endswith('holy Virgins.') and '\n<n>* Otherwise: Rhegium in Narbonese Gaul.</n>\n<n>* Otherwise: Rhegium in Gallia Narbonensis.</n>\n' in en:      # 26 Nov. 2027: the note stood twice and the answer was lost (Martyrology 1890, V Kal. Dec.)
                t=en.replace('\n<n>* Otherwise: Rhegium in Gallia Narbonensis.</n>','')+'\n<r>℟.</r> Thanks be to God.'; k=hashlib.sha1(('en'+t).encode()).hexdigest()[:10]; b[k]=t; r[1]=k; m+=1; continue
            if h=='Matutinum' and la.startswith('<h>Lectio') and la.endswith('Convertímini ad me, et salvi éritis.'):      # the answer after the close of the Prophets, vol. 1 p. 295 (4, 17, 19, 20, 23, 24, 26 Nov. 2027)
                for i,t in ((0,la+'\n<r>℟.</r> Deo grátias.'),(1,en+'\n<r>℟.</r> Thanks be to God.')): k=hashlib.sha1((('en' if i else '')+t).encode()).hexdigest()[:10]; b[k]=t; r[i]=k
                m+=1; v3+=1; continue
            if 'blessed Zdislava' in en: t=en.replace('blessed Zdislava','blessed Zedislava'); k=hashlib.sha1(('en'+t).encode()).hexdigest()[:10]; b[k]=t; r[1]=k; m+=1; continue      # as in her lessons
            if h not in ('Laudes','Vespera'): continue
            if f[-15:-11]!='2027' or not la.startswith(('<h>Canticum: Magnificat','<h>Canticum: Benedictus')) or la.count('<r>Ant.</r>')!=1 or en.count('<r>Ant.</r>')!=1: continue
            for i,t in ((0,la),(1,en)):
                t+='\n'+next(l for l in t.split('\n') if l.startswith('<r>Ant.</r>')); k=hashlib.sha1((('en' if i else '')+t).encode()).hexdigest()[:10]; b[k]=t; r[i]=k
            m+=1; n.append((f[-10:-5],h))
    if m and W:
        use={k for rs in X['h'].values() for r in rs for k in r if k}; X['b']={k:v for k,v in b.items() if k in use}
        open(f,'w').write(json.dumps(X,ensure_ascii=False,separators=(',',':'))+('\n' if s.endswith('\n') else ''))
print(len(n),'antiphons repeated',n,'; asterisk in the English of the Invitatory of one Martyr:',v,'; Novem Lectiones as a rubric:',v2,'; Deo gratias after the Prophets:',v3)
