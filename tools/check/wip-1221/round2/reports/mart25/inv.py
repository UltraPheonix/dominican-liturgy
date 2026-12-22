import collections,re
cnt=collections.defaultdict(lambda:collections.defaultdict(set)); eng={}
for rite in('1954','1909'):
    for l in open('d%s.tsv'%rite,encoding='utf-8'):
        d,h,i,j,f,x,en=l.rstrip('\n').split('\t')
        if '⟨' in x:
            m=re.search(r'⟨(\w+)⟩',x); cnt[(m.group(1),f,x)][(rite,h)].add(d); eng.setdefault((f,x),set()).add(en)
for k in sorted(cnt,key=lambda k:(int(re.match(r'\d+',k[0]).group()),k)):
    print(k[0],'['+k[1]+']',re.sub('<[^>]+>','',k[2]))
    print('    ','; '.join('%s %s:%d'%(r,h[:4],len(s)) for (r,h),s in sorted(cnt[k].items())))
    es=eng[(k[1],k[2])]
    print('     EN',len(es),re.sub('<[^>]+>','',' || '.join(es)))
