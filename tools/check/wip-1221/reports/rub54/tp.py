from mat import *
o=defaultdict(list)
for d in dates():
    x=day(d)
    if x.src!='b24a': continue
    for h in HRS:
        for hd,ls in blocks(x,h):
            for f,l in ls:
                if l.startswith('<n>'): 
                    continue
                if re.search(r'T\.? ?P\.|Temp(ore|\.) Pasch|extra T|\bvel\b [A-Z]|ut supra|ut infra|\bpag\.|\bp\. ?\d|\betc\.?|respective|\bN\.|\(\*\)|¶|— ',re.sub('<r>℣\.</r>|<r>℟\.</r>','',l)): o[(h,hd if not hd.startswith('Lectio') else 'Lectio',re.search(r'.{0,60}(T\.? ?P\.|Temp(ore|\.) Pasch|extra T|\bvel\b [A-Z]|ut supra|ut infra|\bpag\.|\bp\. ?\d|\betc\.?|respective|\bN\.|\(\*\)|¶|— ).{0,30}',l).group(0))].append(str(d))
for k,v in o.items(): print(len(v),k,v[:20])
