import json,re
R=json.load(open('/home/claude/martb/days_raw.json'))
H=json.load(open('/home/claude/martb/hand_changes.json'))
OPS={ # change text -> (old regex, new)
 'Semiduplex':(r'Festum (?:totum )?Duplex','Festum Semiduplex'),
 "'totum' struck":(r'Festum totum Duplex','Festum Duplex'),
 "'Festum' struck":(r'Festum (?=Duplex)',''),
 "'Memoria' struck":(r'\s*Memoria\.?',''),
 "'Memoria' written":(r'Festum Duplex','Memoria'),
 "'Simplex' written above -> Festum Simplex":(r'Festum Duplex','Festum Simplex'),
 "'3 lectiones'":(r'Festum Simplex','Tres Lectiones'),
 "'Duplex' written below":(r'Festum Simplex','Festum Duplex'),
 "'tu' with a caret written over 'Festum' -> Festum totum":(r'Festum Duplex','Festum totum Duplex'),
 'erased between':(None,None),
}
days={}; log=[]
for k,v in sorted(R.items()):
    if k<'03-31': continue
    days[k]={'pages':'pdf '+', '.join(sorted({str(int(p[5:9])+42) for p in v['pages']},key=int)),'date_line':v['date_line'],
             'text':v['text'],'side_notes':v['side_notes'],'note':'','not_ok':[],'hand':[]}
KEEP={'Minh-Manh','Bérrio-Ochóa','Fo-cheu','Fo-chiénsis'}
for k,e in days.items():
    t=e['text'].replace('Dómini-disséminans','Dómini disséminans')
    e['text']=re.sub(r'\b(\w+)-(\w+)\b',lambda m:m.group(0) if m.group(0) in KEEP else m.group(1)+m.group(2),t)
def startclean(t):
    t=re.sub(r'^N (?=[A-Z][a-zéáíóú])','In ',t)
    t=re.sub(r'^I\s?N ','IN ',t)
    t=re.sub(r'^([A-Z])\s+(?=\1[A-ZÆ]{2,})','',t)
    J=re.compile(r'^(?:[A-Z]\s?[IVXLCivxlc]{1,7}\.?(?=\s)|V[Rr](?=\s)|[A-Z]\.(?=\s)|[A-Z](?=\s)|[ivxlcIVXLC]{1,7}\.?(?=[\s>])|\d+[,.·]?|[·.*|>,]|<su[pb]>[^<]*</su[pb]>>?|<su[pb]>[^<]*</su[pb]|E?x[ivxlc]+(?=\s)|Aix(?=\s)|[A-Z]<su[pb]>[^<]*</su[pb]>>?(?:\s*<sub>[^<]*</sub>)?)\s*')
    while True:
        m=J.match(t)
        if not m or not m.group(0).strip(): break
        nxt=t[m.end():]
        if re.match(r'^[A-Z]$',m.group(0).strip()) and re.match(r'^[A-ZÆ]{2,}',nxt) and not re.match(r'^[A-Z]\s+[A-Z]\s',t): break   # drop capital + small capitals
        t=nxt
    t=re.sub(r'^I N ','In ',t); t=re.sub(r'^R ROMÆ','ROMÆ',t); t=re.sub(r'^S ANDOMIRIÆ','SANDOMIRIÆ',t)
    return t
def capfix(t):
    t=startclean(t)
    t=re.sub(r'^([A-Z])\s+([A-ZÆŒ]{2,})',r'\1\2',t)
    m=re.match(r'^([A-ZÁÉÍÓÚÆŒ¹]{2,})(\W)',t)
    if m: t=m.group(1)[0]+m.group(1)[1:].lower()+t[len(m.group(1)):]
    return t
PRE={'12-30':('imperató-. Ex quibus','imperatóre. Ex quibus'),'12-31':('F avénnæ','Ravénnæ'),'12-29':(' * Epist. ad Episcopos Galliæ excodice Archivii Arelatensis Romæ edit.',''),'12-15':('EuxíNatalis dies est Kalendis Augusti. num','Euxínum'),'05-22':('festum tertio Idus Maii antea celebr. APUD','APUD'),'09-27':('Da30. miáni','Damiáni'),
     '11-13':('sancti Thomas e quinetis in schol. catholices COMPLUTI','COMPLUTI'),'09-11':('R<sup>OMÆ</sup> via','ROMÆ via'),'09-12':('I<sup>N</sup> Bithynia','IN Bithynia')}
for k,(a,b) in PRE.items():
    if a in days[k]['text']: days[k]['text']=days[k]['text'].replace(a,b,1)
    else: print('PRE miss',k)
days['12-29']['side_notes'].append('* Epist. ad Episcopos Galliæ ex 5. codice Archivii Arelatensis Romæ edit. (printed footnote)')
days['12-15']['side_notes'].append('Natalis dies est Kalendis Augusti. (printed side-note)')
days['05-22']['side_notes'].append('* Ejus festum tertio Idus Maii antea celebr. (printed side-note; the start was lost in the reading: check)')
days['11-13']['note']=(days['11-13']['note']+' ').strip()+' Handwriting at the top of the page in this copy: \'sancti Thomæ Aquinatis in scholas catholicas\' (not applied: no mark shows where it belongs).'
def margfix(t):
    t=re.sub(r'([a-zæœéáíóú])(?:\s?(?:[Dd]ie|De|DE))?\s?\d{1,2}½?\.?(?:\s[A-Z])?\s([a-zæœéáíóú])',r'\1\2',t)
    t=re.sub(r'\s[Dd]ie\s\d{1,2}\.(?=\s[a-zæœéáíóúA-Z])','',t)
    t=re.sub(r'\s(?:De|DE)\s\d{1,2}\.(?=\s[A-Z])','',t)
    t=re.sub(r'\s*MARTYROLOG\. PRÆD\.\s*\d*\s*',' ',t)
    t=re.sub(r'^(?:Diu\. 41\. |Gxvi> )','',t)
    return t
