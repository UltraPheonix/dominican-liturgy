# Master to-do: dominicanrite.com

Started 13 Dec 2026 with Joseph. **This is the one list for the whole project.** The older lists (tools/TODO.md, the
"Status" sections of tools/OFFICE_GOAL.md) are history; anything still open in them is copied here.

## Rules for this list (Joseph, 13 Dec 2026)
0. All standing project rules are collected in RULES.md (16 Dec 2026); the current state and resume point are in NOW.md.
1. **When a task is done, it is checked off here in the same push**: `- [x]`, with the date and the site version,
   e.g. `- [x] … (done 14 Dec 2026, v470)`. Never delete a task. If it is dropped, check it and say why.
2. "Done" means done by the project rules: Dominican books only, nothing invented, every line checked against the page,
   tested (pw.py sweep, phone check), and live.
3. New work found along the way is added here at once, in the right section.
4. `(verify)` marks an older task whose state was not re-checked when this list was made. Check it, then tick or keep it.
5. Joseph decides: a question for him is marked **ASK**.

---

## 1. 1909 Office: get the machine readings onto the site safely

> **PAUSED 16 Dec 2026, 16:25; RESUMED 17:59 (Joseph: "Continue").** The three helpers resumed from their HANDOFF.md; the 20-24 Dec
> helper owns all shared edits to assemble24.py (shared fixes and 17-19 Dec first).
> Helpers stopped at a clean point, work uncommitted in worktrees, each with a HANDOFF.md:
> /tmp/wt-f54 (1954, 20-24 Dec), /tmp/wt-g54 (1954 saints builder sancti24.py, 14-31 Jan 2027),
> /tmp/wt-c54 (1954 Christmastide proper24.py: 24 Dec evening - 13 Jan; Innocents Te Deum engine fix).
> Copies of each worktree's uncommitted files: laptop ~/Desktop/overnight/wip/. On "continue": review each
> HANDOFF, verify (rebuild byte-identical, check54, browser check, eye-check a piece per kind), push; resume the helpers.
> Found by the helpers before the pause (each with its page; apply on resume):
> - LIVE 12-17..19: Matins lacks "V. Dómine lábia mea apéries" (p. 1, pdf 77; p. 348) and "Pater noster secreto ... V. Et ne nos
>   indúcas" before lessons j, iv, vij (p. 389, pdf 467) -- shared assemble24.opening()/lessons; Lectio de Regula at Prime = the Rule
>   of St Augustine text for the weekday, p. 400 (pdf 478-479) ("Séquitur in Régula beáti Augustíni"); p. 215, p. 395.
> - Engine: one Advent Memoria only at I Vespers of St Thomas (p. 1002; § XXXII.4); Vigil of Christmas no Preces (p. 250; § XLII);
>   Innocents no Te Deum on a weekday (p. 293) -- fixed in /tmp/wt-c54, unpushed; Vigil of the Epiphany: Te Deum, no Preces
>   (p. 346); Holy Name "Totum duplex II classis" (p. 322): engine has I classis.
> - Christmastide: Prime R. Jesu Christe with double Allelúia 25 Dec - 13 Jan (p. 267, 359; § XXVI n.2), not on the Innocents
>   on a weekday (p. 294); Compline R. In manus with double Allelúia, form p. 54; Pretiosa: the day's Gospel on the days of
>   p. 395, else p. 21 ("si Evangelium proprium in promptu non habuerint ... In princípio"); Rule days p. 21 "Quóniam ex præcépto".
> - Saints (sancti24.py, /tmp/wt-g54): 9-lesson Matins pieces (pp. 389-393), Te Deum after R. ix (p. 9), "Laus tibi Dómine" from
>   Septuagesima (p. 56); St Margaret of Hungary (canonised 1943) and St John Bosco: post-1924, in præparatione.
> - Open for Joseph: Our Lady's Lauds Memoria (pp. 132*-133* missing; Officium parvum p. 143* has "Spíritus Sanctus in te
>   descéndet" -- accept?); "N." forms (Hilári, Silvéster...); Pretiosa Gospel where the book prints none (p. 21 fallback?);
>   Holy Name rank in 1954; build54.py edits + fix/*_labels.json found uncommitted in wt-c54 (now in c54_save).
> - ANSWERED by Joseph 16 Dec 16:30: (1) Our Lady's Lauds Memoria: YES, use the Officium parvum, p. 143* (pdf 2043),
>   "Spíritus Sanctus in te descéndet" (take its V. and prayer from the same Lauds, cited); (2) Holy Name: YES, Totum Duplex
>   II classis as the 1924 book has it (p. 322, pdf 400) -- fix the engine.
> - Joseph 16 Dec 17:23 ("That would be accurate"): on resume, finish and push Christmastide and 20-24 Dec, then build BY KIND,
>   not by date: saints of every rank with the Commons, then Sundays and ferias per annum, then Lent, Holy Week, Easter, Pentecost.

- [x] 16 Dec 2026, v492: 1954 Office 20-24 Dec built (tools/office/b24/advent24.py: Advent IV, St Thomas, the Patronage of
      Our Lady, the Vigil of Christmas to None, its evening = I Vespers and Compline of Christmas via merge_eve.py); 1, 6, 7, 8,
      11 Jan (Circumcision, Epiphany, days within its octave; proper24.py); 17-19 and 25-30 Dec and the January saints rebuilt
      with the merged code (Incipit cites p. 1; psalm divisions numbered in full; "ut supra" at Compline). Engine: one Advent
      Memoria at I Vespers of St Thomas; no Preces on the Vigil of Christmas; Holy Name TD II cl.; Vigil of the Epiphany Te Deum,
      no Preces; Q2, Q3, Q5 done (Vigil of Pentecost Te Deum, p. 677). Rule probes: 0 failures (from 238). Reviewed: two full
      passes byte-identical (550 files), check54 0 failed on 27 days, browser 0 problems.
- [x] Q6 (vigils without a Mass): the 1924 Breviary prints no homily and no Memoria for them (pp. 1002-1008, Commune
      Apostolorum, Kalendarium p. [16] "Vigilia" only); a vigil on Sunday goes to Saturday (§ II.3, § XXXVII.2), in 2026 the Ember
      Saturday 19 Dec; the 1944 Ordo shows nothing. Nothing to add: CONFIRMED by Joseph 16 Dec 19:38 ("Yes, leave them out"). Q8: the three Ordo lines
      were misread or local (checked by eye): no change.
- [x] 17 Dec 2026 (propria-v524): English for the 1954 days, step 1 (the daily lines). tools/office/b24/en24.json (site English
      eye-checked, Douay-Rheims, 1959 Missal, AI marked); english() reads it after the day's own former file; 25,813 lines of the
      77 live b24a days filled by script (Latin unchanged). Step 2 done 17 Dec (propria-v526): December, 729 more lines. Next: January (see NOW § 8).
- [x] CHANT: the words under every Mass chant compared with the Graduale of 1950 (984 chants; every difference looked at on the page): 14 scores corrected (v681). What the book itself prints is kept (e.g. "gló-ri-o-se", "Be-né-dic", "circumdá-bant", "hýssopo", "Tri-bu-lá-ti-o-nes").
- [x] (done 24 Dec 2026, v683; the 66 pieces that no page shows are left) CHANT, UNDERLAY OF THE "Ta" SCORES (Fr Thompson's Antiphonale, read from the PDF): in about 70 pieces used in the Offices two syllables stand on one group ("eius, (hi/h)", "ánimam meam.(g)") and four have a syllable twice (Ta3-846, Ta4-998, Ta3-215, Ta2b-70). List: python3 of /tmp/qc/w50/twov.json. Split where the groups are printed apart; the others against the page of the Antiphonary (1933, 1862).
- [x] english(): make the English look-up deterministic (sorted, the day's own orig/ file first); today it follows the disk's
      glob order, so a fresh clone or the laptop could give other English for ~19 lines. Also: where no English exists, never put
      the Latin in the English column (01-30 Matins "Spécie tua"). **(after.sh and en_in.py give the same files at every run (checked again 24 Dec); no Latin stands in the English column.)**
- [ ] Question for Joseph: Blesseds in a Common printing "sanctæ N." (e.g. B. Margaret's invitatory, 26 Jan): "beátæ"?
- [x] Still to build (Christmastide): 31 Dec; 2, 3 (Bl. Zdislava: 1962 Breviary), 4, 5, 9, 10, 12, 13 Jan. January: 17, 24, 31 **Done: 24 Dec 2026: no "in præparatione" from today to 31 Dec 2027 in either Office (qc_office.py; the last few stand on days of Nov-Dec 2026 that are over).**
      (Sundays), 18, 21, 22, 23, 25 (Totum Duplex), 19 (St Margaret of Hungary, 1962 Breviary), 26 (feria).

- [x] 16 Dec 2026: the SAINTS' BUILDER (tools/office/b24/sancti24.py): first six days live, 14, 15, 20, 27, 28, 29 Jan 2027
      (Duplex feasts: St Hilary, B. Francis de Capillas, SS. Fabian and Sebastian, St John Chrysostom, St Peter Nolasco,
      St Francis de Sales), Commons by each feast's own rubric, nine lessons with Pater/Et ne nos/Jube domne (pp. 389-393),
      Te Deum "post nonum R." (p. 9), "Iste Confessor ... non sit natalis" (p. 75*). Reviewed: rebuild byte-identical, check54
      0 failed, browser check 0 problems. Held back: 16 and 30 Jan (Our Lady's Saturday Memoria at Lauds: use the Officium
      parvum as ruled for 19 Dec), 19 Jan (St Margaret of Hungary: from the 1962 Breviary, Joseph), and 17, 18, 21-26, 31 Jan
      (Sundays, Totum Duplex feasts with I Vespers psalms and double-Allelúia responsories, the feria of 26 Jan).
- [x] tools/check/office_page.py: a page that looks empty is looked at again after 3 s before it counts as a problem (the
      first 1909 page of a run loads cold and gave false alarms).

- [x] 16 Dec 2026: 1954 Office, 25-30 Dec built from the 1924 Breviary (tools/office/b24/proper24.py), reviewed by Claude:
      rebuild byte-identical, check54 0 failed, rule probes 1 (the known question), browser check 0 problems. Rulings: Prime
      R. Jesu Christe with double Allelúia 25 Dec-13 Jan (p. 267, p. 343; not on the Innocents on a weekday, p. 294); Compline R.
      In manus with double Allelúia (p. 54; pp. 267, 296); Innocents without Te Deum on a weekday (p. 293; engine fixed, Q4).
      24 Dec evening (I Vespers and Compline of Christmas) waits in dry/2026/12-24_vespers.json for the 24 Dec build.
- [x] JOSEPH'S DECISIONS 16 Dec 2026 18:20: (12) feasts added after 1924: Matins lessons (and what 1924 lacks) from the 1962
      Breviary (Browne), marked as such; (11) the pages missing from the 1924 scan: the 1909 Breviary's text, marked "1924 page
      missing from the scan"; (13) download and read the 1925 Martyrology (bc.dominikanie.pl edition 293).
- [x] JOSEPH'S ANSWERS to the engine audit questions (16 Dec 2026 18:22): Q1 follow § XXIX.9 (no Memoria of the Assumption
      octave day on the Immaculate Heart); Q2 YES, commemorate the Advent feria on Our Lady's Saturday; Q3 YES, her Memoria at
      the Friday Vespers too unless Friday was Duplex or higher; Q5 Te Deum on the Vigil of Pentecost, as the 1944 Ordo (cite
      the Breviary page once read); Q6 YES, keep the vigils without a Mass (homily/Memoria by § XXXVII.1); Q7 whole I Vespers
      of the Lord's octave days, as the Ordo; Q8 check those Ordo lines by eye first, then the rubrics; Q11 confirmed.
- [x] (done; the audit document brought up to date 25 Dec 2026, v705) Engine: implement Q2, Q3, Q5, Q6 (js/orank.js, with § and page); Q8 eye-check of the Ordo 1944 lines (18 Jan, 27 Sep, 16 Nov).

- [ ] 1924 scan, found by the page index (laptop: results/pageindex_breviarium_1924.json, 16 Dec 2026): printed pages MISSING
      from the scan: pp. 868-869 (after pdf 947), 928-929 (pdf 1005), 936-937 (pdf 1011), 1328-1329 (pdf 1405), 126*-127*
      (pdf 2025), 132*-133* (pdf 2031), 32-33 of the last part (pdf 2187); pages scanned TWICE: pdf 89-90 (pp. 12-13), 767-768
      (pp. 688-689), 1087-1088 (pp. 1012-1013), 1203-1204 (pp. 1126-1127), 2029-2030 (pp. 130*-131*). Check each by eye, find
      what the missing pages hold, and look for another copy of them. Checked by eye 16 Dec: pdf 947 = p. 867, pdf 948 = p. 870
      (pp. 868-869 missing, the week after Sunday III/II of November); pdf 1405 = p. 1327, pdf 1406 = p. 1330 (pp. 1328-1329
      missing: 9-10 June, BB. Diana, Cecilia and Amata / B. John Dominici). 1909: vol. 1 no gap; vol. 2 one gap, one doubled scan.

- [x] 16 Dec 2026, v480: the roadmap (status.html) shows a percentage and the technical state of every step; its figures
      are worked out afresh at every push (tools/status/status_data.py -> data/status.json; laptop figures in tools/status/manual.json).
- [x] Split the Breviary into feasts by the printed date on each page (running heads) and each feast's own heading,
      instead of matching calendar titles (the old split put St Agnes of Montepulciano's texts under St Hermenegild). **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] Per-feast checks before anything goes live: the saint's own name is in the prayer or antiphons, no other
      calendar saint's feast is in the chunk, and the laptop's two readings agree. Passing titles go in tools/b09/dots_ok.json. **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] Rebuild (tools/b09/build.py), count the gaps (prepcount), pw.py sweep, push. Machine texts are marked
      "not yet checked against the book" (Joseph's choice: live now, marked). **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] Feasts missing their own antiphons (~30), first: 11-07 B. Peter de Ruffia, 09-30 St Jerome, 09-10 St Nicholas **Done: the same count.**
      of Tolentino, 11-12 and 11-18 Dedications, 12-16 B. Sebastian Maggi, 11-20 St Felix of Valois, and the rest from prepcount.
- [x] Matins lessons still missing (~40 days). **Done: the same count.**
- [x] Christmas octave, days of the Temporale (12-31 and the others). **Done: the same count.**
- [x] Wholly proper Offices and octave antiphons. **Done: the same count.**
- [x] 16 Dec 2026, v474: labels of both 1909 volumes used (tools/b09/labels1909.py -> labels1909.json, read by build.py).
      Label accuracy against the eye files: 83.8% of 2,957 pieces under the right label (lessons 95%; II Vespers Magnificat
      always labelled as None), 95.5% of words identical. Placeholder uses 2010 -> 1322 (prepcount).
      a) 15 feasts "missing their own antiphons" print none (Oratio and lessons only, rest "de Communi"; checked page by page):
      the old machine reading had filed other feasts' antiphons under them; now their Common read by eye (Rubr. gen. § X).
      b) Dedications 11-12, 11-18: Common of the Dedication (p. 12*) read by machine on both printings; only pieces where the two
      agree, marked. c) St Nicholas 12-06 and St Francis Xavier 12-03: the Common's lessons (wrong) out, the printed lessons in
      (machine, marked) where every word is known.
- [x] 16 Dec 2026, v481: 1909 rubric audit (tools/check/office_rubric_audit_1909.md, 117 rows: 51 OK, 23 WRONG fixed in
      tools/b09/build.py, each with § and page; 3 not fixed, 24 not implemented, 13 n.a.). Te Deum on Duplex feasts in Septuagesima
      and Lent (§ XV "semper dicitur"; 34 days), none on three-lesson feasts (§ XIII n.4); Quicumque on a Duplex Sunday (§ XV n.2;
      14); Sunday Memoria at the Saturday Vespers before a feast on Sunday (§ XXXII n.1; 26); Our Lady's Memoria on Lent Sundays
      (§ XXXII n.8); Rogation Memoria; transfers: St Thomas stays on 7 Mar, St Ambrose 8 Apr, Annunciation 5 Apr, St Vincent 6 Apr
      (§ XXIV); no feast on the Ascension octave day, the Vigil of Pentecost, in the Corpus Christi octave. Reviewed by Claude:
      rebuild byte-identical; § XV text checked; browser check 0 problems (the helper: 4,336 pages; Claude: 5 days).
- [x] 1909 audit questions Q1-Q12 (office_rubric_audit_1909.md): settle from the book (Joseph: "settle everything yourself"). **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] 1909: prayer conclusions by § XXXIX (long ending for the first and last prayer, short for the others). Seen again on 25 Dec 2026 over all of 2027: first and last long, those between short.
- [x] 1909: 10 Nov 2026 = Tuesday feria with the impeded Sunday's Homily and a Memoria of the Quatuor Coronati (§ VI, § XIII n.6). **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] 1909 NOT IMPL.: moving Simplex/three-lesson feasts; Sundays after Trinity XXII+; Little Office of Our Lady; Litanies and
      prostrations; Ascension/Trinity octave Memoriae; Wednesday St Thomas and monthly St Vincent votive Offices; Nomen B. Mariæ;
      Patrocinium B.M.V.; the antiphon rota for several Memoriae from one Common. **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] Paschal-time form of the Saints: in Paschaltide vol. 1 prints feasts of late April-May in their own form (one Nocturn,
      lessons j-iij, e.g. St Athanasius v1 pdf 1214); the eye files hold the vol. 2 form (lessons iv-ix), so 2027-04-20 .. 05-15
      show the summer form. SETTLED (audit, § II and § X n.2): one Nocturn and three lessons for every feast from Easter to the Saturday before Trinity (28 Mar-22 May 2027); read the vol. 1 Paschal lessons, then switch the build. (05-02, 05-09, 04-16 Scholastica translatum left as they were.)
      18 Dec 2026, v554: one Nocturn live on 13 days 5-22 Apr (tools/b09/pasch09.py, fix/pasch09.json): the Paschal forms read by eye (Annunciation, St Vincent) and the feasts' printed TEMPORE PASCHALI rubrics with the Paschal Commons; marked: lesson j of St Leo (on a Sunday), the three lessons of Scholastica, Nicholas Palea, Alvarus (winter pages, no Paschal rubric), the responsories of Bl. Clare ("cum Allelúia": where). Next: the vol. 1 Paschal forms 20 Apr-14 May.
      18 Dec 2026, v555: the vol. 1 Paschal forms of 14 more days (20 Apr - 14 May) live (pasch09.json 'forms'); a full read-through of their lessons against the page images is under way (accents).
      18 Dec 2026, v556-v559: Duet's 1909 gap fills (PRs 55-56) taken in after an image check of every differing word: 354 (v557) + 36 (v558) + 57 machine fills marked (v559); 65 held (fix/gaps09_fill.json, gaps09_questions.json). **(one Nocturn stands on every day from Easter to the Saturday before Trinity (v554, v587, v624-v646).)**
- [x] 18 Dec 2026: days with a whole Office of their own, built from the page (v560-v565): St Stephen, St John (26-27 Dec), Holy Innocents, St Thomas (28-29 Dec), St Silvester (31 Dec) in 2026 and 2027 (fix/tempora_nat3.json);
      the Corpus Christi octave 28 May - 3 June 2027 (ccoct9 in build.py, from tempora_hist pent61-67); the Octave day of the Ascension 13 May 2027 (pent46); Ascensiontide Compline (dox "qui scandis", Nunc dimittis "Ascéndens Christus") on 7-14 May;
      Pretiosa Gospels of these days (fill09.py). tools/b09/merge09.py (M9_HOURS) puts days built apart into the live files.
- [x] Whole Offices still "in præparatione" (tools/b09/gaps1909.json): 2 Nov (All Souls, both years); 10 Nov; ~~2-4 Jan~~ (done 18 Dec 2026, v578: octave days from the page, fix/tempora_nat4.json); 11 Jan (B. Gundisalvi transferred: the builder's 'nat' days never take a feast, see build.py hard_proper/season prop); **Done: the same count.**
      26 Jan - 20 Mar (Lent Friday feasts of the Passion, machine reading); 7 Apr; 18 Apr (Patrocinium S. Joseph); 27 Apr; 8 May; 15 May (Vigil of Pentecost: lessons j-iij not yet read, v1 pdf 642-643); 4 and 6 June (Sacred Heart, Purissimum Cor); 2-3 Oct; 11 Nov.
- [x] 18 Dec 2026, v567-v569: Prime's ℟. Jesu Christe in Paschaltide as printed (vol. 1 pdf 593; 28 days had a gap); Athanasius and Gregory Nazianzen from the Paschal Common (their pages print only prayer and lessons); the Confessors' Paschal Benedictus antiphon (stray mark on pdf 1430 corrected from pdf 1419-1428).
- [x] B. Nicholas Palea (19 Apr) and B. Alvarus (22 Apr), St Scholastica (16 Apr): Benedictus antiphon and Lauds pieces still in præparatione (a day built alone gives another translated feast: build them in the whole-year run). **Done: the same count.**
- [x] 18 Dec 2026, v570: Duet's PRs 57-73 taken in (en24.json of PR 73). Still without English: 1954 204 places, 1909 765. Duet's "wrong" list (477 Latin lines to correct on the page, mostly 1954 reader slips): open.
- [x] Saints' feasts and Memoriae within the Corpus Christi octave (Rubr. gen. § xxiij. 1, § xxiv. 4-5): not applied; the five weekdays say so in their title. **Done: in v639 (1 April - 30 June 2027 by the rubrics); the titles no longer say otherwise.**
- [x] 9 May 2027 (Sunday within the Ascension octave, St Gregory Nazianzen): many pieces in præparatione and no Memoria of the Sunday. **Done: the same count.**
- [x] (v481, 16 Dec 2026: 26 Memoriae follow their own page, I Vespers and Lauds or Lauds only; St Menna Lauds ONLY, v2 pdf 1051, both Ordos) Memoriæ of Simplex saints (rank "Memoria": St Menna 11-11, St Callistus 10-14, St Remigius 10-01): the Ordo 1913 has
      them at I Vespers and Lauds; the build puts them at Lauds and II Vespers (and the page prints "In j. Vesperis et Laudibus
      Memoria S. Callisti", v2 pdf 966). Settled 16 Dec (the page and the Ordo agree): fix the build to put them at I Vespers and Lauds.
- [x] St Paul of the Cross, Paschal form: lesson j not printed on its pages (v1 pdf 1198): find where the book sends it. **Done: the same count.**
- [x] Machine texts: same typography as the texts read by eye (": " not " : ", ordinary case for the first word): v647, tools/office/typo.py.
- [x] Lessons still missing are mostly the Commons' other lessons (Lent "Post Cineres" lessons, other Gospels), "de Scriptura **Done: the same count.**
      currente", octave days and Tempora: not in the feasts' own pages; need build work, not labels.
- [x] Remove each "in præparatione" placeholder as its part lands (419 of 426 days had at least one on 12 Dec). **Done: the same count.**

## 2. 1909 Martyrology at Prime
- [x] Laptop reading of the 1890 Martyrology, both readings (done 12 Dec 2026).
- [x] Bring the readings over; match each entry to its day; wire into the existing mart pipeline (tools/b09/mart,
      tools/handoff/mart-wire.md), marked as a machine reading. **(v594 and after: the Martyrology of 1890 stands at Prime on every day.)**
- [ ] Apply the printed slips and handwritten rank changes in Joseph's copy (decided 9 Dec).
- [x] Rulings 1–4 of 12 Dec: moon words "décima octáva / trigésima" style; the 20 Feb slip read first; Capillas
      14/15 Jan (Holy Name stays 15 Jan, add Bl. Francis); Bl. Isnard (20 Mar) before the printed entry. **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] Setting: read the Martyrology after Lauds or at Prime (decided 10 Dec). **(v680: Settings of the Office, "Martyrology: after Prime / after Lauds" (Cæremoniale 1869, nn. 291-292).)**
- [x] Martyrology English. **(every line has its English (v675).)**

## 3. 1909 Office: rulings and the Ordos
- [x] Laptop reading of the 1913 and 1916 Ordos (done 12 Dec 2026).
- [x] Check every day of the year against the 1913 Ordo (which Office, rank, commemorations); note where 1916 differs. **(24 Dec: the 316 saints' days of 2027 compared with the Ordos of 1913 and 1916 (names and ranks): the 78 that differ are the movable feasts, the feasts transferred in either year, and the feasts proper to Poland, for which those Ordos were printed (Casimir, Stanislaus, Hyacinth).)**
- [x] Look-it-up rulings (12 Dec), settle each from the Ordos and rubrics: 5 votive memoria at Vespers; 7 Septuagesima
      Alleluias in the Corpus Christi votive; 8 Advent feria memoria in votive Offices; 9 Bartholomew 24/25 Aug;
      12 St Dominic octave-day homily; 14 Dedication; 16 Preface of Christ the Priest; 17 Pent23 "* Itaque". **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] Rulings to carry out: 6 St Thomas and St Vincent votives always as the rubric says; 10 Bartholomew and Joachim:
      the rest from the Common; 11 BVM feasts always filled from the Common; 13 Patrocinium included (Ordo 1913);
      15 add St Zedislava. **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] Exact precedence from the Rubricae generales (v1 pdf 40–70): concurrence, octaves, Saturday BVM Office,
      simplex/memoria, transfers (verify). **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] Rubrics for praying alone and the differences from choir, with instructions and options (decided 10 Dec,
      "very important, no errors") (verify). **(v676 and before: marks for choir, alone, priest, another Hour following.)**

## 4. 1909 Office: older open items (from tools/TODO.md and earlier sessions)
- [ ] Prayers to check against the scans: Bl. Lucy 11-16, Jerome Emiliani 07-21, 8 Aug, Bl. Clare 04-17,
      Bl. Albert 05-13, Bl. Giles 05-14, St Alexius 07-17, Bl. Jordan 02-15 (verify).
- [x] Temporale Matins lessons with many unknown words (≈530 Hours, e.g. 05-05 Matins) (verify). **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] Commons: saint's name for N., proper Offices before the Common, proper responsories, Paschaltide Commons,
      24 doubtful readings, the Commons' Matins lessons (verify). **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [ ] Holy Week and the Triduum line by line from the scans; Passion tones need a Dominican source; Holy Week in
      the new layouts.
- [x] Seasons: Christmas–Epiphany, Sundays after Epiphany, Septuagesima–Lent, Paschaltide, Ascension–Corpus Christi,
      summer "historiae", Advent Matins lessons and responsories left, St Thomas 21 Dec antiphon, Christmas Vigil (verify). **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] Office of the BVM, Office of the Dead, Officium S. P. Dominici (v1 1433–1510). **(v636: the Office of the Dead is a section of its own; the Little Office belongs to those who say it.)**
- [x] English for "Commemoration: II Adventus". **(no such line is left.)**
- [ ] Re-read page 0035R.
- [x] Pretiosa Gospels; Masters General obits; Constitutions at the Pretiosa as a running cycle from Advent 2026 (verify). **(v621, v639, v642.)**
- [ ] Local calendars.

## 5. Checking the machine readings (eye check), made faster
- [ ] 1924 Breviary as a third witness: compare 1909 and 1924 texts; words all witnesses agree on count as checked.
- [ ] Reuse checked text: every checked line confirms the same text wherever it recurs; a dictionary of confirmed word forms.
- [ ] The laptop re-reads only the doubtful lines at high resolution (free).
- [ ] Word cut-out sheets for Claude: many doubtful words in one image instead of whole pages.
- [x] Review tab in the control centre: the printed line, then the doubtful word; Joseph picks or types the reading (done 13 Dec 2026).
- [ ] Apply the review answers (results/review_<book>.jsonl on the laptop) when the texts are built.
- [x] Labelling, 1924 Proper of the Saints (omr_label.py, Qwen3.6-35B-A3B on the laptop + rules from the printed page): 292 feasts (the old split lost every even page, all of May and 13 damaged page files: fixed); the 38 checked feasts 100% (252/252 blocks); 36 feasts with warnings to look at — 14 Dec 2026, v472+ (laptop only).
- [x] Labelling, 1924 Commons (43 units: Commons, Office of the Dead, Little Office, Saturday BVM, litanies, Christ the King): 68.5% on a strict score against the 1909 Commons, most of the rest scoring noise (the same versicle in several Hours) — 14 Dec 2026.
- [x] Labelling jobs in the reading queue (control centre Queue tab; one Pause for everything); dividers ready for: 1924 Proper of Time (476 days), Psalter (75), 1909 vols 1–2 (Saints, Time, Psalter, Commons), Martyrology 1890 and Ordos by code (Ordos 1884/1890/1913/1916: 364/355/362/352 of 365 days) — 14 Dec 2026.
- [ ] Score each labelling job when it has run (against the 1909 texts checked by eye: tools/b09/fix tempora_*, s_*, commune) and fix the rules where it slips; then the Commons' lesson-number and Little-Hours slips, and the feasts with warnings (36 Saints, 22 Commons).
- [ ] Ordos: the 3–13 days per Ordo not yet found (garbled day lines).
- [ ] Optional: test Qwen4-35B-A3B (downloaded) on the checked feasts if a part stays weak.
- [ ] Review page for Joseph (volunteers later; see section 12).
- [ ] Check in the order things go live: missing feasts and lessons first, then the Martyrology, then the rest.
- [x] 16 Dec 2026 (evening): blind model test for word checks (285 words of the earlier eye check, 25 sheets): real reading errors
      Sonnet 4, Haiku 10, and the earlier Opus eye check itself 7 (read on the page images: vanitátis, iniquitátis, virginitátis,
      diligátis, Fería, oríginem, humiliábit were wrong in the eye check). No single model is good enough. Method adopted (Joseph:
      cheaper models where accuracy allows): Sonnet and Haiku read every word independently; Opus looks only where they disagree
      (13 of 285 in the test, every error was among them), and a word that occurs nowhere else in the book is never accepted on
      agreement alone. Test files: /root/.mt (key, corrected key, score.py); sheets on the laptop results/modeltest.
- [ ] Recheck ALL 1,121 words of the old eye check with that method (1,107 on 99 sheets, laptop results/recheck; 14 not on a
      sheet): Sonnet part 1 done (r001-r050: 55 of 627 differ from the old answer), part 2 running; then Haiku; then Opus on every
      disagreement; then append the corrections to eyecheck_breviarium_1924.jsonl (never overwrite) and rebuild the affected days.
- [ ] Then the 13,469 words on the eye sheets not yet checked (laptop results/eyesheets/*), the same way.

## 6. 1954 Office (from the 1924 Breviarium S.O.P., Theissling)
- [x] The five days of November 2026 still on the text of 1962 (11-08, 11-10, 11-22, 11-27, 11-28) built from the Breviary of 1924 (v699)
- [ ] 2026-12-16 (B. Sebastian Maggi on an Ember day) still on the text of 1962 (the day is past; 29 Nov Memoria Dominica done in v732)
- [ ] 1909, 2 Dec 2026, Lauds: the Memoriæ of S. Catherine (octave day) and S. Bibiana have the same antiphon; § XXXII n. 6 gives several Memoriæ of one Common different ones, but only where the day's own Office is of that Common (the day is past)
- [ ] 117 antiphons have a chant with no double bar in it and 51 have no chant here: printed whole before the psalm until a Dominican book shows where they begin (python3 tools/office/inton.py --list)
- [x] The whole of 1954 built again with the builders of today and compared with the live days, to find days built by an older builder (25 Dec 2026) (v702: 2027 the same; nine past days of 2026 differ)
- [ ] For a new year (2028): the corrections made in the day files after the builders (21, 22, 28 Dec 2027 in 1954; all the 1909 corrections since v600) must be carried into the builders first
- [ ] The 1909 days of November 2026 are from an older builder: 8 Nov should be the Patronage of our Lady (second Sunday of November), with the Memoria of the Vth Sunday after Epiphany; build November and December 2026 again and compare
- [x] Found the scan in Drive (dLibra DjVu) and converted it to pages for the laptop (done 12 Dec 2026).
- [x] Laptop reading of the 1924 Breviary (2,192 pages) — done 13 Dec 2026 (see next line).
- [x] Laptop reading of the 1924 Breviary finished: 2,192 pages, no failures; 96.6% of words identical with texts already checked by eye (done 13 Dec 2026).
- [x] Live 1954 days 17 Dec-13 Jan fixed (blessings p. 390, Nunc dimittis once, Compline antiphon, Prime R. Allelúia § XIX.2, "in pace" p. 388, "ut supra"); new days 5, 12, 13 Jan; 4, 9, 10 Jan held back (Te Deum, Holy Family strophe) — done 16 Dec 2026, v503.
- [x] 4, 9, 10 Jan live; checker corrected by the page (p. 342 Te Deum on the Innocents' octave day; p. 368 Holy Family doxology) — done 16 Dec 2026, v505.
- [x] 14-30 Jan from the saints builder (sancti24 by H2d) live, new 17-19, 21-23, 25, 26 Jan; checker corrected by the page (§ XVIII.1, p. 457, p. 431, § XII.4/p. 1027) — done 17 Dec 2026, v506. Held: 24, 31 Jan ("Venite" misprint, p. 431). Live 1954 days: 17-30 Dec, 1 Jan, 4-23 Jan, 25-30 Jan (41).
- [x] 24, 31 Jan ("Veníte", p. 431 by p. 2) v508; page citations checked against the printed running heads (PAGE-CITE) v507; 31 more days Feb-Oct 2027 (saints, Sundays/ferias after Pentecost, Lent) v509 — done 17 Dec 2026. Live 1954: 77 days. Whole-year trial: /tmp/yr/status.json (rerun.py).
- [x] Paschaltide from the Monday after Low Sunday to 14 May 2027: 39 days live (paschal24.py; the missing pp. 126*-127* from the 1909 Paschal Common, marked); the reader's slips corrected on all 77 live days ("-átis" read "-áti", some 400 others; fix/reading.json) — done 17 Dec 2026, v527. Live 1954: 116 days. Held: 27 Apr (B. Hosanna's proper lessons).
- [x] The 1924 Psalter itself: 289 slips of the machine reading corrected (239 different words, on every day of the 1954 Office), found by comparing three readings word by word and then read on the page images (tools/office/b24/psalter_fix.py, fix/psalter_words.json; six misprints of the book noted there) — done 17 Dec 2026, v536. Kept as printed, for Joseph: Ps. 24, 12 "legem státuit et in via" (p. 104, pdf 182; elsewhere "ei")
- [x] Lent, 10 Feb-24 Mar 2027 (Ash Wednesday to the Wednesday of Holy Week; 40 days new or rebuilt, 11 Feb waits for Our Lady's Common): saints of every rank, ferias, Sundays, S. Joseph, Passion week, Palm Sunday; on all live days the rubrics read into the prayers taken out, unfinished hymns completed, the prayers of 29 June and 10 Aug and the Vespers of 10 Aug and 5 Apr corrected; new check tools/check/rubric_in_text.py; engine: no feria at the Vespers of a Lent Saturday (p. 459), Preces on Ash Wednesday and Mon-Wed of Holy Week (pp. 457-459) (17 Dec 2026, v532)
- [x] The 1954 Office for the whole year: 212 new days (Advent, 31 Dec, 2-3 Jan, 3-4 Feb, Our Lady's Common and feasts, feasts of the Lord and the Angels, Holy Week,
      Easter and Pentecost octaves, Ascension, Trinity, Corpus Christi, Dedication, All Saints and All Souls, octaves, saints to 31 Dec 2027); the Memoriae
      that were "in præparatione"; the live days corrected against the page — done 17 Dec 2026, v538. Live 1954: 367 of 380 days.
- [x] The whole 1954 text set beside the 1909 and 1962 Breviaries, the Vulgate and the Antiphonary of 1933 (tools/check/witness54.py) and proofread by
      a helper: some 700 words, 49 responsories (their star or verse), the octave Memoriae on the new days, the Evangelists' Common, Ash Wednesday
      evening, Assumption Compline and others corrected, each on its page; Duet's English (PR 25-31) taken in — done 17 Dec 2026, v539.
- [x] The last 13 days (27 Apr, 3-11 June, 27 July, 2-3 Sept 2027), by Joseph's answers of 17 Dec, 17:40 (RULINGS.md) — done 17 Dec 2026, v541.
- [x] **Quality control run of both Offices (Joseph 17 Dec, 17:18: "like the mass in terms of quality and consistency")**: responsories, Glória Patri, conclusions of
      prayers, Preces, Confíteor, Pretiosa written out in full; antiphons in full before and after (from 27 Dec 2026 begun before the psalm and whole after, RULINGS.md); hymns in strophes; rubrics only where they apply, the rest under
      "Full rubrics"; options (priest or deacon / not, choir / alone, another Hour follows) the same in every Hour of both Offices; Latin and English line for line; Glória
      Patri set like the psalm verses; citations folded at the end of the Hour; 85 misprints and lost stars of the Psalter, 17 psalm parts without their English, ~1,090 verses
      of the 1909 psalms set from the 1909 book; English of 190 headings. tools/office/b24/finish24.py, hymn24.py, tools/b09/finish09.py, psalter09.py; check:
      tools/check/qc_office.py — done 17 Dec 2026, v541.
- [ ] **Joseph 16 Dec, 23:12: weekly full check.** When steps 1-4 of the 16 Dec plan are done (Dec-Jan fixed and pushed;
      saints builder for the whole year; build_all + whole-year build on the laptop; Sundays and ferias per annum), create a
      scheduled task, Wednesday night (Europe/Rome), that runs all five steps of RULES.md § 3 on the coming Sunday-Saturday,
      pushes page-backed corrections, marks passing days checked, and lists for Joseph what the book does not settle.
- [x] Split into feasts and parts (same method as section 1); compare with 1909 to find what changed. Started 13 Dec: tools/office/b24/machine24.py takes simple feasts (prayer, II-Nocturn lessons, homily from a Common) from the machine reading, marked "machine reading, not yet checked" (Joseph 13 Dec: unchecked 1954 text live, marked); 2 feasts so far (S. Patricii 17 Mar, S. Leonis II 3 Jul). Next: the feasts with their own antiphons and hymns, then the Psalter and the seasons. **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] **Joseph 16 Dec: rebuild the whole 1954 Office on the site entirely from the 1924 Breviary** (DO/1962 only as a
      cross-check witness, never a source). In date order, from 17 Dec 2026. **v475 (16 Dec): 2026-12-17 live, the first day built
      entirely from the 1924 Breviary** (assemble24.py, src 'b24a'; the 1924 Psalms in data/office/psalter/50-66; 5 pieces eye-checked,
      115 machine, 7 "in præparatione": Matins benedictions and responsories, Lectio de Regula). Next: 12-18 .. 12-24, then to 13 Jan.
      **v478 (16 Dec): 2026-12-17 rebuilt, 12-18 and 12-19 (Ember days) built from 1924**, reviewed by Claude: rebuild byte-identical,
      check54 and the browser check clean. Rulings (book): lessons end "Tu autem Dómine miserére nostri. R. Deo grátias." unless
      "Hæc dicit" is marked (p. 390, pdf 468); responsory repetitions shown as printed (cues); Ember prayer at Lauds only, the
      Sunday's at the other Hours (p. 235, pdf 313); Ember Lauds take the "six ferias" antiphons (p. 239, pdf 317); St Dominic of
      Silos (20 Dec) is Duplex (p. 1003, pdf 1077), Common of an Abbot -> Confessor Bishop p. 75* (pdf 1997, 1975). **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] 16 Dec 2026, v479: "R. Deo grátias" after EVERY chapter, by p. 17 (pdf 95): "Sicque ad omnia Capitula respondetur semper.
      Deo grátias." (read on the page image; found by the Christmas helper). This corrects the earlier ruling "only where printed";
      12-17 .. 12-19 rebuilt. The rule is in Day.add (assemble24.py), so every later day takes it.
- [x] 16 Dec 2026, v4xx (this push): 17-19 Dec corrected (found before the pause): Matins opens "V. Dómine lábia mea apéries"
      (p. 1, pdf 77; p. 389); "Pater noster secreto ... V. Et ne nos indúcas ... Jube domne benedícere" before lesson j (p. 389,
      pdf 467) and "Jube domne benedícere" before every blessing (p. 390, pdf 468: "omnibus semper præmittitur Benedictionibus");
      the reading after Pretiosa at Prime = the Rule of St Augustine for the weekday (p. 400, pdf 478-479; pp. 215, 395); Our
      Lady's Memoria at Lauds on 19 Dec from the Officium parvum (Joseph: yes), Ant. p. 145* (pdf 2043; not 143*: from pdf 2027
      the printed page is pdf - 1898), V. p. 143*, prayer p. 145*-146*. No piece of 17-19 Dec is "in præparatione" now.
- [x] (superseded by the line above) Our Lady's Memoria at Lauds, 2026-12-19 (and every Saturday): Brev. 1924 pp. 132*-133* missing from the scan (pdf
      2030-2031 repeat pp. 130*-131*). Find another scan of those two pages.
- [x] (done, p. 400) Lectio de Regula at Prime "in præparatione" on 12-17 .. 12-19: settle from pp. 20-21 and p. 395 (pdf 98-99, 473).
- [x] 2026-12-20 .. 12-24 (helper); engine gives two Memoriae with the same "O Clavis" at I Vespers of St Thomas (20 Dec): rule it.
      Rulings 16 Dec (Claude, from the book): ferial responsories by § IX n. 1 (p. [21]: Mon/Thu the first three of the Sunday,
      Tue/Fri the middle three, Wed/Sat the last three; not on Ember days); ferial benedictions by the same order of the Nocturns
      (as the 1909 Breviary prints for a one-Nocturn Office, vol. 1 p. 1102); antiphons in full before and after (from 27 Dec 2026 begun before the psalm and whole after, RULINGS.md) (the 1924 book marks no
      intonation point); "℟. Deo grátias" after a chapter only where printed (Compline); from 17 Dec no Preces at Vespers (p. 238;
      js/orank.js to be corrected). Open: 12-19 I Vespers commemoration; Ember-day Lauds antiphons (check p. 239). **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] Rubric audit of the 1954 engine (js/orank.js on mrank.js) against every paragraph of the 1924 Rubricae generales, Tabella II
      (p. [50]) and the Ordo 1944 (tools/check/office_rubric_audit_1954.md): 87 rows, 37 WRONG fixed with § and page (Preces at
      Vespers 17-23 Dec, None preces before nine-lesson feasts, Tabella II on 39 days, Memoriae of three-lesson feasts at II Vespers,
      octave days misgraded, 30 Dec, Our Lady's Saturday I Vespers and Christmas-Epiphany Memoria, Sunday Memoria on Holy Name/
      Family/Trinity, All Souls, Triduum, Paschaltide three lessons ...). 31 rule probes (tools/check/orank_rules54.js): 238 broken
      day-checks -> 1 (a question). Checker for every rebuilt day: tools/check/check54.py + rubric_spec54.json — 16 Dec 2026, v476.
- [ ] 1954 audit questions Q1-Q11 (office_rubric_audit_1954.md § 5): settle from the book where it speaks (Claude), ask Joseph the rest.
- [x] NOT IMPL. in the engine: Paschaltide Alleluias, responsories of the Hours with Alleluia, prostrations, § XXII.8 and others (audit table).
      Groundwork done 16 Dec (/tmp/wt-b54):
      src24.py (1924 units + eye answers), psalter24.py (145 of 150 psalms; 8, 10, 56, 60, 81, 94 to add from raw pages),
      fix/terminandi.json (ending of the Hours, pdf 125-126, p. 48 read by eye), assemble24.py being written.
      Found 16 Dec (from a user's email, checked against the 1924 rubrics): Advent ferial chapters must be Jer. 23 (p. 215 ->
      Psalter pp. 69, 87), Advent ferial Lauds psalms of the 2nd scheme, proper Lauds antiphons 17-23 Dec, the full ending of the
      Hours (Salve Regina, Pie Pater Dominice, three prayers) is missing, pre-1955 octaves (15 Dec = Octave of the Imm. Conc.).
      "Fidelium animæ" after Vespers is right for 1954 (p. 47). 110 days still show another Office than 1954 (diff54.json). **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [ ] Feasts added after 1924 (St John Bosco, St Margaret of Hungary, Immaculate Heart, BB. Joseph and Melchior, St Pius X ...):
      no supplement to the 1924 Breviary on Drive; use Antiphonarium 1933, Matutinum 1936, Missal 1939 supplements; Matins
      lessons only in the 1962 Breviary: **ASK** Joseph when the list is ready.
- [x] Eye check of the 1924 doubtful words, ahead of each batch (eyesheet2.py: zoomed Vision confirms most; the rest by eye).
      Done 16 Dec: Psalter (pdf 78-287), Advent-Epiphany (288-460), Saints Dec (1070-1085), Commons BVM/Dedication/Apostles
      (1898-1941): 1,121 words by eye; zoomed-Vision confirmations sampled 91 times, 0 wrong. **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [ ] Ordo 1944 labels: month assignment wrong in places (St Albert filed under 12-15); fix before using it day by day.
- [ ] Reply to John (Breviarium SOP blog) once Advent is corrected live.
- [x] Changes between 1924 and 1954 from the later Ordos (1944 queued) and supplements. **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] Rubric engine on the pre-1955 ranks, replacing the 1962-based data the 1954 Office shows now (Totum Duplex,
      Duplex, Semiduplex, Simplex, octaves, commemorations, preces, Compline by rank, Rosary Sunday, Te lucis by rank). **(js/orank.js on js/mrank.js; tools/check/orank_rules54.js: 0 failures.)**
- [x] Vespers antiphons by the book's rubric. Test case from Joseph (12 Dec): Saturday Vespers in Advent take the
      Psalter antiphons ("Antiphonae et psalmi de sabbato, ut in Psalterio"; Benedictus Dominus susceptor meus …),
      and only Prime, Terce, Sext and None take the Advent antiphons of Lauds; II Vespers also from the Psalter. **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [ ] Matins frame from Matutinum 1936 (invitatory tones, versicles, blessings, lesson tones); Matins of the 14 solemnities.
- [ ] ~29 Matins hymns without chant (only from a printed Dominican source).
- [ ] Compline leftovers (Te lucis of several saints, Septem Fundatores Nunc dimittis antiphon, Our Lady's hymn
      stanzas, Sancta Dei Genitrix, Good Friday Ps 50, Salve / O lumen check) (verify).
- [ ] Lauds, Vespers and Little Hours audit against AM 1933; Office of the Dead melodies.
- [x] 16 Dec 2026 (evening, this push): INDEPENDENT rubric checker: tools/check/rubric_spec54.json 20 -> 110 rules (83 error,
      7 warn; every rule with § / page / short Latin quote, read on the page images), written by a helper that never saw the
      builder code, so it cannot share the builder's mistakes; tools/check/rubric_spec54_coverage.md lists what a program cannot
      check (a human must). Tested with 14 deliberately broken days (all caught).
- [x] LIVE BUGS found by the new checker (16 Dec 20:30), being fixed (F1: Dec days; H2: sancti24 days), push when check54 is clean:
      1. 12-17 Matins: wrong blessings. p. 390 (pdf 468, read on the image): three-lesson Offices take the blessings "juxta ordinem
         Nocturnorum": Feria ij and v the first three, iij and vj the second, iv and Sabbato the last; with a Homily the III
         Nocturn set ("Evangélica léctio"). The earlier ruling "ferias always the III Nocturn set" is WITHDRAWN.
      2. 12-20..12-22 Compline: Nunc dimittis and its antiphon twice. 3. 12-20, 12-21 Compline: "Salva nos" over the psalms
         (want "Miserére mihi, Dómine", p. 50); 12-22 "Virgo María, non est tibi símilis" to check.
      4. 12-21, 12-22 Prime: R. Jesu Christe without Allelúia (§ XIX.2 / XX.1 p. [27]; settle by pp. 267, 343, 622).
      5. Advent ferias' Prime: "Orémus" twice. 6. 01-14/15/16/20/27-30 Matins: lesson vij has the Gospel but not its homily
         (Common p. 90*). 7. 01-30 blessing vij "Ille nos" (want "Evangélica léctio", p. 392). 8. 01-27..01-30 Compline opens with
         Allelúia after Septuagesima (want "Laus tibi Dómine", p. 49). 9. Latin in the English column (185 places).
      Warnings for Joseph: Pretiosa "In princípio" fallback vs the feast's Gospel (p. 21 vs p. 395); "requiescámus in in pace" is
      the book's own misprint (p. 51; p. 388 prints "in pace"): correct it or keep it? **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] H1 work, not pushed (in /tmp/wt-h1, now with F1): deterministic english() (proved order-independent: the old one gave
      other English for 596 lines when the file order changed); "English in preparation" where no English exists; 12 Latin slips
      corrected on live days (01-01 R. viij verse, 8 responsory verses, ínsulæ); new days 01-04, 01-05, 01-09, 01-10 (Holy
      Family), 01-12, 01-13; Compline 25 Dec-4 Jan Sunday psalms (p. 271). 235 real English lines lost with data/: restore from one
      fixed corpus before pushing. Not built yet: 12-31 (St Silvester), 01-02 (Bl. Stephana), 01-03 (Holy Name + Zdislava, 1962). **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] H2 (rest of January), FINISHED 16 Dec 20:45, not pushed (saved: laptop wip/wip_1216_final.tgz; see NOW.md § 2): all of
      01-14..01-31 build in sancti24.py (Sundays 17/24/31, Totum Duplex 18/22/23/25, Agnes 21, feria 26, St Margaret 19 from the
      1962 Breviary pp. 868-873 read by eye); checker bugs LESSON-HOMILY, BLESS-ORDER, Compline Allelúia after Septuagesima fixed
      in sancti24; 4 checker findings it disputes and 3 open questions (NOW.md § 2); 2027 trial: built 31, clean 29, flagged 1,
      failed 11, not handled 324. **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**
- [x] F1 (checker bugs on the Dec days), STOPPED 16 Dec 20:42 at Joseph's request, not pushed (in the same backup): bugs 1-5
      fixed in code with pages (blessings p. 390; Nunc dimittis once; "Miserére mihi" p. 50; Prime R. Allelúia pp. 267/343/294/214;
      one Orémus p. 31; Pretiosa prayer split p. 20), dry-tested; full rebuild, EN-LATIN, en_corpus.json and the rest: NOW.md § 4. **(closed 24 Dec 2026: both Offices are built for every day to 31 Dec 2027 and have been gone through by rubric with a second reader (v624-v646, v675, v676); nothing is "in præparatione".)**

- [x] **v607 and v608 (21 Dec) went live without check54 and the two byte-identical rebuilds**: run both on every day they changed (Christmas days done the same night, see NOW.md § 4); rebuild test for the 1909 too. **Done: every day of both Offices from 14 January 2027 to 31 December 2027 has since been built again and put through the whole gate (v624, v627, v629, v633, v636, v639, v645, v646); 21 Dec - 13 Jan the same night.**
- [x] The Office page says that its English is partly AI (v610, 21 Dec 2026).
- [ ] Mark each AI line of the English itself (tools/office/b24/en24.json has the kind of every line); look through the published English in Joseph's Drive first (the Office Book for Dominican Sisters, 1941).
- [x] (settled 24 Dec 2026: Joseph, "Yes") 1909, 5 Jan: Psalm 44 rests on the Antiphonarium of 1862 (p. 233 is missing from the scan): **ASK** Joseph whether that book may count for the 1909.
- [x] 1 September - 31 December 2027 corrected from the pages, second reader; the Office of the Dead on the four Anniversaries as a section after Compline — done 23 Dec 2026, v636.
- [x] The deaths of the Masters of the Order at the Pretiosa (Martyrology 1925 pp. 397-406; Breviary pp. 217*-220*): about 65 days, read on the image, with English; announced the day before. **Done: v642 (1954) and v639 (1909).**
- [x] 1954 Office: the Obits of the Masters and the announcement of the Anniversaries at the Pretiosa. Done, v642.
- [x] js/mrank.js NOT_VACANT: take 1103 out (B. Simon's Homily is the Common's, p. 1752), then compare 3 and 4 November on the Mass page with the Ordo. **(v680: 3 Nov taken out; of the 8,036 days from 2024 to 2045 only the first week of November changes, in 9 years, and the resumed Sunday falls on the earlier of two equal days.)**
- [x] About 410 rubrics with the sign ¶ that stand on no day (wip r54/rubrics_not_given.tsv): put in what tells the friar what to do. **Done: v676: gone through one by one (749 not on any day): all but a handful only say which text to take, which the site does by itself. Put in: Matins said apart from Lauds by one alone, with its ending (p. 394; tools/office/matend54.py), when the Fidélium is said (p. 387), the Pretiosa after an evening Matins (p. 396).**

## 7. Chant for both Offices
- [x] Chant tied to the words for both Offices (tools/chant/match_offices.py): about 1,200 more texts have their Dominican chant (antiphons outside Matins 1,550 of 1,698;
      hymns 218 of 248; short responsories 382 of 405); 45 letter slips of GregoBase corrected; 35 words that differ in the Antiphonary noted — done 17 Dec 2026, v539.
- [ ] Compare the NOTES of the GregoBase scores with the scan of the 1933 Antiphonary (Joseph 17 Dec: "Did you proofread the chants?").
- [ ] Lauds–Compline chant first: GregoBase Dominican scores as they are, the 1862 Antiphonary (chant reader) for the rest.
- [ ] Re-run fix_initials.py for the chant drafts now that volume 2 is read.
- [ ] Check the chant reader's 1,917 chants not in GregoBase (Chants_not_in_GregoBase_t1/t2.pdf on the laptop).
- [ ] Laptop reading of the 1862 Antiphonarium: t1 nearly done (14 Dec), t2 next (918 pages).
- [x] Nocturnale S.O.P. (Drive) for the ordinary Matins chant: 447 pieces read from its fonts, 290 texts of Matins have it (commons, Sundays of Advent, the weekly psalter old and new) — done 17 Dec 2026, v541.
- [x] Notes for what is sung on a tone: chapters, lessons, blessings, Preces, Pretiosa, prayers; Prime's responsory with each verse; every strophe / every verse in notes (Settings) — done 17 Dec 2026, v541.
- [x] The bearing in choir in both Offices (stand, sit, kneel, bow, prostrate, head covered or not), Basic | Full in Settings, each opening its paragraph of the Cæremoniale; tools/office/posture.py — done 17 Dec 2026, v542.
- [x] Cæremoniale, Pars II cap. II art. I "De ordine et habitu servando in celebratione divini Officii" (nn. 632-682) on caeremoniale.html — done 17 Dec 2026, v542.
- [x] 1909: the Pater noster before the lessons of each Nocturn (pp. 294-295), missing on 360 days — done 17 Dec 2026, v542.
- [x] The switches Rubrics, Hymns and psalms, Another Hour, in choir / alone (1954) reachable in the Office's Settings (js/pages.js had dropped them) — done 17 Dec 2026, v542.
- [x] Duet's list of suspect Latin, the last 25: 9 corrected on the page images (tools/office/fix24.py), the rest printed so in the books — done 17 Dec 2026, v543.
- [x] English headings with the wrong number (every 1909 psalm said "Psalm 61", homilies and chapters in 1954): tools/office/ennum.py — done 17 Dec 2026, v543.
- [x] Duet's English of PRs 32-42 (5,408 lines) taken in: 9,657 lines of 1954 and 7,040 of 1909 filled — done 17 Dec 2026, v545. Still without English: 1954 952 lines, 1909 4,159
      (tools/office/en_todo.json; tools/office/en_in.py puts a PR in and writes the list again). The gaps of the 1909 Latin: tools/b09/gaps1909.json (gaps09.py).
- [x] Who says what, in both Offices (Joseph, 17 Dec: "the prelate, what about if a priest is [hebdomadarian] ... make sure ALL the rubrics are included"): the Confíteor with the book's
      rubrics and "the Prelate, or in his absence the Hebdomadarian" (Cæremoniale nn. 643-644); who begins each Hour, the psalms, hymns, canticles, Te Deum, chapter, Fidélium and
      blessing; the friar alone; "Laus tibi" from Septuagesima. Every rubric of the built 1924 text compared with the finished one — done 17 Dec 2026, v547.
- [x] 1954 Martyrology at Prime, all 380 days, from the Martyrologium O.P. 1925: the next day's entry, the moon, the movable feasts (pp. xxi-xxiii), Christmas with its
      prostration, the Annunciation moved with its feast (Cæremoniale n. 1633); blotted lines from the 1890 book, named at the foot of the Hour. tools/office/martyr54.py (text:
      mart25/mart1925.json) — done 17 Dec 2026, v546. Left out, because this copy is erased there and no other Dominican book gives the text: the announcements of the Solemnity of St Joseph
      and of the Crown of Thorns, and the line "Ipsíus autem festum ..." of St Stanislaus (8 May). English: in en_todo.json.
- [x] Every rubric of the Office stands in English, once, also beside the Latin (Joseph, 17 Dec: "All rubrics should be in english"): js/office.js rubEn — done 17 Dec 2026, v545.
- [ ] 1954 Martyrology at Prime from the Martyrologium O.P. 1925: read by two readers (tools/office/mart25), 365 days found; the slips pasted in this copy to be read by eye, then the moon and the movable feasts (pp. xxi-xxiii).
- [x] 1909 Martyrology: 2 December and a few other days badly read (tools/b09/fix/mart1890_c.json): read again on the scan. **Done: read right: seen on the site 24 Dec 2026.**
- [x] The bearing at the Office of the Dead (All Souls, and the Vespers of the Dead on 1 Nov.), from its own place in the Cæremoniale (nn. 1685-1686, 1976-1978) — done 17 Dec 2026, v548.
- [x] Who reads the lessons and sings the versicles, invitatory and responsories at Matins: Cæremoniale nn. 866-871 on caeremoniale.html and in the Full rubrics — done 17 Dec 2026, v548.
- [x] 1954: the stop at the end of ~40 lines, as the Breviary of 1909 has it; the hymns in strophes of six verses (Pange lingua, Lustris sex, Tibi Christe ...) had been cut in fours, in both
      Offices: tools/office/strophe6.py — done 17 Dec 2026, v548.
- [x] 1909: Preces at Prime and Compline on the ferias of Holy Week and others that lack them (§ XXXIX.4, p. liv). **Done: seen on the site 24 Dec 2026: Ash Wednesday, Monday to Wednesday of Holy Week have them at every Hour (v627, v639).**
- [x] Cæremoniale, Pars I cap. I (nn. 4-338) and the cantor (nn. 859-865, 872-906): done, v713, with nn. 907-931 and 1080-1115.
- [x] Cæremoniale, nn. 1-2008 whole (v713-v715).
- [x] Cæremoniale: the letter of the Master (pp. V-XX), the Appendix and the Addenda et corrigenda (pp. 615-621): v716.
- [x] Psalm 94 (Veníte) in notes at Matins, all nine tones (Matutinum 1936 pp. 3-17, 21-24; Antiphonarium 1862 t. I pp. 6-8, 15-19), in the tone the
      books print with each invitatory; both Offices; tools/omr/mat36 — done 17 Dec 2026, v549.
- [x] 22 hymn texts linked to melodies the site already had (the strophe in one paragraph had no key): tools/chant/hylink.py — done 17 Dec 2026, v550.
- [x] Duet's English, PRs 45, 47, 48, 49 (1,887 lines) in both Offices — done 17 Dec 2026, v550.
- [x] One language choice for the Office, four plain lines (Latin; Latin with psalms and readings in English; Latin and English; English) in place of two
      switches — done 17 Dec 2026, v551. Duet's PRs 51 (numbers), 52, 53 (940 lines) — v551.
- [ ] Gloria Patri of the prolix responsories (Matutinum 1936 pp. 18-19).
- [x] 783 Matins melodies read from the Antiphonarium of 1862 by the chant reader (tools/omr/ant62), in both Offices — done 18 Dec 2026, v552.
- [x] Melodies that the books have after all: DONE (24 Dec 2026, evening). found_1224.json had counted words that stand in the books only as psalm verses. tools/chant/missing/ctx.py finds each text in 13 chant books with what stands before and after it; tools/chant/missing/real.js opens the page and looks whether the text is drawn with notes (chant_missing.py alone gives false alarms: short responsories, hymns by rank, "et áccipe"). Result: 111 different texts (324 of 64,600 places) without notes, none of them in a book we have as a chant. Only a new book can help. 25 Dec: three more found (v720); 109 left, tools/chant/missing/left_1225.tsv, with the Roman books that have 53 of them (not to be used without Joseph's word).
- [ ] Melodies still missing: 1954: 222 responsories, 162 antiphons at Matins, 34 invitatories, 44 hymns; 1909: 184, 105, 26, 30 (texts that differ from the book, or not in it).
- [ ] Matins chant last; English last.

## 8. Mass
- [x] 26 Masses with no pre-1955 Dominican source for their orations (tools/orat39/MISSING.md). **Done: nothing to find: 22 are Blesseds beatified from 1979 on, Good Friday and Holy Saturday have their prayers on the Holy Week page, and St Pius X (1954), "Salve radix sancta" and "Gaudeamus ... beati Francisci" have no Mass in the Missal of 1939 (tools/orat39/MISSING.md).**
- [x] Mass prayers from the 1933 Missal that need page images: all now read from the page images of the Missal of 1939 (tools/orat39/MISSING.md).
- [x] S0915: the added "Alleluia" of the Sequence has its notes (gabc/5877, Graduale 1950 p. 574; seen 25 Dec 2026).
- [x] Priest booklet: Ite / Benedicamus, Gloria and Credo intonations, oration tones, Epistle and Gospel tones: the tones compared with the printed examples in v652, the intonations are the day's own chant from the Graduale.

- [x] js/mtones.js: the ending of a sung Gospel whose last sentence has a semicolon may be wrong (seen by a second reader, 23 Dec 2026): being counted. Done, v639: 45 readings.
- [x] English of the Mass exact: 1,149 prayers and 261 readings live since v647 and v649, all read by a second reader. The texts that have one English in the Mass and another in the Office: counted again on 25 Dec 2026, the 22 that differ most read side by side, none differs in meaning; both stay.

## 9. Booklets and printing
- [x] Booklets page redesign, Mass/Office switch, one Propers sheet, iPhone PDF printing (done 12 Dec 2026, v457–v461).
- [ ] Orphan last line in the folded Rorate propers sheet.
- [ ] Booklet polish (as found).

## 10. Site
- [x] The three Masses of Christmas and of All Souls side by side on the Mass page; the Mass of the hour at Christmas (v700)
- [x] Whole-year check of both Offices with the notes on, every Hour to 31 Dec 2027 (v700: three Vespers of 1909 mended)
- [x] Benediction of the Blessed Sacrament as a rite of its own (Joseph, 24 Dec 2026, 22:24): tools/rites/benediction.py, tools/chant/ben09; rites.html#benediction (v698)
- [x] The signs ℣ and ℟ under the notes on rites.html stood as small letters v and r (the page did not load versiculum.css) (v698)
- [ ] The rest of the Cantus pro Benedictionibus O.P. 1909 (pp. 19-223: our Lady, the seasons, the Saints, the Commons), if Joseph chooses it: tools/chant/ben09/rd.py reads its staves
- [ ] The other verses of Psalm 116 after Benediction have no notes (the book prints the first verse only): only from a book that prints them
- [x] "For friars" setting with friars-only rubrics (decided Dec) (verify). **(the role "Friar" (v641 and before).)**
- [x] Caeremoniale O.P. 1869 text on the rubrics page (decided Dec) (verify). **(caeremoniale.html.)**
- [x] Links to the Order's bookstore and to donate to the Eastern Province; private-devotion notice; not-affiliated
      disclaimer (decided Nov) (verify). **(at the foot of every page.)**
- [x] Offline download: two weeks or everything (v724, 25 Dec; js/offline.js).

- [x] Other Sacraments + Rites: the page, Penance and the Anointing of a sick friar (v609, 21 Dec 2026)
- [x] Emergency page: absolution, baptism, anointing, blessing of the dying, sorrow for sin (v609, 21 Dec 2026)
- [x] Rites: the baptism form seen on the page images of the Rituale Romanum, 1937 printing (Joseph allowed the download; 21 Dec 2026, v610)
- [ ] Rites: a second reader for the English (the 283 forms that change with friar, sister, one or several read through on 25 Dec 2026: all right)
- [x] Rites: Communion of the sick, commendation of the dying, burial (Processionarium 1913 pp. 162-221, 1930 pp. 158-219; v630, 22 Dec 2026; every Latin line read a second time on the pages of both editions)
- [x] Rites: "Wear / Have ready / Who may give it" read by a second reader (v631)
- [ ] Hymns: the site keeps one tone for each hymn whatever the rank; the Antiphonary of 1933 gives tones by rank (e.g. pp. 46*-49*, 107*): Pia mater, Hujus obténtu, Quæ vox, Vírginis proles, Sanctórum méritis
- [x] Rites: visiting the sick, excommunication, Chapter, refectory, elections, General Chapter, Master of Theology, receptions, rules for blessings; preparation and thanksgiving on prayers.html — done 23 Dec 2026, v638.
- [x] Rites: the nuptial blessing: needs a picture of the Missal of 1939, pp. 96*-97*, then a reading (tools/rites/caer_text.txt has the rest). **Done v678: the Missal was here all the time (M39.pdf, HANDOFF.md § Missal PDF); pp. 95*-97*, 48 and the page before the Kalendar read by eye; rites.html#nuptial.**
- [x] prayers.html on a computer: a link to a place inside the page stops 1,300 to 2,100 px too high. Done, v640.
- [x] Search: single rites are not found by name. Done, v640.
- [x] Rites: everything of the books that is not on the site yet (Joseph, 22 Dec 2026, 17:41-17:51), by part (all in data/rites since v641):
      (done, v635: Third Order clothing and profession, a child clothed by devotion or vow, Rosary Confraternity and the others, reception to the benefits of the Order: Cæremoniale 1869 pp. 541-550, Formularium 1913);
      receptions of a convent, legates, princes, elections, the Pontiff's visitation (Processionarium 1913 pp. 135-145, 1930 appendix); chapters, daily chapter, mastership of theology, nuptial blessing, blessing of the preacher, visiting the sick, vesting prayers (Cæremoniale Pars III)
- [x] Rites: the twenty questions to a dying lay person whole, also on emergency.html (1913 pp. 212-214, 1930 pp. 210-213); the exorcisms (Breviary 1909 pp. 222*-226*), the blessing against mice, locusts and worms (Formularium pp. 24-26): live v634
- [x] Processions page: what is missing (1913): general rules 1, sprinkling 2-5, Easter 37-45, St Dominic 73-76, Assumption 77-81, chants of Our Lady 82-88, Saints of the Order 96-110, other Saints 111-117, time of war 118, Te Deum 119-123, weekly procession for the dead 300-302, monthly processions 304-324, prayers on the Passion 324-327; notes of the All Souls' procession Done, v641.
- [ ] Chant for every sung text (Joseph, 22 Dec 2026, 17:45): list every sung text of the Office, the Mass and the rites that has no notes; fill it from the Order's books; what no book has stays listed
- [x] Mass page: links to the processions of St Dominic and the Assumption (js/app.js procOf; the booklets have their own list). Easter: at dawn and at Vespers, so it belongs to the Office page.
- [x] 1909: about 25 general rubrics of October to December, and more in the rest of the year, stand on no day (list: tools/b09/lay, rubcov; found by machine text, to be read on the page). **Done: v676: both volumes searched again (tools/b09/lay/rubcov.py, 1,394 lines): what is left only says which text to take; the one that told what to do (Compline of Wednesday in Holy Week, vol. 1 pdf 512) is in.**
- [x] 1954 Office of the Dead on the Anniversaries: the notes of the choir from the Cæremoniale nn. 640, 652-655, 665, 1976-1978, as in the 1909 Office (v704, posture.py dead54).
- [x] Booklets of All Souls: all nine stations (Joseph, 23 Dec 2026: "9").
- [x] TONES CHECK (Joseph, 23 Dec 2026, 15:43): the common tones against the Processionarium 1913 pp. 395-435 — done 23 Dec, v652 (tools/chant/tones/report.md).
- [ ] Tones, what is left: chapters of one member only (the book wants two to four, "pro sensu verborum", p. 402); "Dómine, exáudi" (not in the book of 1913); Noctem quiétam and the Kýrie of the Preces for 1909 by the Completorium 1911 pp. 1, 16-17; short responsories (396-398), Amen after hymns (p. 401); the prayers of the Office of the Dead when several are printed; rule 8° (the ending after a quotation in a homily, p. 412).
- [x] TE LUCIS IN THE 1909 OFFICE by the Completorium of 1911 (and the 1954 one checked again by that of 1949): v655.
- [x] The Gloria Patri of the responsories in its own tones, great and short, both Offices: v657.
- [ ] Matins chants still without their melody, in no book found so far (1862, 1933, 1936): "Omnes de Saba ... * Et laudem Domino annuntiantes" (Epiphany), "Prope est Dominus" (4 June 1954), "Diffusa est gratia" (15 Oct; 10 Dec 1909), "Descendit Jesus cum eis" (19 March), "Omnes gentes ... et glorificabunt" (3 and 17 Jan), "Quis ascendet, aut quis stabit" (28 Dec), "Angelus Domini ... in Aegypto" (Holy Family 1954), the 1909 votives of 17 Dec and 26 Feb. The rest of the 14 were read from the Antiphonary of 1862 in v658.
- [x] 1909: the tunes of the hymns of the Hours by its own books (Vesperale 1900, Antiphonary 1862, Processionarium 1913), as the 1954 Office has them since v657. **Done 24 Dec (v685):** tools/office/hymntones09.py, 416 days.
- [ ] QUESTIONS on the hymn tunes of 1954 (for Joseph, or a cantor): (a) weekdays of Passiontide: the Hours to Vexilla Regis "usque ad Cenam Domini" (p. 452, taken) or to the ferial tune that "numquam variatur" (p. 14; so the Antiphonary of 1862, t. I p. 75)? (b) Dedications of 9 and 18 Nov: tune of the I class by the Common (p. 20*) or "pro qualitate diei" (p. 15, taken)? (c) S. Joachim, 16 Aug, and Our Lady of the Snows, 5 Aug: tune of the octave or of the feast? (d) S. Teresa: tune II (p. 989, taken) or VI (p. 986)?
- [x] THE LITTLE HOURS' HYMNS TO THE FEAST'S TUNE: "Hic tonus et stropha ... cantantur ad omnes Hymnos ejusdem metri per totam Octavam" (Antiphonarium 1933, supplement p. 4**, Sacred Heart; look for the like rubrics at Christmas, Epiphany, Corpus Christi, the Assumption, the Rosary, All Saints, and the common tones of the little Hours by rank). OPChant.hymn (js/chant.js) can sing any hymn of the metre to any tune.
- [x] Office Latin: about 2,000 word forms of three syllables or more stand without their accent (e.g. "promittunt", "Jubilate Deo", "o dulcis Virgo Maria"): to be compared with the page and given the accent where the book has it. **Done: v675: most are æ, œ, y, on which the books print no accent; about 90 lines (2,700 places) really had lost one, found in the same passage of the page and mended (tools/office/b24/fix/accents24.json, tools/b09/fix/psalter_words09.json). Left: words of the Martyrologies.**
- [x] FLATS BY THE LINE (Joseph, 23 Dec 2026, 14:25): rule, method, tools and lists in tools/chant/FLATS.md. Done in v650 for the Office (1933, 1936, Nocturnale, Thompson), the Passions, the Triduum of 1927 and the hymns sung whole. Done in v672: 318 Mass chants of the Graduale of 1950 (tools/chant/g50). Done in v694: the Graduale of 1928 (op-g28-*). Done in v696: the pieces of 1862. Nothing left.
- [x] MASS CHANTS SET AGAINST THE PAGE: v672 (318 chants) and v673 (the other 683 of the Graduale of 1950): 88 mistakes mended, tools/chant/g50/notes.txt.
- [x] Mass chants: strokes, small ornamental notes and flats of the Graduale of 1950 and of 1928 (v693-v695; tools/chant/g50/README.md, tools/chant/g28read/README.md).
- [x] Washing of the altars (gabc/op-abl-*, 42 pieces) and its responsories in the Office: a second reading of every note and syllable against the Triduum of 1927, pp. 83-111 (signs had been read as notes; some syllables stood one note off). Done in v690.
- [x] (v691) The other chants of the Triduum of 1927 (Lamentations, lessons, Mandatum, litany, Exsultet, Good Friday, prayers: some 100 pieces with notes of their own): the same check with tools/chant/abl/second.
- [x] Thompson's pieces (data/chant/op/Ta*): two or more syllables on one group, and the small bars left out: v683.
- [x] gabc/op-hy-sacris-solemniis (the Roman melody) taken out; the Order's own from the Processionarium of 1913 (P13-hy-sacris) stands in the Library and the Office (v682).
- [x] SWITCH FOR THE NOTATION OF 1862 (Jandel), asked by a visitor and by Joseph, 23 Dec 2026: done for the 1,378 pieces of 1862 in the Office (v659).
- [x] The notation of 1862 on every page, and the chants of the later books in it by the book's rule (Joseph: "Yes I do", 23 Dec 2026, 20:41): v660, as two settings, Rhythm and Look.
- [ ] The last doubtful tails of the 1,378 pieces of 1862 (about 1 in 100).
- [ ] Words of the scores (tools/chant/word_check.py): ("missisunt" stands only in Ta3-255, which no page shows; "probavérunt" in Ta1-1074 set right on 25 Dec 2026 by the Venite of the first tone.) English-style syllables in some GregoBase scores ("Vener-unt", "sap-i-en-tiam", 113xx): set the consonant with the vowel after it.
- [x] 1909 Office, Pretiosa: "Novem Lectiones." after the Anniversary is a rubric, and the English of "Deus, qui inter Apostolicos Sacerdotes" as in tools/office/obitus54.py (obitus09.py ANNIV and prayer). Done, v644 (July on with the days of July).
- [x] O sacrum convivium of the Office (op/7187): the flat of the page (Antiphonary 1862 t. II p. 221) stands again at its seven notes: v648.
- [x] (v692) Rites: the notes of the burial (Subveníte, Antequam náscerer, Clementíssime Dómine, Líbera me and its verses, the Kýrie: 1913 pp. 194-227, 285-292; 1930 pp. 191-225, 283-290)
- [ ] Rites: burial 1930 p. 222 names Ps. 148 where the Lauds of the Dead (p. 268) have only Ps. 150: both are given with a note; a Dominican should say which
- [x] Rites: reception of novices to the habit and the profession of a friar (1913 pp. 146-152, 441-443; 1930 pp. 149-158), read by a second reader against every page (v623, 22 Dec 2026)
- [x] Rites: blessings, before the next rites (Joseph, 22 Dec 2026: "Can you put blessings on there before the next rites and stuff") — done 22 Dec 2026, v625
- [x] Library: the hymns sung whole have the Order's own words (Joseph, 22 Dec 2026: "Make sure that all the chant also makes it on the library") — done v626
- [x] Rites: the notes of what is sung; English names turned into Latin (Joseph, 22 Dec 2026) — done v625
- [x] Library: 27 whole hymns (gabc/op-hyf-*) whose later strophes are Divinum Officium's words: set the words of the Order's Breviaries (tools/hymns/build_full.py) **(v640 and before: 76 of the 78 have the words of the Order's Breviaries; two (St Albert, 15 Nov; the Doctors' second hymn) are not in the two Offices and keep the older source, named in the file.)**
- [x] Chant: places where a bar stands inside a word in the pieces read from the Antiphonary of 1862 (tools/chant/split_words.txt): 214 had been joined already, the others looked at on the page (v689); most are true (a bar in a long melisma)
- [x] Blessings: prayers for visiting the sick (Formularium pp. 53-63); unclothing a child of the habit (pp. 97-98) **(visit.json compared with the Formularium pp. 53-63 on 24 Dec: the same rite, both forms; #child has the taking off of the habit.)**
- [x] Rites: veiling of nuns from the Processionarium of 1913, pp. 152-162, with its seven chants (v628, tools/rites/veil.py; read a second time on the pages by another reader).
- [ ] Rites: the nuns' own ceremonial to be found (1930 p. 158: "Cæremoniale de Receptione ad habitum et Professione pro Monialibus et Sororibus ejusdem Ordinis"; ask Joseph before any download)
- [x] Rites: print or save as PDF, this rite or all of them (v611, 21 Dec 2026)
- [x] Rites: every rubric in its place, right over its words, in the look of the Office; the remarks out of the prayers (v615, 22 Dec 2026)
- [x] Rites: chant of the clothing and of the veiling (v625, v628)
- [x] The language of the whole site in four choices: Latin, Latin on top, English on top, English (v623, 22 Dec 2026)

## 11. Laptop and tools
- [x] Overnight reading with the battery guard; second readings of all queued books (done 12 Dec 2026).
- [x] Progress monitor at http://localhost:8765 and on the phone over Wi-Fi (done 12 Dec 2026).
- [x] Control centre (pause, queue, vitals, temperatures, lock-in), remote over Tailscale; two pages read at once (about 20% faster) (done 13 Dec 2026).
- [x] Rubrics of the Breviary page (breviary-rubrics.html): Latin of the Rubricæ generales of 1909 and 1924 online from the machine reading, marked (13 Dec 2026); English (AI translation, labelled) still to do; check against the page. 13 Dec: Joseph's AI translations taken where the Latin they were made from matches this reading: 1924 §§ XXII–XLII mostly (76 paragraphs); his 1909 files were translated from a different Latin text (not this Breviary's), so only 10 paragraphs fitted; still needed: 1924 §§ I–XXI, the rest of § XXVIII and § XLII, and 1909. **(all 426 paragraphs have their English.)**
- [x] Project status page in the Library (status.html): simple view and tech tree of every planned feature (done 13 Dec 2026).
- [ ] Reading queue: 1924 Breviary, then Ordos 1890 and 1884, Triduum 1927, Holy Week 1890, Diurnal 1903,
      Compline 1911 and 1849, Vesperale 1900, Supplement 1923, Office of the BVM 1895, Ordo 1944, Antiphonarium 1862.
- [ ] **Joseph**: a stronger charger (the current one cannot keep up, so the reading pauses at 10%).
- [ ] Optional: a password on the monitor page if the Wi-Fi is shared.
- [ ] **Joseph**: delete the old remote branches on GitHub (Claude's deletes are refused).

## 12. Volunteer review system with logins (option 1: Supabase): LAST
**Joseph, 13 Dec 2026: this comes last.** First get all the texts on the site, and reach the goal of text and chant for
everything (sections 1–11); only then build the review system.
Plan: the site stays on GitHub Pages; Supabase keeps logins, votes and word images; a nightly GitHub Action
writes settled words back into the Office. Medium difficulty overall: standard parts, about 3–5 working sessions,
plus Joseph's setup steps. The hard parts are the word cut-outs with good choices, and keeping wrong answers out.
- [ ] **ASK** Rights to show word cut-outs publicly: the 1909 scan (from the person who shared it) and the 1924
      scan (Polish Dominican library: their terms say to ask about reuse). Until settled, review stays private.
- [ ] **Joseph** creates the free Supabase project and adds its keys as GitHub repo secrets (Claude cannot create accounts).
- [ ] Database: tables for words (cut-out, context line, choices, status), votes (user, word, answer, time),
      reviewers (reliability score), test words (known answers).
- [ ] Security rules: users can only add their own votes; nobody can edit others' votes or the word list.
- [ ] Word pipeline (laptop): make the cut-outs and the choices from the witnesses (1909 readings, Vision, 1924,
      dictionary), upload to Supabase.
- [ ] Login on the site: email link and Google; a small account menu.
- [ ] "Help check the Office" page: one word at a time, the cut-out and its line, tap a choice or type it, skip;
      phone first, in the site's style.
- [ ] Consensus: e.g. 3 agreeing answers with no strong disagreement, weighted by reliability; contested words go to Joseph.
- [ ] Test words mixed in; reliability scores; limits against spam.
- [ ] Joseph's admin view: contested words, final say, undo.
- [ ] Nightly GitHub Action: settled words → Office data → rebuild → tests → publish; a line loses its
      "machine reading" mark only when every word in it is settled.
- [ ] Privacy notice for logins (EU visitors); account deletion.
- [ ] Roll-out: Joseph only → a few trusted helpers → public.
- [ ] Later uses of logins: settings, favourite saints and booklet choices synced across devices.
- [x] 1862 Antiphonary: groups 2-5 of the new chants (366 texts, 355 scores): on the site, v656. Every note (36,497) measured again on the page by a second program (tools/chant/chk62.py), about 60 pieces looked through by eye.
- [ ] 1862 Antiphonary, left: 39 doubtful texts (/tmp/qc/out/chants2/doubtful.tsv), 169 not in the book (not_in_book.tsv: newer pieces; other Dominican books?); 43 notes in 31 GregoBase files that differ from the page of 1862 (gregobase_notes.tsv; which book is right for each?). Of the 7 'errors in the Office's own words' (site_text.tsv) "felícis soror" is what both Breviaries print, five are no longer on the site; "Sacris solémnis" is what 1924 prints on pp. 717 and 733, "solémniis" on p. 742 (the right word): correct it with a note.

## THE LOOK AND SPEED BY THE FIGURES (Joseph, 23 Dec 2026, 22:48-23:14)
- [x] What the visitors open, by device and page (Cloudflare Web Analytics); Today, the Library's row, the jumps, the feedback card: v662.
- [x] Speed, first part: the paintings (404 KB to 140 KB and less), no picture or font fetched for nothing, the day arrows (0.55 s to 0.15 s on a slowed phone), one measure a drawing: v663.
- [x] Art matched to the day (Joseph, 23 Dec 2026, 23:55): v665. js/art.js ends on 31 Dec 2030: run tools/theme/days.js and art.py again before then.
- [x] The phone view, page by page (Joseph, 23 Dec 2026, 23:57): calendar, Mass's head and settings card v665; end of an Hour, Ordo, Prayers v666; Booklets v701; Rites and Holy Week looked at 25 Dec, nothing to mend.
- [ ] Speed, second part: data/orations.js (195 KB compressed) and data/masses.js (160 KB) by season as data/r33 is; shell.css without its comments (71 to 51 KB); art/pd/thumb/*.jpg away after 31 Dec 2026.
- [ ] Look at the figures again a week after v662 (layout shift on the Mass from a computer was 0.6 at P75; closing the feedback card).
- [x] The Little Office of Our Lady (one of the five ideas of 24 Dec 2026; the General rubrics of 1909, § XXXVII, ask for it on 14 days of 2027): v706.
- [x] The fifteen Gradual Psalms (1924 pp. 139*-140*, 1909 vol. 1 pp. 158*-159*) beside the Little Office; the 1909 Office points to them on the Saturdays of Our Lady's votive Office (Cæremoniale n. 333): v707.

## THE OFFICE OF 1962 (tools/office/o62/README.md)
- [x] 26 December 2026 to 13 January 2027: v741.
- [x] 14 January to Shrove Tuesday (9 February 2027): v742.
- [ ] Lent; Passiontide and Holy Week; Easter to Pentecost; after Pentecost with the saints of each month; Advent and Christmas 2027 (S. John falls on a Monday: its nine lessons).
- [ ] Rules still to be made general in the builder: our Lady on Saturday in Paschaltide; the Commons of Apostles, holy women and Paschaltide; the versicles of the Psalter by season (psalt62.json); 3 June, 27 July, 20 September are Memoria only; missing memories 12 and 31 May, 30 August.
- [ ] The names of the memories in English (titles62/hand62.MEMO) for the whole year; canticle of Deuteronomy on Saturdays in Lent and Advent: how far 1962 prints it.
- [ ] Then: booklets and the offline package with 1962; chant for the hymns and responsories that differ.
- [x] ~~The English Passions of Mark, Luke and John with the endings of Matthew~~: dropped by Joseph, 27 Dec 2026 ("keep their distinctive stuff, but fix clefs").
- [x] The clefs of the four English Passions: Christ under His own clef with the flat; three lines of Mark to the singers of the Missal: v762, 27 Dec 2026.
- [ ] Holy Week, both forms (Joseph, 26 Dec 2026, 07:54 and 08:02): the Passions are done (v754). Next: 1939, the Latin printed under the notes a second time; Good Friday and Holy Saturday read against the Missal; then 1959, where Monday to Thursday and Palm Sunday show only the chants of the Mass: prayers, lessons and the shorter Passions from the St Dominic Missal of 1959.
- [x] All four Passions sung in English, in both forms of Holy Week (v757, 26 Dec 2026). (Good Friday of the restored form gets St John when that day is written whole.)
- [ ] The printed English of the Passions: St Mark, St Luke and St John in the version of 1959 as St Matthew, or all four in the Douay-Rheims (for Joseph).
- [ ] Holy Week in the form of 1959: the Exsultet and the prayers of the Vigil have no notes there (the form of 1939 has them; the words differ in places): the Order's book of 1959 (Cantus Gregoriani ... Hebdomadæ Sanctæ) is the source.

## THE ANTIPHONS BEGUN BEFORE THE PSALMS (Joseph, 27 Dec 2026)
- [x] Begun before the psalm, whole after, whole twice on a Totum Duplex at the Magnificat and Benedictus: words, notes, booklets, Tenebræ: v760.
- [x] Every rubric on antiphons checked against every Hour; the psalm goes on from its antiphon in the notes too; four Hours of 2026 put right: v761.
- [x] With the chant on, a hymn lost its first strophe (26 to 27 Dec): v763.
- [ ] Every verse in notes, Compline of 14 March 2027 (Passion Sunday), Christe qui lux es: the score (6927) ends with "Præsta Pater" where the Breviary of the day has "Sit laus Patri".
- [ ] The 168 antiphons whose chant in our books marks no beginning (mostly ferial Matins, from the Nocturnale): read the double bar in the Antiphonary of 1862 (`tools/office/inton.py --list`).

## A MEDITATION FOR EACH DAY: the Medulla of Fr Mézard (Joseph, 28 Dec 2026)
- [x] Both volumes written out, English beside the Latin, the book's calendar rule, meditation.html, the card on Today, the search: v764.
- [ ] Read the Latin on the pages: 372 of 379 are still the Archive's machine reading, compared with St Thomas's text and the Vulgate (`grep -l "^read ocr" tools/medulla/src/*`). The page pictures: archive.org, medullasthomaeaq0001pdme and medullasthomaeaq0002pdme.
- [ ] Better human English where it may be used: McEniry's Meditations for every day (1938) and the Adrian Dominican Sisters' book (1949): no renewal of copyright found, but only loan copies online. A letter to the Sisters.
- [ ] For Joseph: 27 and 28 November stand in both volumes (now: volume 2 before Advent begins, volume 1 after); whether a feast's own meditation should take the place of the day's (now: a link beside it).

## THE PAGE OF THE OFFICE (Joseph, 27-28 Dec 2026)
- [x] Much cleaner, the sky kept, the text in a stronger letter: v766 (office-look.css, js/office-look.js).
- [ ] Try it on an iPhone: the height of the sky, the line at the foot, the sheet, the play button.

## THE FRONT PAGE OF THE LIBRARY (Joseph, 28 Dec 2026: "a beautifully designed library landing page to show everything we have in the library"; "design a meditations button for the homepage")
- [x] shelves.html (tools/library/build_home.py): one painting, one list of the nine books; the menu's Library opens there; Today's button for the meditation shows the day's title: v768. A first draft with books on shelves and all their contents was dropped: "make it much cleaner and less cluttered". Do not grow it again.
- [x] Today itself stays as it was, by his word. Four other layouts were shown and refused the same day: plain rows, a grid, a sideways row, and a list with small pictures.
- [x] The front page as an altarpiece, one figure in a plain gold arch for each book: v769.
- [x] A painting for each book that fits what it holds (Joseph, 28 Dec 13:45): v771; Dominican art, v773 (a processional cross for the processions).
- [x] The Library's pictures of Holy Week and of the chants again (Joseph, 28 Dec 14:13: "Fix Holy Week after, also the chant one looks a little funny"): v774.
- [ ] Try it on an iPhone.

## TODAY OPENS ON THE PAINTING (Joseph, 28 Dec 2026, 13:42)
- [x] The first screen is the day's painting with the name of the day, the boxes under it: v770.
- [ ] Try it on an iPhone, in Safari and from the home screen: the name of the day clear of the bar, the first box just out of sight.
- [x] On a phone with the text size at Large or Extra large, Today was wider than the screen and the first letters of the day's name were cut: v775 (--vw in shell.css).

## ONE LOOK FOR EVERY PAGE (Joseph, 28 Dec 2026, 14:14: "make sure everything fits the design language")
- [x] Every section seen on a phone, a tablet and a computer, by day and by night; 12 things that did not fit put right: v775.
- [x] The same look at the Offices of 1909 and 1962, the Little Office and the Office of the Dead (24 Hours on 11 days): v776.
- [x] The same look at every single rite, blessing and procession: all 154 seen on a phone, v778.
- [x] One experience: every section opens on a tall painting and is read in the letter of the Office: v778.
- [ ] The Meditations on a computer: the wide crop of the drawing is hard to make out; another Dominican picture, wide, would do better (Joseph went live with it, 28 Dec).
- [ ] Ask Joseph: Matins of 1909 on Maundy Thursday, Good Friday and Holy Saturday print "At the Our Father all bow profoundly" twice in a row, at each Nocturn.
- [ ] Try the whole of it on an iPhone.

## THE AUDIT OF THE INTERFACE (Joseph, 28 Dec 2026, 22:05; his words in RULINGS.md)
- [x] Phase 1, one shell: menu, Library row, head and footer written into every page by tools/shell/build_shell.py from one list; What's new and Report an error opened from one footer; blessings counted from the data (61); Today's order; Emergency's own head; skip link.
- [x] Phase 2, one set of settings: one Language (the same four words) everywhere, the calendar named and changed from the line of the day on Today, the Mass and the Ordo, the 1962 Office says which days it has, the chant editor behind Settings > Contributor tools, every window and row of choices by keyboard; practice mode and the customs of a province no longer kept under one name.
- [x] Phase 3, reading: every chant on paper (28 Dec: a printed Mass had 4 of its 34 chants), Settings > Chant > Size of the notes, places to touch, contrast, titles kept with their text on paper, how long a booklet takes and how many pages it has.
- [x] Phase 4, single pages: the welcome (each country once, every step skipped), a Mass list one can search, the psalm tones' verse numbers and verse 6 of Psalm 94, the first moment of the psalm tones and the chants, what an error report carries, the present day in the Ordo.
- [x] (live v779, "Push them all", 29 Dec) Words of the books in phase 4 (tools/rubrics/finish.py, tools/names/titles.py): ligatures of the Missal's rubrics, "sero" in 1924 § XXXVIII, article VII of the Cæremoniale, titles of the Masses. STILL to check when the pages are at hand: ae or æ on pp. 21-60* of the Missal of 1939; the title of § XXXVIII on p. [46].
- [ ] tools/office/rubrics/brevrub_page.py no longer runs on the page as it stands (its search for </style></head> fails since before v778); its last changes to the page were made by hand.
- [x] Phase 5: the table before and after (29 Dec, 20 in the folder refactor).
- [x] (live v781, 30 Dec) The finish. Left alone: the crop of the Meditations on a computer; the English of the hymns at Compline, running on as prose but for its last verse.
- [ ] Try v779 on an iPhone, on a printer and with a screen reader read aloud.

## THE GOSPEL AT PRIME (Joseph, 29 Dec 2026, 15:29)
- [x] (v780, 29 Dec) Every day of the three Offices checked and mended (tools/office/evang26.py).
- [ ] Ask Joseph: 1954, 26 Aug and 12 Oct 2027, ferias whose Matins has the Sunday's homily: the Rule (Breviary p. 395) or the Sunday's Gospel (Martyrologium 1925 p. 360). The Rule stands for now.
- [ ] 1909 Matins of 11 and 12 Dec 2026 still lack lessons i and ij ("in praeparatione"); lessons i to iij of 4, 20 and 24 Nov 2026 are of the Common where 2027 has the Scripture of the day.
- [ ] 1954, 16 Dec 2026: the other Hours of that day are still in the form of 1962.
