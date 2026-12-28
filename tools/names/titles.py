# -*- coding: utf-8 -*-
"""One way of writing the titles of the Masses (28 Dec 2026, from Joseph's audit: "orthography/consistency issues (ligatures, saint name spellings, OP vs O.P., etc.)").
Only what is a slip of the data or two ways of writing the same thing; no name is given another form. Applied to data/masses.js (title, en) and to the same words in
data/search.js; run after build_masses.py and build_search.py. A second run changes nothing. The list for reading: python3 tools/names/titles.py list
 - O.P. stands between commas, as in the Kalendar of 1960 (S. Hyacinthi, O.P., C.); at the end of a title it follows its word
 - E. C. D. with spaces everywhere; B. for a bishop (the English letter) is E.
 - ligatures; Ss. for two Apostles, SS. in capitals only with a title in capitals; capitals and words cut short"""
import re, sys, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); LISTING = sys.argv[1:] == ['list']
FIX = [('FestivitaS', 'Festivitas'), ('Baptistae', 'Baptistæ'), ('Multae tribulationes', 'Multæ tribulationes'), ('Aeterno Sacerdote', 'Æterno Sacerdote'), ('de Poenis', 'de Pœnis'),
       ('S. Marci, Evangelist', 'S. Marci, Evangelistæ'), ('Cathedra S. Petri. Apostoli', 'Cathedra S. Petri Apostoli'), ('— S. Philippi et Iacobi', '— Ss. Philippi et Iacobi'),
       ('Feb. — Matthiæ Apostoli', 'Feb. — S. Matthiæ Apostoli'), ('Feb 24 — Matthiæ Apostoli', 'Feb 24 — S. Matthiæ Apostoli'),
       ('S. Bonaventuræ, B. C. D.', 'S. Bonaventuræ, E. C. D.'), ('O.P. M. II Cl.', 'O.P., M.'), ('E.C.D.', 'E. C. D.'), ('et Soc., Mm. O.P., Mm.', 'et Soc., O.P., Mm.'), ('Melchioris E., O.P. et soc.', 'Melchioris E., O.P., et Soc.'),
       ('Hyacinthi Cormer ', 'Hyacinthi Cormier '), ('Michælis Czartorysky', 'Michaelis Czartorysky'), ('B. Agneti a Iesu', 'B. Agnetis a Iesu'), ('Hyacinthi et soc., OP, Martyrum in Philippinis III', 'Hyacinthi et Soc., O.P., Martyrum in Philippinis'),
       ('S. IOSEPHI, SPONSI B. MARIÆ VIRG. C. et Eccl. Univ. Patr.', 'S. Iosephi, Sponsi B. Mariæ Virg., C. et Eccl. Univ. Patr.'), ('AQUINATIS O.P. C. D.', 'AQUINATIS, O.P., C. D.')]
# the English names: St., Sts., O.P.
NAME = [(r'\bSt(?= [A-Z])', 'St.'), (r'\b(?:SS\.|Sts)(?= [A-Z])', 'Sts.'), (r'\bOP\b', 'O.P.')]
def one(t):
    n = t
    for a, b in FIX:
        if b not in n: n = n.replace(a, b)
    return re.sub(r'([a-zæœ.]),? O\.P\.,?(?= (?:[A-ZÆ]\.|et |Matr|Vid|Virg|Ep|Mm|M\.))', r'\1, O.P.,', n)
def run(f, pat):
    p = os.path.join(R, f); s = open(p, encoding='utf8').read(); seen = []
    def r(m):
        n = one(m[2])
        if n != m[2]: seen.append((m[2], n))
        return m[1] + n + m[3]
    o = re.sub(pat, r, s)
    if LISTING:
        for a, b in seen: print(a, '=>', b)
    elif o != s: open(p, 'w', encoding='utf8').write(o); print('written', f, len(seen))
run('data/masses.js', r'("(?:title|en)":")((?:[^"\\]|\\.)*)(")')
def two(t):
    for a, b in NAME: t = re.sub(a, b, t)
    return t
_one = one; one = two; run('data/masses.js', r'("name_en":")((?:[^"\\]|\\.)*)(")'); one = _one
if not LISTING: run('data/search.js', r'((?<=\["Mass",)"|(?<=",)")((?:[^"\\]|\\.)*)(")(?=,"[^"]*","index\.html#|,"index\.html#)')
