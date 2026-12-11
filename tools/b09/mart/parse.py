# Martyrology 1890: corrected OCR pages (out/final) -> day entries. Notes in /home/claude/martb/README
import re,os,json,unicodedata,sys
SRC='/tmp/mf/final'
def strip(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn')
MON={'Januárii':1,'Februárii':2,'Mártii':3,'Aprílis':4,'Maii':5,'Júnii':6,'Júlii':7,'Augústi':8,'Septémbris':9,'Octóbris':10,'Novémbris':11,'Decémbris':12}
MONK={strip(k).lower():v for k,v in MON.items()}
ORD={'pridie':2,'tertio':3,'quarto':4,'quinto':5,'sexto':6,'septimo':7,'octavo':8,'nono':9,'decimo':10,'undecimo':11,'duodecimo':12,
 'tertiodecimo':13,'quartodecimo':14,'quintodecimo':15,'sextodecimo':16,'septimodecimo':17,'decimooctavo':18,'decimoseptimo':17,'decimosexto':16,'decimoquinto':15,'decimonono':19}
DIM=[31,28,31,30,31,30,31,31,30,31,30,31]
def roman_date(s):
    t=strip(s).lower().replace('idús','idus').replace('.','').strip(); t=re.sub(r'^([a-z]) ([a-z]+)',r'\1\2',t)
    t=re.sub(r'\s+',' ',t)
    m=re.match(r'^(?:(.+?) )?(kalendis|kalendas|nonis|nonas|idibus|idus) (\w+)$',t)
    if not m: return None
    o,kind,mon=m.groups(); M=MONK.get(mon)
    if not M: return None
    n=ORD.get((o or '').replace(' ',''),1) if o else 1
    big=M in (3,5,7,10)
    if kind.startswith('kal'):
        if n==1: return (M,1)
        pm=12 if M==1 else M-1; d=DIM[pm-1]+2-n; return (pm,d)
    base=(7 if big else 5) if kind.startswith('non') else (15 if big else 13)
    return (M,base+1-n)
HEAD=re.compile(r"^(?:[ivxlcnuIVXLCNU*\d\.]{0,8}\s*[A-Z]?\s*[)|]?\s+|[A-Z]\s+)?((?:[A-Z]\s?[a-zéáíóú]+\s(?:[a-zéáíóú]+\s)?)?(?:[Kk]al[eé]ndis|[Kk]al[eé]ndas|[Nn]onis|[Nn]onas|[Ii]dibus|[Ii]d[uú]s)\s[A-ZÁÉÍÓÚ][a-zéáíóú]+)\.?\s*:?\s*(?:Luna|Lun|Lu|L|na)\b.*$")
def junk(l):
    s=l.strip()
    if not s: return True
    if re.fullmatch(r'[\.\s]{8,}',s) or re.fullmatch(r'(?:[a-zA-Z]\s+){5,}[a-zA-Z]?',s+' '): return True
    if re.fullmatch(r'[\d\s\.|]+',s): return True
    if re.fullmatch(r'(?:JANUARIUS|FEBRUARIUS|MARTIUS|APRILIS|MAIUS|JUNIUS|JULIUS|AUGUSTUS|SEPTEMBER|OCTOBER|NOVEMBER|DECEMBER)[\.,]?(?:\s+\d+)?|\d+\s+[A-Z]+[\.,]?|MARTYROLOG\. PRÆD\.?',s): return True
    if re.fullmatch(r'[ivxlc]{1,6}\s*[A-Z]?|[IVXLC]{1,6}\s*[A-Z]?|\*\s*[A-Z]',s): return True
    return False
pages=sorted(f[:-4] for f in os.listdir(SRC) if f<'mart-0120L')
days={}; cur=None
for pid in pages:
    for raw in open(f'{SRC}/{pid}.txt',encoding='utf-8').read().split('\n'):
        l=raw.strip()
        m=HEAD.match(l)
        if m:
            rd=roman_date(m.group(1))
            if rd:
                key='%02d-%02d'%rd
                cur={'date_line':m.group(1),'pages':[pid],'lines':[]}
                days.setdefault(key,[]).append(cur); continue
        if cur is None or junk(l): continue
        if pid not in cur['pages']: cur['pages'].append(pid)
        cur['lines'].append(l)
def clean(lines):
    side=[]; body=[]
    for l in lines:
        if re.match(r'^\*\s*(Alias|Ejus|Cujus|Natalis|Hujus|Olim|Dies|Obdormivit|Obiit)',l): side.append(l); continue
        if re.fullmatch(r'Die \d+\.?',l): continue
        body.append(l)
    t=''
    for l in body:
        if t.endswith('-') and not t.endswith(' -'): t=t[:-1]+l
        elif t: t+=' '+l
        else: t=l
    margins=re.findall(r'\s*\bDie \d+\.?',t)
    t=re.sub(r'\s*\bDie \d+\.?(?=\s|$)','',t)
    t=re.sub(r'(\w)- (\w)',r'\1\2',t)
    t=re.sub(r'\s+',' ',t).strip()
    return t,side,[m.strip() for m in margins]
out={}
for k,vs in sorted(days.items()):
    best=max(vs,key=lambda v:len(' '.join(v['lines'])))
    t,side,mg=clean(best['lines'])
    out[k]={'date_line':best['date_line'],'pages':best['pages'],'copies':len(vs),'text':t,'side_notes':side,'margin':mg}
json.dump(out,open('/home/claude/martb/days_raw.json','w'),ensure_ascii=False,indent=1)
ks=sorted(out); print(len(ks),'days', ks[:3], ks[-3:])
import datetime
allk=[(datetime.date(2001,1,1)+datetime.timedelta(i)).strftime('%m-%d') for i in range(365)]
miss=[k for k in allk if k not in out and k>='03-11']; print('missing',len(miss),miss[:60])
