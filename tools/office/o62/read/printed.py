"""printed.py VOLUME RANGE …: which pieces (slots) the Proper of Saints prints for each day (printed62.json: mmdd -> [slots]): these are not taken from the Common."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slots, day
from day import fold
from ownlec import M
P = os.path.join(slots.HERE, '..', 'printed62.json'); J = json.load(open(P)) if os.path.exists(P) else {}
for n, pg, X in day.sections(sys.argv[1], sys.argv[2]):
    m = re.match(r'(?i)die (\S+) ([a-z]+)', fold(n))
    if not m: continue
    mo = next((v for k, v in M.items() if k[:4] == m[2][:4]), 0); d = re.sub(r'\D', '', m[1].replace('o', '0').replace('l', '1').replace('i', '1').replace('r', '1').replace('s', '5')); k = '%02d%02d' % (mo, int(d or 0))
    if k == '0139': k = '0129'
    S, no = slots.from_book(X); K = sorted({re.sub(r'\+', '', x) for x in S if not x.startswith('V1')} | {{'T': 'T.cap', 'S': 'S.cap', 'N': 'N.cap'}[y] for y in 'TSN' if any(x.startswith('[%s] chapter' % y) for x in no)}); J[k] = sorted(set(J.get(k, [])) | set(K)); print(k, pg, ' '.join(J[k]))
json.dump(J, open(P, 'w'), indent=0, sort_keys=True)
