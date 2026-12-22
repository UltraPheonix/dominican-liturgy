import re,glob,os,unicodedata,json
from s2 import Day
def n(t): return ''.join(c for c in unicodedata.normalize('NFD',t.replace('æ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe').replace('ǽ','ae')) if not unicodedata.combining(c)).lower()
K=[('perfid','perfid|faithless'),('haeres|haeretic','here[ts]'),(r'\bdamnat|\bdamna','damn|condemn|perdition'),('infern|inferi|inferos','hell|infernal|below|dead|grave'),('maledic','curs|maledic|revil'),('exsecr|execr','execr|abhor|abomin|curs|detest'),(r'\bimpi[iouae]','wicked|impious|ungodly|godless'),(r'\bjudae(?!a\b|am\b|ae\b)','jew|jud'),('nefari','wicked|nefari|abomin|impious|godless'),('sceler|scelest','crime|wicked|villain|guilt|sin'),('pravit','deprav|wicked|pervers|perver|evil|crook'),('diabol','devil|diabol'),('daemon','devil|demon'),('gehenn','hell|gehenna'),('contere|contriti?|contriv','crush|break|broke|contrit|bruis|destroy|grind'),('infidel','infidel|unbeliev|faithless|heathen'),('gentil','gentil|heathen|pagan|nation'),('schism','schism'),('idol','idol'),('peccat','sin|trespass|offen'),('verber|flagell','scourg|beat|whip|lash|flog|stripe'),('blasphem','blasphem'),('iniquit','iniqu|unjust|wicked|sin'),('hosti[bus]*m?\\b|hostes','enem|foe|victim|host|advers|sacrifice'),('superb','proud|pride|haught'),('punit|punire|punien','punish'),('vindict|ultio','veng|aveng|reveng|punish')]
P={}
for f in sorted(glob.glob('/tmp/qc/out/r09a/D2p1b/data/office1909/2027/*.json')):
    d=os.path.basename(f)[:5]; D=Day('new','2027-'+d)
    for h,rows in D.D['h'].items():
        for r in rows:
            if len(r)<2 or not r[1]: continue
            a=D.g(r[0]).split('\n'); b=D.g(r[1]).split('\n')
            if len(a)!=len(b): print('LEN',d,h); continue
            for x,y in zip(a,b):
                if '<n>' in x and len(x)<200 or x.startswith('§') or 'in preparation' in y: 
                    if 'in preparation' in y: P.setdefault('PREP',set()).add((x,y))
                    continue
                P.setdefault((x,y),d+h[:4])
print('lines without English (distinct):',len(P.pop('PREP',())))
for (x,y),w in P.items():
    a,b=n(x),n(y)
    for l,e in K:
        m=list(re.finditer(l,a)); 
        if m and not re.search(e,b): print(w,l[:12],'|',x[max(0,m[0].start()-60):m[0].end()+45].replace('\n',' '),'||',y[:0 if len(y)>400 else 260])
