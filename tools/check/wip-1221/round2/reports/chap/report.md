# chap: the Chapter, elections, Master of Theology, visiting the sick, bride and groom, the refectory, rules for blessings; preparation and thanksgiving at Mass (22 Dec 2026)

Base 8be41cbd; the patch also applies to origin/main 788e8e0a.

## What is handed over
- `files/`: 14 new files (tools/rites/caer_text.txt = every text with its page; caer.py; caer_tones.js/.json; data/rites/visit, chapter, gencap, election, excom, magister, nuptial, refectory, rules .json; tools/prayers/prayers_brev.py).
- `chap.patch`: 8 changed files (js/rites.js, tools/rites/build.py, chant.py, need.py, data/rites/chant.json, need.json, tools/prayers/build_prayers.py, prayers.html).
- `on_third/`: the six files that clash with third.patch, already joined: main 788e8e0a + third.patch + the js and need fixes of revthird + mine. So: third first (with its fixes), then files/, then on_third/ over it, then the two prayers files from chap.patch, then `python3 tools/rites/build.py`. rites.html and sw.js: mine does not touch them.

## What stands
Cær. = Cæremoniale 1869 (pdf = page + 27). Br. = Breviary 1909 vol. 1 / 1924. Form. = Formularium 1913. Proc. = Processionarium 1913.

| address | rite | pages |
|---|---|---|
| #chapter | the daily Chapter: Pretiosa, reading, the dead, sermon, Pope and benefactors, faults | Cær. nn. 1847-1858, pp. 555-558; Br. 1909 pp. 25-27, 198*-205*; 1924 pp. 20-21, 173*-181* |
| #gencap | the General Chapter: prayer for it, procession, celebration, absolutions | Cær. nn. 1831-1838, 1859, pp. 551-553, 558; Br. 1909 p. 202*, 1924 p. 177* |
| #election | Master, Provincial, Conventual Prior | Cær. nn. 1839-1846, pp. 553-555; Br. 1909 pp. 203*-205* |
| #excom | absolution from excommunication in the external forum | Cær. nn. 1860-1862, pp. 559-560; Form. pp. 122-124 (switch) |
| #magister | promotion to Master of Sacred Theology | Cær. nn. 1808-1811, pp. 538-541 |
| #visit | visiting the sick | Br. 1909 pp. 236*-239*, 1924 pp. 201*-205*; Form. p. 63; Cær. nn. 1902-1904, pp. 574-576 (folded) |
| #nuptial | blessing of bride and groom at their Mass | Cær. nn. 1886-1887, pp. 568-569; Missal 1939 pp. 96*-97* |
| #refectory | the table as the friars keep it: dinner, fast, supper, collation; Triduum, Easter time | Cær. nn. 1863-1873, pp. 561-564; Br. |
| #rules | rules for journeys, blessings, relics | Cær. nn. 1874-1876, 1882, 1889-1897, pp. 565-572 |
| prayers.html | Præparatio ad Missam, Gratiarum actio post Missam | Br. 1909 pp. 226*-232*, 1924 pp. 189*-196* |

- First page: new groups "The Chapter and the Order" and "Marriage"; #excom under Penance; #visit with the sick; #rules under Blessings.
- The Cæremoniale names most texts by their first words. One plain line at the top of each such rite says so and says where the rest is from; every line has its page when the rubrics are in full.
- The Cæremoniale's blessings of travellers, of superiors, of the preacher and the short table blessings were already on the site in the Breviary's words. They are not repeated. The vesting prayers were already in prayers.html, from the Missal.

## Compared
- **Art. V § V (Cær. nn. 1929-1932, p. 584) with viat2:** rubrics only, the same substance as the Processionarium: friars called to dying lay people; the questions "notatas in Processionario per ordinem, morose et distincte"; the Protestations; in the agony the prayers to our Lady and the Passions, "vel omnes, vel aliqua earum, etiam repetendæ"; then the Commendation as for a friar. It prints no text of its own. Nothing added.
- **Passion canticle (Cær. nn. 1899-1901, pp. 572-574):** left to proc3, who has its notes. The Cæremoniale differs: no "ad singulos Inceptionem faciendo"; the verse "Tradidit spiritum" is sung higher, as in the Passion of Palm Sunday; the Cantor follows "in sexto tono" with the same pause; it spells "Exurge".
- **Elections:** proc3 has #master and #prior from 1913/1930 and already quotes the Cæremoniale's added rubrics. My #election is the Cæremoniale's own form.

## Chant
- Set from the tones the Order prints (Proc. 1913): psalms p. 388 § X; versicles pp. 395-396; prayers, Jube Domne, blessings, Tu autem pp. 407-409, 413. These are set by the printed rule, not printed note by note at these places.
- Recordare Virgo mater: read from Proc. 1913 p. 87, compared by eye with 1930 p. 88. Media vita, Veni Sancte Spiritus, Regina cæli: the scores already on the site.
- Without notes, because no Dominican page seen prints them or shows where the voice falls: Oculi, Edent, Confiteantur, Memoriam; the blessings Regularibus disciplinis, Mensæ cælestis, Ad cenam, Largitor; Benedicamus Domino, Kyrie, Gloria at table; "Requiem æternam dona eis" after the psalms; the Psalm Ad te levavi in the prayer for the General Chapter (its versicles and prayers are read: "legendo"). The prayers with the sick, for bride and groom, at the promotion and in the absolutions are read.
- Proc. 1913 p. 388 does print a tone for the psalms at the Pretiosa. The note in tools/hw39/gen_quad6h_prime.js ("No Dominican book gives a tone", Ps. 116) should be corrected; the notes there agree with it.

## How it was checked
- Cæremoniale: every page used was seen; the Latin was then compared by machine with the text of the same pages: only faults of the machine reading differ. Breviaries: both editions compared by machine with accents; seen on the page except 1924 pp. 189*-196*, 205* and 1909 p. 232*.
- Short rubrics compared with the full ones; four that said less were filled out.
- Browser: all nine rites, the first page and prayers.html at 390 and 1300 px, short rubrics and (some) full: no script error, no sideways scroll, no stray mark; looked at on both widths. The joined state (on_third) at 390 px: first page, my nine rites, the seven of third, #habit, #veil, blessings: no error, no sideways scroll. Its computer width was not run.

## Not checked
- **The nuptial prayers against a page.** They come from the machine text of the Missal of 1939; I saw no image. Please have pp. 96*-97* read before this rite goes live.
- A second reader for the English and for the notes. The print window, dark mode by eye, English-only view, an iPhone.

## Not given, because no book at hand has it
- The blessing of the pilgrim's scrip and staff (Cær. n. 1874: only in the Collectarium). The Collectarium itself: "Oratio Absolve" (p. 326) and "Prætende" (p. lvj) in the General Chapter are the prayers that begin so in the Breviary; a note says so at the lines.

## For decision
1. Elections: keep #election (1869) beside proc3's #master and #prior, or make it their third edition? I would do the second; until then the first page would show both.
2. Is chant set by the books' printed rules wanted at the versicles, psalms and prayers? The page says how it was made. In #chapter, #election and #refectory a setting turns the notes off.
3. Under these rites stands the sentence "The law now in force decides who may use them", as under the others.
4. "Carissima" and the plural forms with the sick follow the Breviary's own rule; a note says so.

Misprints of the books kept, with a note: "instituti" (Cær. p. 539), "Prælatis regularibus … valent" (p. 570).
Not done: search index, status page, What's new, sw.js, the same paragraphs on caeremoniale.html.
