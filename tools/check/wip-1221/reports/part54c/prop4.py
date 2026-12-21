import re,os,datetime,sys
from hom import na,seq
sys.argv=['x']
def norm(s): return re.sub(r'[^a-zæœ ]','',re.sub(r'\s+',' ',na(re.sub('<[^>]*>',' ',s)).replace('j','i'))).strip()
R=[(1197,1202,'2027-02-24'),(1407,1412,'2027-06-11'),(1454,1467,'2027-07-01'),(1721,1729,'2027-10-03'),(1807,1820,'2027-11-01'),(1836,1840,'2027-11-08'),(1843,1848,'2027-11-11'),(1849,1862,'2027-11-12'),(1874,1876,'2026-11-21'),(1885,1890,'2027-11-25'),(1891,1898,'2027-10-22'),(1213,1220,'2027-03-08'),(1245,1250,'2027-03-24'),(1260,1267,'2027-04-06'),(1271,1280,'2027-04-30'),(1288,1294,'2027-04-05'),(1340,1346,'2027-05-05'),(1355,1363,'2027-05-10'),(1378,1383,'2027-05-24'),(1546,1553,'2027-08-04')]
bk=dict()
for n,t in seq: bk[n]=bk.get(n,'')+t
for a,b,d in R:
    p=str(datetime.date.fromisoformat(d)-datetime.timedelta(1))
    A=' '+norm(open('d/%s.txt'%p).read())+' '+norm(open('d/%s.txt'%d).read())+' '
    A=re.sub(' +',' ',A)
    ms=[];tot=0
    for n in range(a,b+1):
        for m in re.finditer(r'(Ant\.|R\.|V\.|ANTIPHONÆ|\[Text\] [1-5I]\.)\s+((?:[A-ZÆ][^:;?!*]{18,}))',bk.get(n,'')):
            w=norm(m.group(2)).split()[:9]
            if len(w)<4: continue
            tot+=1
            if not any(' '+' '.join(w[i:i+4])+' ' in A for i in range(0,min(4,len(w)-3))): ms.append('%d %s %s'%(n,m.group(1)[-4:],m.group(2)[:60].replace('\n',' ')))
    print('##',d,open('d/%s.txt'%d).readline()[:60].strip(),'missing',len(ms),'of',tot)
    for x in ms: print('    ',x)
