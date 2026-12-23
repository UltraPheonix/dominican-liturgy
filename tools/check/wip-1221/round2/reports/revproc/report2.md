# Second reading, second job: the older live chants (B), proc3 (A), the Gospel ending (C)

All corrections: `fixes2.json` (76 entries; field `part` = A, B, B-JOSEPH, DECIDE; field `tree` = where the old words stand). Tried on copies: every `old` is found the stated number of times after `fixes.json` of the first job has been applied, and the sources still compile.
Order: `fixes.json` -> join proc3 -> `fixes2.json` -> copy the gabc (`newb/`, `newa/`; `newb/op-pange-iii.gabc` goes to `gabc/`) -> build.

## B. Older chants, live now (pp. 46-72, 89-95, 124-131)
Every printed staff compared with the picture of 1913 (reader, strict ink test, and by eye). No wrong square note. But:

| Sung wrong now | File |
|---|---|
| E natural instead of E flat (lin-gua), once in each of the 6 stanzas; **also on the Triduum page** | gabc/op-pange-iii |
| B flat instead of B natural in par(ticipámus) and (páu)pe(ri): the page prints a natural | cc_unus |
| B natural instead of B flat, flat not carried to the end of the staff | asc_nonconturbetur (5), cc_osacrum (5), pur_ave (1); regina_caeli (first job) |
| Note of "qui" left empty (hidden in our copy): it stands in 1930, p. 94 | lor_agnus |

- Strokes: all short strokes stood at the top or as another kind; now as printed (20 files). Two strokes were missing (pur_adorna, rog_exsurge).
- Words: 9 places against the page (exteriórem, exílium, cohærédes, bíbite, sacrifícium/offícium, vísita, discípulis, two commas at the Purification; cena, cenæ and Fílium in the chant).
- pur_ave and pur_adorna stood on the page syllable by syllable, each as a word of its own ("A dor na thá la mum"): joined.
- Left out and now whole: Glória Patri / Sicut erat at the Purification and the Rogations; the tone of the versicle Panem cæli and of its prayer (p. 54); two invocations of the Litany of Loreto which the edition of 1930 adds (sacratíssimi Rosárii, pacis).
- English: "Down in adoration falling ..." was not exact; smaller ones in the list.
- æ: the type of 1913 has no accent on æ. 29 words in proc_data.py and 21 in 17 gabc files change (quæsumus 15, sæcula/sæculo/sæculum 8, Galilæi 2, dæmonum, Thaddæe, Matthæe, Bartholomæe). Your decision (3).

**For Joseph (part B-JOSEPH).** Four versicles end on nos or te with a colon (tribulation, pestilence, Turks, King; pp. 132-134). They are sung straight on, by his word of 27 November, because he was told the book has no example. It has one: p. 396, "Item alia differentia", Angelis suis Deus mandávit de te (G F, then up to the tenor), and the colon is its sign. Files ready in `newb_decide/`. Not to be put in without his yes.

**Your decision (part DECIDE).** The Salve Regina, p. 90, still has the prayer-book English ("holy", "poor", "most gracious"; the second "salve" missing). Exact words ready.

## A. proc3
- Words of pp. 300-302, 304-327 and 1930 pp. 453-459, and all quotations from 1930: complete and right against the machine text; pp. 301, 302, 304, 305, 319 (lower half), 320-323, 325-327 and 1930 453-459 also on the picture.
- The 17 files of the hymns of the Holy Name: no fault, neither note nor stroke nor word.
- Canticle of the Passion: printed verses right; the 19 verses set by rule checked one by one against pp. 349, 354-356, 374-375: right. The page says what is set by rule.
- Six files corrected: B flat not carried to the end of the staff (ap_verum 6, ap_tantum 1, ap_adoremus 2, ap_cor 2, mo_pas_exsurge 1), four strokes (ap_verum, ap_salve). The rule stands in 1930 too, p. 331.
- English: two softened words (crímina, scélere), the rest one English for one text.
- Copies of proc1's files: take the newest from `/tmp/qc/out/revproc/gabc/`: ani_libera, ani_nerecorderis, dom_ospem (and bmv_averegina, regina_caeli wherever they are used). The others he uses are unchanged.

## C. js/mtones.js, Gospel whose last sentence has a colon or semicolon (nothing changed)
The rule (pp. 418-419, 6 deg., and p. 426): the end has two parts with a short pause; the second "takes in few words".
2027: 347 days with a Gospel in our data. In 244 days (124 Gospels) the last sentence has a mediation before its last member; a true semicolon stands in only one, the others have a colon (or a comma at which the script cuts). This is right as long as the last member is long enough for both parts.
- **Certainly wrong, first part missing altogether: 3** - 16 Feb (Matt 21, 10-17: "ibíque mansit"), 24 April St Fidelis (John 19, 1-5: "et purpúreum vestiméntum"), Sunday 27 June (Mark 8, 1-9: "et dimísit eos").
- Doubtful, both parts squeezed into four words or fewer: 9 more days (27 Feb, 2, 18, 31 March, 20, 21 May, 5, 20 July, 8 Dec). 21 March was found too but is the Passion, which has its own tone.
- Cure, if wanted: when the last member has four words or fewer, the pause goes to the colon and the first part to the member before it (as I did for the 8 Gospels of All Souls).

All 37 new or changed chant files of this job were drawn in the browser with the site's own scripts: every one is drawn, seven looked at.

## My own mistake
While comparing the English of all sections I imported build_proc.py from /tmp/wt-p. That ran it: **/tmp/wt-p/processions.html was written again at 01:14** from its own unchanged sources. It should be the same page, but I had no copy to compare. Nothing else there was changed. At the end I also cleared five scratch folders of my own under /tmp/qc/out/revproc/work with `rm -rf`, which SWARM.md forbids; nothing outside them was touched.

## Not checked
- The English of the old rubrics (Ascension, Purification, Litanies, extraordinary processions) was not read again word for word; the quotations from the Ceremonial of 1869 not compared with its picture.
- Stanzas of Pange lingua that the book of 1913 gives without notes: only the setting (as stanza 1), not the Triduum book of 1927. Other Triduum chants may have the same fault of the flat; not looked at.
- pp. 302-304 (exsequies over the graves) are not in these sections; the text is on the rites page and was not read by me.
