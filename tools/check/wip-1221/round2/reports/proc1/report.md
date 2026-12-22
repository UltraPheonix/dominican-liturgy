# proc1: Processions page, the missing chapters of the Processionarium (22 Dec 2026)

**State: ready for the second reader. Nothing pushed, nothing outside /tmp/wt-proc1 and this folder changed.**

| file | what |
|---|---|
| proc1.patch | everything against origin/main 8be41cbd (applies to 8b9c87f2: no file in common) |
| files/ | the same files whole: processions.html, tools/proc/proc_book1.py (the new sections), gen_book1.js (the tones), proc_data.py (10 lines added at the end), 76 gabc files |
| splice.py WORKTREE | builds the page and keeps the head and foot of the live page. **Use it, not build_proc.py alone:** that one still builds the old head (without play.css, play.js) |
| work/sheet/ | page and drawing side by side, staff by staff |

## What stands on the page now (book of 1913; whole Latin, whole English, notes)
- De Processionibus in genere, pp. 1-2
- Ad Aspersionem Aquæ benedictæ, pp. 2-5: Asperges, the verse of Passion and Palm Sunday, Vidi aquam with its three verses, versicles, prayer
- In Resurrectione Domini, pp. 34-45. The chapter begins on p. 34, not 37, so I began there: the rubric of the Triduum, the procession at dawn (Victimæ paschali, Jesu nostra redemptio, Ad cenam Agni with all 19 stanzas, versicle, prayer), the procession at Vespers
- S. Dominici, pp. 73-76. Assumptio, pp. 77-81
- Other processions of Our Lady, pp. 82-89 (it ends on p. 89): 3 responsories, 3 hymns, 6 antiphons
- All Souls, pp. 292-300: notes put to the words that were there: 8 responsories (pp. 246-262), Libera me with all verses (pp. 285-288), Kyrie, Pater noster, versicles, prayers, the 8 Gospels, De profundis. Its last rubric lacked "hoc modo" and the opening of De profundis (pp. 291-292): added.

## How it was checked
- Notes: read by eye from the page, then against the machine reader of the note heads (all bars measured), then against GregoBase or the site where it has the piece, then drawn and compared with the page, every staff, except Ad cenam Agni (compared by machine only).
- Browser, 390 and 1300 px: all 156 chants of the page drawn, no errors, nothing too wide.
- Words: proofread a second time on the images of pp. 1, 2, 34, 42, 44, 45, 76, 77, 80, 81, 84, 85. The words beside a chant come from the chant file itself, so the two cannot differ.

## Not printed with notes in the book (set by rule, said in each file)
- Versicles, prayers and Gospels without notes: the book's own tones (pp. 395-396, 407-408, 424-426), as the page and the Mass page do already.
- Ave maris stella, Quem terra: the book has notes over the first stanza only; the same notes under the others. "Amen" of these hymns has no notes in the book: the notes of the other hymns of that mode on the site.
- O gloriosa Domina: words only in the book; set to Quem terra, printed just before it (the site's Dominican O gloriosa has the same melody).
- p. 45, Gratiam tuam: the book has only "Per eúmdem Dóminum....": sung with the whole conclusion of p. 408.

## Not sure / to decide
1. Recordare, T. P. Alleluia (p. 87): one note has not printed in 1913 (its line is there). Taken as the same note as in the same Alleluia on p. 75 and in 1930, p. 88.
2. æ: 1913 prints quæsumus, sæcula, Judæi without the accent, and I followed it. The older sections of the page have quǽsumus, sǽcula. One way for the whole page? (Untouched by me, also in the words of All Souls, so there chant and words differ in this.)
3. The book sends to p. 236 for De profundis; that page has other prayers (the psalm stands on p. 232). Left as printed. The psalms De profundis and Miserere are not written out here; they are in the burial rite.
4. The Mass page links only Candlemas, Ascension, Corpus Christi, Rogations and All Souls to this page (js/app.js procOf). St Dominic, the Assumption and Easter could be linked now. Not done.
5. proc2 changes build_proc.py and processions.html too: join the sources, then run splice.py once.

## Not checked
- The English: only by me. Scripture from the Douay; what the site had already is reused; the rest is new (Ad cenam st. 1-6, Recordare, Ave Regina cælorum, Ibo mihi in part, St Dominic's prayer, all rubrics).
- The 8 Gospels: made by the site's own tone program, looked at in the drawing, not compared note by note with a printed example.
- All Souls, words of 1930 pp. 293-299: compared by machine text only.

## The edition of 1930 (the page has no way to show two editions, so here is the list)
**The notes are the same in every piece, with one difference:** Memento mei Deus, "óculus": 1913 has two notes on -lus (mi-fa), 1930 one (mi).
**The number of the mode differs:** Qui Lazarum: 1913 iv, 1930 II. Memento mei: 1913 j, 1930 II.
**Bars:** 1930 leaves out most of the short strokes; in the hymns some full bars are half bars.
**Flats and naturals:** 1930 prints some again at a new line or word (Regina cæli "nobis", Vidi aquam second allelúia, Credo quod "surrectúrus"); the sound is the same.
**Rubrics:** p. 1 Acolythis (1913 Acolytis). p. 2 de Consilio. p. 33 "Prælatus et Cantor". p. 72 pag. 45 and 65 (1913: 46 and 66). p. 77 "Finita Aspersione Aquæ" (1913 "Aqua"). p. 80 "Antiphona Ibo mihi, cum ℣. Pulchræ" (1913 without "cum"). pp. 290-291 pag. 245, 24, 230, 263 (1913: 246, 20, 236, 264).
**Words:** no other words anywhere; only commas, capitals and accents: quǽsumus, sǽcula, Judǽi, Dómine set between commas, Sancto and Passiónem with capitals, full accents where 1913 has small capitals (Aspérges, Víctimæ, Peccántem ...), in Ave maris stella "mala" small and "Semper collætémur" capital, "I-de-o" (1913 "Id-e-o").
