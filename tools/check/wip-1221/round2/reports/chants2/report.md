# chants2: the missing chants of the two Offices (22-23 Dec 2026) - WORK IN PROGRESS, nothing to be put in yet

## 1. Where the 691 missing texts stand (where.tsv; machine text, then the pages of 1862 looked at)
484 in the Antiphonary of 1862, 15 only in another book, 113 nearly (other words, another verse, another Saint's name), 79 nowhere.

## 2. What was wrong with the reading of 1862 as used on 17-18 December (found now, mended in src/)
- "allelúia" was cut into five syllables (lú-i-a): 81 files on the site have it; every other score of the site has "ia" together.
- The first note of a syllable: measured on GregoBase's 125 pieces of this book, a new model of the print (src/sylmodel.py: the gap before a note, the place of the letters).
- The natural sign was mostly not read (src/natfind.py finds every one by its shape).
- A clef that disagreed with the custos before it was CHANGED to agree; a misread custos so shifted whole lines. Now the clef is what the picture shows (two readers), and a disagreement is looked at.
- Pieces that begin at the right end of a line (short staff) were read in the wrong order.
