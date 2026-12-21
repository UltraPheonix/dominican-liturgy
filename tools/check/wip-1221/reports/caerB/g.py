from lib import *
import sys,unicodedata
def na(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','ae').replace('Œ','oe')
    return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower().replace('j','i')
_c={}
def H(r,d):
    if (r,d) not in _c:
        if len(_c)>60: _c.clear()
        _c[(r,d)]=day(r,d)[1]
    return _c[(r,d)]
def lines(r,d,h):
    for i,L in enumerate(H(r,d).get(h,[])):
        hd=plain(L[0]) if '<h>' in L[0] else ''
        for x in L: yield i,hd,x
def G(r,d,h,rx,w=150,out=True):
    R=re.compile(na(rx)); res=[]
    for i,hd,x in lines(r,d,h):
        if R.search(na(plain(x))): res.append((i,hd,x))
    if out:
        print('%s %s %s /%s/ %d'%(r,d,h[:4],rx,len(res)))
        for i,hd,x in res: 
            fl=re.match(r'⟦(\w+)⟧',x); print('   [%d %s] %s%s'%(i,hd[:24],(fl.group(1)+': ') if fl else '',plain(x)[:w]))
    return res
if __name__=='__main__':
    a=sys.argv
    for r in (a[1].split(',')):
        for d in a[2].split(','):
            for h in a[3].split(','): G(r,d,next(x for x in HH if x.startswith(h)),a[4],int(a[5]) if len(a)>5 else 150)
