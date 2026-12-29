# -*- coding: utf-8 -*-
"""The last hand on the three books of rubrics, after their builders (28 Dec 2026, from Joseph's audit). Run from the root; a second run writes nothing.
  python3 tools/rubrics/build_rubrics.py; python3 tools/theme/covers.py; python3 tools/rubrics/finish.py; python3 tools/shell/build_shell.py
1. rubrics.html and data/rubtext.js: ae and oe as the ligatures of the printed Missal of 1939, as in every other text of it on the site.
2. rubrics.html: the first section of De defectibus, which the book numbers I and gives no title, stands in the contents by its opening words.
3. breviary-rubrics.html, caeremoniale.html: a remark where the page of the book is damaged or numbered wrongly.
4. a space between the Latin and the English of a title, so that a copied or spoken title is not one word.
The list with sources and pages: tools/rubrics/finish.md."""
import re, os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
P = lambda f: os.path.join(ROOT, f)
EN = {'does', 'goes', 'shoes', 'toes', 'undergoes', 'foregoes', 'oboes', 'heroes', 'poem', 'poet', 'coexist'}
def lig(s):
    return re.sub(r'\w*[aAoO][eE]\w*', lambda m: m[0] if m[0].lower() in EN else m[0].replace('ae', 'æ').replace('oe', 'œ').replace('Ae', 'Æ').replace('Oe', 'Œ').replace('AE', 'Æ').replace('OE', 'Œ'), s)
def lig_html(h):   # the text only: no tag, no address, no script
    return re.sub(r'(<(script|style)\b[\s\S]*?</\2>|<[^>]*>)|([^<]+)', lambda m: m[1] or lig(m[3]), h)

def note(t, sid, la, en):
    """a remark under the title of a section"""
    x = '<p class="rb-dmg">%s</p>' % en
    if x in t: return t
    i = t.index('<h2 class="rb-cht" id="%s">' % sid); j = t.index('</header>', i); k = t.find('<details', i, j); k = j if k < 0 else k
    return t[:k] + x + t[k:]

def write(f, t):
    o = open(P(f), encoding='utf8').read()
    if o != t: open(P(f), 'w', encoding='utf8').write(t); print('written', f)

# 1, 2
f = 'rubrics.html'; t = open(P(f), encoding='utf8').read(); a = t.index('<main'); b = t.index('</main>')
m = lig_html(t[a:b])
I = ('<span class="rb-n">I</span> <span class="rb-h-la rb-open">Sacerdos celebraturus…</span> <span class="rb-h-en rb-open">The priest who is to celebrate…</span>')
if 'href="#defectus-i"' not in m:
    m = m.replace('15 sections</span></summary><ol><li><a href="#defectus-ii">', '16 sections</span></summary><ol><li><a href="#defectus-i">%s</a></li><li><a href="#defectus-ii">' % I, 1); assert 'href="#defectus-i"' in m
    k = m.index('id="defectus-i">') + len('id="defectus-i">'); m = m[:k] + '<h3 class="rb-h3">%s</h3>' % I + m[k:]
t = t[:a].replace('data-title-la="Dominican Rite — Rubricae Missalis"', 'data-title-la="Dominican Rite — Rubricæ Missalis"') + m + t[b:]
SP = lambda t: re.sub(r'</span>(<span class="rb-(?:h|t|toc|k)-(?:en|la))', r'</span> \1', t)
write(f, SP(t))
f = 'data/rubtext.js'; t = open(P(f), encoding='utf8').read(); i = t.index('window.RUBTEXT'); s = t[i:]
s = re.sub(r'"((?:[^"\\]|\\.)*)"(:?)', lambda m: m[0] if m[2] else '"' + lig_html(m[1]) + '"', s)   # (the keys are addresses)
write(f, t[:i] + s)
f = 'data/search.js'; t = open(P(f), encoding='utf8').read()   # the same titles in the search box
write(f, re.sub(r'\["Rubric",.*?,"rubrics\.html#[^"]*"\]', lambda m: re.sub(r'("Rubric",")((?:[^"\\]|\\.)*)(")', lambda k: k[1] + lig(k[2]) + k[3], m[0], count=1), t))

# 3
f = 'breviary-rubrics.html'; t = open(P(f), encoding='utf8').read()
t = t.replace('On the Office of the Dead (the title is damaged on the page)', 'On the Office of the Dead')
t = note(t, '1924-XLIII', '', 'The type of this title is damaged on p. 48, which shows only “De … De…”. The English is from what the section treats of.')
t = note(t, '1924-XII', '', 'A word of this title, after “et”, is lost on p. 21.')
t = note(t, '1924-XXIX', '', '“acciden.” is so shortened in the title on p. 36: accidentali.')
t = t.replace('De Matutinis in post Completorium dicendis', 'De Matutinis in sero post Completorium dicendis')
t = note(t, '1924-XXXVIII', '', 'The title on p. 46 is without “sero”, which the section itself has in its first line, and the title of 1909 (§ XXXVI).')
write(f, SP(t))
f = 'caeremoniale.html'; t = open(P(f), encoding='utf8').read(); q = 'De Rubricis propriis tam in Officio et Missa'
t = t.replace('<span class="rb-n">VI</span><span class="rb-tt"><span class="rb-h-la">' + q, '<span class="rb-n">VII</span><span class="rb-tt"><span class="rb-h-la">' + q).replace('>VI ' + q, '>VII ' + q).replace('>VI Of the proper rubrics of the feasts of saints', '>VII Of the proper rubrics of the feasts of saints')
t = t.replace('Pars IV · Caput I · Articulus VI</span><span class="rb-k-en">Part IV, Chapter I, Article VII (printed VI)', 'Pars IV · Caput I · Articulus VII</span><span class="rb-k-en">Part IV, Chapter I, Article VII').replace('Pars IV · Caput I · Articulus VI</span> <span class="rb-k-en">Part IV, Chapter I, Article VII (printed VI)', 'Pars IV · Caput I · Articulus VII</span> <span class="rb-k-en">Part IV, Chapter I, Article VII')
t = note(t, 'caer-p4-c1-a7', '', 'The book numbers this article VI, as the one before it (p. 472).')
write(f, SP(t))
