# ps09: the psalter of the 1909 Office against the page (22 Dec 2026)

Nothing on the site was changed. The Latin psalter files of /tmp/wt-push2 are the same now as when they were read.

## Files
- **fixes.tsv**: 197 rows, each with context, both volumes' pages, days of use and kind (word, stop, capital, flex, division, G = Israel).
- **fixed_lines.tsv**: the same for the psalter files as whole lines, old and new (153 Latin lines, and 2 English lines of Ps. 21), ready to apply.
- **misprints.tsv**: 17 places where the book itself seems wrong. Nothing is to be changed on the site for them, but Ps. 77:28 needs a decision.
- **variants.tsv**: 10 places where vol. 1 differs from itself between its printings of one psalm.
- **other_printings.tsv**: stops and flexes that differ in the 765 other printings (Proper, Common, Office of the dead). MACHINE READING ONLY: not proposals.
- **coverage.tsv**: every text, days, a day and Hour, page, how it was read. notes_eye.txt: working notes.

## What was compared
183 psalm and canticle texts are used (426 days), and with them the Te Deum, Ps. 116 of Prime and the Invitatory psalm. All 183 were found whole in the Psalterium of both volumes; none lacks a verse at the beginning, in the middle or at the end.

1. Machine reading of both volumes aligned with the site by program: 938 words with a difference.
2. Each of the 875 that lie in the first printing of a text was looked at on the image of both volumes. The other 63 lie only in a further printing inside the Psalter; those of stops in vol. 1 were settled on the image, those of an accent on i were mostly not looked at singly.
3. Every text read whole by eye once in vol. 1, at about 450 px a column (LESS than the 700 px asked), the site's words under each printed line.
4. The 38 texts said on 400 days or more (Compline, Prime, Terce, Sext, None, Lauds, Magnificat) read a second time at 700 px without the machine's marks, and the Te Deum at 700 px. This second reading found nothing new.
5. All proposed corrections of the psalter files (but for Israel) looked at once more on both volumes. The corrected text was then compared again with both machine readings: only slips of the reader, the misprints and the variants listed here were left.

## What was found
- **Daily texts are sound.** In the psalter files the only correction in them, Israel apart, is 118:111 Hereditáte.
- **Words** (all in both volumes): 77:50 "et" is missing; 77:28 suórum for eórum; 32:15 singillátim; 72:2 pene (twice); Deut 32:38 lacténtem; Isa 12:4 "in illa die" for "in die illa"; 12:1 oblivísceris; fœnum (10 places), prœlium (5), hereditáti, áeris, fenerátor, fetántes, fetósæ, Bucináte, Ismaelítæ, Zebee.
- **Seven flexes missing**: 51:8, 76:17, 106:26, Deut 32:29, 32:53, 32:58, and 21:11; four more in the Quicúmque.
- **Division**: 21:10-11. "In te projéctus sum ex útero" begins v. 11. The English must move with it (given).
- **Quicúmque** (40 days): 30 places, above all "sanctus" with a small s, and stops.
- **Stops** still those of 1924: 24:1, 27:9, 32:22, 44:11, 58:15, 80:4, 107:3, 107:7, 128:6, 129:1-4, 130:1, 131:1, 134:15, 134:18, 139:2, Exod 15:2 and others; brackets at 88:51.
- **Outside the psalter files**: Te Deum, 10 places (392 days); Prime Ps. 116 "Laudate" without its accent (423 days); Invitatory: "veníte adorémus" without a comma, "Dómino:" and its Glória Patri without asterisks.
- **Israel**: the book prints no diaeresis. 68 places in the psalms and canticles, and Mísael (kind G in fixes.tsv). The rest of the 1909 Office mostly has Israel already, but 16 day-texts still have Israël (e.g. 2026-12-24 Matins "In Israël magnum nomen ejus").

## For the lead to decide
1. **"Spirítui sancto"** with a small s in every Glória Patri: so in all 36 places where the machine reading has it in the two volumes, 3 seen on the image. It touches every Hour.
2. **77:28 "castrórum suórum"**: followed as printed; it may be a misprint for eórum.
3. **Magníficat 1:54**: "suæ." (p. 129) or "suæ," (p. 147, to which the Common sends). I would take p. 147.
4. **Ps. 150:4**: the site has the comma of the ferial printings (chordis, et), everywhere else in Pss. 148-150 the stops of Sunday.
5. The Invitatory's "Dómino:" does not hold for the Little Office of our Lady (p. 159*, comma).

## Doubtful or not checked
- **í and i.** Where the machine saw no accent I looked. Where both the machine and the site have í and the page may have only a dot, only the reading by eye would show it, and at that size it can escape. Accents plainly missing on the page are listed in misprints.tsv and kept on the site: that list is not complete.
- **32:20**: "noster" has a worn letter in both volumes (nester?).
- Vol. 2 was not read whole by eye: only its machine reading, and its image at the differences. No difference of words between the volumes was found.
- The stops of psalms as printed again in the Proper and Common were not checked on the image. The site uses one text of each psalm everywhere.
- The verse numbers are the site's own; the book prints none.
- **English**: verse numbers agree in all texts and no verse belongs to another. In Ps. 94 the English has no asterisks. A quick comparison by program, not a proofreading.

## An accident to know of
At 12:22-12:24 I moved the folder "pg" (169 page pictures of another helper) out of the shared scratchpad with my own files, saw it and put all 169 back within about two minutes. A script that wanted them in that moment may have failed. My files are now in the subfolder ps09.
