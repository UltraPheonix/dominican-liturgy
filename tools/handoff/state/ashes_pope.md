# Ash Wednesday blessing of ashes (A) + the Pope's name in chant (B) — helper "ashes_pope", 3 Dec 2026

Joseph's rulings, RULINGS.md 3 Dec 09:05. Not pushed by this helper.

## RESUME HERE (3 Dec, second helper run, tasks 1-5 of the main session's list)
- Task 1 (Ash Wednesday after Joseph's 09:59 rulings): DONE in code, browser check queued (/tmp/ash_check1.log).
  Files: tools/ashes/build.js, tools/ashes/psalms_la.txt (new), tools/ashes/psalms_en.txt (new), data/ashes.js,
  gabc/op-ash-absolutio.gabc (header only), js/app.js (2 lines, see below), js/booklet.js (3 edits), tools/ashes/check.py.
- Task 2 (Pope's name in chant): DONE in code, check queued. Files: js/names.js, js/app.js (1 line in renderInto),
  tools/proc/build_proc.py (RENDER), processions.html (rebuilt).

- Task 3 (Corpus Christi procession): DONE except the notes of 3 responsories + Sacris solemniis (see "C").
- Task 4 (1959 Holy Week in the booklets): code done (js/booklet.js hw59, js/bbuilder.js "Holy Week rite"), tests queued.
- Task 5: the year run started 13:00 (/tmp/yr/run_all.sh: year.js both calendars, mass_sweep PORT=8765, year_check.py
  mass 1939/1960 in locked chunks, book 1939/1960). Old results copied to /tmp/year_prev/ (tracked files deleted locally,
  the new run rewrites them: do not push the deletions).
- 3 Dec ~12:55 the coordinator froze js/app.js, js/booklet.js, js/names.js, processions.html for a push: do not edit them
  until it confirms.

## C — Corpus Christi (task 3)
Processionarium O.P. 1913 pp. 51-66 (pdf 67-82): p. 51 rubric (as the Ascension p. 46; "quando defertur SS.
Sacramentum ... ut in Dominica tertia mensis" = Appendix p. 320), stations: ℟. Respexit Elias (toni iij, pp. 51-52),
℟. Accepit Jesus (toni vj, pp. 52-53), ℟. Unus panis (toni j, pp. 53-54); at the church door Ant. O sacrum convivium
(toni v, with an ending "sine allel."), ℣. Panem cæli, Oremus Deus qui nobis (p. 54); "Ad Processionem generalem" (p. 55):
Pange lingua toni iij / vj / v (pp. 55-57), Sacris solemniis toni vij (pp. 57-59), Verbum supernum toni viij (pp. 59-61),
Lauda Sion toni vij et viij (pp. 61-65), Ant. O quam suavis toni vj (pp. 65-66).
GregoBase (live source lists 11/12/14/20, 3 Dec): has O sacrum 7187, O quam suavis 5027, Verbum supernum 5303 (1st
stanza), Lauda Sion 4211 (G50, Fr Innocent Smith), Pange lingua (site files op-pange-iii/vi/v from AM33, checked vs the
Triduum 1927); NOT the three responsories nor Sacris solemniis. Those used: tools/proc/gabc/cc_osacrum, cc_oquam,
cc_verbum ("linquens" for GB's "linguens"), cc_lauda (final Alleluia of the Mass dropped, Proc. ends at Amen; "datur"
for GB's "datus"); each compared with the Proc. page BY EYE only (same melody; not note by note).
Files: tools/proc/proc_data.py (section 'corpus', after 'ascensio'), processions.html (rebuilt), js/app.js procOf
(CorpusChristi link), js/booklet.js extras 'proc-corpus' (+ text-only pairs read for the corpus section only).
Test: check.py proc: #corpus 7/7 chants drawn, 390/1300 x 1939/1960, no errors; Mass-page link OK.
To do: typeset the 3 responsories and Sacris solemniis from the page. Tools: /tmp/tr/grid.py (staff-position grid on the
300-dpi page, pdftoppm -r 300 -f 67 -l 70 -gray -png p.pdf /tmp/ap/cch). Calibrated on Viri Galilaei (p. 46): the
notes of a syllable stand over its vowel (a melisma runs on to the right under the next syllable's consonants).
DRAFT (unchecked, c4 clef, staves 1-3 of p. 51) for Respexit Elias:
  (c4) RE(efEDg)spe(fe)xit(e) (::) E(dg/hiHG)li(hj)as(j) (;) ad(i) ca(jk)put(j/jIHG) (,) su(hj)um(j) (;)
  sub(jIG)ci(h)ne(g)rí(f)ci(gh)um(gFE) pa(de)nem:(e) (:) qui(efED) (,) sur(ghg/hj)gens(j) (;) có(ijk)me(jij)dit(hGF) (;)
  et(gh) bi(gFE)bit.(e) (::) Et(g) am(gh)bu(hg)lá(g,jjIHh)vit(g) (:) in(efd) for(e)ti(f)tú(gh)di(hg)ne(g) (;) ...
  doubts: "Re(efEDg)" vs "spe(g/fe)"; "ca(jk)" upper note k or l; the h with a left stem at the end of "lá".

### js/app.js lines (this run)
- renderInto (line ~437): `if (body && window.OPNames && OPNames.gabc) body = OPNames.gabc(body);`
- massSequence (line ~1719): the foot of the altar on Ash Wednesday, 1960: `{t: 'ordo', k: 'foot', ash60: 1}` instead of od('foot')
- drawOrdo (line ~2176): `if (k === 'foot' && it && it.ash60 && ...) lines = ASHES.foot60(lines);`

### Task 1 details
- Absolution "Dóminus Jesus Christus": already sung in the Hours tone (gabc/op-ash-absolutio); header now cites the ruling.
- The seven psalms in full: a fold "Psalmi pœnitentiales" (F block) in both forms, text of Proc. pp. 6-13 as printed (accents
  as printed: the book omits some, e.g. sagittæ, infixæ, altare, vitulos, sacrificium (50:21), sæculum; the fi ligature
  hides the accent in infirmus, confirma, filios, deficient, configitur, fieri; "lácrymis", "pópulus" (101:23) as printed;
  the flexa sign as †), English Douay divided as the book divides the verses, Glória Patri after each psalm (the rubric).
  How sung: the book prints no notes and names no tone ("alternatim dicendo Versus", p. 6; the antiphon "sine cantu");
  GregoBase has no Dominican score: text only.
- 1939 preces: the ℟. of each versicle added from Proc. p. 13-14 (the Missal p. 54 prints the versicles only).
- 1960 (M65 p. 41): Mass after the blessing without the Confession: data/ashes.js ASHES.foot60(lines) replaces the
  foot-of-the-altar lines from "In nómine Patris" (with its rubric) to Aufer a nobis and the kissing of the altar by the
  M65 rubric (cited), in the Mass page, the priest's booklet; the people's booklet shows the rubric. 1939 unchanged.
  The evening-Mass ¶ (repeat the blessing) is already printed in the 1960 rite.

## A — done
Files:
- tools/ashes/build.js (new): generates data/ashes.js and gabc/op13-ash-dv, op13-ash-ostende, op-ash-exaudi-vv,
  op-ash-exaudi, op-ash-absolutio, op-ash-benedictio, op-ash-benedictio-60, op-ash-concede. Run: `node tools/ashes/build.js`.
- data/ashes.js (new, generated): window.ASHES["5aw"]["1939" | "1960"] = one section in the HW_TEXT block format.
- js/app.js (2 edits): massSequence, `hw('start'); ch('pr')` → the ASHES section pushed as {t:'hwtext', n:'ash'} (else
  ch('pr') as before); ProprOP gains `cal60: function () { return cal60(); }`.
- js/booklet.js (1 edit, extrasOf line ~325): the '5aw' 'pr' entry gets hw:'ash', new wording, src M39 pp. 54-56 /
  M65 pp. 39-41 (via api.cal60).
- index.html, booklet.html: `<script src="data/ashes.js">` after holyweek_text.js. sw.js: 'data/ashes.js' in SHELL
  (VERSION not bumped).
- tools/ashes/check.py (browser check), tools/ashes/books.py (booklet PDFs).
Tests (3 Dec, under the lock): node --check all; `check.py mass`: 390x844 and 1300x900 × 1939/1960 × propers/solemn/low:
1 section, 11 chants all drawn, rite before the Introit, no page/console errors (aborted font requests ignored).
Booklets for 10 Feb 2027: Priest/Choir/People solemn 1939 and 1960 + Priest low 1939: ready, no chant or page errors.
Screenshots and PDFs: /tmp/ash_shots/ (mass-*-rite.png, mass-*-top.png, *.pdf), contact sheets /tmp/ash_books/ash39-*.png.

Sources used (each block cites its page):
- M39 pp. 54-56 (pdf 61-62, spreads); M65 pp. 39-41 (pdf 50 right, 51) as the 1960 form.
- Processionarium O.P. 1913 pp. 6-19 (pdf = printed + 16 here): notes of Dóminus vobíscum (p. 14), Osténde (p. 19),
  prayers pointed for the tone (pp. 14, 15, 19); tone of the Orations at the Hours pp. 407-408 (OPMassTones 'hours').
- Graduale O.P. 1950 = /home/claude/dl/caer/g.pdf (pdf = printed + 14), pp. 67-69: Exáudi nos verses Infíxus, Veni,
  Laborávi, Glória Patri (same as Proc. pp. 16-17) → op-ash-exaudi-vv (transcribed: GregoBase has none).
- GregoBase live incipit index (3 Dec): Dominican scores only 4802/6719/5601 (Hinkley, G50), already on the site; no
  Fr Innocent Smith score of these.
- English: St Dominic Missal 1959 pp. 114-117 (/tmp/A6/dm.txt), Ps. 68 Douay (bible/en); rubrics translated (said in src).

## B — findings (not implemented)
Chants singing "N." for the Pope:
- gabc/op-hw-quad6f-06 (Good Friday 1939 bidding, M39 p. 172; Triduum 1927 p. 191 prints "Papa nostro N. ⁊"): N. at
  the flexa of tone II (pp. 404-406): Leóne → Le(h)ó(h)ne;(g) (syllables after the accent to MI, as fun(h)dán(h)tur;(g)).
- gabc/op-exsultet-5 (Triduum 1927 p. 267): "Papa nostro <i>N.</i>(hhh)" three notes on the tenor → Le(h)ó(h)ne(h).
  (Same file also has Antístite / Imperatóre / Rege nostro N. — not the Pope; leave.)
- tools/proc/gabc/ex_papa (Proc. p. 134, inlined in processions.html): "fámulum tuum N.(h) quem" → accusative Leónem
  on the tenor. Its TEXT (and data/addiv.js "fámulum tuum N. quem pastórem", English "Your servant N., whom") is not
  filled by names.js today — tell the coordinator (owner of names.js text).
- The Litany has no N. (Ut Domnum Apostólicum). 1959 Holy Week has no chanted Pope prayers (text only, names.js fills).
- Render paths: Mass/holyweek pages hwGo → loadGabc → renderInto; booklets A.loadGabc/A.renderInto (procChant uses
  renderInto with gabc from processions.html); processions.html renders inline (js/chant.js OPChant.render, built by
  tools/proc/build_proc.py RENDER) and does not load names.js.
- Tests still to do for B: check.py pope (written, not run); booklets for Good Friday 26 Mar 2027.

## Questions for Joseph (this run)
6. Ash Wednesday 1960 (M65 p. 41: "statim ascendit, altare osculatur in medio et erectus se munit signo crucis"): the
   site drops everything at the foot from "In nómine Patris ... Confitémini Dómino" to Aufer a nobis. Is "In nómine Patris"
   (and Confitémini) then said at the altar with the sign of the cross, or nothing?
7. The penitential psalms carry flexa signs (†) in the Processionarium though the rubric says "dicendo": said recto tono
   or on a psalm tone? Shown as text only.
8. "percípere" (M39 p. 55) vs "accípere" (Proc. p. 15, M65) in the blessing: the 1939 form sings what the Missal prints
   (percípere). Keep, or follow the Processionarium under the notes?
9. The Bishop's name in chant (Exsultet "Antístite nostro N."): fill it like the Pope's when a diocese is chosen?

## Questions for Joseph (earlier; 1-5 answered 3 Dec 09:59)
1. Absolution "Dóminus Jesus Christus" (M39 p. 54): the Missal names no tone for it; it follows "Quae sequuntur, dicat eo
   modo, quo dicuntur Orationes ad Horas" and the Processionarium (p. 14) prints it pointed like the prayers (flexa
   signs, colon). I set it to the Hours tone (gabc/op-ash-absolutio). Sung, or said?
2. Preces "Et ne nos indúcas ... Dómine exáudi" (before that rubric) and the antiphon Ne reminiscáris after the psalms:
   given as text only (no tone named). Right?
3. 1960 = Missale O.P. 1965: its p. 41 rubric (Confiteor, Aufer a nobis omitted in the Mass after the blessing) and the
   evening-Mass ¶ are 1964/65 changes. Shown as text only; the Order of Mass still shows the prayers at the foot. Apply
   it in 1960 mode, or mark these lines as post-1960?
4. The seven penitential psalms: only referenced (Proc. pp. 6-13). Print them in full on the page?
5. M39 p. 54 prints "Kýrie elésion" (misprint); the site writes eléison.

## Joseph answered 3 Dec 09:59 (see RULINGS.md, last section) — apply before resuming

## NOTE from the caer helper (Mass helper 6, 3 Dec ~13:00): friars' lines in the ashes rite (Joseph 09:59 ruling)
- I do NOT edit data/ashes.js, tools/ashes or your app.js lines. What I add:
  - js/app.js friarsHw (~line 3024): the gate `state.hwr !== '1939'` also lets the Ash Wednesday rite through
    (window.ASHES[state.key]), in both calendars, and FRIARS lines may carry cal '39'/'60' there. friarsHw is already called
    by hwBlocks for every block of your 'hwtext' sections, so the friars' lines (data/friars.js, ids FA1-FA4, hw: ['5aw'])
    are anchored on the Latin of your R blocks: '^Quando Missa fuerit celebranda' (1939), '^1\. Quando Missa fuerit
    celebranda' (1960), '^(2\. )?Facta absolutione, surg', '^Finita benedictione cinerum, aspergat' (1939) /
    '^4\. Dum cineres imponuntur' (1960), '^(3\. )?Postquam vero Prior cineres'. If you reword or split these blocks, keep
    those openings (or tell me in tools/handoff/state/caer.md).
  - js/app.js massSequence: ONE NEW LINE just before your `hw('start'); if (ASH) ...` line: `if (O) q.push({t: 'frpre'});`
    (a strip of friars' lines before the rite before Mass: Candlemas, k 'pre' in data/friars.js); and one render line
    `else if (it.t === 'frpre') ...` in drawMass's item loop. booklet.js ignores the new item type.
