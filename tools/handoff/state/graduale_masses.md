# Graduale 1928: the Mass chants still missing (helper, started 2 Dec 2026 night)

Task (coordinator): every Mass chant the site lacks that the G28 has, in this order: (1) the four G28 Masses checked/wired?
(2) EpiDom1, PentDom1; (3) Pent0s Alleluias pp. 261-262; (4) C104s pp. 104*-105*, S0609b, S1119; (5) the votive Masses'
text-only chants; (6) Paschal Alleluias C64s, C93s, Peter & Paul; Guardian Angels votive Tract; Seven Sorrows Alleluia.
Kyriale: another helper (gabc/op-g28-ky-*): do not touch. Coordinator owns KY28 + ordinaryIds in app.js.

## WARNING: do NOT run tools/g28/apply.py
It is not idempotent against today's data/masses.js: it undoes later fixes (S1102_2/3 Gradual, S0428 title, S0702 m39text,
S0613 season ...). Tested 2 Dec night, file restored from backup. Wire new chants with tools/g28/wire_masses.py (this
helper's own small idempotent editor of masses.js; JSON round-trip of masses.js is byte-identical).

## Done
1. The four G28 Masses: already second-passed and wired (D.md, 27 Nov: S1002, S1015, S1024, S1115 via corrections.json
   `set`; masses.js has op-g28-{angeli,teresia,raphael,albertus}-*). Nothing to do.
2. EpiDom1 / PentDom1 (1960 Missal M65 pp. 27-28, 199-200; read on the M65 scan, pdf pages 44-45 and 132-133):
   - EpiDom1 = In excelso throno; Resp. Benedictus Dominus Deus Israel V. Suscipiant; Al. Jubilate Deo omnis terra servite;
     Off. Jubilate Deo omnis terra; Comm. Fili, quid fecisti.
   - PentDom1 = Domine, in tua misericordia; Resp. Ego dixi V. Beatus qui intelligit; Al. Verba mea auribus;
     Off. Intende voci; Comm. Narrabo omnia.
   - G28 has NO such Masses: its Sunday in the Epiphany octave is the Holy Family (pp. 46-49), its first Sunday after
     Pentecost is Trinity (pp. 264-266), Corpus Christi follows at p. 267. In the whole G28 text layer (and GregoBase's
     Dominican sources) there is no In excelso throno, Domine in tua misericordia, Ego dixi, Benedictus Dominus Deus Israel
     or Alleluia Verba mea / Jubilate (servite). Only the Offertories/Communions exist elsewhere in G28 with the same text:
     Jubilate Deo omnis terra (Off., G28 p. 125, site id 6611), Intende voci (Off., Lent, site 5467), Narrabo (Comm., Lent,
     site 6592). The Masses themselves (texts too) are not on the site (showLacking). Left for Joseph's chant source.

## Rulings received (Joseph via coordinator, 2 Dec night)
- "Everything should be on GregoBase, check there for chants before you transcribe": first look for a Dominican score
  (G50 = GregoBase source 14, or Fr Innocent Smith); if one exists use it and CHECK it against the 1928 scan, noting
  differences; transcribe only where none exists. Note here which pieces came from GregoBase.
- EpiDom1 / PentDom1 stay "not available yet" (G50 lacks them too).

## 3. Pent0s: DONE (wired, drawn in Chrome, booklet checked)
Six gabc, each read note by note from the 1928 scan and then compared with the G50 GregoBase piece of the same chant
(all agree note for note; the G50 ids are 6596, 5244, 5665, 6443, 5989, 6552):
gabc/op-g28-pent0s-al1 (Emitte, p. 249, omisso neumate), al2 (Loquebantur, p. 255, omisso neumate), al3 (Factus est,
p. 257, omisso neumate), al4 (Veni Sancte Spiritus, p. 249, omisso neumate), al5 (Benedictus es, pp. 265-266, verse then
"Repet." Alleluia with the neuma), al6 (Laudate Dominum, p. 262, as printed with "Semel dicitur" / "Repet. Allelúia").
Wiring: tools/g28/wire_masses.py (Pent0s: al = the six, alEach, gr 6986 and grAt dropped; D.chants + D.trans records;
D.chants[id].norep on al1-4). js/booklet.js l. ~302: the "After the verse the Allelúia is repeated" rubric is skipped
for chants with norep (one-line edit, node --check OK). Chrome: Pent0s 2027-05-22 sung: 163 chants drawn, 0 errors;
booklet choir: 0 wrong repeat rubrics.
Question for Joseph (p. 262): al5 "a duobus cantetur et solum post Versum repetatur (cum neumate)": the site gives the
first Alleluia without the neuma (sung by two), then the verse, then the Alleluia repeated with the neuma. Right?

## 4. C104s, S0609b, S1119: DONE (wired, drawn in Chrome)
- C104s: the ruling's "pp. 104*-105*" are G50 pages; in G28 the Mass "Pro vitanda mortalitate seu tempore pestilentiae"
  is pp. 95*-97* (djvu 364 right - 365 right). G28 p. 95*: "Responsorium Misit Dóminus, pag. 49." Wired: gr = G50 6504
  (the Gradual of p. 49, already the site's Epi2 Gradual; from GregoBase, NOT yet checked note by note against G28 pp. 49-50,
  first staff agrees at overview resolution). QUESTION: its words end "et erípuit eos de intéritu eórum"; the Missal
  p. 90* prints "... de morte eórum".
- S0609b: G28 p. 480 (djvu 254 left): "Missa Gaudeamus ut in Communi unius Virginis non Martyris, pag. 51*, cum hac
  differentia in Officio: sanctárum Vírginum de quarum ..."; p. 52* notates the segment. New gabc/op-g28-gaudeamus-dianae:
  GregoBase 4291 (G50 p. 51*, Innocent Smith) checked staff by staff against G28 p. 51*, with the 1928 readings, + the
  p. 52* segment and the T. P. Allelúia (p. 51*, missing in 4291) read note by note from the scan.
  Differences 4291 vs G28 p. 51*: "fe-stum" last note punctum (4291 virga); G28 prints a bar after "festum"; 4291 lacks
  the T. P. Allelúia.
- S1119: G28 p. 601: "Missa Gaudeamus de Communi unius Sanctae Mulieris, pag. 59*"; p. 59*: "Missa Gaudeamus, ut in
  Festo Virg. non Mart., pag. 51* (cum differentia notata pag. 52*), praeter seq." (only the Tract Veni sponsa, G50 6032,
  differs; never needed on 19 Nov.). New gabc/op-g28-gaudeamus-elisabeth (same base; "beátæ" from p. 52* "* be-á-tæ Annæ",
  "Elísabeth" from the last line of that block). QUESTION (p. 52*): no flat is printed before "E-lí-sa-beth" (the flat
  stands before "Margarítæ", before the bar); sung as printed, B natural. Should the flat hold (as in "Annæ", "Vírginis")?