for k,e in days.items(): e['text']=margfix(e['text'])
if '3. Antea lend. urilis ebr.' in days['04-01']['text']:
    days['04-01']['text']=days['04-01']['text'].replace(' 3. Antea lend. urilis ebr.',''); days['04-01']['side_notes'].append('3. Antea Kalend. Aprilis celebr. (side-note, partly cut on the scan)')
for k,e in days.items(): e['text']=capfix(e['text'])
MANUAL={'05-08':('delátum · ibi','delátum : ibi'),'12-02':('Epíscopi · Dorcestriénsis','Epíscopi Dorcestriénsis'),'04-01':('Ctava ','Octava '),'09-01':('Estum ','Festum '),'12-25':('Nno a creatióne','Anno a creatióne'),'12-01':('Ahum Prophétæ','Nahum Prophétæ'),'10-17':('Octav anc udovíci Bertrándi Simplex.','Octava sancti Ludovíci Bertrándi. Simplex.'),
        '09-11':('R<sup>OMÆ</sup> via','Romæ via'),'09-12':('I<sup>N</sup> Bithynia','In Bithynia'),'04-17':('P¹s¹s in','Pisis in')}
for k,(a,b) in MANUAL.items():
    if a in days[k]['text']: days[k]['text']=days[k]['text'].replace(a,b,1)
    else: print('MANUAL miss',k,days[k]['text'][:50])
SPECIAL={'05-25':('úptum. Memoria. Romæ','úptum. Romæ'),'07-12':('umbrósæ. Festum Duplex. Medioláni','umbrósæ. Duplex. Medioláni'),
         '10-19':('miráculis. Festum Simplex, Romæ','miráculis. Festum Duplex. Romæ')}
FIXDAY={232:'10-19'}
for h in H:
    if h['n'] in FIXDAY: h['day']=FIXDAY[h['n']]
for h in H:
    if h['status']=='none' or h['day'] not in days: continue
    if 'second copy' in h['change']: continue
    e=days[h['day']]
    if h['status']=='unclear':
        if h['n'] in (41,291): continue      # 05-17, 12-16: marks, probably nothing
        e['not_ok'].append('hand change at the rank not clear on the scan: '+h['change']); continue
    op=next((o for key,o in OPS.items() if key in h['change']),None)
    if op is None: log.append(('noop',h['day'],h['change'])); continue
    if op[0] is None: e['hand'].append(h['change']); continue
    if h['day'] in SPECIAL:
        a,b=SPECIAL[h['day']]; assert a in e['text'],(h['day'],a); e['text']=e['text'].replace(a,b); e['hand'].append(h['change']); continue
    n=len(re.findall(op[0],e['text']))
    if n==1:
        e['text']=re.sub(op[0],op[1],e['text']); e['text']=re.sub(r'\s+([.:;,])',r'\1',e['text']).replace('  ',' '); e['hand'].append(h['change'])
    else: log.append((n,h['day'],h['change'])); e['not_ok'].append('hand change not applied (%d matches): %s'%(n,h['change']))
days['03-31']['not_ok'].append('the reading of this page is garbled at the start (drop capital, a side-note mixed in, words cut): eye pass needed')
for k,e in days.items():
    if e['hand']: e['note']='In this copy, by hand: '+'; '.join(e['hand'])+' (applied, decision 3).'
    del e['hand']
t25=days['12-25']['text'].replace('Anastásiæ!','Anastásiæ.').replace('vírginis!','vírginis.')
t25=re.sub(r'\s*hic altiori voce, sed in eodem tono lectionis dicitur\s*:\s*',' ⟪r⟫hic altiori voce, sed in eodem tono lectionis dicitur :⟪/r⟫ ',t25)
t25=re.sub(r'\s*Prosternant se fratres, et facto signo a Prælato, surgant\.\s*',' ⟪r⟫Prosternant se fratres, et facto signo a Prælato, surgant.⟪/r⟫ ',t25)
days['12-25']['text']=t25; days['12-25']['note']=(days['12-25']['note']+' The rubrics hic altiori voce... and Prosternant se fratres... are printed in the text; a hand stroke after Anastásiæ and after vírginis (the stop is read).').strip()
days['12-29']['text']=re.sub(r'\s*\* Epist\. ad Episcopos Galliæ ex\s?(?:5\. )?codice Archivii Arelatensis Romæ edit\.','',days['12-29']['text'])
days['07-24']['text']=re.sub(r'\s*\*Ejus natalis fuit pridie idus Julii\.\*','',days['07-24']['text']); days['07-24']['side_notes'].append('* Ejus natalis fuit pridie idus Julii. (printed side-note)')
days['12-31']['text']=re.sub(r'\s*Et álibi\s*:.*$','',days['12-31']['text'])
for k,e in days.items():
    t=re.sub(r'\s*([:;])\s*',r' \1 ',e['text']); t=re.sub(r'\s+([,.])',r'\1',t); e['text']=re.sub(r'\s+',' ',t).strip()
json.dump({'days':days},open('/home/claude/martb/mart1890_c.json','w'),ensure_ascii=False,indent=1)
print(len(days)); [print(l) for l in log]
print(sum(1 for e in days.values() if e['not_ok']),'days with not_ok')
