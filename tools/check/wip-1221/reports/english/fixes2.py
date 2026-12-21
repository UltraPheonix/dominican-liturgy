import json,glob,re,sys
W='/tmp/wt-qc/'
fx=json.load(open('fx_raw.json'))
en24=json.load(open(W+'tools/office/b24/en24.json'))['lines']
com=json.load(open(W+'data/office1909/common.json'))
orig={f:open(f).read() for f in sorted(glob.glob(W+'tools/office/b24/orig/20*/*.json'))}
WRONG={ # en_now prefix -> (is wrong?, en_right source)
}
def bareEn(s): return re.sub(r'^(Ant\.|℟\.|℣\.)\s*','',s).replace(' * ',' ').strip()
def srcs(e):
    b=bareEn(e); out=[]
    for k,v in en24.items():
        if bareEn(v['en'])==b: out.append({'file':'tools/office/b24/en24.json','key':k[:100],'kind':v.get('kind')})
    o=[f.replace(W,'')[-18:] for f,s in orig.items() if b[:40] in s]
    if o: out.append({'file':'tools/office/b24/orig/<year>/<MM-DD>.json (old Divinum Officium day build, English kept when the Latin was replaced)','days':o[:12],'n_days':len(o)})
    ck=[k for k,t in com.items() if isinstance(t,str) and b[:40] in t]
    if ck: out.append({'file':'data/office1909/common.json','keys':ck[:6]})
    return out
WRONGPFX=['Ant. The Master saith: My time','Ant. With desire I have desired','Ant. But thou, O Lord, knowest all','Ant. The Lord helpeth them','Ant. Busy like a bee','Ant. I have asked the Lord for three','Ant. Valerian found Cecilia praying in her chamber, and with her','Ant. Let us adore the','Ant. O Lord my King, give me','Ant. Let us tell again','Ant. God, for His great love','Ant. One of the two which','℟. Forgive the misdeeds','℣. and when they had opened','℟. He comes to save','℟. Alleluia.','℟. Whose I am not worthy.','℟. Avenge, * O Lord, our blood.']
out=[]
for f in fx:
    e=f['en_now']
    if not any(e.startswith(p) or e.replace(' * ',' ').startswith(p.replace(' * ',' ')) for p in WRONGPFX): continue
    right=None
    oth=f['other_english_on_file_for_this_exact_Latin']
    if oth:
        k,pl=next(iter(oth.items())); right={'text':k,'on_file_at':pl[0]}
    if f['la'].startswith('Ant. Veníte'):
        right={'text':'(no antiphon English on file; the English of the first verse of the same cell is "Come let us praise the Lord with joy: let us joyfully sing to God our saviour." - cell line 3, e.g. data/office/2027/01-17.json Matutinum Invitatory, id fb8d173c76)','on_file_at':None,'note':'null if the antiphon must be its own line'}
    out.append({'rite':f['rite'],'la':f['la'],'en_now':e,'en_right':right,'source_file':srcs(e),'places':f['places']})
json.dump(out,open('/tmp/qc/out/english/fixes.json','w'),ensure_ascii=False,indent=1)
print(len(out))
for o in out: print(o['rite'],o['la'][:40],'|',o['en_now'][:40],'| right:',(o['en_right'] or {}).get('text','None')[:40] if o['en_right'] else None,'| src:',[ (s['file'][-24:],s.get('n_days')) for s in o['source_file']])
