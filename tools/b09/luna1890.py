import datetime
SHARED={(2,5),(4,5),(6,3),(8,1),(9,29),(11,27)}
def labels(year):
    """{date: set(labels)} for a year; label 0 = '*'"""
    out={}; L=0; d=datetime.date(year,1,1)
    while d.year==year:
        if (d.month,d.day) in SHARED: out[d]={L,(L-1)%30}; L=(L-2)%30
        else: out[d]={L}; L=(L-1)%30
        if (d.month,d.day)==(12,30): pass
        d+=datetime.timedelta(1)
    return out
def golden(y): return y%19+1
def epact(y):
    # Gregorian epact (Lilian), as in the calendar tables
    g=golden(y); c=y//100
    s=(c - c//4 - (8*c+13)//25)  # solar minus lunar equation
    e=(11*(g-1) - s + 8) % 30
    return e
def age(d):
    L={}; x=d
    while True:
        if x not in L: L.update(labels(x.year))
        if epact(x.year) in L[x]: return (d-x).days+1
        x-=datetime.timedelta(1)
if __name__=='__main__':
    print('epact 2026',epact(2026),'2027',epact(2027))
    chk={(1,1):23,(1,2):24,(1,3):25,(1,4):26,(1,19):11,(1,20):12,(2,4):27,(2,5):28,(2,6):29,(2,7):1,(2,8):2,(2,22):16,(3,9):1,(3,10):2,(3,11):3,(3,12):4}
    bad=[(k,v,age(datetime.date(2027,*k))) for k,v in chk.items() if age(datetime.date(2027,*k))!=v]
    print('mismatches',bad)
    L=labels(2027); print([ (d.strftime('%m-%d'),sorted(v)) for d,v in L.items() if d.month==12 and d.day>=18])
