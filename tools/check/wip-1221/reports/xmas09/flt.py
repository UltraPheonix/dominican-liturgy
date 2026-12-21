import re,sys
L=open('match.txt').read().split('\n')
recs=[L[i:i+3] for i in range(0,len(L)-2,3)]
junk=re.compile(r"^(Ant|Cap|Benedictio|Amen|R|V|br|Rv|T|Oratio|Aña|Ana|Lectio|IN|K|X|Y|j|ij|iij|iv|v|vj|vij|viij|ix)( (Ant|Cap|R|V|br|T|j|ij|iij))* ≠ .{0,12}$|^∅ ≠ (T|R|V|X|Y|K|Rv|Aña|Ana|Oratio|Capitulum|Lectio|Amen|Glória|Alia|AD|IN)( .{0,40})?$")
mart=[];n=0
for a,b,c in recs:
    w=[x for x in c.strip().split('; ') if not x.startswith('acc:') and not junk.match(x)]
    if not w: continue
    is_m=('Prima' in a) and len(b)>100 and ('ætérnum' not in b)
    lab=a.split(' ')
    if float(lab[0])<0.55 or is_m: mart.append((a,b[:110],'; '.join(w)[:150])); continue
    n+=1; print(a,'|',b.strip()[:60],'|','; '.join(w)[:330])
print('---- low/other',len(mart),n)
if len(sys.argv)>1:
    for m in mart: print(m)
