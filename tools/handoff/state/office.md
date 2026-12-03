# Office helper — state (started 2026-12-03 08:50; updated 09:35)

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

## Questions for Joseph
1. OK to bring the commons1909-v2 work onto main (unchecked saints' lessons then show 'in preparation')?
2. Memoriae printed 'In Laudibus' only (Cyriacus 8 Aug, p. 673) / 'In j. Vesperis et Laudibus' (Praxedes, p. 610): the build
   puts commemorations at Lauds and Vespers. Follow the rubric? (Default if no answer: follow it, once the engine places them.)
3. Saints whose own prayer has not been read yet (~240, mostly Aug-Dec) fall back to the prayer of their Common (e.g. 'Præsta…
   gloriósos Mártyres' for SS. John and Paul, Cosmas and Damian, the Japanese/Tonkin martyrs). The page may print a proper prayer.
   Keep the Common's prayer until each is read (current), or show 'Oratio in præparatione'?
