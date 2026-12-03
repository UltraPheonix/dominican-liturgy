# Ash Wednesday blessing of ashes (A) + the Pope's name in chant (B) — helper "ashes_pope", 3 Dec 2026

Joseph's rulings, RULINGS.md 3 Dec 09:05. Not pushed by this helper.

## RESUME HERE (3 Dec ~14:30, wound down at Joseph's request; all 5 tasks done and tested)
- PUSHED as v312: tasks 1-3 first part (Ash Wednesday, the Pope's name in chant, Corpus Christi procession).
- Since v312, all tested, nothing pushed: Candlemas 1960 foot of the altar (M65 p. 382), the 1959 Holy Week rite in the
  builder (task 4), the 3 Corpus Christi responsories and Sacris solemniis (1st stanza) read from the page, the booklet
  spelling fix ("quia", not "quja"), task 5's full-year run (results below).
- Next, if resumed: the coordinator's list: (2) check that every procession day's Mass page links to processions.html
  (both calendars); (3) booklet PDF spot-check on 10 varied days of 2027 with the no-ticks builder. Also: the
  remaining stanzas of Sacris solemniis are printed under the notes (pp. 57-59) but only the 1st is typeset (like
  Verbum supernum); the responsories' doubtful readings are listed in each gabc header (check on the page).

## FILES FOR THE BIG PUSH (ashes_pope; all tested)
- js/app.js (Candlemas: ash60 'c' for S0202 in massSequence; drawOrdo `ASHES.foot60(lines, it.ash60)`)
- js/booklet.js (map of the foot items after the seq filter; ordoLines `foot60(lines, it.ash60)`; the people's foot
  rubric for 'cx'; J() "qu" fix) — also holds the coordinator's 13:30 edit (proc-salve)
- js/bbuilder.js (task 4 "Holy Week rite") — also holds the coordinator's 13:30 no-ticks edit
- data/ashes.js, tools/ashes/build.js (foot60c, foot60(lines, kind))
- processions.html, tools/proc/proc_data.py, tools/proc/gabc/cc_respexit.gabc, cc_accepit.gabc, cc_unus.gabc,
  cc_sacris.gabc (new)
- tools/ashes/check.py (modes mass pope proc builder candle)
- tools/check/out/year2027_1939.jsonl, year2027_1960.jsonl, book2027_1939.jsonl, book2027_1960.jsonl,
  year2027_findings.md (task 5's new run)
- tools/handoff/state/ashes_pope.md
Tests (3 Dec, under the lock): check.py mass 12/12, proc 4/4 (#corpus 11/11 chants drawn) + Mass-page link 4/4,
candle 4/4 (1939 Confiteor; 1960 rubric p. 382 + prayers marked), pope 12/12 (Good Friday, Exsultet, processions chant
and text), builder 8/8; booklets: Candlemas 1960 priest (rubric, no foot Confiteor), 1939 people (no "quja"), Corpus
Christi 1939 choir / 1960 people / 1960 priest, Good Friday 1959 priest/people, Palm Sunday 1959 choir, Ash Wednesday
1960 people: all "ready to print", 0 chant or page errors.

### Task 5 (final, 3 Dec ~14:25)
- year.js (both calendars), mass_sweep (224 cases, 0 flagged), year_check.py mass 1939 + 1960 (730 days), book 1939 +
  1960 (24 booklets, all ready, 0 errors). 0 page/console/HTTP errors, 0 chants that fail, 0 missing English, 0
  placeholders. 1960: only the known gaps (EpiDom1 11-12 Jan, PentDom1 25/28 May, as RULINGS 2 Dec night) and Holy
  Week's card (by design).
### Task 5 findings so far
- year_check 1939 (365 days) via year_report.py, compared with the previous run (/tmp/year_prev/findings_prev.md):
  FIXED since then: the 12 Blesseds' Introit placeholders, C79s Kyriale; Dominicae minores now Mass III (except Sundays
  with a Totum Duplex / solemn-octave memory: Pent2 in the octave of Corpus Christi etc., II). S0130b (Mass VI) and S1228
  (Mass I) now follow the previous report's bug 1 fix; the analyzer still expects VIII there and writes "III?" for minor
  Sundays: analyzer out of date, not the site. Holy Week days: card by design. Last Gospel 25 Apr: unchanged (question 1
  of year2027_report.md still open).
- New bug FIXED: js/booklet.js J() (the Missal's j spelling in the booklets) turned "quia" into "quja" (and quiétam,
  quiéscit): the rule u+i+vowel now skips "qu". Seen in the 1960 Candlemas priest's booklet, Communion of the faithful.
- year.js 1939: 2027-02-03 S0203 "no Tract": correct, M39 pp. 374-375 "Infra Septuagesimam non dicitur Tractus".
  2027-03-27 Quad6s "Alleluia in Lent": false positive (Holy Saturday). 2027-09-03 S0903 "missing gabc null": by design
  (Missal text without notes, chants later than G50). 1960: Quad6s (same), S0531 and S0903 (same, by design).
- mass_sweep (PORT=8765): 224 cases, 0 flagged.

### Candlemas (coordinator 3 Dec, the caer helper's finding)
M65 p. 382 (pdf 235, read on the scan): "AD MISSAM. In Missa quæ sequitur benedictionem et processionem candelarum,
omittitur confessio cum absolutione, una cum sequenti versiculo et oratione Aufer a nobis. Sacerdos igitur ... statim
ascendit, altare osculatur in medio et erectus se munit signo crucis." M39 has no such rubric: 1939 unchanged. 1960
Mass page: both forms (the rubric, then the prayers marked "left out after the procession"; ash60 'c'); 1960 booklets:
left out when the extra proc-purificatio is ticked ('cx'), else as usual. Ash Wednesday booklets likewise: the Confession
is left out only when the extra 'pr' (the ashes) is ticked.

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
10. 1960 calendar, Communion of the faithful (data/ordo.js commSimple): the server still says the Confíteor with
    Misereátur and Absolutiónem before Ecce Agnus Dei. The friars' Communion in 1960 follows M65's Ritus (p. l, nn. 3-7:
    no Confiteor). Does M65 give the faithful's Communion without the Confiteor too (as the 1960 Roman rubrics do)? Only
    a Dominican book can decide; not changed.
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

## Joseph answered the open questions on 3 Dec 14:12: see RULINGS.md (last section) before resuming
