# makes the block of long Latin texts of commendation.py (T13, T30) out of the raw readings, with the words that change
import re
from paras import paras
KEYS=[('r0','Cum Frater penitus'),('r1','Si Fratres ad ref'),('conserv','~conservátor animárum'),('r2','Finitis Litaniis'),('prof','Proficíscere'),('miser','Deus miséricors'),('comm','Comméndo te'),('susc','Súscipe'),('lib0','Líbera'),
 ('comtibi','Commendámus tibi'),('del','Delícta'),('clem','Clementíssima'),('conf','Ad te confúgio'),('r3','Si anxiatur'),('r4','Egressa anima'),('sub','℟. Subveníte'),('subv','℣. Suscípiat te'),('subr','℣. Réquiem ætérnam dona ei, Dómine, et'),('tibi','Tibi, Dómine'),('mtuam','Misericórdiam tuam'),
 ('r5','Interim Prælatus'),('r6','Est autem sep'),('omnh','Omnípotens sempitérne Deus, qui humáno'),('r7','Deinde incipiat Sacerdos Ant'),('r8','Finitis Psalmis'),('diri','Diri vúlneris'),('partem','Partem beátæ'),('soli','Deus, cui soli'),('fid','Fidélium Deus'),('r9','Et hic Comm')]
PK=[('p0','¶ Poterit'),('p1','In nómine sanct'),('p2','Item protéstor'),('p3','Protéstor quod'),('p4','Protéstor étiam quod'),('p5','Protéstor étiam super'),('p6','His protest'),('p6b','Secúndo, succ'),('p6c','Ultimo, sanct'),('a0','Cum homo est'),('a1','In primis'),
 ('o1','Dómine Jesu Christe, per ago'),('o2','Dómine Jesu Christe, qui pro nobis'),('o3','Dómine Jesu Christe, qui per'),('m0','Postea, si adhuc'),('mh','Orationes ad beatam'),('m1','Mediátrix'),('m2','Auxiliátrix'),('m3','Reparátrix'),('m4','Illuminátrix'),('m5','Advocátrix'),('z0','Hic '),('z1','Cum Infirmus')]
def m(a,b): return '{%s|%s|%s|%s}'%(a,b,a,b)
def sub(t,a,b,n=1):
    c=len(re.findall(a,t)); assert c==n,(a,c,n,t[:60]); return re.sub(a,b,t)
