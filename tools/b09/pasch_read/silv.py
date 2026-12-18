import json,re,copy
R='/tmp/wt-push2/tools/b09/fix/'
S=json.load(open(R+'s_decfeb.json'))['S. Silvéstri Papæ et Conf.']
CC=json.load(open(R+'commune1909_eyepass.json'))['commons']
CP=CC['Commune unius Confessoris Pontificis']; SL=CC['Commune unius Confessoris non Pontificis — Aliud Evangelium (Luc. 12, Sint lumbi)']
J=json.load(open(R+'tempora_nat3.json')); TN=json.load(open(R+'tempora_nat.json'))['days']
def hy(L):
    st=[s.replace(' / ','\n') for s in L]
    st[-1]=re.sub(r'\s*Amen\.$','',st[-1])
    return '\n\n'.join(st)+'\nAmen.'
def rb(s):
    m=re.match(r'(.*?),? \* (Allelúia, allelúia\.) .*?℣\. (.*?) (Allelúia\.) Glória\. (.*)$',s)
    a=m.group(1)+','; return [a,m.group(2),m.group(3),m.group(4),m.group(5)]
NAME={'sancto suo N.':'sancto suo Silvéstro.','Sancte N.':'Sancte Silvéster','sancte N.':'sancte Silvéster'}
def nm(x):
    s=json.dumps(x,ensure_ascii=False)
    for a,b in NAME.items(): s=s.replace(a,b)
    assert ' N.' not in s, s[:200]
    return json.loads(s)
cm=CP['mat']; L=S['lessons']; H=S['lesson_heads']
heads={k:re.sub(r'^IN (I+)\. NOCTURNO\.',lambda m:'In %s. Nocturno.'%m.group(1),v) for k,v in H.items()}
heads['7']='In III. Nocturno. Léctio sancti Evangélii secúndum Lucam. Lectio vij. Cap. 12.'; heads['8']='Lectio viij.'; heads['9']='Lectio ix.'
les={k:L[k] for k in '123456'}; les['7']=SL['mat']['homily7']; les['8']=SL['mat']['lessons']['8']; les['9']=SL['mat']['lessons']['9']
mat={'invit':nm(cm['invit']),'nants':cm['nants'],'nvr':cm['nvr'],'resp':nm(cm['resp']),'lessons':les,'lesson_heads':heads,
     'gospel7':SL['mat']['gospel7'],'homily7':'Homilía sancti Gregórii Papæ. (Homil. 13. in Evang.)','hymn':hy(S['v1.hymn'])}
lc=S['laud.cap']
e={'title':'S. Silvéstri Papæ et Conf.','rank':'Simplex','pages':'v1 pdf 863-868 (book pp. 777-782)','oratio':S['oratio'],'mat':mat,
   'laud':{'ants':S['laud.ant'],'cap':lc,'hymn':hy(S['laud.hymn']),'vr':S['laud.vr'],'bened':S['laud.bened'],'commem':S['comm_laud']},
   'prime':copy.deepcopy(TN['nat-1225']['prime']),
   'terce':{'cap':lc,'resp':rb(S['tert']['rb'][0]),'vr':S['tert']['vr']},
   'sext':{'cap':S['sext']['cap'],'resp':rb(S['sext']['rb'][0]),'vr':S['sext']['vr']},
   'none':{'cap':S['non']['cap'],'resp':rb(S['non']['rb'][0]),'vr':S['non']['vr']},
   'al':S['al'],
   'note':'From s_decfeb.json (read from the page images, v1 pdf 863-868). Matins as the page orders: "Quæ infra notata non sunt dicantur de Communi unius Confessoris, pag. 68*" (v1 pdf 1373-1385, eye-read), with "Silvéster" (vocative, as printed in the ℣. and Magnificat antiphon) and "Silvéstro" (dative) for N.; "IN III. NOCTURNO. Homilia in Evangelium Sint lumbi., ut in Communi unius Confessoris non Pontificis, pag. 83*" (v1 pdf 1389-1390). Simplex: no II Vespers; the Vespers of 31 Dec are I Vespers of the Circumcision.'}
print(e['terce']['resp'],e['sext']['resp'],e['none']['resp']); print(mat['invit']); print(mat['resp']['6'])
J['days']['nat-1231']=e
json.dump(J,open(R+'tempora_nat3.json','w'),ensure_ascii=False,indent=1)
