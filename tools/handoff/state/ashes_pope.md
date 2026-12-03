# Ash Wednesday blessing of ashes (A) + the Pope's name in chant (B) — helper "ashes_pope", 3 Dec 2026

Joseph's rulings, RULINGS.md 3 Dec 09:05. Not pushed by this helper.

## RESUME HERE
- **A is done and tested** (see below). **B has not been started: no file was changed for B.**
- Next step for B: add a chant function to js/names.js (its own block; the coordinator owns names.js's TEXT replacements)
  and a one-line hook in js/app.js renderInto (or loadGabc) that applies it, plus names.js on processions.html via
  tools/proc/build_proc.py (RENDER string). Design and findings under "B" below.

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

## Questions for Joseph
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