# the words that change, in the book's own forms
F13={
 'conserv':[(r'Fámulo tuo, qui \(vel Fámulæ tuæ, quæ\)',m('Fámulo tuo, qui','Fámulæ tuæ, quæ')),(r'Per Christum Dóminum\. ℟\. Amen\.','Per Christum Dóminum[+ nostrum].'),(r'Omnípotens','Omnípotens')],
 'prof':[(r' ℟\. Amen\.','')],
 'miser':[(r'hunc fámulum tuum N\.,',m('hunc fámulum tuum','hanc fámulam tuam')+' {N},'),(r'Rénova in eo',"Rénova in "+m('eo','ea')),(r'Per Christum Dóminum\. ℟\. Amen\.','Per Christum Dóminum[+ nostrum].')],
 'comm':[(r'caríssime Frater',m('caríssime Frater','caríssima Soror')),(r'Constitútus',m('Constitútus','Constitúta')),(r' ℟\. Amen\.','')],
 'susc':[(r'servum tuum',m('servum tuum','ancíllam tuam')),(r' ℟\. Amen\.','')],
 'comtibi':[(r'fámuli tui N\.',m('fámuli tui','fámulæ tuæ')+' {Ng}'),('precamúrque','precamúrque')],
 'del':[(r'servum tuum',m('servum tuum','ancíllam tuam')),(r'\beum\b',m('eum','eam'),4),(r'pro eo',"pro "+m('eo','ea'),3),(r'exútus',m('exútus','exúta')),(r' ℟\. Amen\.','')],
 'tibi':[(r'fámuli tui ut defúnctus',m('fámuli tui','fámulæ tuæ')+' ut '+m('defúnctus','defúncta')),(r'Per Christum\.\.\. ℟\. Amen\.','Per Christum[+ Dóminum nostrum].')],
 'mtuam':[(r'servi tui',m('servi tui','ancíllæ tuæ')),(r'resuscitátus',m('resuscitátus','resuscitáta')),(r'pænárum','pœnárum'),(r'Per Christum\.\.\. ℟\. Amen\.','Per Christum[+ Dóminum nostrum].')],
 'omnh':[(r'servi tui',m('servi tui','ancíllæ tuæ')),(r'insignítus',m('insignítus','insigníta')),(r'\beum inter',m('eum','eam')+' inter'),(r' ℟\. Amen\.','')],
 'diri':[(r'Fratris nostri',m('Fratris nostri','Soróris nostræ')),(r'in perpétuam','in perpétuum'),(r' ℟\. Amen\.','')],
 'partem':[(r' ℟\. Amen\.','')],
 'soli':[(r'cónpetit','cómpetit'),(r'fámuli tui',m('fámuli tui','fámulæ tuæ')),(r'Per Christum\.\.\. ℟\. Amen\.','Per Christum[+ Dóminum nostrum].')],
 'fid':[(r'cum Deo Patre, etc\. ℟\. Amen\.','cum Deo Patre[+ in unitáte Spíritus sancti Deus, per ómnia sæcula sæculórum].')],
 'o1':[(r'Fámuli tui \(vel Fámulæ tuæ\)',m('Fámuli tui','Fámulæ tuæ')),(r'eum \(vel eam\)',m('eum','eam')),(r'Deus per\.\.\.\.$','Deus per[+ ómnia sæcula sæculórum. Amen].')],
 'o2':[(r'Fámuli tui \(vel Fámulæ tuæ\)',m('Fámuli tui','Fámulæ tuæ'))],
 'o3':[(r'Fámuli tui \(vel Fámulæ tuæ\)',m('Fámuli tui','Fámulæ tuæ'),2)],
 'm1':[(r'huic Fámulo tuo','huic '+m('Fámulo tuo','Fámulæ tuæ')),(r'et eum líberet','et '+m('eum','eam')+' líberet')],
 'm2':[(r'huic Fámulo tuo','huic '+m('Fámulo tuo','Fámulæ tuæ'))],
 'm3':[(r'Fámulum tuum',m('Fámulum tuum','Fámulam tuam'))],
 'm4':[(r'Fámuli tui',m('Fámuli tui','Fámulæ tuæ')),(r'Crucis ipsum','Crucis '+m('ipsum','ipsam'))],
 'm5':[(r'Fámulum suum',m('Fámulum suum','Fámulam suam')),(r'sic eum récipi','sic '+m('eum','eam')+' récipi')],
 'p1':[(r'Ego N\.','Ego {Nn}')],
}
F13['comtibi'].append((r'insunuáre','insinuáre'))
DROP={'lib0','a1','z0','z1','mh','sub','subv','subr','m0','a0'}
F30={
 'conserv':[(r'fámulo tuo, qui vel \(fámulæ tuæ, quæ\)',m('fámulo tuo, qui','fámulæ tuæ, quæ')),(r'Per Christum\.\.\.','Per Christum[+ Dóminum nostrum].'),(r'Omnipótens','Omnípotens')],
 'prof':[(r'Per eúmdem Christum\.\.\.','Per eúmdem Christum[+ Dóminum nostrum].')],
 'miser':[(r'hunc fámulum tuum N\. vel \(hanc ancíllam tuam\),',m('hunc fámulum tuum','hanc ancíllam tuam')+' {N},'),(r'in eo vel \(ea\)','in '+m('eo','ea'))],
 'comm':[(r'caríssime Frater vel \(caríssima Soror\)',m('caríssime Frater','caríssima Soror')),(r'Constitútus',m('Constitútus','Constitúta'))],
 'susc':[(r'servum tuum vel \(ancíllam tuam\)',m('servum tuum','ancíllam tuam'))],
 'comtibi':[(r'fámuli tui vel \(ancíllæ tuæ\) N\.',m('fámuli tui','ancíllæ tuæ')+' {Ng}'),('precamurque','precamúrque')],
 'del':[(r'servum tuum',m('servum tuum','ancíllam tuam')),(r'eum (?:vel )?\(eam\)',m('eum','eam'),4),(r'pro eo \(ea\)','pro '+m('eo','ea'),3),(r'exútus \(exúta\)',m('exútus','exúta'))],
 'clem':[(r'fámuli vel \(ancíllæ\) N\.',m('fámuli','ancíllæ')+' {Ng}'),(r'lætus \(læta\)',m('lætus','læta'))],
 'conf':[(r'fámuli vel \(ancíllæ\) N\.,',m('fámuli','ancíllæ')+' {Ng},'),(r'mereatur','mereátur')],
 'tibi':[(r'fámuli tui vel \(ancíllæ tuæ\) ut defúnctus \(defúncta\)',m('fámuli tui','ancíllæ tuæ')+' ut '+m('defúnctus','defúncta')),(r'Per Christum\.\.\.','Per Christum[+ Dóminum nostrum].')],
 'mtuam':[(r'servi tui vel \(ancíllæ tuæ\)',m('servi tui','ancíllæ tuæ')),(r'resuscitátus \(resuscitáta\)',m('resuscitátus','resuscitáta')),(r'Per Christum\.\.\.','Per Christum[+ Dóminum nostrum].')],
 'omnh':[(r'servi tui vel \(ancíllæ tuæ\)',m('servi tui','ancíllæ tuæ')),(r'insignítus \(insigníta\)',m('insignítus','insigníta')),(r'eum \(eam\)',m('eum','eam'))],
 'diri':[(r'Fratris nostri vel \(Soróris nostræ\)',m('Fratris nostri','Soróris nostræ'))],
 'soli':[(r'fámuli tui vel \(fámulæ tuæ\)',m('fámuli tui','fámulæ tuæ')),(r'Per Christum\.\.\.','Per Christum[+ Dóminum nostrum].')],
 'fid':[(r'cum Deo Patre, etc\.','cum Deo Patre[+ in unitáte Spíritus Sancti Deus, per ómnia sæcula sæculórum].')],
 'o1':[(r'fámuli tui vel \(fámulæ tuæ\)',m('fámuli tui','fámulæ tuæ')),(r'eum vel \(eam\)',m('eum','eam')),(r'Deus per\.\.\.$','Deus per[+ ómnia sǽcula sæculórum. Amen].')],
 'o2':[(r'fámuli tui vel \(famulæ tuæ\)',m('fámuli tui','fámulæ tuæ'))],
 'o3':[(r'fámuli tui vel \(fámulæ tuæ\)',m('fámuli tui','fámulæ tuæ'),2),(r'per eos','per os')],
 'm1':[(r'huic fámulo tuo','huic '+m('fámulo tuo','fámulæ tuæ')),(r'et eum líberet','et '+m('eum','eam')+' líberet')],
 'm2':[(r'huic fámulo tuo','huic '+m('fámulo tuo','fámulæ tuæ'))],
 'm3':[(r'fámulum tuum',m('fámulum tuum','fámulam tuam'))],
 'm4':[(r'fámuli tui',m('fámuli tui','fámulæ tuæ')),(r'Crucis ipsum','Crucis '+m('ipsum','ipsam'))],
 'm5':[(r'fámulum suum',m('fámulum suum','fámulam suam')),(r'sic eum récipi','sic '+m('eum','eam')+' récipi')],
 'p1':[(r'Ego N\.','Ego {Nn}')],
}
def build(raw,rawp,F):
    P=paras(raw); Q=paras(rawp); out={}
    for ks,PP in ((KEYS,P),(PK,Q)):
        i=0
        for k,s in ks:
            j=next((j for j in range(i,len(PP)) if (s[1:] in PP[j][1] if s[0]=='~' else PP[j][1].startswith(s))),None)
            if j is None: print('no',raw,k); continue
            p,t=PP[j]; i=j+1 if k not in('r0',) else j
            for f in F.get(k,[]): t=sub(t,f[0],f[1].replace('\\','\\\\'),*(f[2:]))
            t=re.sub(r' \* ',' ⁎ ',t)
            out[k]=(p,t)
    return out
A=build('raw13.txt','raw13p.txt',F13); B=build('raw30.txt','raw30p.txt',F30)
A={k:v for k,v in A.items() if k not in DROP}; B={k:v for k,v in B.items() if k not in DROP}
bad=[(e,k,re.findall(r'.{12}(?:\(|N\.|vel |\.\.\.).{10}',v[1])) for e,D in(('13',A),('30',B)) for k,v in D.items() if k[0]!='r' and re.search(r'\(|N\.|vel |\.\.\.',v[1])]
for b in bad: print(b)
def lit(D):
    o='{\n'
    for k,(p,t) in D.items():
        o+=' %r: (%r, (\n'%(k,p[0] if len(p)==1 else tuple(p))
        w=t.split(' '); L=['']
        for x in w:
            if len(L[-1])+len(x)>200: L.append('')
            L[-1]+=x+' '
        L[-1]=L[-1][:-1]
        o+='\n'.join('   %r'%l for l in L)+')),\n'
    return o+'}\n'
open('la_block.py','w',encoding='utf-8').write('T13 = '+lit(A)+'T30 = '+lit(B)); print(len(A),len(B))
