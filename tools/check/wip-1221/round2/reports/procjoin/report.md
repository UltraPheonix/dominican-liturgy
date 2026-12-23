# procjoin: the Processions page, whole (23 Dec 2026)

**State: ready to go live. Local commit in /tmp/wt-p on live v640 (178b0320). Nothing pushed.**
List for the push: `push_files.txt` (files only, none deleted). Built files among them: processions.html, data/search.js, data/rites/chant.json.

## What is in
- 27 sections, 290 scores: proc1, proc2, proc3, and the second reader's fixes.json, fixes2.json, gabc/, newb/, newa/. Every `old` was found the stated number of times.
- NOT in, as ordered: `newb_decide/` (four versicles; Joseph's yes).
- Your decisions: O spem miram with B flat and its note; the Te Deum of tedeum_en.json (30 lines compared by script); the Salve Regina of p. 90 exact; "familiars" for familiáres.
- æ without accent on the whole page (his fix 3). The tools that make the tones (tools/proc/gen_*.js) now write the same files as the corrected ones, so a new run undoes nothing. gen_ex.js needs `EX_MONO=recto EX_MONO_FINAL=1`.

## How the page is now
- First a list in eight groups: Sundays; Our Lady; the seasons and feasts of the year; the dead; every month; to the altars; for any need; rules and other chants.
- Each procession opens on its own place. All links are as they were (#ascensio, #defuncti ...); new ones for each Saint (#proc-thomas), each chant to our Lady (#bmv-alma) and the parts of a procession.
- Folded under their names: the order of the procession, the 14 Saints of the Order, the 6 kinds of other Saints, the 12 chants to our Lady, the prayers for rain, peace and so on, the hymns of the Holy Name, the chants of 1930.
- Long ones have the bar of Sacraments + Rites ("3 of 5, Third station").
- Settings behind one button: language (the four of the site), rubrics (as in the book / English only), chant (notes / words only). Print: a window as on the Rites page; prints what is open.
- Our remarks (misprints, editions, where notes come from) stand under "About this text" at the foot of each procession, none among the prayers.
- Under the notes the Latin words are not shown a second time when they are the same (compared word by word at the build); they stand in the page all the same and show with "Words only".
- A rubric that sends to another procession has a link under it. Our "(above)" and "(below)" are gone, since nothing stands above any more.

## The corrected chants elsewhere
| Changed file | Also used on |
|---|---|
| gabc/op13-tedeum, td13 and tdF in tools/rites/chant.py (strokes) | rites: habit, master, confrat, rosary, third; Library |
| gabc/op-pange-iii (E flat) | Holy Week (Triduum), Library |
| gabc/op-tantum-iii: **the same fault, found now** ("er-go"), corrected after the Triduum of 1927 p. 72 and the Antiphonary of 1933 p. 540, both seen | Holy Week (Good Friday), Library |
| gabc/op-hyf-op-pange-iii, op-hyf-op-tantum-iii (made from them) | Library |
| recsalve13 (strokes), recave13 (flat, liquescents) from the corrected files; recave30 (flat on the second "Ave", page seen) in tools/rites/chant_rec.txt | rites: convent |
| the rest of tools/proc/gabc | this page, and through it the booklets of Candlemas, Ascension, Corpus Christi, the Rogation days, All Souls |

## Tests
| Test | Result |
|---|---|
| Build twice | the same file |
| `node --check` on all scripts, also those in the page | right |
| tools/check/proc_ui.js (new): 27 processions, 4 languages, rubrics two ways, then words only; 390 and 1300 px, light and dark | 864 views, 0 bad, 0 errors, every score drawn, nothing wider than the screen |
| Links: 70 places named by the Mass page, the search and the booklets | all there |
| Mass page, 5 days, and 4 searches (Hyacinth, Adoro te, Candlemas, Litany of Loreto) followed to the page | right place each time |
| Print window: Ascension, St Thomas alone, altar of St Dominic (Latin only), Corpus Christi | PDFs made; looked at: 3 of 4 pages of the Ascension, all of St Thomas and of the altar of St Dominic, 4 of 13 of Corpus Christi |
| The booklets of the 5 days that read this page, 3 kinds each, live against new | all drawn, no errors |
| The six rites with changed notes (tools/check/rites_ui.js) | no errors; it calls the 32 px play buttons small, as it does on live |
| Pope's name in the prayer of p. 134, in words and notes | right |
| tools/check/ask_test.js | 80 of 80 |

After the last full round (four widths and lights) two sentences of the list were changed; the phone round was run again after that. With my own eyes: the list, 14 of the 27 processions, settings, print window, night. The other 13 (Candlemas, Easter, Rogation days, St Dominic, Assumption, chants to our Lady, Salve, other Saints, time of war, Te Deum, Rosary, altar of St Dominic on the screen, rules) only by script.

## What differs from live
`diff_live.txt`: all 9 live sections, item by item: 100 of about 840 items changed, every one a correction of the second reader, your decision, the æ, or a remark of ours moved to the foot. No live text or score is missing.

## Open, for you or Joseph
1. **Rites page at night on a computer: the chosen setting cannot be read** (words in the colour of the button; live now). Cure, one line in rites.html, `.rt .rt-rows .seg button.on`: `color: var(--paper) !important`. Not changed: not my file.
2. **All Souls in the booklets**: the procession now has its notes, so the priest's booklet grows from 36 to 63 pages and the choir's from 16 to 26 (nine stations, eight Gospels). Everything is drawn. If four stations are enough there, js/booklet.js needs a choice.
3. No choice of edition on this page: the text is that of 1913; where 1930 or the Cæremoniale rules otherwise, its words stand beside a line, with name and page. No maker wrote short rubrics; "English only" is what the page offers.
4. O sacrum convivium of the Office (data/chant/op/7187) has B natural in seven places where the Processional has flat. Not looked at on the page of the Antiphonary.
5. The Mass page links Candlemas, Ascension, Corpus Christi, Rogation days, St Mark and All Souls. St Dominic, the Assumption and Easter could be linked now (js/app.js procOf).
6. Status page, NOW.md and "What's new" are not touched.

## Not checked by me
- No text or note read again on the pages, except the places named above. The words "fi-li-i" of the Salve in the chant: the accent is hidden by the note on p. 89, left as it was.
- iPhone and Safari: only Chromium here.
- tools/ashes/check.py and tools/proc/check_page.py wait for all chants at once and no longer fit; tools/check/proc_ui.js takes their place for this page.
