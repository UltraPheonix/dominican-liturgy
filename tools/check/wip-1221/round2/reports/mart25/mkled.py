import re,glob
pages={}; order=[]
for f in ('p1c1a6','p1c1a7','p1c1a8','p1c1a9','p1c1a10','p2c2a1','p2c2a3','p2c2a4','p3c1a1'):
    for m in re.finditer(r'^\[(\S+) \| (\S+)\]',open('/tmp/wt-qc/tools/caer/text/%s.txt'%f,encoding='utf-8').read(),re.M): pages[m.group(1)]=(m.group(2),f); order.append(m.group(1))
V={'OK':'ok','W':'WRONG','M':'missing-note','N':'not-in-the-Office','R':'none-in-range','D9':'breviary-differs','D54':'breviary-differs','D54x':'breviary-differs','T':'not-checked','G':'not-checked','K':'WRONG','W9':'WRONG','W54t':'WRONG'}
D={}
for g in sorted(glob.glob('led/*.txt')):
    for l in open(g,encoding='utf-8'):
        a=l.rstrip('\n').split('|')
        if len(a)<3: print('BAD',l); continue
        while len(a)<4: a.append('')
        n,w,v,e=a[0],a[1],a[2],'|'.join(a[3:])
        if n in D: print('DUP',n)
        if v=='T': e='a rule about what is said: each Breviary governs; days tested by the rubric checkers (rub09, rub54, part*)'+('; '+e if e else '')
        if v=='G': e='Little Office: '+e
        if v=='D54' and not e.startswith('1909'): e='1954 only: '+e
        D[n]=(w,V[v],e.replace('ℌ','head'))
miss=[n for n in order if n not in D]; extra=[n for n in D if n not in order]
print('missing',miss,'extra',extra,len(order))
import collections
C=collections.Counter()
with open('/tmp/qc/out/caerA/ledger.tsv','w',encoding='utf-8') as F:
    F.write('number\tpage\tarticle\twhat it orders\tverdict\tdates and evidence\n')
    for n in order:
        w,v,e=D[n]; C[v]+=1; F.write('\t'.join([n,pages[n][0],pages[n][1],w,v,e])+'\n')
print(C)
