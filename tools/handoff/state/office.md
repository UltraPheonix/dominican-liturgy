# Office helper — state (started 2026-12-03 08:50; stopped 11:15 at Joseph's request; resumed 12:00)

## RESUME HERE (session 2 stopped at Joseph's request — chunk 3 done, NOT pushed)
- fix/h01.json = 167 saints' prayers read by eye, 02-25 → 09-30 (plus 05-08 Apparition of St Michael = the 29 Sept. prayer by
  the rubric p. 452). Rebuilt; tools/check/office.py 1909 = 0 errors (prep_prayer 334 → 157 since the session began).
  Browser test office_page.py: see the last report to main.
- NEXT: task 5 from 10-02 Guardian Angels (v2 pdf ~909-919 Rosary pages already located in the OCR: Rosary prayer 'Deus, cujus
  Unigénitus' p. 827 ff.) → 11-26; then 05-24 Auxilium Christianorum (pdf 569-573, prayer not found yet); then the Commons eye
  check (first: 04-30 I Vespers of SS. Philip & James must take 'Beáti éritis', Common of Apostles p. 26*, per p. 432), then
  the rest of B in OFFICE_HANDOFF §3 order. Tools: tools/b09/eyetools/orat.py, add.py, at.py (at.py = crop by
  re-OCR line number).

## FILES FOR THE BIG PUSH (everything since v314)
- data/office1909/  (whole directory)
- tools/b09/build.py
- tools/b09/fix/h01.json
- tools/handoff/state/office.md
- tools/b09/eyetools/orat.py, add.py, at.py  (new reading tools; optional)
(tools/b09/pending/ holds only gate_patch.py, already applied and live; nothing else pending.)

## RESUME HERE (session 2, chunk 2 — after v314)
- v314 (ed0f158) live = tasks 1-4 + h01 through 05-26. h01_next.json merged and deleted.
- CHUNK 2 built (not pushed): fix/h01.json now 139 saints' prayers, 02-25 → 08-31, each with pdf + book page and the memoria
  rubric ('at'). build.py: comm_ant also takes a verified memoria versicle (laud.vr / v1.vr / v2.vr) — Tiburtius 08-11
  (p. 684) and Sabina 08-29 (p. 737) print their own ant. + V. office.py 1909: 0 errors; prep_prayer 264 → 180.
  WAIT for main's push confirmation before the next rebuild.
- NEXT (task 5 continued): prayers from 09-01 Philumena / Giles (v2 pdf 827), 09-02 Stephen of Hungary (828), 09-03 Bl. Guala
  (830), then on to 11-26 (list: run the 'todo' snippet = calendar titles 02-25..11-26 without an 'oratio' in fix files).
  Also left open: 05-08 Apparition of St Michael (p. 452 → 09-29's Office), 05-24 Auxilium Christianorum (pdf 569-573).
- Found for the ranking engine (not implemented): St Mary Magdalene has a simple octave (memoria with own antiphons at Lauds
  'O mundi lampas' and Vespers 'In diébus illis' on 07-23 p. 618 and 07-29 pp. 630-632); Assumption omits the Memoria of
  St Lawrence at both Vespers and Lauds (p. 689); Invention of St Stephen's prayer has a short conclusion when followed by
  another Memoria (p. 642), likewise the Assumption octave prayer (pp. 698, 715); 06-23 Vespers shows a ferial Vespers
  instead of I Vespers of St John Baptist (precedence approximate); St Joachim (Sunday in the Assumption octave, p. 705) is
  not in calendar1909.txt (movable).

## RESUME HERE (12:20 — session 2)
- TASK 1 DONE (not pushed): gate_patch.py applied to tools/b09/build.py (+ module-level `import latdict as LD`; + head_ok():
  lesson headings/homily headings/gospel incipits are gated together with the lesson text, so 'Papa}.' / 'Grcgdrii' headings
  no longer leak). Rebuilt (253 day files changed). office.py 1909: markup 0, stray 0, duplesson 0, hours4 0; only 'N.' 8 hits
  on 4 days left. ~650 garbled Matins lessons now 'in præparatione'; 7 Matins with doubled lesson sets now placeholders.
  office_page.py on 8 dates x 2 rites x 2 sizes: 0 problems. Sent to main; WAIT for push confirmation before the next rebuild.
- Side effect to note: a garbled commemoration antiphon now falls back to the Common's (e.g. 2027-05-05 Pius V: 'In civitáte
  Dómini…' instead of the garbled proper 'Pii nomen…'), to be replaced when the saint's page is read.
- TASKS 2-4 EDITED, NOT YET REBUILT (waiting for main's push confirmation of task 1):
  * fix/h00.json +26 prayers read on the scans (all 14 crops + the 8 'not found' + memoriae Marcellinus & Peter 06-02, Remigius
    10-01, Seven Brothers 07-10, Procopius 07-11 with 'at' v1+laud): pages in each entry. 08-05 Snows: the feast p. 656 prints only
    lessons ('ut in Festis B. Mariæ V., pag. 1*'); its prayer 'Supplicatiónem servórum' is printed at its Memoria p. 655 (pdf 737).
    07-22 Magdalene: 'Largíre nobis clementíssime Pater' (p. 613, pdf 695) replaces the wrong 'Tuórum corda fidélium'.
    The 4 Crowned (11-10) print the Common's 'Præsta… gloriósos Mártyres' in full (p. 968): recorded as read.
  * Task 3 (07-21 Vespers): build.py comm_ant now takes a commemoration's own antiphon ONLY from the fix files (laud.bened,
    v1.magn, v2.magn), never from the machine reading (offices1909 misfiled Magdalene's 'In diébus illis: Múlier' under Jerome
    Emiliani; his Office p. 609 prints only prayer + lessons). Jerome then gets the Common's 'Similábo eum viro sapiénti'
    + V. Amávit eum, checked on v1 pdf 1384 (p. 78*; p. 81* sends Conf. non Pont. to Conf. Pont. 67* ff.).
  * Task 4 'N.': 04-26 BB. Dominic & Gregory: h00 'v1.vr' + 'al' = 'Oráte pro nobis beáti Domínice et Gregóri.' (pp. 409, 413);
    build.py adds Paschaltide allelúja to a verified 'al'/'v1.vr'; with_proper ignores versicle-only keys for the lesson rule
    (XL). 06-08/09 'beátæ N.' goes with Bl. Diana's own prayer (v1 p. 1204). 09-05 'Ord. N.' = Ordinis Nostri as printed in
    the Calendarium p. xxix (v1 pdf 33): tools/check/office.py exempts 'Ord. N.'.
  * Task 1 pushed live as v311 (61f4e14). REBUILT 13:40 with tasks 2-4 + fix/h01.json (55 prayers 02-25 → 05-26):
    office.py 1909 = 0 errors (N 0, stray 0, markup 0, duplesson 0, hours4 0); prep_prayer 334 → 264. Sent to main; WAIT for
    that push before rebuilding again. Do not edit h01.json until then (new readings go to /home/claude/b09work/pending.json).
- TASK 5 (B, saints' prayers first) in progress: fix/h01.json, calendar order; tools in /home/claude/b09work (orat.py MM-DD STEM
  1 MINPDF = locate by the re-OCR + crop; add.py = append an entry; both copied to tools/b09/eyetools/; FIXOUT=path redirects add.py).
  8 more prayers read and saved in tools/b09/pending/h01_next.json (Caracciolo, Norbert, Bl. John Dominici, Bl. Stephen Bandelli,
  Anthony of Padua, Basilides et Soc. [v1,laud], Angela Merici, Medard [v1,laud]): merge into fix/h01.json AFTER main confirms the
  push of the 13:40 build, then continue from 06-09 Primus & Felician / 06-14 Basil. Done through 05-26 except: 05-08 Apparition of St Michael
  (p. 452: 'Omnia quæ hic notata non sunt fiant sicut in præcipuo festo S. Michaelis, die xxix. Sept.' → use 09-29's prayer
  when read), 05-24 Auxilium Christianorum (v2 pdf 569-573, prayer not yet found). Located, not yet saved: 06-05 Caracciolo
  (v2 pdf 597), 06-06 Norbert (v2 pdf 599).
- Found for the Commons/ranking step: 04-30 Vespers (I Vespers of SS. Philip & James) shows the Magnificat 'Fíliæ Jerúsalem…
  Mártyrem cum coróna' (TP Common); p. 432 (v2 pdf 514) prescribes 'Beáti éritis' de Communi Apostolorum p. 26*.
- Rubric noted for the ranking engine: p. 78* — several Confessor memoriae at II Vespers take 'Confessor Dómini', 'Iste Sanctus',
  'Ecce vere Israelita' and the versicles in order I-III (not implemented).

## RESUME HERE (session 1)
- LIVE as v299 (commit 62aa45a): the commons1909-v2 Office work, the psalm fix, fix/h00.json (36 prayers checked on the scans),
  tools/check/office.py, tools/check/office_page.py. Nothing in data/office1909 or tools/b09/build.py has changed since.
- NOT APPLIED YET: tools/b09/pending/gate_patch.py. It hides unchecked machine text that isn't clean (Temporale lessons and
  responsories, TP short propers, san_oratio prayers, commemoration antiphons, and lesson sets with a lesson number twice),
  using machine_ok() = no stray OCR character and no unknown word, saints' names allowed. This is the rest of TODO A
  (check: 12 markup, 148 stray, 42 duplicate lessons, 2027-05-03 Matins over 4%). To do:
  `python3 tools/b09/pending/gate_patch.py && cd tools/b09 && python3 build.py` (~3.5 min); then
  `python3 tools/check/office.py` (errors should drop to the 'N.' ones);
  `flock /tmp/browser.lock python3 tools/check/office_page.py` (server on :8765). If TP('oratio_week') coming back None breaks
  week_oratio, fall back to the placeholder. Then send main the file list.
- Eye work in progress (not yet in any fix file): prayer crops made by tools/b09/eyetools/ocrop.py for the feasts that now show
  their Common's prayer (question 3 below). Read and transcribe:
  v2 1032 BB. Jerome, Valentine et al. (crop cut at the bottom: the prayer continues in the next column/page), v2 1050 Four Crowned,
  v2 587 Alphonsus Navarrete (cut), v2 590 Sadoc, v2 581 Peter Sanz, v2 625 John & Paul, v2 767 Hippolytus, v2 875 Cornelius &
  Cyprian (cut), v2 877 Januarius (cut), v2 890 Cosmas & Damian (cut), v2 922 Eustace, v2 954 Denis, v2 886 Our Lady of Mercy,
  v1 1290 BB. Diana, Cecilia, Amata.
  Not found by ocrop yet: 05-29 BB. William et Soc. (v2 584), 07-09 SS. John et Soc. (v2 672), 07-11 BB. Ignatius Delgado et Soc.
  (v2 678), 09-22 Maurice (v2 883), 10-21 Ursula (v2 979), 07-22 Mary Magdalene (v2 694; the prayer on the site looks
  like Bl. Villana's), 08-05 Our Lady of the Snows (v2 738), 10-24 Raphael (v2 986).
  Rebuild the crops: `flock /tmp/browser.lock python3 tools/b09/eyetools/ocrop.py v2 1050 coronat` (VOL PAGE STEM) or
  `tools/b09/eyetools/crop.sh VOL PAGE L|R|F Y0% Y1% [DPI]`; tools/b09/eyetools/findpg.py 'MM-DD|STEM' finds the pages.
  Write the results into tools/b09/fix/h00.json (or a new h01.json): key = the calendar1909.txt title; 'pages', 'oratio';
  'at': ['v1','laud'] for memoriae limited by their rubric.
- Environment after a restart: scans from CMAA (curl Breviarium-1909-1/2-optimized.pdf → /home/claude/dl/b09/b1.pdf, b2.pdf;
  symlink /tmp/b09/b1.pdf, b2.pdf, v1.pdf, v2.pdf); /tmp/b09/ocr from tools/b09/ocr/*.txt.gz (command at the foot of reocr.sh);
  gunzip tools/b09/ref/*.gz into /tmp/b09/; Divinum Officium sparse clone at /home/claude/divinumofficium/divinum-officium
  (`git clone --depth 1 --filter=blob:none --sparse https://github.com/DivinumOfficium/divinum-officium.git` then
  `git sparse-checkout set web/www/horas/Latin web/www/horas/English`), needed by build.py.
- Then continue B in the order of the plan below.


Scope: office.html (content/markup only; styling = restyle helper), js/office.js, data/office*, tools/b09, tools/office.
Task from main: TODO.md A (1909 live errors) then B (1909 finish); survey; Office check script (TODO 31). Do NOT push.

## KEY FINDING (read first)
- tools/TODO.md A/B is from 26 Nov. The Office chat's later work (eye-checked saints, verified-only build, re-OCR, propers)
  is on origin branch `commons1909-v2` (local branch `office-v2`). Its handoff = tools/OFFICE_HANDOFF.md (now in the tree).
  tools/handoff/README.md "PHASE 3: OFFICE": Joseph asked to publish that branch at the start of the Office phase.
- main and the branch have NO common ancestor → ported with `git restore --source=office-v2 --worktree -- tools/b09
  data/office1909 tools/OFFICE_HANDOFF.md` (worktree only, nothing staged). Kept main's office.html / js/office.js (branch older).
- Environment (recreate after restart):
  * scans: /home/claude/dl/b09/b1.pdf, b2.pdf (CMAA Breviarium-1909-1/2-optimized.pdf); /tmp/b09/{b1,b2,v1,v2}.pdf symlinks
  * /tmp/b09/ocr: restore with the command at the foot of tools/b09/reocr.sh
  * /tmp/b09/latdict2.json, latcnt3.json: gunzip tools/b09/ref/*.json.gz
  * Divinum Officium sparse clone: /home/claude/divinumofficium/divinum-officium (web/www/horas/Latin+English), needed by build.py
  * /tmp/b09/crop.sh VOL PAGE L|R|F Y0% Y1% [DPI] → page crops in /tmp/b09/eye; /tmp/b09/dump.py, pr.py (day dumps)
  * build: `cd tools/b09 && nice python3 build.py` (~3.5 min)
- Page offsets: v2 Sanctorale book page = pdf − 82 (p. 396 = pdf 478; p. 982 = pdf 1064); v1 Sanctorale = pdf − 86.

## Survey: what the Office page does today
- office.html + js/office.js: date bar, 8 Hour tabs, Options (rite 1954/1909, chant, priest presides, date). Data are pre-built
  per day: data/office (1954 = Divinum Officium OP 1962 data adapted; blocks + per-day patches 'p' for priest; runtime
  seasonal transforms: Te lucis doxologies, Lent responsory, BVM Compline, Christmas/Easter/Holy Week Compline, preces)
  and data/office1909 (generated complete by tools/b09/build.py; shown untouched). Psalms load as shards (§NN.key).
- 1909 = psalter + ordinary complete; Advent short propers; saints from Commons + eye-checked proper pieces; prayers of
  unchecked saints from the old OCR pipeline (san_oratio); Temporale proper days (Christmas, Triduum, Paschaltide...) and
  many lessons are 'in præparatione'; Martyrology placeholder at Prime; no ranking engine (precedence approximate).

## Done
- Ported the branch (above). Rebuilt data/office1909 (reproduces the branch build except 8 days).
- NEW LIVE BUG FIXED: build.py psalm_lines dropped DO half-verse lines ('92:1a'): 50 psalms short, Ps 99 empty. Fixed
  (letters stripped, inline '(4a)' cut, as data/office/psalter). Rebuilt; check: 0 empty shards.
- tools/check/office.py (TODO 31) written: both rites; errors (empty, missing, shard, markup, stray, N, runon,
  wrongprayer) and warnings (placeholders by kind, noname, hours4, unknown words). `--list KIND`, `--json`.
- Scans read (prayers): Bl. Lucy 11-16 (v2 pdf 1064, p. 982); Bl. Clare 04-17 (478, p. 396); Bl. Albert 05-13 (546, p. 464);
  Bl. Giles 05-14 (547, p. 465); St Alexius 07-17 (686, p. 604); St Jerome Emiliani 07-21 (691, p. 609); Praxedes memoria
  (692, p. 610; 'In j. Vesperis et Laudibus'); Bl. Augustine of Lucera 08-08 (754, p. 672); Cyriacus memoria (755, p. 673;
  'In Laudibus'). Bl. Jordan 02-15 already verified in fix/b05.json.
- Sent status to main 09:30.

- Joseph 09:20 (RULINGS): (a) YES bring commons1909-v2 onto main; (b) YES 'In Laudibus' memoria at Lauds only.
- tools/b09/fix/h00.json: 36 prayers read by eye (A3 eight + 27 garbled/wrong prayers found by the check + memoriae of
  Praxedes, Cyriacus, Petronilla, Liborius with 'at' hours + Octave of St Catherine de' Ricci by the rubric p. 927).
- build.py: verified prayer first for commemorations; 'at' (v1/laud/v2) honoured; I-Vespers memoriae (v1_memoriae);
  fix entries merged key by key across files; a prayer-only entry does not change lesson handling.
- tools/check/office_page.py: browser check (both rites, 8 Hours, 390x844 + 1300x900): 0 problems on 7+3 dates.
- 10:40 sent file list to main for the push. DO NOT rebuild until main confirms the push.

## Doing
- Write fix/h00.json with those prayers; comm_rows to use verified prayers (PFIX[title].oratio) before san_oratio.
- Then: check-script hits (markup/stray = unchecked Commons/Temporale lessons → hide unless verified; wrongprayer list).

## Next
- Browser test (flock /tmp/browser.lock) 390x844 + 1300x900, both rites; then report A to main; then B in OFFICE_HANDOFF §3 order.

## Found, not mine
- data/office (1954) has working-tree changes from another helper (not me).
- New design: the Office pill reads "Office 1954" while the 1909 Office is shown (localStorage officeRite=1909) — restyle/shell.
- 07-21 Vespers: commemoration of St Jerome Emiliani takes the antiphon 'In diébus illis: Múlier…' (Magdalene's): comm_ant
  uses the old machine entry; to check.

## Plan for B (order of OFFICE_HANDOFF §3, mapped to TODO B 5-11)
1. A leftovers: gate machine text (patch ready: /home/claude/b09tools/gate_patch.py — machine_ok() on Temporale lessons,
   responsories, TP short propers, san_oratio, commemoration antiphons; day_lessons dropped when a lesson number repeats).
   Apply only after main confirms the push; rebuild; check; browser test.
2. Saints eye pass (TODO B5 part): gaps Nov 27–Feb 23 (Desponsatio 02-11, Seven Founders 02-17, Aimo 02-21 lessons, Matthias
   02-24, Zdislava 11-28, 12-31…01-14, octaves), then 02-25 → 11-26 in calendar order (scratch/batches.json); prayers first
   for the ~240 saints still without a read prayer (fix/h0x.json), then lessons iv-vi legends, then full Offices.
3. Place the transcribed-but-unplaced pieces (Little Hours chapters, Compline antiphons, blessings, commemorations...).
4. Commons eye check (TODO B5): every Common vs scan, the 24 doubtful readings, Matins lessons/homilies, 'N.' left (06-09, 06-15).
5. Proper of Time (TODO B6-B8): Advent (O antiphons, Christmas Vigil) → Christmas–Epiphany (v1 pdf 284–373) → after Epiphany →
   Septuagesima–Passiontide → Holy Week/Triduum line by line → Easter–Rogations → Ascension–Corpus Christi → Sundays after
   Trinity with the summer historiae → Ember days, vigils.
6. Psalter and Ordinary eye check; preces; suffrages; Prime chapter office (Martyrology), Marian antiphons.
7. Other Offices (TODO B10): BVM, Office of the Dead, St Dominic (v1 1433–1510), special services.
8. 1909 ranking engine (TODO B9, Rubricae generales v1 pdf 40–70): concurrence, octaves, Saturday BVM, simplex/memoria, transfers.
9. Clean-up (TODO B11): placeholders out as parts land; tools/check/office.py clean.
10. Chant (GregoBase Dominican sources first; Jandel 1862 GB 35/36; 1933 books where identical).

## Questions for Joseph
1. ANSWERED 09:20: yes, commons1909-v2 merged (live v299).
2. ANSWERED 09:20: yes, a memoria printed 'In Laudibus' is at Lauds only (done with 'at' in the fix files).
3. OPEN: Saints whose own prayer has not been read yet (~240, mostly Aug-Dec) fall back to the prayer of their Common (e.g. 'Præsta…
   gloriósos Mártyres' for SS. John and Paul, Cosmas and Damian, the Japanese/Tonkin martyrs). The page may print a proper prayer.
   Keep the Common's prayer until each is read (current), or show 'Oratio in præparatione'?

## Joseph answered 3 Dec 09:59 (see RULINGS.md, last section) — apply before resuming

## Note from the 1954 Office helper (3 Dec, afternoon)
- js/office.js (shared): drawRow now prints a small page citation under a block when the day has `k` (day.k[la id], only
  on 1954 days rebuilt from the 1924 Breviary, rite '1954' only); the footer source line has a third form for days with
  `src: 'b24'`. 1909 paths untouched; markup ids unchanged.

## Joseph answered the open questions on 3 Dec 14:12: see RULINGS.md (last section) before resuming
