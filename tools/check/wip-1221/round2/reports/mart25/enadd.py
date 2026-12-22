# English for corrected or supplied lines: (Latin line as it now stands [or its beginning], English)
A=[
('Apud Ephesum natális sancti Joánnis','At Ephesus, the birthday of Saint John, Apostle and Evangelist, who, after the writing of the Gospel, after his banishment into exile and the divine Apocalypse, remaining until the time of the Emperor Trajan, founded and ruled the Churches of all Asia, and at last, worn out with old age, died in the sixty-eighth year after the passion of the Lord, and was buried near the same city.'),
('Octáva sancti Stéphani','The Octave of Saint Stephen, the first Martyr.'),
('Octáva sancti Joánnis, Apó','The Octave of Saint John, Apostle and Evangelist.'),
('Octáva sanctórum Innocéntium','The Octave of the Holy Innocents.'),
('Octáva Epiphaníæ','The Octave of the Epiphany.'),
('Sancti Pauli, primi Eremítæ','Saint Paul, the first Hermit, Confessor, who on the fourth day before the Ides of January was borne up among the companies of the blessed.'),
('Octáva sancti Joánnis Baptístæ','The Octave of Saint John the Baptist.'),
('Octáva sanctórum Apostolórum Petri','The Octave of the holy Apostles Peter and Paul.'),
('Octáva sancti Patris nostri Domínici','The Octave of our holy Father Dominic.'),
('Octáva sancti Lauréntii Mártyris','The Octave of Saint Lawrence, Martyr.'),
('Octáva sancti Augustíni Epíscopi','The Octave of Saint Augustine, Bishop.'),
('Octáva Nativitátis beatíssimæ','The Octave of the Nativity of the most blessed Virgin Mary, the Mother of God.'),
('Octáva ómnium Sanctórum','The Octave of All Saints.'),
('Octáva immaculátæ','The Octave of the Immaculate Conception of the blessed Virgin Mary.'),
('Commemorátio sancti Patris nostri Domínici in Suriáno','The Commemoration of our holy Father Dominic at Soriano.'),
('Ferráriæ beátæ Lucíæ de Nárnia','At Ferrara, blessed Lucy of Narni, Virgin, of the Order of our holy Father Dominic, whose incorrupt body is honoured at Ferrara with the highest veneration. She died on the seventeenth day before the Kalends of December; but her feast is kept today.'),
]
# English that existed for the line before the correction and is carried over; (entry, beginning of the line, [(old, new)] where the sense changed)
CARRY={'01-30':[('Philippian','Philappian')],'04-08':[('to the lions','to panders')],'06-30':[('At Sajanega','At Salanigo')],'09-22':[('at Agaunum','at the place Agaunum')]}
import json,re,difflib,sys
exec(open('/tmp/claude-0/s/397270239298/scratchpad/en.py').read().split("miss0=")[0])
def run():
    out={}; left=[]
    for k in N:
        old=[q.strip() for p in O[k]['paras'] for q in re.split(r'(⟪.*?⟫)',p) if q.strip()]
        for p in N[k]['paras']:
            for q in re.split(r'(⟪.*?⟫)',p):
                q=q.strip()
                if not q or q.startswith('⟪') or 't|'+key(q) in E: continue
                en=next((e for a,e in A if q.startswith(a)),None); src='AI translation'
                if not en:
                    m=max(old,key=lambda o:difflib.SequenceMatcher(None,key(o).split(),key(q).split(),autojunk=False).ratio()); e=E.get('t|'+key(m))
                    if e and difflib.SequenceMatcher(None,key(m).split(),key(q).split(),autojunk=False).ratio()>.8:
                        en=e['en']; src=e.get('src','AI translation')
                        for a,b in CARRY.get(k,[]):
                            if a in en: en=en.replace(a,b)
                if not en: left.append((k,q)); continue
                out['t|'+key(q)]={'batch':'mart25','en':en,'first':'','kind':'AI','la':q,'n':1,'src':src}
    return out,left
if __name__=='__main__':
    out,left=run(); json.dump(out,open('/tmp/qc/out/mart25/en_add.json','w'),ensure_ascii=False,indent=1); print(len(out),'English lines added/carried;',len(left),'still without')
    f='/tmp/wt-mart/tools/office/b24/en24.json'; import subprocess
    raw=subprocess.run(['git','-C','/tmp/wt-mart','show','HEAD:tools/office/b24/en24.json'],capture_output=True,text=True).stdout; d=json.loads(raw); d['lines'].update(out)
    same=[json.dumps(json.loads(raw),ensure_ascii=False,indent=1)+e==raw for e in ('','\n')]; print('format kept',same)
    open(f,'w').write(json.dumps(d,ensure_ascii=False,indent=1)+('\n' if same[1] else ''))
    open('/tmp/qc/out/mart25/en_missing.txt','w').write('\n'.join('%s\t%s'%x for x in left)+'\n')
