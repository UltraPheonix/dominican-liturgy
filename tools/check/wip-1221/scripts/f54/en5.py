import json,subprocess,re,unicodedata
p='/tmp/wt-f54/tools/office/b24/en24.json'; raw=open(p,encoding='utf-8').read(); E=json.loads(raw); L=E['lines']
def key(x): return re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', ''.join(c for c in unicodedata.normalize('NFD', x.lower().replace('æ', 'ae').replace('ǽ', 'ae').replace('œ', 'oe').replace('j', 'i')) if not unicodedata.combining(c)))).strip()
la='In illo témpore: Defúncto Heróde, ecce Angelus Dómini appáruit in somnis Joseph in Ægýpto, dicens. Surge, et áccipe púerum, et matrem ejus: et vade in terram Israël. Defúncti sunt enim: qui quærébant ánimam púeri. Tu autem Dómine miserére nostri.'
L['t|'+key(la)]={'batch':'xmas54','en':'At that time: When Herod was dead, behold an Angel of the Lord appeared in sleep to Joseph in Egypt, saying: Arise, and take the Child and his Mother, and go into the land of Israel. For they are dead that sought the life of the Child. But thou, O Lord, have mercy upon us.','first':'2027-01-05','kind':'published','la':la,'n':1,'src':'Douay-Rheims, Matt. 2, 19-20, as at Matins of this day'}
open(p,'w',encoding='utf-8').write(json.dumps(E,ensure_ascii=False,indent=1))
print([ (k,v['en']) for k,v in L.items() if k.startswith('r|secundum matth')])
