"""Independent occurrence / concurrence / memoria model from Rubr. gen. 1924 (§§ XV-XXXIII, Tab. I-II, Notanda); the calendar rows are the
printed Kalendarium (kal39.txt = Missale 1939 + supplements; 'in L.' = Laudibus tantum read from the 1924 Kalendarium)."""
from lib import *
import sys
LTANT={'0503':'Alexandri','0510':'Gordiani','0616':'Quirici','0702':'Processi','0723':'Apollinaris','0725':'Christophori','0728':'Nazarii','0729':'Felicis','0801':'Machab','0806':'Xysti','0807':'Donati','0808':'Cyriaci','0811':'Tiburtii','0814':'Eusebii','0818':'Agapiti','0822':'Timothei','0829':'Sabin','0830':'Felicis','0915':'Nicomedis','0916':'Euphemi','1002':'Leodegarii','1007':'Sergii','1031':'Quintini','1108':None,'1109':'Theodori','1111':'Menn','1114':'Britii','1129':'Saturnini'}
R={'Totum Duplex I classis':'TD1','Totum Duplex II classis':'TD2','Totum Duplex':'TD','Duplex':'D','Semiduplex':'SD','Simplex':'S','Tres Lectiones':'3L','Memoria':'M','Vigilia':'VIG'}
RK={'TD1':9,'TD2':8,'TD':7,'D':6,'SD':5,'S':4,'3L':3,'M':2,'ML':1}
KAL={}
for l in open('kal39.txt'):
    m=re.match(r'(\d{4}) (.*)',l)
    if not m: continue
    for e in m.group(2).split(' | '):
        t,_,r=e.partition(' ~ '); r=re.sub(r' \{.*','',r).strip()
        KAL.setdefault(m.group(1),[]).append((t.strip(),r))
def easter(y):
    a=y%19;b=y//100;c=y%100;d=b//4;e=b%4;f=(b+8)//25;g=(b-f+1)//3;h=(19*a+b-d-g+15)%30;i=c//4;k=c%4;l=(32+2*e+2*i-h-k)%7;m=(a+11*h+22*l)//451
    mo=(h+l-7*m+114)//31;da=(h+l-7*m+114)%31+1
    return D.date(y,mo,da)
def fe(d): return (d-easter(d.year)).days
def adv1(y):
    n=D.date(y,11,30); return min((n+D.timedelta(k) for k in range(-3,4)),key=lambda q:(q.weekday()!=6,abs((q-n).days)))
FEASTSUB=['Cathedra','Translatio','Impressio','Inventio']
LORD=re.compile(r'Domini\b|D\. N\. J|Nominis Jesu|Crucis|Sanguinis|Salvatoris|Trinit|Corporis Chr|Cordis Jesu|Christi Regis|Transfig|Dedicatio|Familia|Coron')
BVM=re.compile(r'B\. ?M|Mariæ V|Mariæ ad Nives|Rosarii|Mariae')
def season(d):
    k=fe(d); a=adv1(d.year)
    if d>=a and d<D.date(d.year,12,24): return 'ADV'
    if (d.month,d.day)>=(12,24) or (d.month,d.day)<=(1,13): return 'NAT'
    if k<-63: return 'EPI'
    if k<-46: return 'SEPT'
    if k<0: return 'QUAD'
    if k<56: return 'PASC'
    return 'TRIN'
def cal(d):
    """offices falling on d: (name, rank)"""
    o=[]
    k=fe(d); md=d.strftime('%m%d')
    for t,r in KAL.get(md,[]):
        rr=R.get(r)
        if 'Anniversarium' in t or 'Commemoratio Omnium F' in t or 'Pro Italia' in t: continue
        if md=='0131' and False: pass
        if rr is None: rr={'Octava solemnis':'OCTSOL','Octava solemnissima':'OCTEPI'}.get(r,r)
        if t.startswith('Octava Dedic'): rr='OCTSIMP'
        if t.startswith('Octava SS. Innoc'): rr='OCT3L'
        if t.startswith('Octava S. Joannis Baptist'): rr='OCTSIMP'
        if t.startswith('Octava S. Stephani') or t.startswith('Octava S. Joannis Ap'): rr='OCT3L'
        if rr=='M' and LTANT.get(md) and LTANT[md] in t: rr='ML'
        o.append((t,rr))
    # movable
    Y=d.year
    def put(t,r): o.append((t,r))
    if k==-52: put('Translatio S. Catharinæ Senensis','TD')
    if k==-9: put('Compassio B. Mariæ V.','TD')
    if k==17: put('Solemnitas S. Joseph','TD1')
    if k==24: put('Octava Solemnitatis S. Joseph','OCTSOL')
    if k==39: put('Ascensio Domini','TD1')
    if k==46: put('Octava Ascensionis','OCTSOLP')
    if k==60: put('Corpus Christi','TD1')
    if k==67: put('Octava Corporis Christi','OCTCC')
    if k==68: put('SS. Cordis Jesu','TD1')
    if k==75: put('Octava SS. Cordis Jesu','OCTSOLP')
    if k==69: put('Purissimi Cordis B. M. V.','TD')
    if d.month==10 and d.weekday()==6 and d.day<=7: put('SS. Rosarii B. Mariæ V.','TD1')
    if d.month==10 and d.weekday()==6 and d.day>=25: put('D. N. Jesu Christi Regis','TD1')
    ro=[q for q in (D.date(Y,10,i) for i in range(1,8)) if q.weekday()==6][0]
    if d==ro+D.timedelta(7): put('Octava SS. Rosarii','OCTSOL')
    if d.weekday()==6 and (2<=d.day<=5) and d.month==1: put('SS. Nominis Jesu','TD2')
    if d.weekday()==6 and 7<=d.day<=12 and d.month==1: put('S. Familiæ Jesu Mariæ Joseph','TD')
    return o
