#!/usr/bin/env python3
"""Rubrics, cues and unfinished hymns left in the prayed text of the 1954 Office (the Latin column of the day files).
    python3 tools/check/rubric_in_text.py FILE...
The Breviary of 1924 prints its rubrics without accents and its prayers with them, so three long words running without an accent are a rubric. Also
told: the rank before a prayer, a page number, "ut in j Vesperis", "T. P. Allelúia" in a place that is not a fixed text, a hymn that does not end
with Amen. Text in <n> (rubric), <r> (red) or <h> (title) is not looked at. Prints what it finds; exit 1 if anything."""
import collections, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'office')); from whole import day as whole
OK = (r'Post Antiphonam ad Nunc dimittis, si Preces', r'secreto Pater noster\. Deinde subjungatur alte', r'Secreto dicatur: Credo in Deum', r'Abraham génuit Isaac', r'Cetera ut in Hymno',  # Compline, Pretiosa, the Martyrology: texts the Psalter prints without accents
      r'Benedicámus Dómino, ut supra\.', r'Kalendas? \w+ Luna|senectute quievit|patris familias, dein Anachoretæ|mundi contemptu insignis', r'Occidens, Aquilo',
      r'Quando autem Frater solus dicit Completorium', r'Cetera de (Psalterio|Feria)', r'Vírginem et Mártyrem', r'Exiit sanguis et aqua', r'Angelo Ephesi', 'Angelus ergo, et virgo')
RX = re.compile(r'(?:(?<=\n)|^)(?:Totum Duplex|Semiduplex|Duplex|Simplex) [A-ZÆ]|\bpag?\. ?\d|\bpagina \d|\but in (?:j|ij|primis) Vesp|\but supra\b|cum ceteris|¶|Super Psalmos|Capitulum [A-Z]|[\[\]{}|_\ufffd]|[\u0370-\u04ff\u0600-\u06ff\u3000-\u9fff]|\bCap\. |\b\d+ [A-Z][a-zæœáéíóú]+|Ad (?:Magnificat|Benedictus|Memoriam)\b|\bOratio [A-Z]|Deo grátias\. Tu autem|salvi éritis\. Tu autem')
def long(w):
    s = re.sub('qu', 'q', w.lower()); s = re.sub('gu(?=[aeiou])', 'g', s); s = re.sub('[æœ]|au', 'a', s); s = re.sub(r'^[ij](?=[aeiou])', 'j', s)
    return len(re.findall('[aeiouy]', s)) >= 3
def scan(t):
    out = []; raw = t
    if '<h>Hymnus' in t:
        x = re.sub(r'<n>.*?</n>|<h>.*?</h>', '', t, flags=re.S).strip()
        if not re.search(r'Amen\.?$', x): out.append('hymn without Amen: ...' + x[-70:].replace('\n', ' / '))
    t = re.sub(r'<(n|r|h)>.*?</\1>', '\n', t, flags=re.S); t = re.sub(r'§\S+|</?c>', '', t)
    for m in re.finditer(r'<r>Ant\.</r>[^\n]*Kyrie eléison', raw): out.append('Kyrie in an antiphon: ' + m.group(0)[:80])
    for ln in t.split('\n'):
        ln = ln.strip()
        for m in RX.finditer(ln): out.append('%s: %s' % (m.group(0), ln[max(0, m.start() - 40):m.end() + 60]))
        L = [(m.start(), m.end(), bool(re.search('[áéíóúýǽÁÉÍÓÚ]', m.group(0)))) for m in re.finditer(r'[^\W\d_]+', ln) if long(m.group(0)) and not re.search('[æœ]', m.group(0))]
        i = 0
        while i < len(L):
            j = i
            while not L[i][2] and j + 1 < len(L) and not L[j + 1][2]: j += 1
            if not L[i][2] and j - i >= 2: out.append('unaccented: ' + ln[max(0, L[i][0] - 40):L[j][1] + 40])
            i = j + 1
    return [x for x in out if not any(re.search(k, x) for k in OK)]
def main(fs):
    C = collections.OrderedDict()
    for f in fs:
        d = whole(f)
        for H, rows in d['h'].items():
            for r in rows:
                for x in scan(d['b'].get(r[0], '')): C.setdefault(x, []).append('%s %s' % (f[-15:-5], H))
    for x, w in C.items(): print('%s (%d) %s' % (w[0], len(w), x))
    print('rubric_in_text: %d' % len(C))
    return 1 if C else 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
