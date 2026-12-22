import sys,re
# v.py RITE DATE HOURS [all]  compact view: headings, notes, and first 70 chars of others
rite,date,hs=sys.argv[1:4]; allx=len(sys.argv)>4
for h0 in hs.split(','):
    print('######',rite,date,h0)
    for l in open('d%s.tsv'%rite,encoding='utf-8'):
        if not l.startswith(date): continue
        d,h,i,j,f,x,en=l.rstrip('\n').split('\t')
        if h!=h0: continue
        t=re.sub(r'</?[rn]>|<br>','',x)
        n='⟨' in x
        if not t: continue
        print('%2s.%-2s %-4s %s'%(i,j,'['+f+']' if f else '',('** ' if n else '   ')+t[:230 if n or allx else 75]))
