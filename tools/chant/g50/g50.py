"""g50.py: the pages of the Graduale of 1950: printed number -> (volume, pdf page); lines of a page"""
import json,re,glob,collections
V='/tmp/lap/g50/vision_graduale_1950_%d/p%04d.json'
def J(v,p):
    try: return json.load(open(V%(v,p)))
    except Exception: return []
def nums():
    out={}; votes={1:collections.Counter(),2:collections.Counter()}; star={1:collections.Counter(),2:collections.Counter()}
    for v in (1,2):
        for p in range(1,422):
            L=sorted(J(v,p),key=lambda x:x['box'][1])[:5]
            for x in L:
                m=re.fullmatch(r'\W*(\d{1,3})(\*?)\W*',x['text'].strip())
                if m: (star if m[2] else votes)[v][int(m[1])-p]+=1; break
    return votes,star
if __name__=='__main__':
    a,b=nums(); print({v:c.most_common(6) for v,c in a.items()}); print({v:c.most_common(6) for v,c in b.items()})
