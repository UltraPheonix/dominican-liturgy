import json,glob,re,unicodedata,collections,sys
M=json.load(open('data/chant/office.json'))
def K(s): return re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)).replace('æ','ae').replace('œ','oe').replace('j','i'))
def plain(l): return re.sub(r'<[^>]+>','',re.sub(r'^⟦\w*⟧','',l)).replace('*','*')
for rite in ('office','office1909'):
    C=json.load(open('data/%s/common.json'%rite)); have=collections.Counter(); miss=collections.Counter(); ex={}
    for f in glob.glob('data/%s/202*/*.json'%rite):
        d=json.load(open(f)); B=d.get('b',{})
        for h,rows in d['h'].items():
            for r in rows:
                t=B.get(r[0]) or C.get(r[0]) or ''
                L=[re.sub(r'^⟦\w*⟧','',x) for x in t.split('\n')]
                head=L[0] if L else ''
                for i,l in enumerate(L):
                    k=None
                    if l.startswith('<r>Ant.</r>'):
                        k=('iv' if 'Invitatorium' in head else '')+K(plain(l)[5:]); typ='invitatory' if 'Invitatorium' in head else 'antiphon'
                        if 'Invitatorium' in head and any(x.startswith('<r>Ant.') for x in L[:i]): continue
                    elif l.startswith('<r>℟.br.</r>'): k='rb'+K(plain(l)[5:]); typ='short resp'
                    elif l.startswith('<r>℟.</r>') and ' * ' in l and 'Responsorium' in head and 'breve' not in head: k='re'+K(plain(l)[2:].split('*')[0]); typ='responsory'
                    elif re.search(r'Hymnus', head) and l.strip() and not re.match(r'<(?!c>)',l) and not any(x.strip() and not re.match(r'<(?!c>)',x) for x in L[1:i]): k='hy'+K(plain(l.split('<br>')[0])); typ='hymn'
                    if not k or len(k)<6: continue
                    ok = k in M or any(x.startswith(k) for x in ()) 
                    (have if ok else miss)[(typ,k)]+=1; ex.setdefault((typ,k),f[-15:-5]+' '+h)
    print('==',rite)
    for typ in ('antiphon','invitatory','hymn','responsory','short resp'):
        hv=sum(1 for t,k in have if t==typ); ms=sum(1 for t,k in miss if t==typ)
        print('  %-11s distinct with notes %4d, without %4d (places without: %d)'%(typ,hv,ms,sum(v for (t,k),v in miss.items() if t==typ)))
    json.dump({'%s|%s'%k:ex[k] for k in miss},open('/tmp/p9/miss_%s.json'%rite,'w'),ensure_ascii=False,indent=0)
