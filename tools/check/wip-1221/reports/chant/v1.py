import os,re,json,collections,glob
R='/tmp/wt-qc'
out=collections.defaultdict(list)
def chk(path):
    g=open(path,encoding='utf-8').read(); rel=os.path.relpath(path,R)
    hdr=''; body=g
    if '%%' in g: hdr,body=g.split('%%',1)
    else:
        if re.match(r'\s*[a-z-]+:',g): out['noseparator'].append(rel)
    if hdr and not re.search(r'^name:',hdr,re.M): out['no name header'].append(rel)
    if hdr:
        if not re.search(r'^(book|source|office-part)',hdr,re.M) : out['no source/book header'].append(rel)
    b=re.sub(r'%[^\n]*','',body)
    if not b.strip(): out['empty'].append(rel); return
    if b.count('(')!=b.count(')'): out['unbalanced parens'].append(rel)
    for a,c in (('[',']'),('{','}'),('<','>')):
        if b.count(a)!=b.count(c): out['unbalanced '+a+c].append(rel)
    if not re.search(r'\((?:[a-m]?\d?|[a-z]*)?c[1-4]\)|\(f[1-4]\)|\(c[1-4]\)|\(cb[1-4]\)',b): out['no clef'].append(rel)
    if re.search(r'\[(flex|med|ant)[^\]]*\]|flex\]|\[flex',b,re.I): out['[flex] mark'].append(rel)
    if re.search(r'\(\)',b): out['empty notes ()'].append(rel)
    t=b.rstrip()
    if not re.search(r'\((?:[^()]*?)(?:::|:::)\s*[^()]*\)\s*(?:<[^>]*>\s*)*$|::\s*\)\s*$|\(::[^)]*\)\s*$|\(Z\)\s*$|\(::\)',t[-60:]): out['no final double bar'].append(rel)
    # text outside parens with odd characters
    txt=re.sub(r'\([^)]*\)','',b); txt=re.sub(r'<[^>]*>','',txt)
    if re.search(r'[|_^@#$~=\\]|\d',txt.replace('\n',' ')): out['odd chars in text'].append((rel,re.findall(r'.{0,12}[|_^@#$~=\\\d].{0,12}',txt.replace('\n',' '))[:2]))
    # syllable with no letters before note group
    if re.search(r'\)\s*\(',b) and False: pass
    # note group with letters outside range / illegal chars
    for m in re.finditer(r'\(([^)]*)\)',b):
        s=m.group(1)
        if re.search(r'[^a-zA-Z0-9_.;:,\'\-!/~<>\[\]{}\s@*+^`\\ ()$%]',s): out['odd char in notes'].append((rel,s)); break
    # missing spaces: two letters-word syllables lacking space?  lowercase after ')' directly then ' ' absent between words: heuristic: token '(...)X' where previous syllable ends with punctuation
    if re.search(r'[.;:?!]\([a-z]+\)[A-Za-zÁ-ž]',b): out['punct then text no space'].append(rel)
    if re.search(r'\) *\) ',b): pass
    if '\ufffd' in g: out['replacement char'].append(rel)
    if re.search(r'[Oo0]CR|\bTODO\b|\?\?',g): out['OCR/TODO mark'].append(rel)
    if '\t' in body: pass
for d in ('data/chant/op','gabc'):
    for f in sorted(glob.glob(os.path.join(R,d,'**','*.gabc'),recursive=True)): chk(f)
for k,v in out.items(): print(k,len(v),[x if isinstance(x,str) else x for x in v[:6]])
json.dump(out,open('/tmp/qc/out/chant/v1.json','w'),ensure_ascii=False,indent=0)
