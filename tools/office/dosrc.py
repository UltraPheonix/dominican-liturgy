"""Read Divinum Officium source files (horas/Latin|English/...): sections, file inheritance ('@path' on the first line), section
references ('@path:Section' or '@:Section', with ':s/a/b/' substitutions). Used by build54.py for texts the data lack.
python3 tools/office/dosrc.py Latin CommuneOP/C5 'Ant 2'"""
import os, re, sys
ROOT = '/home/claude/divinumofficium/divinum-officium/web/www/horas'
_cache = {}


def sections(lang, path):
    key = (lang, path)
    if key in _cache: return _cache[key]
    f = os.path.join(ROOT, lang, path + '.txt')
    secs, parent, cur = {}, None, None
    if os.path.exists(f):
        lines = open(f, encoding='utf-8').read().split('\n')
        if lines and lines[0].startswith('@') and ':' not in lines[0]: parent = lines[0][1:].strip()
        for l in lines:
            m = re.match(r'^\[(.+?)\]\s*(\(.*\))?\s*$', l)
            if m:
                cur = m.group(1); secs.setdefault(cur, [])
                if m.group(2): secs[cur + '\x00cond'] = m.group(2)
                continue
            if cur is not None: secs[cur].append(l)
    out = ({k: '\n'.join(v).strip() for k, v in secs.items() if not k.endswith('\x00cond')}, parent)
    _cache[key] = out
    return out


def get(lang, path, section, depth=0):
    if depth > 12: return None
    secs, parent = sections(lang, path)
    t = secs.get(section)
    if t is None:
        return get(lang, parent, section, depth + 1) if parent else None
    return resolve(lang, path, t, depth)


def resolve(lang, path, t, depth=0):
    out = []
    for l in t.split('\n'):
        m = re.match(r'^@([^:]*)(?::([^:]+))?((?::s/.*)*)$', l.strip())
        if m:
            p = m.group(1) or path
            sec = m.group(2)
            x = get(lang, p, sec, depth + 1) if sec else None
            if x is None: out.append(l); continue
            for sub in re.findall(r':s/((?:[^/\\]|\\.)*)/((?:[^/\\]|\\.)*)/(\w*)', m.group(3) or ''):
                try: x = re.sub(sub[0], sub[1].replace('\\n', '\n'), x, count=0 if 'g' in sub[2] else 1)
                except re.error: pass
            out.append(x)
        else:
            out.append(l)
    return '\n'.join(out)


if __name__ == '__main__':
    print(get(sys.argv[1], sys.argv[2], sys.argv[3]))
