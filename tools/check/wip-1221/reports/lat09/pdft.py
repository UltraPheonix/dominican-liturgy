import pymupdf,glob,json
out={}
for v,k in((1,'prior'),(2,'posterior')):
    f=glob.glob('/mnt/user-data/uploads/black-and-white version/*%s*'%k)[0]
    p=pymupdf.open(f);out[v]=[pg.get_text() for pg in p]
json.dump(out,open('pdftext.json','w'),ensure_ascii=False)
print([len(out[v]) for v in out],sum(len(t) for t in out[1]))
