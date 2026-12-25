"""headings without their text, in every Hour of both Offices"""
import json,re,glob,collections,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..")
for base in ('office','office1909'):
    W=R+'/data/%s/'%base; C=json.load(open(W+'common.json')); C=C.get('b',C); P={}
    c=collections.defaultdict(list)
    for f in sorted(glob.glob(W+'20??/*.json')):
        D=json.load(open(f)); g=lambda i:D['b'].get(i) or C.get(i) or ''
        for h,_ in D['h'].items():
            for r in D["h"][h]:
                for lang in (0,1):
                    if len(r)<=lang or not r[lang]: continue
                    t=g(r[lang]); parts=re.split(r'(<h>[^<]*</h>)',t)
                    for i in range(1,len(parts),2):
                        hd=re.sub('</?h>','',parts[i]); b=re.sub(r'⟦\w*⟧','',parts[i+1]); b0=re.sub(r'<n>.*?</n>','',b).strip()
                        if hd in ('Hymnus','Hymn') and not (b0.count('<br>')>=2 or '§' in b0): c[(lang,hd,b0[:70].replace('\n',' / '))].append(f[-15:-5]+h[:4])
                        elif not b.strip(): c[(lang,hd,'EMPTY')].append(f[-15:-5]+h[:4])
                        elif not b0 and not lang: c[(lang,hd,'only rubric: '+re.sub(r'<[^>]*>','',b).strip()[:110].replace('\n',' / '))].append(f[-15:-5]+h[:4])
    print('=====',base)
    for k,v in sorted(c.items(),key=lambda x:(x[0][0],-len(x[1]))): print(len(v),v[:4],k)
