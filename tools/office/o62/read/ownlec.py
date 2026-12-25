"""ownlec.py: which days of the Proper of Saints have a first lesson and responsories of their own printed (ownlec62.json: mmdd -> the slots of Matins printed there). The ordinary Office of the others takes lessons i, ii of the week (nn. 205, 218)."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slots, day
from day import fold
M = {'ianuarii': 1, 'februarii': 2, 'martii': 3, 'aprilis': 4, 'maii': 5, 'iunii': 6, 'iulii': 7, 'augusti': 8, 'septembris': 9, 'octobris': 10, 'novembris': 11, 'decembris': 12}; out = {}
if __name__ == '__main__':
    for vol, rng in (('prior', '444-580'), ('altera', sys.argv[1] if len(sys.argv) > 1 else '299-514')):
        last = 0
        for n, pg, P in day.sections(vol, rng):
            m = re.match(r'(?i)die (\S+) ([a-z]+)', fold(n)); 
            if not m: print('?', pg, n[:60]); continue
            mo = next((v for k, v in M.items() if k[:4] == m[2][:4]), None); d = int(re.sub(r'\D', '', m[1].replace('o', '0').replace('l', '1').replace('i', '1').replace('r', '1').replace('s', '5')) or 0)
            k = '%02d%02d' % (mo or 0, d); K = []
            for p in P:
                if p[0] in ('lec', 'resp'): q = re.match(r'[ivx1l]+', (p[1] or '').strip()); K.append(('L' if p[0] == 'lec' else 'R') + (q[0].replace('1', 'i').replace('l', 'i') if q else '?'))
            out['%s %s' % (k, pg)] = K
    json.dump(out, open('/tmp/w62/ownlec_raw.json', 'w'), indent=0)
    for k, v in out.items():
        if 'Li' in v or 'Ri' in v: print(k, ' '.join(v))
