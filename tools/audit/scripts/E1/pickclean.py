import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import clean
R = json.load(open('/tmp/E1/picked.json'))
OCRONLY = ['ChristusRex|pc', 'S0120|or', 'S0211|pc', 'G420|pc', 'S0810|pc', 'S0325|se', 'S1126b|se', 'S0410b|or', 'Octava S. Laurentii|pc', 'd38|se', 'bvmAdv|se', 'Pasc0m|or', 'Quad4t|or']
SEL = [k for k, r in R.items() if r.get('en') and (not r['real'] or any(k.endswith(x) for x in OCRONLY))]
def c2(t):
    t = t.replace('“', '').replace('”', '').replace('’', "'").replace('é', 'e').replace("be'to", 'be to').replace('our,hearts', 'our hearts')
    t = re.sub(r'(?<=[a-z]),\.(?=\s)', ',', t); t = re.sub(r'(?<=[a-z])[.,](?=[a-z])', ' ', t)
    t = re.sub(r'\b(that|her|of|by|O|blessed)[.:](?= )', r'\1', t); t = t.replace('blessed: martyrs', 'blessed martyrs').replace('Blessed Vitgin', 'Blessed Virgin')
    t = t.replace('allure-ments', 'allurements').replace('and and', 'and').replace('selfdenial', 'self-denial').replace('our: propitiation', 'our propitiation')
    t = re.sub(r'\s+([,;:.])', r'\1', t); t = re.sub(r'\s+', ' ', t)
    return clean(t)
out = {k: c2(R[k]['en']) for k in SEL}
json.dump(out, open('/tmp/E1/picked_clean.json', 'w'), ensure_ascii=False, indent=0)
for k, t in out.items(): print(k.split('|', 1)[1][:30], R[k]['p'], '|', t)
