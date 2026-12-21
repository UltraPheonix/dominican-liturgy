import pickle,re,unicodedata,datetime
o=pickle.load(open('mdate.pkl','rb'))
def nm(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn').replace('æ','ae').lower()
ORD={'pridie':2,'tertio':3,'quarto':4,'quinto':5,'sexto':6,'septimo':7,'octavo':8,'nono':9,'decimo':10,'undecimo':11,'duodecimo':12,'tertio decimo':13,'quarto decimo':14,'quinto decimo':15,'sexto decimo':16,'septimo decimo':17,'octavo decimo':18,'nono decimo':19,'decimo nono':19,'duodevicesimo':18,'undevicesimo':19,'decimo octavo':18,'decimo septimo':17,'decimo sexto':16,'decimo quinto':15,'decimo quarto':14,'decimo tertio':13,'septimo decimo':17,'vicesimo':20,'vicesimo primo':21,'vicesimo secundo':22}
ORD['duodecimo']=12
MON={'novembris':11,'decembris':12,'januarii':1,'ianuarii':1,'februarii':2,'martii':3,'aprilis':4,'maii':5,'junii':6,'iunii':6,'julii':7,'iulii':7,'augusti':8,'septembris':9,'octobris':10,'maji':5}
ENM={'january':1,'february':2,'march':3,'april':4,'may':5,'june':6,'july':7,'august':8,'september':9,'october':10,'november':11,'december':12}
MOON={'prima':1,'secunda':2,'tertia':3,'quarta':4,'quinta':5,'sexta':6,'septima':7,'octava':8,'nona':9,'decima':10,'undecima':11,'duodecima':12,'tertia decima':13,'quarta decima':14,'quinta decima':15,'sexta decima':16,'septima decima':17,'octava decima':18,'nona decima':19,'decima nona':19,'duodevicesima':18,'undevicesima':19,'vicesima':20,'vicesima prima':21,'vicesima secunda':22,'vicesima tertia':23,'vicesima quarta':24,'vicesima quinta':25,'vicesima sexta':26,'vicesima septima':27,'vicesima octava':28,'vicesima nona':29,'tricesima':30,'trigesima':30,'vicesima octava':28}
EN={'first':1,'second':2,'third':3,'fourth':4,'fifth':5,'sixth':6,'seventh':7,'eighth':8,'ninth':9,'tenth':10,'eleventh':11,'twelfth':12,'thirteenth':13,'fourteenth':14,'fifteenth':15,'sixteenth':16,'seventeenth':17,'eighteenth':18,'nineteenth':19,'twentieth':20,'thirtieth':30}
def enn(s):
    s=s.lower().strip()
    m=re.match(r'(\d+)',s)
    if m: return int(m.group(1))
    if s.startswith('twenty-') : return 20+EN.get(s[7:],-99)
    return EN.get(s)
def roman(d,kind,n,mon,year):
    # return date
    if kind=='K':
        nxt=datetime.date(year+(1 if mon==12 else 0),mon%12+1,1); return nxt-datetime.timedelta(days=n-1)
    nonesd=7 if mon in(3,5,7,10) else 5; idesd=nonesd+8
    base=nonesd if kind=='N' else idesd
    return datetime.date(year,mon,base)-datetime.timedelta(days=n-1)
bad=[]
for rite,rows in o.items():
    for date,l,e in rows:
        D=datetime.date.fromisoformat(date)
        s=nm(re.sub(r'\bAnno D.*','',l))
        m=re.match(r'\s*(.*?)\s+(kalendas|nonas|idus)\s+[\']?(\w+)\b[ :.,]*luna\s+(.*?)[. ]*$',s)
        if not m: bad.append((rite,date,'unparsed',l,e)); continue
        o1,kw,mo,lu=m.groups(); n=ORD.get(o1.strip()) 
        if n is None: bad.append((rite,date,'ord?',l,e)); continue
        mon=MON.get(mo)
        if kw.startswith('kal'):
            # ordinal counts from next month's kalends
            nm_=mon; 
            ty=D.year
            # month in text = month whose kalends; compute
            kdate=datetime.date(D.year+(1 if (mon==1 and D.month==12) else 0),mon,1)
            dd=kdate-datetime.timedelta(days=n-1)
        else:
            dd=roman(D,'N' if kw=='nonas' else 'I',n,mon,D.year)
        if dd!=D+datetime.timedelta(days=1):
            bad.append((rite,date,'DATEWRONG',l,e,str(dd)))
        mn=MOON.get(lu.strip().rstrip('.'))
        if mn is None: bad.append((rite,date,'moon?',l,e)); continue
        # english
        le=e.lower()
        # compare moon
        mm=re.search(r'(?:the )?([\w\- ]+?) day of the moon',le)
        if mm:
            x=mm.group(1).split('. ')[-1].split(': ')[-1].replace('the ','').strip()
            en_n=enn(x.split()[-1]) if '-' not in x else enn(x.split()[-1])
            if en_n!=mn: bad.append((rite,date,'MOON',l,e))
        elif 'preparation' not in le and e: bad.append((rite,date,'en-form?',l,e))
        elif not e or 'preparation' in le: bad.append((rite,date,'enmissing',l,e))
        # english date part
        mm=re.search(r'(?:The |the )?([\w\- ]+?) day before the (kalends|nones|ides) of (\w+)',e,re.I)
        mm2=re.search(r'The (\w+) of (\w+)',e)
        if re.search(r'day before the (Kalends|Nones|Ides)',e):
            m3=re.search(r'^(?:The )?(.*?) day before the (Kalends|Nones|Ides) of (\w+)',e)
            if m3:
                g=m3.group(1).lower(); en_n=enn(g) if g not in ('',) else None
                if g in ('',): en_n=None
                if en_n!=n or ENM.get(m3.group(3).lower())!=mon or {'kalends':'kal','nones':'nonas','ides':'idus'}[m3.group(2).lower()]!=kw[:3]: 
                    if not (n==2 and False): bad.append((rite,date,'ENDATE',l,e))
        elif re.match(r'The day before',e): 
            if n!=2 or ENM.get(re.search(r'of (\w+)',e).group(1).lower())!=mon: bad.append((rite,date,'ENDATE2',l,e))
        elif 'preparation' not in e: bad.append((rite,date,'en-date-form?',l,e))
import collections
print(collections.Counter((b[0],b[2]) for b in bad))
for b in bad:
    if b[2] not in('enmissing',): print(b)
