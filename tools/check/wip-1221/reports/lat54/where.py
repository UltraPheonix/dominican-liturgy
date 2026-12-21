import json,glob,re,sys,collections
def where(needles):
    out=collections.defaultdict(list)
    for f in sorted(glob.glob('/tmp/wt-qc/data/office/20*/*.json')):
        d=json.load(open(f))
        if d.get('src')!='b24a': continue
        date=re.search(r'(\d{4})/(\d\d-\d\d)',f); date=date.group(1)+'-'+date.group(2)
        for hr,rows in d['h'].items():
            for r in rows:
                t=d['b'].get(r[0],'')
                for nd in needles:
                    if nd in t: out[nd].append((date,hr,r[0]))
    return out
if __name__=='__main__':
    nd=sys.argv[1:]
    for k,v in where(nd).items():
        print(k,len(v),sorted(set((a,b) for a,b,c in v))[:12])
