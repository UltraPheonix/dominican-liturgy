# Burial: report

## What is here

- `burial.py`: the rite, in the form of anointing.py (`RITE`, two editions, 1310 lines in all). Written by a generator from templates; the file itself is what counts and can be edited by hand.
- `chants.md`: what the books print with notes, and what of it the repository has.
- `questions.md`: doubts, each with its page.
- `js-patch.py`: the changes that js/rites.js needs (run it in the root of the site). It was tried on js/rites.js as it stood in /tmp/wt-push2 on 22 December.
- `test/`: my copy of tools/rites with burial added, and what it built (`test/data/rites/burial.json`, about 494 KB).

## What the rite has

| Part | 1913 | 1930 | For whom |
|---|---|---|---|
| lot: washing and vesting | 185-186, 188 | 183, 186 | friar, sister |
| del: to the church | 188-190 | 186-188 | friar, sister |
| vig: the watch | 190-191 | 188-189 | friar, sister |
| mis: Mass and Office, where they stand | 191-192 | 189-190 | friar, sister |
| rec: reception at the church | 221-223 | 219-221 | lay |
| abs: absolutions in choir | 192-197, 211 | 190-195, 209 | friar, sister; lay "as the friars" |
| pro: to the grave, Ps 117 | 197-200 | 195-198 | the same |
| sep: at the grave, Pss 41, 131, 138, the prayers | 200-207 | 198-205 | the same |
| cle: Clementíssime, or the Our Father | 207-209, 211 | 205-207, 209 | the same |
| red: the return, Pss 50, 129, prayers | 209-211 | 207-209 | the same |
| exa: the Office for a lay person | 223-224 | 221-223 | lay |
| par: a child | 225-228 | 223-227 | child |
| suf: eight days after dinner | not in the book | 301-302 | friar, sister |
| exs: 7th and 30th day, anniversary | 302-303, 289-292 | 300-301, 286-290 | all but children |

The Líbera me is taken from 1913 pp. 285-288, 1930 pp. 283-286. Psalms from the books' own pages (Ps 50: 209, 264-265 | 207, 263-264; Ps 129: 232 | 230-231; Ps 137: 232-233 | 231-232; Pss 148-150: 269-271 | 268; the closing Réquiem 230 | 229), Ps 148 of 1930 from the Breviary 1924 p. 13; Pater noster and Glória Patri from the Breviary of 1909 and 1924. Each such line has its own source and a note.

Settings: who (friar or sister; lay person; lay person as the friars; child), man or woman, no priest / priest / bishop, where the body is received, which of the three prayers, whether the grave is already filled, Psalm 137 for a child, which later day.

## How it was checked

1. Every page named above was read as an image, both editions, and the Latin written from it.
2. Second pass: my Latin was compared word by word, accents included, with the machine text of the same pages (1913: 7,266 words, 1930: 7,254), and every difference was looked up on the image. Then a third comparison the other way round, for words of the book that my text might lack: it found one rubric I had missed, "Hæc resumptio" (1913 p. 286; 1930 p. 283), and two short ones of the Kyrie and the Our Father (288-289 | 286). They are now in. What is still not covered is page headings, the small headings "Oratio" and "Responsorium", and the parts listed below as left out.
3. In the last reading I found one more error of mine, "et exaltábo te" in 1930 (p. 197 has no "et"). Corrected.
4. Punctuation compared the same way.
5. build.py `check()` passes; the whole build passes with burial in it.
6. In the browser, phone width: 41 settings of the 304 possible, both editions, both rubric lengths (4 of them with the final file, after the corrections of points 2 and 3): no script error, no mark left over, no empty line, nothing wider than the screen. The other settings only by a script that builds the lines without a browser.

## Not checked

- The English by anyone but me.
- Print and PDF; tablet and desktop width; dark mode.
- The notes: only what chants.md says.

## Where I moved something

- "Quod si aliqua venerabilis Processio" stands before the Líbera in `rec`, where it is needed.
- "Quando autem Defunctus est ad tumulum" (1913 p. 222; 1930 p. 220) stands at the way to the grave in `exa`.
- "Hoc idem fiat" (1913 p. 211; 1930 p. 209) stands at the head of `abs` for a lay person.
Each keeps its own page in src.

## Left out on purpose

- The Office of the Dead and the Mass (task). The procession on All Souls' Day (1913 pp. 292-300; 1930 pp. 290-298) and the weekly procession for the dead (1913 pp. 300-302; 1930 pp. 298-300), with their verses and prayers: they are not a burial. The one of 1913 for All Souls is already on the processions page.
- **Overlap with viat:** the rubrics of the washing stand inside the Commendation after the death (1913 pp. 185-186, 188; 1930 pp. 183, 186). I have the rubrics, viat has the Commendation itself. If viat has them too, one of the two should go.

## To put it in

1. `tools/rites/burial.py`; in build.py import it and add `burial.RITE` to RITES.
2. js/rites.js: run js-patch.py, or make the same changes by hand (the lead was working on that file; every replacement in the script stops with an error if its place is gone). It adds the tab, the short names of the parts, the defaults, the settings, and the page number of a woman.
3. need.json has no entry for burial. The books name for it: "Albs, stoles and maniples; for the exequies a black cope" (1913 pp. 192, 302-303; 1930 pp. 190, 300) and "Holy water, thurible, cross, two candles; the pall; the Processional" (1913 pp. 188-193; 1930 pp. 186-191).
4. No notes are attached. Omnis spíritus and In conspéctu could take the files named in chants.md after a proof reading; Sit nomen differs at "Dómini".
