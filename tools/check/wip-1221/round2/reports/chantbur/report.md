# chantbur: the chant of the burial rite, Processionarium O.P. 1913 and 1930 (22 Dec 2026)

**State: all the pieces of /tmp/qc/out/burial/chants.md are read, drawn and compared with the page; ready for a second reader. Nothing is on the site; nothing outside this folder was changed.**

| file | what |
|---|---|
| gabc/ (26) | one file per piece and edition: `...13`, `...30`; no number = both books print the same words, notes and bars |
| chant_burial.json | the same pieces verse by verse, in the form of `CH` in tools/rites/chant.py ({key: mode, src, v}); also the two openings "Sit nomen." and "In conspéctu." |
| ties.tsv (183) | rite, edition, part, line (from 0, in data/rites/burial.json of /tmp/wt-rit), text -> `piece.verse`, and a class |
| open.tsv (39) | lines that look as if they had notes and have none in the books, with the reason |
| sheets/ (26) | page (left; "194:0-5" = p. 194, staves 0 to 5) and the drawing of js/chant.js (right) |

## Classes in ties.tsv
- **A (107):** the notes stand on that page, or the book sends to them ("ut supra", "Cantus hujus ℟. habetur pag. 283").
- **B (73):** the page prints the same words with the sign of the fall (or only names the psalm); the notes to these words stand on another page of the same book.
- **C (3, 1930, Suffragia, p. 302):** neither notes nor sign; the book says "decantetur (vel recitetur)". Needs a decision; I would leave them without notes.

## How it was read
1. By eye from the page image, staff by staff, each book by itself (1930 straightened first: its pages are curved).
2. By the staff reader of chant33 (it measures heads and strokes against the four lines). No pitch differs in either book (one head at the edge of a 1930 page, "discússio", the reader lost: by eye only). A separate pass measured every bar stroke (top and bottom).
3. The signs were looked at again enlarged: flats and naturals, the notes with one tail (Sit, ré-, il-, for-, púl-, An-, -léi-), the small hooks (mor-, et, -mén-, -púl-, léi-).
4. Drawn with js/chant.js and compared with the page, every piece and both editions.

## What the books show
- **The notes are the same in both books, in every piece.** Only the bars differ: 1913 has short strokes between the words which 1930 leaves out (in Subveníte, Antequam, Clementíssime, Líbera me). So these four have a file for each book; the others have two files only where words or commas differ.
- Bars as in tools/rites/chant.py: `;4` the stroke in the middle, `;6` the one at the top, `;2` the short one below, `;` the long one. In 1913 some strokes are two spaces long and not three: the drawing has no such stroke and shows three.
- Before *Ut dum corpúsculum* and *Ad æternitátem* 1930 has a double bar, 1913 a full bar.
- The naturals at "mortis", "ejus" (Clementíssime) and "judicáre" (Líbera me) stand in both books.
- The two Kýries have the same notes; only the bar after "Christe, eléison" differs.
- The repeats (⁎ In conspéctu, ⁎ Modo, ⁎ Quando, ⁎⁎ Dum véneris) are written out, because the text of the site has them written out. The books print their first words only; the notes are those of the responsory on the same pages.

## Files the site has already
- 7163 (Omnis spíritus) and J1-131-3 (In conspéctu): same notes; other bars, and 7163 has a small hook at "lau-" which neither Processional prints.
- 9932 (Sit nomen): **not the same** (at "Dómini" the books have j-i on -mi- and i on -ni; and a tail at "Sit").
- J1-867-0 (Líbera me, 1862): **not the same melody in every place**; use `burlibera13` / `burlibera30`.

## Open
- **"Erue, Dómine, ánimam ejus" (14 lines):** both books print it with the sign of the fall and never with notes; only "ánimas eórum" has notes. The sign means the same fall on the last syllable, but I did not write it out. To be decided.
- **Pater noster (20 lines):** the books have notes for the two words "Pater noster" only (`burpater.0`); the line of the site has the whole prayer.
- 1930 p. 302, "Réquiem ætérnam dona ei ... lúceat ei": the notes stand over "eis" (pp. 285-286).
- "In conspéctu Angelórum" as a versicle (1913 p. 227, 1930 p. 226) is not the antiphon: no notes.
- "Aperíte mihi portas" after the psalm: the books say "submisse legendo": it is read. No notes, rightly.
- Not read: the verses Quid ego and Nunc Christe (All Souls only), the psalm tones and Euouae, the tones of the prayers.

## For the one who puts it in
- `CH.update(json.load(...))`, and `l['g'] = 'piece.verse'` from ties.tsv. The keys begin with `bur`: leave them out of `dress()` as the `vel` ones are, because `dress()` keeps one bar for each word and would lose the strokes inside a word. The words already are those of the edition.
- To compare the words, `norm` must first take away `[+ ]`, `†` and `{a|b}`. So compared, all 183 agree. For a woman, `clementissime.3` has "peccatríce" to the same notes (the book prints both words).
- Commas: 1913 "Dómine, exáudi" (p. 292, under the notes) is "Dómine exáudi" in the site's psalm (p. 232).
