exec(open('zo.py').read().split("W=max(i.width")[0])
W=1100
row=[];out=[];x=0
ims=[i.resize((int(i.width*300/i.height),300)) for i in ims]
rows=[[]];w=0
for i in ims:
    if w+i.width>W and rows[-1]: rows.append([]);w=0
    rows[-1].append(i);w+=i.width+10
o=Image.new('RGB',(max(W,max(sum(i.width+10 for i in r) for r in rows)),310*len(rows)),'white')
for k,r in enumerate(rows):
    x=0
    for i in r: o.paste(i,(x,310*k)); x+=i.width+10
o.save('tmp/z.png'); print(o.size)