- Chrome: S0609b 2027-06-09, S1119 2026-11-19, C104s 2026-12-03 (sung): 0 errors, 0 failures.

## 5./6. Votive and Paschal chants (partly done)
- C63pp (votive Peter & Paul), Paschaltide: G28 p. 81* (djvu 357 right): "II. Allelúia, V. In die resurrectiónis, pag. 211.
  Offertorium Repléti sumus, et Communio Ego sum vitis, ut in die 25 Aprilis." Wired season.pasch al[1] = G50 5632 (p. 211),
  of = G50 5938 (the 25 April Offertory, as S0425). From GregoBase; NOT yet checked note by note against G28 p. 211-212 and
  p. 452 (first two staves of p. 211 agree at overview resolution). Chrome 2027-04-21: 0 errors, no text-only part left.
- C44cor (votive Sacred Heart, M39 44*-46*, all 8 chants text-only): ALL are printed in G28 pp. 363-368 (djvu 192 right -
  195 left), "Feria VI post Oct. Corporis Christi, Sanctissimi Cordis Jesu": Officium Egredímini (p. 363; NB no T.P.
  Allelúia printed, the Missal has one), Resp. Dícite fíliæ Sion (364), Al. Díscite a me (364-365), "In Missis votivis:
  Post Septuagesimam, omisso Allelúia, dicitur sequens Tractus Ego autem sum vermis" (365-366), "Tempore Paschali, omissis
  praecedentibus dicuntur Allelúia sequentia": Dómine Deus meus clamávi (366-367), Convertísti planctum (367); Off. Dómine
  Deus in simplicitáte (367-368), Comm. Gustáte (368). NONE is on GregoBase (G50 has the 1929 Mass; the E-incipit index
  has no Dominican Egredimini or Ego autem sum vermis). NEXT: transcribe these 8 from the scan (gabc/op-g28-cor-in, -gr, -al,
  -tr, -al2p, -al3p, -of, -co) and wire via wire_masses.py (C44cor parts + season.lent.tr + season.pasch.al). Also the
  VPA "inText" Egredímini in app.js (~l. 621) then has a melody.
