import json,glob,re,unicodedata,sys

W='/tmp/wt-push2/'
def load(o):
    ps={}
    for f in glob.glob(W+f'data/{o}/psalter/[0-9][0-9].json'): ps.update(json.load(open(f)))
    return ps
def na(s): return re.sub(r'[^a-z ]','',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('j','i')) if not unicodedata.combining(c)))
