exec(open('/tmp/f54/crops.py').read())
import json
D=json.load(open('/tmp/wt-f54/tools/office/mart25/mart1925.json'))
J={'01-03':'laudibus exstat','01-30':'recolitur','02-12':'fastis','03-04':'numerum retulit','04-10':'translatum','05-22':'venusti','06-18':'declaratus','06-21':'clarissimi','08-02':'pridie hujus|prídie','08-21':'idibus decembr','08-26':'recensetur','08-28':'viviani'}
def pages(k,rx):
    for pg in sorted({p[0] for p in D[k]['pages']}):
        L=json.load(open('/tmp/m25/vision_martyrologium_1925/p%04d.json'%pg))
        if any(re.search(rx,na(x['text'])) for x in L): return pg
    return None
its=[(pages(k,r),r,k,1.0,3.6) for k,r in J.items()]; print(its)
run([i for i in its if i[0]],'/tmp/f54/ms1.png')
J={'09-01':'sentiani|solverat','09-07':'pompejopoli|pompejo','09-19':'conspicitur','10-04':'assisii','10-16':'bercharii','11-11':'merueri|cotyæi|cotyaei','11-21':'in templo','12-06':'et minis','10-12':'lauretina','01-16':'obsignavit','01-19':'cornelia','02-14':'flaminia','12-28':'bethlehem judae|bethlehem jud'}
its=[(pages(k,r),r,k,1.0,3.6) for k,r in J.items()]; print(its)
run([i for i in its if i[0]],'/tmp/f54/ms2.png')
