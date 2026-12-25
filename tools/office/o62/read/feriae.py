"""feriae.py VOLUME KEY RANGE [names]: the lessons and responsories of the weekdays of a week, from the Proper of the Time, kept in feriae62.json as KEY-2 … KEY-7 (feria II … Sabbato), KEY-1 the Sunday.
build62 takes them for the feria, for the first two lessons of a feast of three lessons (n. 205, 218) and of our Lady on Saturday."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slots, day
from day import fold
NM = {'Feria secunda': 2, 'Feria tertia': 3, 'Feria quarta': 4, 'Feria quinta': 5, 'Feria sexta': 6, 'Sabbato': 7}
P = os.path.join(slots.HERE, '..', 'feriae62.json')
if __name__ == '__main__':
    vol, key, rng = sys.argv[1:4]; J = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}; want = sys.argv[4].split(',') if len(sys.argv) > 4 else list(NM)
    SE = day.sections(vol, rng); print([(n, pg) for n, pg, X in SE])
    for nm in want:
        c = [X for n, pg, X in SE if re.sub(r'\W', '', fold(nm)) in re.sub(r'\W', '', fold(n))]
        if not c: print('NOT FOUND', key, nm); continue
        S, no = slots.from_book(c[0]); Z = {k: v for k, v in S.items() if re.match(r'(lec|res)\d$', k)}; J['%s-%d' % (key, NM.get(nm, 1))] = Z
        print('%s-%d' % (key, NM.get(nm, 1)), ' '.join('%s:%s' % (k, (v[0][1] + ' ' + str(len(v[0][2]))) if k[0] == 'l' else ('%d%s' % (len(' '.join(v[0])), 'G' if v[3] else ''))) for k, v in Z.items())); [print('     ', x[:200]) for x in no if re.match(r'(lec|res)', x)]
        for k, v in Z.items():
            if k[0] == 'r' and not all(v[1] or ['', '']): print('      ', k, 'English incomplete', v[1])
            if k[0] == 'l' and not v[0][3]: print('      ', k, 'no English')
    json.dump(J, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
