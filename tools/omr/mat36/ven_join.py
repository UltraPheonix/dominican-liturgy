import json,re
from collections import Counter
SEC=['Veníte','Quóniam Deus','Quóniam ipsíus','Hódie','Quadragínta','Glória']
def join(n):
    g=''; clef=None
    for x in json.load(open('/tmp/omr36/V_%s.json'%n)):
        if 'err' in x: print('ERR',n,x['at'],x['err']); continue
        if x['clef']!='(?)': clef=clef or x['clef']
        if x['clef'] not in('(?)',clef): print('clef',n,x['at'],x['clef'])
        g+=(' ' if x['first'] and g else '')+x['g']
    t=re.sub(r' \([,;:]+\)(?= ?\([,;:])','',g)
    v=re.split(r'(?<=\)) (?:\(::?\) |\(;\) )?(?=(?:Quó\(|Hó\(|Qua\(|Gló\())',g)
    return clef,v
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]:
        c,v=join(n); print('=====',n,c,len(v))
        for x in v: print(x,'\n')
