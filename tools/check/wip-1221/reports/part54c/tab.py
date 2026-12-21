import sys,re,glob
# per day: hour psalms, prime versicle, RB alleluia, hymn last strophe
def load(d):
    r={}
    for l in open('g/%s.txt'%d):
        if l.startswith('TITLE'): r['t']=l[6:].strip(); continue
        h,x=l[0],l[2:].rstrip('\n'); r.setdefault(h,[]).append(x)
    return r
def secs(L):
    out=[];cur=['',[]]
    for x in L:
        if x.startswith('## '): out.append(cur); cur=[x[3:],[]]
        else: cur[1].append(x)
    out.append(cur); return out[1:]
def hour(r,h):
    o={}
    for s,b in secs(r.get(h,[])):
        if s in o: s=s+"'"
        o[s]=b
    return o
if __name__=='__main__':
    import datetime
    a,b=sys.argv[1:3]
    d=datetime.date.fromisoformat(a)
    while str(d)<=b:
        r=load(str(d)); print('==',d,d.strftime('%a'),r['t'])
        for h in 'PTSNC':
            o=hour(r,h); ps=o.get('Psalmi',[])
            rb=o.get('Responsorium breve',[])
            print(' ',h,'|',' ; '.join(re.sub('Psalmus ','',x)[:40] for x in ps if not x.startswith('{')),'| RB',' / '.join(re.sub(r'^[℟℣]\. ','',x)[-45:] for x in rb[:1]+rb[2:3]+rb[-2:-1]),'| HY',' '.join(x.split('//')[-1][:70] for k in o if k.startswith('Hymnus') for x in o[k] if x.startswith('HYM')))
        d+=datetime.timedelta(1)
