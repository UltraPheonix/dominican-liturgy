import pickle,re,unicodedata,datetime,collections
o=pickle.load(open('mdate.pkl','rb'))
def nm(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn').replace('æ','ae').lower()
U={'primo':1,'secundo':2,'tertio':3,'quarto':4,'quinto':5,'sexto':6,'septimo':7,'octavo':8,'nono':9}
def lat_ord(w):
    w=w.replace(' ','')
    if w=='pridie': return 2
    if w in U: return U[w]
    if w in ('decimo',): return 10
    if w=='undecimo': return 11
    if w=='duodecimo': return 12
    for a,v in U.items():
        if w==a+'decimo': return 10+v
        if w=='decimo'+a.replace('o','o'): pass
    m=re.fullmatch(r'decimo(\w+)',w)
    if m and m.group(1) in U: return 10+U[m.group(1)]
    if w=='duodevicesimo': return 18
    if w=='undevicesimo': return 19
    if w=='vicesimo': return 20
    return None
MON={'novembris':11,'decembris':12,'januarii':1,'ianuarii':1,'februarii':2,'martii':3,'aprilis':4,'maii':5,'maji':5,'junii':6,'iunii':6,'julii':7,'iulii':7,'augusti':8,'septembris':9,'octobris':10}
ENM={'january':1,'february':2,'march':3,'april':4,'may':5,'june':6,'july':7,'august':8,'september':9,'october':10,'november':11,'december':12}
EO={'first':1,'second':2,'third':3,'fourth':4,'fifth':5,'sixth':6,'seventh':7,'eighth':8,'ninth':9,'tenth':10,'eleventh':11,'twelfth':12,'thirteenth':13,'fourteenth':14,'fifteenth':15,'sixteenth':16,'seventeenth':17,'eighteenth':18,'nineteenth':19,'twentieth':20,'thirtieth':30}
def eo(s):
    s=s.strip().lower()
    if s.startswith('twenty-'): return 20+EO[s[7:]]
    return EO.get(s)
def MOONL(w):
    w=w.replace('ae','e')
    w=w.strip().replace(' ','')
    d={'prima':1,'secunda':2,'tertia':3,'quarta':4,'quinta':5,'sexta':6,'septima':7,'octava':8,'nona':9,'decima':10,'undecima':11,'duodecima':12,'trigesima':30,'tricesima':30,'duodevicesima':18,'undevicesima':19,'vicesima':20}
    if w in d: return d[w]
    m=re.fullmatch(r'decima(\w+)',w)
    if m and m.group(1) in d and d[m.group(1)]<10: return 10+d[m.group(1)]
    m=re.fullmatch(r'(\w+)decima',w)
    if m and m.group(1) in d and d[m.group(1)]<10: return 10+d[m.group(1)]
    m=re.fullmatch(r'vicesima(\w+)',w)
    if m and m.group(1) in d and d[m.group(1)]<10: return 20+d[m.group(1)]
    return None
def todate(D,ordn,kw,mon):
    y=D.year
    if kw=='k':
        k=datetime.date(y+(1 if (mon==1 and D.month==12) else 0),mon,1); return k-datetime.timedelta(days=ordn-1)
    nones=7 if mon in(3,5,7,10) else 5
    base=nones if kw=='n' else nones+8
    return datetime.date(y,mon,base)-datetime.timedelta(days=ordn-1)
issues=[]
for rite,rows in o.items():
    prev=None
    for date,l,e in rows:
        D=datetime.date.fromisoformat(date); T=D+datetime.timedelta(days=1)
        s=nm(re.sub(r'\banno d.*','',nm(l)))
        s=s.replace("'",'')
        m=re.match(r'\s*(?:(\S+(?: \S+)?)\s+)?(kalendas|nonas|idus|kalendis|nonis|idibus)\s+(\w+)\W+luna\s+(.*?)\W*$',s)
        if not m: issues.append((rite,date,'LA-unparsed',l,e)); continue
        o1,kw,mo,lu=m.groups(); mon=MON.get(mo)
        k=kw[0]
        if kw in('kalendis','nonis','idibus'): n=1
        else: n=lat_ord(o1.strip()) if o1 else None
        if n is None or mon is None: issues.append((rite,date,'LA-parse',l,e)); continue
        dd=todate(D,n,k,mon)
        if dd!=T: issues.append((rite,date,'LA-DATE-WRONG(says %s)'%dd,l,e))
        ml=MOONL(lu)
        if ml is None: issues.append((rite,date,'LA-moon?',l,e)); continue
        if prev is not None and ((ml-prev)%30 not in (1,0,2)) and False: pass
        # english
        if not e or 'preparation' in e: issues.append((rite,date,'EN-missing',l,e)); continue
        em=re.match(r'^(?:The )?(?:(.*?)(?: day)? )?(?:before |of )?(?:the )?(Kalends|Nones|Ides) of (\w+)\s*[.:]?\s*(?:the )?(.*?) day of the moon\.?\s*$',e,re.I)
        if not em: issues.append((rite,date,'EN-unparsed',l,e)); continue
        eord,ekw,emo,emoon=em.groups()
        if eord is None or eord.strip()=='': en_n=1 if re.match(r'^The (Kalends|Nones|Ides)',e) else (2 if re.match(r'^The day before',e) else None)
        else: en_n=eo(eord.replace('The ','').strip())
        if en_n is None and re.match(r'^The day before',e): en_n=2
        if en_n is None: issues.append((rite,date,'EN-ord?',l,e)); continue
        edd=todate(D,en_n,ekw[0].lower(),ENM[emo.lower()])
        if edd!=T: issues.append((rite,date,'EN-DATE-WRONG(says %s)'%edd,l,e))
        emn=eo(emoon.strip().replace('the ',''))
        if emn!=ml: issues.append((rite,date,'MOON-MISMATCH',l,e))
print(collections.Counter((i[0],i[2][:14]) for i in issues))
for i in issues:
    if i[2] != 'EN-missing': print(i)
