"""A day of the Office with all its texts: day(path) is the file of the day, its 'b' filled up with what many days share in common.json
(tools/office/pack.py). For the tools that only read."""
import functools, json, os
@functools.lru_cache(maxsize=8)
def _common(p): return {k: v for k, v in json.load(open(p, encoding='utf-8')).items() if isinstance(v, str)} if os.path.exists(p) else {}
def day(path):
    d = json.load(open(path, encoding='utf-8')); c = _common(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(path))), 'common.json'))
    if c: d['b'] = {**c, **(d.get('b') or {})}
    return d
