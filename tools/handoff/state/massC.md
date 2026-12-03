# Mass helper (C) — processions page, booklets, chant gaps (3 Dec 2026)

Lane: processions.html / tools/proc, booklets (js/booklet.js), chant gaps, year_report.py.
Shared with B: js/app.js, js/booklet.js, js/bbuilder.js, data/ordo.js, processions.html, tools/proc (re-read before edits).
Rulings noted: 17:00 / 17:07 (1960 mode = 1939 rubrics; only calendar + texts missing from 1939 from the 1960 books).

## RESUME HERE (3 Dec ~19:00) — all tasks done; everything up to here pushed in v319
- Task 3 booklet spot-check DONE (read-only, nothing to fix found): 10 days of 2027 (Adv1 28 Nov, Christmas midnight,
  Epiphany, Candlemas, Ash Wednesday, Quad3t, Palm Sunday, Easter, Pentecost, St Dominic 4 Aug) x choir/priest/people/
  readings x 1939 and 1960 = 80 PDFs (solemn form) + All Souls S1102 (choir/priest/people, both calendars): all "ready to
  print", 0 chant errors, 0 page errors (log /tmp/mc/bk/log.txt, PDFs /tmp/ash_books/*2027_*). Text scan
  (/tmp/mc/bk/scan.py): no undefined/null/"not available"/empty brackets/split words; "N." only in the Canon's mementos
  and "Antístite nostro N." (no diocese chosen). Pages looked at: Advent choir, Christmas people, Palm Sunday choir,
  Pentecost 1960 choir, All Souls choir/people: layout clean. 1960 Candlemas / Ash Wednesday priest: the Confiteor is
  there, no M65 rubric (B's 17:07 change). Gabc-wide bars inside words: tools/check/bar_in_word.py -> fixed before v319.
- Minor, not changed: Pentecost 1960 choir p. 3 begins with one staff carrying only the "Amen" of the Vidi aquam (an
  orphan line; the pagination's keep rule) — cosmetic.

## Method (new tools, tools/proc)
- grid.py PAGE STAFF [x0 x1]: the Processionarium staff enlarged, every line/space labelled with its gabc letter (Z env).
- heads.py PAGE [STAFF]: note heads + bars (BH=1 prints bar lengths in staff spaces). heads.py cmp P:S,... GABC: aligned
  diff page vs gabc (global alignment; bars included). Bars in this book: quarter = 1 space, half = 1.5-2, full = 3.
  Bars of 1.5 spaces are ambiguous (the earlier readers took them as quarter or half): left as first read.
- barfix.py: proposes the page's bars for a gabc (used for Lauda Sion, then applied by the strophe pattern).

## Task 1 results (Processionarium pp. 51-66)
- cc_sacris: all 7 stanzas + Amen (pp. 57-59), each staff checked. Corrected the first reading of the 3rd line:
  "vé(l)te(k)ra(jij), No(l)va(k)sint(j)óm(i)ni(ih)a(gfg)" (was k/ji/j, k j i ih gf g: one step low, porrectus split);
  full bar after "gáudia" (was double). Text/accents as printed under the notes (typicum, epulis, bibite, officium,
  Presbyteris, ceteris, visita unaccented). proc_data txt aligned; rubric now "all seven stanzas under the notes".
- cc_respexit (pp. 51-52): notes confirmed; bars: half after "ambulávit" (was full), quarter after "usque" (added), half
  after "manducáverit" (was quarter).
- cc_accepit (pp. 52-53): "ce(gi)" (pes of a third; was ghi); half bars after "Jesus", "fácite", "in meam" (were full),
  half before "ánima" (was quarter).
- cc_unus (pp. 53-54): confirmed, no change.
- cc_osacrum (GregoBase 7187 vs p. 54): same notes; page adds quarter bars after Christus, Passiónis, implétur, nobis,
  pignus, inside alle- (kvJIH,gxivHGF); full bar after grátia (was half); "al(hg~)" (was h>). New cc_osacrum_sine
  (the "sine allel." ending, p. 54: da(hf/gxgvFE/e)tur(d)), wired after its rubric in proc_data.
- cc_oquam (GregoBase 5027 vs pp. 65-66): same notes; page adds quarter bars after Spíritus, dulcédinem, tuam, pane and
  inside demonstráres, inánes (GregoBase "//").
- cc_verbum: all six stanzas + Amen from pp. 59-61 (GregoBase had stanza 1); the book's clef is C3 (same pitches);
  bars as printed (double after "Verbum", then ; : ; ::). proc_data text aligned (æmulis, discipulis, præmium, salutaris).
- cc_lauda (GregoBase 4211, G50 p. 269 vs pp. 61-65): same notes; bars conformed: full bar at each line end within a
  strophe (G50 half), quarter bar at the caesura of each 8-syllable line.
- Pange lingua: iii and vi agree with p. 55; v (p. 56) has a full bar after the melisma ending line 4 → new
  tools/proc/gabc/cc_pange_v.gabc (the Holy Week page keeps gabc/op-pange-v, Triduum 1927); proc_data points to it.
- Virgas: the book draws the head of most climacus as a virga; the page-read files write it without 'v' (left as is).

## Joseph 17:45 rulings applied
- Bars: Graduale O.P. 1928, front matter "DE SIGNORUM USU" (djvu page 6 of /home/claude/books/grad): "2. Virgulæ B notam
  immediate præcedentem ceteris longiorem esse significant ... et plenissime respirandi tribuunt facultatem. 3. Virgulæ C
  ... mediocriter respirandi copiam faciunt cantantibus. 4. Virgulæ D ... non dant copiam respirandi, nisi breviter, ubi
  partes longiores fuerint." The figure: B = full bar; C = a thin bar of about two staff spaces (centred); D = a thin bar
  of about one and a half spaces or less. The Processionarium 1913 has no notitia of its own (its front matter is
  Cormier's letter and the Imprimatur). So: 3 spaces = B (:), about 2 = C (;), 1 to 1.5 = D (,). heads.py classifies so;
  applied to plain (;) of 1.5 spaces: Respexit "cibi (,) illíus", "comédit (,) et bibit", Unus "unánimes (,) in domo".
  Gregorio's Dominican bars (;1)-(;6) from GregoBase (O sacrum, O quam, Lauda, Hodie ...) are short bars already: left.
- Virgas: the head of every climacus printed with a stem (checked: all 33 looked at have it; tools/proc/virga.py)
  -> 'v' added: cc_sacris 21, cc_respexit 12, cc_accepit 4, cc_unus 10, asc_viri 3. The other procession files already
  wrote the virga.

## Task 2 results (the other processions)
- Pange lingua iii, vi: agree with p. 55; v: one bar (fork cc_pange_v, above).
- Ascension (asc_viri, asc_omnis, asc_nonconturbetur, asc_orex), Purification (pur_dominus, pur_lumen, pur_ave,
  pur_adorna, pur_responsum, pur_hodie), op-proc-olumen, salve_regina, inviolata, regina_caeli, rog_exsurge, lor_kyrie,
  lit_*: compared with heads.py cmp; every flagged spot I looked at was a misreading of the detector (rhombi, ligatures,
  flats, ledger notes, custos) except: pur_lumen (p. 68) double bars after "Quia vidérunt" and "Quod parásti" (were full)
  and a quarter bar after "fáciem" (none). rog_exsurge's verse is printed with an F clef on the 2nd line (gabc F3: same
  pitches). Not checked note by note: the litany invocations "set for this site" (lit_ora, lit_sancti ..., lor_invocation_*,
  built by rule from printed models) and the tones (tone_*, ex_*: texts not notated in the book).

## Task 4 (year_report.py)
- exp_kyriale 1939 now reads the rule of js/app.js kyriale39: Sundays II (majores: Adv1-4, 7a, 6a, 5a, Quad1-6, Pasc1,
  Pent0) else III unless a memory of a Totum Duplex / solemn octave (pv >= 79) -> II; feria/vigil without Gloria VIII,
  feasts without Gloria keep their rank; octaves VI (simple) / III (solemn). Sunday commemorations from the page:
  tools/check/sunday_commems.py -> tools/check/out/sunday_commems2027.json. Good Friday excluded (no Ordinary).
- Rerun on the 13:25 year runs (both calendars): Kyriale 25 "differs" + 6 "open question" -> 0. Other findings unchanged
  and known (Holy Week card; 1960 EpiDom1/PentDom1 gaps; 25 April last Gospel = helper B's question).

## All Souls procession in the booklets (main's request)
- js/booklet.js: extrasOf 'proc-defuncti' (key === 'S1102' only, after: true); loadProc reads the word-only pieces of
  'defuncti' as of 'corpus'; procUnits posture "After Mass" for it. Tested: S1102 2 Nov 2027 choir/priest/cong, 1939 and
  1960, all "ready to print", the procession after the Mass (people: "After Mass", the stations in Latin/English);
  S1102_2 (second Mass) without it.

## Exact lines edited (shared files)
- tools/proc/proc_data.py: Corpus section only — comment lines ~236-243; Sacris rub + txt; Verbum rub + txt;
  ('gabc','cc_osacrum_sine','','5') after the "Sine allel." rub; 'op-pange-v' → 'cc_pange_v'.
- processions.html: regenerated by build_proc.py (no hand edits).
- js/booklet.js (3 lines): extrasOf (after the "25 April on Easter Sunday" comment) the proc-defuncti push; loadProc
  `(id === 'corpus' || id === 'defuncti')`; procUnits posture(... id === 'defuncti' ? 'After Mass' ...).
- gabc/op-m39-praef-quadragesima-solemn (bar inside "dicéntes" removed), op-m39-praef-cruce-solemn,
  -epiphania-solemn, -spiritu-sancto-solemn, -trinitate-solemn, op-m39-pater-solemn (a bar doubled before the final ::).

## FILES FOR THE BIG PUSH
- processions.html (rebuilt), tools/proc/proc_data.py
- tools/proc/gabc/cc_sacris.gabc, cc_respexit.gabc, cc_accepit.gabc, cc_unus.gabc, cc_osacrum.gabc,
  cc_osacrum_sine.gabc (new), cc_oquam.gabc, cc_verbum.gabc, cc_lauda.gabc, cc_pange_v.gabc (new)
- tools/proc/grid.py, heads.py, barfix.py, virga.py, check_page.py (new tools)
- tools/proc/gabc/pur_lumen.gabc, asc_viri.gabc
- js/booklet.js
- gabc/op-m39-praef-quadragesima-solemn.gabc, op-m39-praef-cruce-solemn.gabc, op-m39-praef-epiphania-solemn.gabc,
  op-m39-praef-spiritu-sancto-solemn.gabc, op-m39-praef-trinitate-solemn.gabc, op-m39-pater-solemn.gabc
- tools/check/year_report.py, tools/check/sunday_commems.py (new), tools/check/bar_in_word.py (new),
  tools/check/out/sunday_commems2027.json, tools/check/out/year2027_findings.md
- tools/handoff/state/massC.md

## Questions for Joseph
(1, 2 answered 17:45 and applied, above.)
