import re,os,json
SRC='/tmp/mf/final'
pages=sorted(f[:-4] for f in os.listdir(SRC) if 'mart-0121L'<=f<'mart-0147L')
MONTHS='Januarius|Februarius|Martius|Aprilis|Maius|Junius|Julius|Augustus|September|October|November|December'
stream=[]  # (text, page)
for p in pages:
    for l in open(f'{SRC}/{p}.txt',encoding='utf-8').read().split('\n'):
        s=l.strip()
        if not s or re.fullmatch(r'[\d\s]+',s) or re.fullmatch(r'(\d+\s+)*(LECTIONES EVANGELIORUM|Lectiones Evangeliorum|DE TEMPORE\.?|DE SANCTIS\.?|DE COMMUNI\.?|MARTYROLOG\. PRÆD\.)(\s+\d+)*',s): continue
        m=re.fullmatch(r'(?:\d+\s+)?('+MONTHS+r')\.?(?:\s+\d+)?',s)
        if m: s='⟪MONTH '+m.group(1)+'⟫'
        stream.append((s,p))
T=''; pos=[]
for s,p in stream:
    if T.endswith('-'): T=T[:-1]
    elif T: T+=' '
    pos.append((len(T),p)); T+=s
def page_at(i):
    pg=pos[0][1]
    for a,p in pos:
        if a<=i: pg=p
        else: break
    return pg
items=[]; i=0; month=None; section='tempore'
pat=re.compile(r'(Secúndum (?:Matthæum|Marcum|Lucam|Joánnem)\.|Evang(?:elium)?\.|⟪MONTH (\w+)⟫|IN COMMUNI|EVANGELIA DE COMMUNI|Seq[uv]itur in Regula|INCIPIT REGULA)')
last=0
while True:
    m=pat.search(T,i)
    if not m: break
    tok=m.group(1)
    if tok.startswith('⟪'): month=m.group(2); section='sanctis'; i=last=m.end(); continue
    if 'COMMUNI' in tok: section='communi'; i=m.end(); continue
    if 'Regula' in tok or 'REGULA' in tok: items.append({'section':'regula','start':m.start()}); break
    title=T[last:m.start()].strip(' .;,')
    if tok.startswith('Secúndum'):
        e=re.search(r'Tu autem(?: Dómine\s*;?\s*miserére nostri\.?)?(?:\s*R[Y]?\.\s*Deo grátias\.)?\.?',T[m.end():])
        end=m.end()+(e.end() if e else 0)
        body=T[m.end():m.end()+(e.start() if e else 0)].strip()
        items.append({'section':section,'month':month,'title':title,'evangelist':tok[9:-1],'gospel':body,'page':page_at(m.start())})
    else:
        e=re.search(r'pag\.\s*\d+\.|(?:sicut|ut) in die\.|ut in Dominica sequenti\.|(?:ut in|in) [^.]*?(?:B\. M\. V|Paschæ|Domini|Communi)\.',T[m.end():m.end()+220])
        end=m.end()+(e.end() if e else 0)
        items.append({'section':section,'month':month,'title':title,'ref':T[m.start():end].strip(),'page':page_at(m.start())})
    i=last=end
json.dump(items,open('/home/claude/martb/pretiosa_gospels.json','w'),ensure_ascii=False,indent=1)
import collections
print(len(items), collections.Counter(i['section'] for i in items))
bad=[x for x in items if len(x.get('title',''))>140 or len(x.get('title',''))<4 or (x.get('gospel') is not None and not 20<len(x['gospel'])<1500)]
print('suspicious',len(bad))
for x in bad[:12]: print('  ',x['page'],'|',x.get('title','')[:120],'|',(x.get('gospel') or x.get('ref',''))[:60])
