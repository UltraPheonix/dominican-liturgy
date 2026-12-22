import sys,re
# ql.py RITE REGEX(on text) [hour] -> dates
rite,rx=sys.argv[1],re.compile(sys.argv[2]); hr=sys.argv[3] if len(sys.argv)>3 else None; full='-f' in sys.argv
T=dict(l.rstrip('\n').split('\t')[:2] for l in open('t%s.tsv'%rite)); seen={}
for l in open('d%s.tsv'%rite):
    d,h,i,j,f,x,en=l.rstrip('\n').split('\t')
    if hr and hr!='-f' and not h.startswith(hr): continue
    if rx.search(x): seen.setdefault(d,[]).append((h[:4],i+'.'+j,x[:150]))
for d,v in seen.items(): print(d,T[d][:90],'|',v if full else ','.join(sorted(set(a for a,_,_ in v))))
