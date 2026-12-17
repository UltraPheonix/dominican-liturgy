# HANDOFF F1b (16 Dec 2026), worktree /tmp/wt-h1 (base 0896e81b). Nothing pushed.

## CHECKPOINT
- 86fd5367 "F1b checkpoint" (local commit in /tmp/wt-h1; H1 + F1 + F1b work, data/ rebuilt by pass.sh, two passes byte-identical).

## Done (in the checkpoint)
1. English: STOPPED (Joseph 23:15). The en_corpus work was dropped (nothing written). `assemble24.en_guard()` (no Latin in the
   English column: headings -> site's own heading English from orig/ (Hymnus->Hymn, Oratio->Prayer ...) else "English in
   preparation"; "Psalmus N" -> "Psalm N"; every other Latin label, Scripture refs included -> "English in preparation") is written
   and was tested on 12-17 (EN-LATIN clean) but is OFF (`EN_GUARD = False`), so no day changed. english() behaviour unchanged.
2. Misprints (RULES § 2), shared `assemble24.MISPRINTS` + `misprints()`, applied in Day.add with the note in the slot's citation
   ("the book's misprint corrected: ..."):
   - "requiescámus in in pace" -> "in pace": p. 51 (pdf 129) prints "in / in pace"; p. 388 (pdf 466) "requiescámus in pace" (both images).
     compline() corrects the antiphon before its English is looked up; ruling recorded in questions.json (slot "Ad Nunc dimittis Ant. Salva nos").
   - "ut u pra dicatur" -> "ut supra dicatur": p. 51 (pdf 129), the s not printed; "ut supra" two lines above. Removed from proper24's
     reader-slip list (it was noted there as a reader's slip).
   Days changed (Latin): Compline of 12-17..12-23 and the sancti24 days 01-14,15,16,20,27..30 (in in pace / ut supra); citation text
   only on 12-24..01-13. Nothing else changed (latdiff against the pre-change build).
3. `assemble24.compline(..., sept=False)`: new keyword. sept=True gives the p. 49 (pdf 127) Septuagesima opening ("omisso Allelúia ...
   Laus tibi Dómine, Rex ætérnæ glóriæ"), same row and citation as H2's sancti24.compline_sept (p. 431 note for the Saturday before
   Septuagesima). Default False = old behaviour; H2d can switch to sept=True and drop compline_sept. Dry-tested on 2027-02-01.
4. Prime-R ruling into questions.json: `advent24.prime_resp_question(day)` (pp. [27], 267, 343, 294, 214), called on 12-21/12-22.
5. merge_eve.py: a block of the evening whose citation changed may take the new citation if no other Hour of the day uses it
   (needed after item 2; text must still be equal).
6. Pages read on the image and added to /tmp/pagequotes.md: p. 342 (pdf 420), 347 (425), 368 (446), 51 (129), 388 (466), 49 (127).

## Checks (check54 on 2026-12-17..12-30, 2027-01-01, 01-04..01-13)
- All errors left: EN-LATIN (65, deferred by Joseph); 01-04 TEDEUM-RANK + RESP-REPEAT; 01-09/01-10 DOXOLOGY (6). DOUBLED-WORD gone.
- Warnings: PSALM-LABEL (12-19, 12-20), PRETIOSA-GOSPEL (12-20..12-23, 26-29, 01-01, 05, 06, 10: open question to Joseph, NOW § 5).

## The checker is wrong (proposals; checker not edited)
- 01-04 TEDEUM-RANK/RESP-REPEAT: check54.want_tedeum: `key == 'S1228' and ctx.dow != 0` also catches the Octave day (engine: key S1228,
  cls OCTD). p. 342 (pdf 420, image) prints for 4 Jan: "R. iij. Centum quadragínta ... — Glória. — In illis. Canticum Te Deum laudámus."
  Propose: `key == 'S1228' and e['cls'] != 'OCTD' and ctx.dow != 0`. The build (Te Deum) is right.
- 01-09 Compline, 01-10 Prime-Compline DOXOLOGY: p. 347 (pdf 425): "Hæc Stropha Glória tibi Dómine, qui apparuísti dicatur ... etiam de
  Sanctis per Octavam Epiphaniæ, nisi aliter notetur."; p. 368 (pdf 446): Holy Family hymn ends "Jesu, tuis obédiens ..." then "Sic
  terminantur Hymni ad Completorium et per Horas." The build (Jesu, tuis obédiens) is right; propose: the DOXOLOGY rule gives way on the
  Holy Family (I Vespers' Compline to II Vespers' Compline).
- Seen: 01-04 lesson iij "quadlóquia" is already corrected to "collóquia" (proper24 slip, p. 342 image confirms "col-lóquia").

## Next (scope from the coordinator): Sundays and ferias after Epiphany and after Pentecost, Advent before 17 Dec; shared Compline.

## CHECKPOINT 2
- c64106b9 "F1b checkpoint 2: tempora24 locator; stream24 reads pdf 841/906" (local, not pushed). Built days unchanged: a shuffled
  pass (PYTHONPATH=/tmp/h1/shuf B24_GLOB_SEED=7) is byte-identical to the checkpoint-1 build (data/, questions.json, xcheck.json).

## Sundays and ferias after Pentecost: tools/office/b24/tempora24.py (LOCATOR, approved by the coordinator; builds nothing)
- The model: pdf 827 "In Dominicis per Annum dicitur Officium, ut in I Dominica post Oct. Epiphaniæ pag. 385"; pdf 829 "In Feriis per
  Annum ... sicut I Dominica post Octavam Epiphaniæ pag. 385. et ejus hebdomada pag. 398" = H2's sancti24.sunday_office() + renderers.
- Locates, per date: week unit (Dom. I-IX post Oct. Trin. pdf 827-868, then Aug/Sep/Oct/Nov I-V pdf 869-957 by § V first Sunday of the
  month), Nocturn unit (II/III Nocturn, Ben./Magn. ants, Oratio: Dom. I-XXII post Oct. Trin. pdf 958-1000; resumed Epiphany Sundays
  pdf 485/491/497/503 by the p. 919 table), Historia responsories (period, first Sunday "quando de Dominica agitur", R. ix replaced
  once read: engine decides which Sundays had the Sunday's Office), ferial lessons (FERIA heading of the week unit) and the ferial RR
  (week after Dom. I post Oct. Trin., pdf 830-835, p. 755 "RR. præcedentis Hebdomadæ dicuntur ... usque ad Adventum"), September and
  November four-Sunday rules (pdf 909, 942). Rules quoted in tempora24.R with page; all 20 appended to /tmp/pagequotes.md.
- Image checks: § V (pdf 38-39), pdf 16, 462, 827, 828, 829 (fer_oratio corrected from the image: "nisi in casibus a Rubr. gen. § VI,
  num. 2 exceptis"), 835, 869, 891, 900, 909, 915, 937, 942, 997. Some crops cut a column edge (pdf 16 start, 828 right edge, 869 left
  edge, 900 start); the visible words agree with the machine text. pdf 886 (aug_v) NOT read on the image; the code does not use it.
- Printed page numbers checked from the running heads (pdf 869 = p. 789, 909 = p. 829, 942 = p. 862, 947 = p. 867, 948 = p. 870).
- 2027 table: /tmp/f1b/loc2027.txt (35 dates: 25 Sundays after the Octave of Trinity, impeded or not, and the 10 engine ferias).
  Sample of 10 dates checked against the unit headings on the images (06-06, 06-16, 07-18, 08-01, 08-26, 09-12, 09-26, 10-24,
  11-07, 11-21): all agree (/tmp/f1b/img/s1.png, s2.png).
- UNSETTLED 2027-11-10 (Feria IV of "Dom. III vel II Novembris"): its feria lessons stand on book pp. 868-869, MISSING from the scan
  (pdf 947 = p. 867, pdf 948 = p. 870). RULES § 2: use the 1909 text, marked "1924 page missing from the scan". Not done.
- Not settled / not yet handled: 21 Sundays after the Octave (rule p. 917, pdf 995, not read on the image; does not occur in 2027);
  Ember days of September (pdf 829, 903: own Oratio at Lauds); common Vigils on ferias (pdf 830); Saturday Vespers (pdf 869: "Oratio
  Dominicæ ... quæ in crastinum occurrerit"); the Sundays and ferias after Epiphany (pdf 462-508) and Advent before 17 Dec
  (pdf 288-317): units are parsed (units()['epi'], ['adv']) but locate() does not handle them yet.
- Also fixed (shared): stream24.page() now reads pdf 841 and 906, whose reader JSON has a stray backslash for a lost line break
  ("qui\egréssus" -> "qui egréssus", "delí-\cta" -> "delícta"); before, any build touching them crashed. Valid pages unchanged.

## Next (for whoever continues)
1. Adapter in sancti24 (H2d's file): for a Sunday after the Octave of Trinity, give sunday_office() a unit dict from tempora24.locate():
   n1 lessons from the week unit; RR j-ix from the Historia unit (R. ix replaced when 'RR' says so); n2/n3 lessons, Ben./Magn. ants and
   Oratio from the Nocturn unit; the rest from the Epi2 model. Ferias: the per-annum feria builder (H2's week1_feria / feria model) with
   lessons and RR as located. Then dry-build every 2027 date in /tmp/f1b/loc2027.txt and run check54.
2. Extend locate() to the Sundays/ferias after Epiphany and Advent before 17 Dec (units already parsed).