- Not in G28 (searched the text layer and the votive section pp. 61*-81*: Trinity, Corpus Christi, Five Wounds 64*-68*,
  Holy Name, Holy Cross, Holy Ghost, Our Lady, Peter & Paul, then Pro unione 81*): no votive Mass of the Angels (C61ang),
  no Passion votive "Ecce vidimus" (C47pass), no Christ the High Priest (C64s, after 1928); the Guardian Angels Mass
  (pp. 567-571) prints no Tract; 15 Sept. (p. 558): "omnia ut in Feria VI post Dominicam Passionis pag. 352 praeter quod
  omisso tractu cantatur sequens Allelúia V. Stabat" (= the site's op-g50-stabat-sancta-al) — no "O vos omnes" Alleluia.
  Not on GregoBase G50 either: Hóstiam et oblatiónem, Beátus homo, Vita nostra (Epi1 votive), Ipse invocábit / Habet in
  vestiménto (Christ the King votive), Fundaménta / Tu glória Jerúsalem (S1208 votive), O vos omnes Alleluia (S0915,
  C47pass), Angelis suis Tract (S1002, C61ang), In die resurrectiónis is 5632 (done above).
  Candidates by identical text, NOT wired (need Joseph's yes: the G28 does not assign them to these Masses):
  C61ang gr "Laudáte Dóminum de cælis ... V. Laudáte eum omnes Angeli" = op-g28-raphael-gr word for word (G28 pp. 589-590);
  C61ang al "In conspéctu Angelórum psallam tibi: adorábo ..." = the Missal's Ps. 137 text; the Graduale sings it as
  "... Dómine Deus meus" (G50 5176, G28 p. 470) — cf. the St Raphael ruling.
  S1208 votive Tract "Fundaménta ejus": G28 p. 379 (Vigil of the Immaculate Conception) has a "Fundamenta ejus" piece:
  check its text against M39 p. 334 before using it.
  C93s (Pro Fidei propagatione, 1939) and C64s: not in G28 (C93s's G28 neighbours: Pro unione Ecclesiae 81*-84*, Pro
  eligendo Summo Pontifice 85*-90*, Tempore belli 91*, Pro quacumque necessitate 92*-93*, Pro vitanda mortalitate 95*-97*).

## 7. Session of 3 Dec 2026 (helper 2)
### 7a. G50 scores checked note by note against the 1928 scan (crops with tools/handoff/scratch/g28w/crop2.py, every staff)
- G50 6504 (Misit Dóminus, C104s Gradual) vs G28 pp. 49-50 (djvu 35 right, last staff; djvu 36 left, staves 1-7): AGREES note
  for note (pitches, neume groups, B flats at "e-ó-rum" and "num.", bars in the same places, clef c3, mode V). Words as G28:
  "de intéritu eórum". No change.
- G50 5632 (Alleluia V. In die resurrectiónis, C63pp T.P.) vs G28 pp. 211-212 (djvu 116 right staves 7-8; djvu 117 left staves
  1-2): AGREES note for note (c3, mode VII). No change.
- G50 5938 (Off. Repléti sumus, C63pp T.P.) vs G28 p. 452 (djvu 237 left, staves at y 1560-2790; c4, mode I): AGREES note for
  note, including the flats on "mus" and "vi-" and the NATURAL before "cór-" (zoomed: a natural sign, as G50 "iy"). No change.
  (G50's header says p. 455: that is the 1950 page; G28 prints it on p. 452.)
- G50 5176 (Alleluia V. In conspéctu Angelórum ... Dómine Deus meus, for C61ang) vs G28 pp. 470-471 (djvu 247 left staves at
  y 2352-3252, right staves at y 630-1130; c4, mode I): AGREES note for note. No change.
- So no difference to log for any of the four.

### 7b. Joseph's rulings of 3 Dec (in RULINGS.md), applied
- Pent0s Alleluia V: current form right; untouched.
- C104s Gradual: G28's words "de intéritu eórum" kept; untouched.
- op-g28-gaudeamus-elisabeth: flat carried through on "Elísabeth": "sa(hih)" -> "sa(ixhih)" (c4, B = i), commentary updated;
  gregorio compiles.
- C61ang (votive Angels): wired with wire_masses.py: parts.gr = op-g28-raphael-gr, parts.al = 5176, season.pasch.al =
  [5176, 6824] (T.P. Alleluia I In conspectu, II Angelus Domini as before); the Tract Angelis suis stays text-only (no G28
  melody); new D.trans record op-g28-raphael-gr (Douay Ps. 148:1-2; there was none); Mass note rewritten (cites G28 pp. 470,
  589-590 and the Missal's different Alleluia verse). C63pp's stale note ("no Dominican melody available") rewritten too.

### 7c. apply_fixes conflicts (coordinator, 3 Dec): "CONFLICT(add) C3.json ['masses','C61ang']" and the same for C63pp
- Cause: C3.json ADDS these Masses whole (also C44cor and S1208.vot); wire_masses.py then changed them, so the live value no
  longer matched C3's "new".
- What C3 wanted: the whole Mass as the Missal gives it, with the wired chants as text-only items (vtext/vnote). Diffed: the only
  differences were the wired chant items and the notes (and "Ángelis" -> "Angelis", which is apply_fixes' own canon()).
- Fix (wire_masses.py, idempotent): (1) the chant items it replaces keep the Missal's text as `mtext`/`mnote` (taken from the live
  item or from C3's value at the same position; not displayed: app.js shows `vtext` instead of the chant, so it cannot stay
  `vtext`); (2) at the end it sets every fixes/*.json "add" entry for a Mass it wires to the wired value (+ a "wired" remark), so
  C3 and masses.js agree. Result: `apply_fixes.py --dry` = {'applied': 0, 'done': 6004, 'conflict': 0}; two runs of
  wire_masses.py are byte-identical (masses.js and C3.json).

### 7d. C44cor (votive Sacred Heart): 8 chants transcribed and wired (3 Dec)
- None on GregoBase (checked before: G50 has the 1929 Mass), so all 8 read note by note from G28 pp. 363-368, every staff
  cropped with crop2.py, every doubtful neume zoomed (z.py), syllable placement measured where ambiguous (text-glyph vs
  note-head columns: /tmp/g28w/vow.py, kept only in /tmp). Files (header = page + djvu + staves):
  gabc/op-g28-c44cor-in (p. 363, c4, III), -gr (p. 364, c3 respond, c2 verse, VII), -al (pp. 364-365, c4, I),
  -tr (pp. 365-366, F clef f3, II), -alp1 (pp. 366-367, c4, I), -alp2 (p. 367, c4, VIII), -of (pp. 367-368, c4, VI),
  -co (p. 368, c4, III). All compile with gregorio (no warnings). Texts extracted from the gabc agree with the Missal's
  (M39 pp. 44*-46*) apart from what the Graduale prints differently (below).
- Internal checks: the jubilus of -alp1 after "Allelúia." and after "meam" are note-for-note the same (as printed); -alp2's
  "lætítia" sings the melody of its own "Al-le-lú-ia" and the same jubilus; the Tract's "plebis." and "caput." the same cadence.
- Wired (wire_masses.py): parts in/gr/al/of/co, season.lent.tr = [tr], season.pasch.al = [alp1, alp2]; the Missal's texts
  kept as mtext/mnote; 8 D.chants + 8 D.trans records (Douay-based English; gr/of/co marked 'own' where composite);
  Mass note rewritten; C3.json's C44cor add synced (apply_fixes --dry: 0 conflicts).
- Differences Graduale vs Missal (left as the Graduale prints them):
  * Introit: G28 prints no "T. P. Allelúia, allelúia" (the Missal does). Nothing added (never infer a note). QUESTION.
  * Offertory and Communion: G28 ends both with "allelúia" (the feast falls after Pentecost); the Missal has "T. P.
    Allelúia". The app's seasonalGabc()/stripAlleluia() already drops a final alleluia from in/of/co outside Paschaltide
    (C44cor is not in KEEP_AL), so outside Paschaltide they end "eórum," (f, mode VI) and "ejus," (e, mode III).
  * Offertory "Deus Israël" (G28) / "Deus Israel" (Missal).
  * The VPA inText "Egredímini ... parans crucem Salvatóri suo" (app.js ~l. 637, S0424) is a different text after
    "mater sua": not this melody; left alone.

### 7e. Chrome check of C44cor (3 Dec; headless /usr/bin/google-chrome + playwright, one browser; the 8765 server had gone,
restarted with `python3 -m http.server 8765` from the repo root)
- index.html#C44cor&ordo=sung, dates 2027-07-02, 2027-02-05&season=lent, 2027-05-07&season=pasch; 1960 and &cal=1939; width
  1200 and 390: 12 views, 0 console errors, 0 "could not be drawn", no horizontal overflow. Per annum: Officium, Resp., Alleluia
  Díscite, Off., Comm.; after Septuagesima the Tract Ego autem replaces the Alleluia; Paschaltide: the two Alleluias, no Resp.
  Outside Paschaltide Off./Comm. end "eórum." / "ejus," (final alleluia stripped by the app); in Paschaltide with "allelúia".
  The Gradual's clef change (c3 -> c2) and the Tract's F clef draw correctly (slot screenshots looked at).
- Seen, not changed (outside this task): (1) with only d=2027-05-07 (season auto) the Mass page did NOT switch to the
  Paschal chants; it needs season=pasch (same for d=2027-02-05 and the Tract). (2) The page footer of conf:'missal' Masses
  reads "Graduale O.P. (1950), p. 44*-46*", i.e. the Missal's pages under the Graduale's name (app.js ~l. 1915).
  (3) C44cor 'pref' is Nativitate; RULINGS (Prefaces) name the proper Sacred Heart Preface (M39 inserted leaf p. 135).

### 8. S1208 votive Tract "Fundaménta": NOT wired
- G28 p. 379 (djvu 200 right), Vigil of the Immaculate Conception (7 Dec.): "Fundaménta ejus in móntibus sanctis: díligit
  Dóminus portas Sion super ómnia tabernácula Jacob" is the VERSE of the Responsorium "Sapiéntia ædificávit sibi domum"
  (mode I, gradual style), ending at "Jacob." It is not the Tract the Missal gives for the votive Mass (M39 p. 334: Tract
  Fundaménta ... V. Gloriósa dicta sunt de te, cívitas Dei. V. Homo natus est in ea: et ipse fundávit eam Altíssimus).
  The G28 text layer has no "Homo natus" / "ipse fundávit"; its only "Gloriósa dicta sunt" is the Communion of 10 Dec.
  (p. 384, "... de te María"). So the Tract stays the Missal's text (S1208.vot.lent). QUESTION for Joseph below.

## Files changed by this helper
- new gabc: op-g28-pent0s-al1..al6, op-g28-gaudeamus-dianae, op-g28-gaudeamus-elisabeth
- 3 Dec: new gabc op-g28-c44cor-{in,gr,al,tr,alp1,alp2,of,co}; gabc/op-g28-gaudeamus-elisabeth (flat on "Elísabeth");
  tools/g28/wire_masses.py (C44cor, C61ang, C63pp note; mtext/mnote carry; fixes/*.json "add" sync);
  data/masses.js (C44cor, C61ang, C63pp; 8 chants + 9 trans records) and tools/audit/fixes/C3.json (C61ang, C63pp,
  C44cor entries = wired value), both only through wire_masses.py
- new tools/g28/wire_masses.py (idempotent masses.js editor: Pent0s, S0609b, S1119, C104s, C63pp)
- data/masses.js (via wire_masses.py only: masses Pent0s, S0609b, S1119, C104s, C63pp; 8 chants + 8 trans records)
- js/booklet.js (one condition, ~l. 302: skip the "Allelúia is repeated" rubric when D.chants[id].norep)
- tools/handoff/state/graduale_masses.md (this file)
mass_sweep (3 Dec): cases 224 flagged 0.
mass_sweep (3 Dec, after C44cor/C61ang wiring, port 8765): cases 224 flagged 0. apply_fixes --dry: 0 conflicts.

## Questions for Joseph (with pages)
(Questions 1-4 ANSWERED by Joseph on 3 Dec, see 7b and RULINGS.md.)
5. G28 p. 363 / M39 p. 44*: the C44cor Introit has no T. P. Allelúia in the Graduale (the Missal has one). Leave it without
   (as now), or is there a Dominican rule for adding it (front matter, djvu 10 left, "Modi communes")?
6. S1208 votive Mass, Tract Fundaménta (M39 p. 334): no Dominican melody in G28/G50 (p. 379 has only the Vigil's Gradual
   verse "Fundaménta ... Jacob", mode I). Keep the Missal's text without notes?

## (notes of step 3, kept)
3. Pent0s (G28 p. 262 rubric, read on the scan): "Quatuor Allelúia sequentia a toto Choro stante, (omisso neumate)
   cantantur, et non repetuntur nec ante nec post Versum. Post I. Lect. Allelúia, V. Emítte, pag. 249. Post II. Lect.
   Allelúia, V. Loquebántur, pag. 255. Post III. Lect. Allelúia, V. Factus est, pag. 257. Post IV. Lect. Allelúia, V. Veni,
   Sancte Spíritus, pag. 249. Post V. Lect. Allelúia, V. Benedíctus es, pag. 265, a duobus cantetur et solum post Versum
   repetatur (cum neumate). Post Epistolam cantatur sequens similiter." (then Alleluia Laudate Dominum, "Semel dicitur").
   M39 (Pent0s) prints after Lesson V "Allelúia. V. Dan. 3 Benedíctus es Dómine Deus patrum nostrórum ..." (an Alleluia):
   the site's gr 6986 (the hymn Benedictus es) there is WRONG. Plan: op-g28-pent0s-al1..al5, parts.al = [al1..al5, 6552],
   alEach, drop gr/grAt.
