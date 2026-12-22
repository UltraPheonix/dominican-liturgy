#!/usr/bin/env python3
"""The letters u and v (Joseph, 22 Dec 2026: "why has v replaced u, I know it's traditional, but can you switch it back everywhere"; "Maybe keep it as an Easter egg for the entire
website at the bottom of the about section labeled 'super trad mode' which switches us to vs on the website").
    python3 tools/fonts/trad.py        (needs fontTools and brotli)
1. EB Garamond writes v for u wherever the language is Latin (its feature "locl" for LAT), and an iPhone does so whatever the page says: the feature is taken out, and the file gets a new
   name (…-u.woff2), so that no phone keeps the old one.
2. fonts/trad/: for each serif face of the site a small font with u, ú, ù, û, ü and their capitals only, drawn as v and V with the same accent. style.css puts it before the usual face on the Latin text
   when "Super trad mode" is on (html.trad); the text itself is not changed, so searching and copying still find u."""
import os
from fontTools.ttLib import TTFont
from fontTools import subset
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphCoordinates
from fontTools.ttLib.tables.ttProgram import Program
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/fonts/'
def u_back(w):
    src = R + 'ebg/eb-garamond-latin-%s-normal.woff2' % w; out = src.replace('.woff2', '-u.woff2')
    if not os.path.exists(src): src = out
    F = TTFont(src); G = F['GSUB'].table; n = 0
    for s in G.ScriptList.ScriptRecord:
        for l in s.Script.LangSysRecord:
            if l.LangSysTag.strip() == 'LAT':
                L = l.LangSys; k = [i for i in L.FeatureIndex if G.FeatureList.FeatureRecord[i].FeatureTag != 'locl']; n += len(L.FeatureIndex) - len(k); L.FeatureIndex = k; L.FeatureCount = len(k)
    F.flavor = 'woff2'; F.save(out); print(os.path.basename(out), 'taken out:', n)
def trad(src, out):
    F = TTFont(R + src); c = F.getBestCmap(); gs = F.getGlyphSet(); hm = F['hmtx']; glyf = F['glyf']; want = []
    def bounds(g):
        x = glyf[g]; x.recalcBounds(glyf); return x.xMin, x.yMin, x.xMax, x.yMax
    for base, v, low in (('u', 'v', 1), ('U', 'V', 0)):
        new = {ord(base): c[ord(v)]}
        for ch in ('úùûü' if low else 'ÚÙÛÜ'):
            if ord(ch) not in c: continue
            # the accent of u on v: what the accented letter has above its plain letter, moved to the middle of the v
            comp = [k for k in glyf[c[ord(ch)]].components] if glyf[c[ord(ch)]].isComposite() else None
            if not comp or len(comp) < 2:   # drawn in one piece: the contours that stand above the letter are the accent
                co, ends, fl = glyf[c[ord(ch)]].getCoordinates(glyf); top = bounds(c[ord(base)])[3]; vb, ub = bounds(c[ord(v)]), bounds(c[ord(base)]); dx = round((vb[0] + vb[2]) / 2 - (ub[0] + ub[2]) / 2); st = 0; acc = []
                for e in ends:
                    pts = [(co[i][0] + dx, co[i][1], fl[i] & 1) for i in range(st, e + 1)]; st = e + 1
                    if min(q[1] for q in pts) > top * .97: acc.append(pts)
                assert acc, (out, ch)
                g0 = glyf[c[ord(v)]]; c0, e0, f0 = g0.getCoordinates(glyf); g = Glyph(); xs = [(x, y) for x, y in c0]; es = list(e0); fs = [f & 1 for f in f0]
                for pts in acc: xs += [(x, y) for x, y, _ in pts]; fs += [f for _, _, f in pts]; es.append(len(xs) - 1)
                g.numberOfContours = len(es); g.coordinates = GlyphCoordinates(xs); g.endPtsOfContours = es; g.flags = bytearray(fs); g.program = Program(); g.program.fromBytecode([])
                name = 'trad%04X' % ord(ch); glyf[name] = g; g.recalcBounds(glyf); hm[name] = hm[c[ord(v)]]; new[ord(ch)] = name; continue
            p = TTGlyphPen(gs); vb, ub = bounds(c[ord(v)]), bounds(comp[0].glyphName); dx = round((vb[0] + vb[2]) / 2 - (ub[0] + ub[2]) / 2)
            p.addComponent(c[ord(v)], (1, 0, 0, 1, 0, 0))
            for k in comp[1:]: p.addComponent(k.glyphName, (1, 0, 0, 1, k.x + dx, k.y))
            name = 'trad%04X' % ord(ch); glyf[name] = p.glyph(); hm[name] = hm[c[ord(v)]]; new[ord(ch)] = name
        for t in F['cmap'].tables:
            if t.isUnicode(): t.cmap.update(new)
        want += list(new)
    F.setGlyphOrder(list(dict.fromkeys(F.getGlyphOrder())))
    o = subset.Options(); o.layout_features = []; o.flavor = 'woff2'; o.notdef_outline = True; o.name_IDs = ['*']; s = subset.Subsetter(o); s.populate(unicodes=want); s.subset(F)
    os.makedirs(R + 'trad', exist_ok=True); F.flavor = 'woff2'; F.save(R + 'trad/' + out); print(out, len(want), os.path.getsize(R + 'trad/' + out))
if __name__ == '__main__':
    for w in ('400', '500', '600'): u_back(w)
    for w in ('400-normal', '500-normal', '600-normal', '400-italic'): trad('cg/cormorant-garamond-latin-%s.woff2' % w, 'cg-%s.woff2' % w)
    for w in ('500', '600'): trad('cg/cormorant-sc-latin-%s-normal.woff2' % w, 'sc-%s.woff2' % w)
    for w in ('400', '500'): trad('ebg/eb-garamond-latin-%s-normal-u.woff2' % w, 'eb-%s.woff2' % w)
    trad('CrimsonText-Regular.woff2', 'ct-400.woff2')
