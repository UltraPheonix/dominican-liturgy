# xmas09 — second review of the 1909 Office, 21 Dec 2026 – 6 Jan 2027

Read: 17 days × 8 Hours = 136 Hours, Latin and English, against the 1909 Breviary vol. 1 (pdf page = q.py number) and the Ordo of 1913.
"pdf N, image" = the page image was looked at. Nothing outside /tmp/qc/out/xmas09/ was changed.

Order below: A (in order of the date it bites), B, C, what is right, what was not checked.

## A — the wrong thing would be prayed

### A1. Compline, short responsory: "In pace" instead of "In manus tuas" — CONFIRMED
- Where in the range: 24–31 Dec, 1, 5, 6 Jan ("In pace in idípsum * Dórmiam et requiéscam"); 2, 3, 4 Jan have In manus tuas but without Alleluia.
  Whole data from today: "In pace" on 121 days; 113 of them wrong (right only 13, 14, 20, 21, 27, 28 Feb, 6, 7 Mar 2027).
- Should be, 24 Dec–13 Jan: "℟. In manus tuas Dómine comméndo spíritum meum, * Allelúia, allelúia. ℣. Redemísti me Dómine, Deus veritátis. Allelúia, allelúia. Glória. In manus." (form p. 153, pdf 239).
  On other days of the year: In manus tuas (p. 150); in Eastertide with Alleluia.
- Proof: p. 152 (pdf 238, image): the rubric "Sequens ℟. In pace. dicatur tantum in Sabbatis et Dominicis diebus, in festis Duplicibus et Totis Duplicibus ad utrumque Completorium, et infra Octavas Solemnes" stands under the heading "A SABBATO POST CINERES AD SABBATUM ANTE DOMINICAM IN PASSIONE": it is a Lenten rubric, applied to the whole year.
  p. 293 (pdf 379, image): "℟. In manus tuas. per totum annum dicantur ad Completorium, nisi aliter signetur". p. 771 (pdf 857, image), Innocents: "℟. In manus tuas. dicatur cum duplici Allelúia., etiamsi Dominica non fuerit"; Ordo 1913, 28 Dec: "In Compl. R. In manus cum Allel." p. 214 (pdf 300, image): Christmas to the day after the Octave of the Epiphany "quotidie dicuntur Responsoria Horarum cum Allelúia". Same decision already taken for the 1954 Office (questions.json, "Compline, 24 Dec. evening - 13 Jan.").
  On 28 Dec the page's own rubric (In manus tuas) contradicts the text under it.
- Cause: tools/b09/build.py, compline(): `inpace = w in (0, 6) and s not in ('pass',)`, and the callers of compl9 with inpace.
- The reverse error, same rubric: in Lent the Mon–Fri Duplex and Totum Duplex days (15–19, 22–26 Feb, 1–5, 8–12 Mar 2027 = 20 days) show In manus tuas and should have In pace. 13 Mar 2027 (Saturday before Passion Sunday) already belongs to the next heading: In manus tuas.
- Eastertide weekdays (seen 5 Apr, 10 May): the asterisk stands before "Comméndo" and the answer to ℣. is "Comméndo spíritum meum. Allelúja, allelúja."; the book: "… spíritum meum, * Allelúia, allelúia", answer "Allelúia, allelúia" (B).

### A2. Prime, short responsory in Christmastide without the Alleluia — CONFIRMED
- 25, 26, 27, 29, 30, 31 Dec 2026, 1, 5, 6–13 Jan 2027, and 25, 26, 27, 29, 30, 31 Dec 2027 (22 days). Right on 2, 3, 4 Jan and on 28 Dec (excepted by the rubric).
- Site: "Jesu Christe Fili Dei vivi * Miserére nobis." Should be: "Jesu Christe Fili Dei vivi miserére nobis, * Allelúia, allelúia."
- Proof: p. 214 (pdf 300, image) and p. 257 (pdf 343) as in A1, "excepto festo sanctorum Innocentium"; p. 770 (pdf 856, image) counts Prime among the Responsoria Horarum; pp. 786, 789 print the form.

### A3. Totum Duplex feasts: Prime, Terce, Sext, None responsories without the double Alleluia — CONFIRMED
- 21 Dec 2026: "In omnem terram * Exívit sonus eórum" etc., while the full rubric on the same page says the opposite.
- Should be "In omnem terram exívit sonus eórum, * Allelúia, allelúia" and so on.
- Proof: p. 33* (pdf 1339, image): "℟℟. de Communi Sanctorum ad Horas cum duplici Allelúia. dicantur in festis Totis Duplicibus et infra Octavas Solemnes extra Septuagesimam"; Rubr. gen. § XVI, same.
- Count: 39 Totum Duplex days so (70+ others are right). From today: 2026-12-21; 2027-01-11, 17, 20–23; 05-25, 26; 06-07, 11, 15, 24; 07-14, 25, 26; 08-10, 16, 24, 28, 30; 09-15, 21, 30; 10-09, 10, 18, 21, 28, 30; 11-11, 15; 12-06, 13, 21.

### A4. 21 Dec (St Thomas), Lauds, Memoria of Advent: wrong antiphon — CONFIRMED (also 21 Dec 2027)
- Site: "Dicit Dóminus: Pœniténtiam ágite: appropinquávit enim regnum cælórum, allelúia."
- Should be: "Nolíte timére: quinta enim die véniet ad vos Dóminus noster."
- Proof: p. 747 (pdf 833, image) and p. 188: "omissa Antiphona Feriæ currentis, dicitur sequens Aña. Nolíte timére…". That antiphon is nowhere in the 1909 data.

### A5. Prime's versicle in Advent on feasts — CONFIRMED
- 21, 22, 23 Dec: "℣. Qui sedes ad déxteram Patris." Should be "℣. Qui ventúrus es in mundum."
- Proof: p. 165 (pdf 251, image): "Versus Qui ventúrus es in mundum. dicatur ad Primam per totum Adventum, etiam in festis Sanctorum, nisi aliter notetur."
- 25 days in all: also 30 Nov–4, 7, 16 Dec 2026 (past); 29 Nov–4, 6, 7, 16, 17, 18, 20–23 Dec 2027.

### A6. 23 Dec Vespers: of the feria instead of II Vespers of St Dominic of Silos — CONFIRMED by the rubrics
- Site: Pss. 126–130, chapter Ecce dies, Cónditor alme, Magn. O Emmánuel, and only a Memoria of St Dominic.
- Should be: whole II Vespers of St Dominic (Duplex, transferred; Common of one Abbot; Magn. ant. Similábo eum), then Memoria of Advent: Ant. O Emmánuel, ℣. Roráte cæli, prayer Excita.
- Proof: Rubr. gen. § XXV n. 2 (a Duplex has its II Vespers; the rule the site itself used for 22 Dec), § XXXII nn. 2–3 (the ferias of Advent have a Memoria); Ordo 1913, 23 Dec: "In V. m. sequ. (Ana: O Emanuel)". The Office of the Vigil begins at Matins.
- Only place in the data where a Duplex loses its II Vespers to a feria or vigil.

### A7. 24 Dec Matins: hymn of Corpus Christi — CONFIRMED (also 24 Dec 2027)
- Site (Latin and English): "Verbum supérnum pródiens, Nec Patris linquens déxteram … O salutáris hóstia … Uni trinóque Dómino".
- Should be (p. 195, pdf 281, image): "Verbum supérnum pródiens, A Patre olim éxiens, Qui natus orbi súbvenis Cursu declívi témporis. Illúmina nunc péctora … Judéxque cum post áderis … Non demum arctémur malis … Laus, honor, virtus, glória".
- Cause: the hymn is looked up by its first words. Same cause as A8. I scanned the year: these are the only two mix-ups (4 dates).

### A8. 30 Dec Matins: hymn of All Saints — CONFIRMED (also 30 Dec 2027)
- Site: "Christe Redémptor ómnium, Consérva tuos fámulos … Gentem auférte pérfidam".
- Should be the Christmas hymn "Christe Redémptor ómnium, Ex Patre Patris Unice … Glória tibi Dómine, Qui natus es de Vírgine".
- Proof: p. 222 (pdf 308, image): "Hymnus Christe Redémptor ómnium., ut in Nativitate Domini, pag. 201".

### A9. 25 Dec Prime, Pretiosa in choir: wrong Gospel — CONFIRMED (also 25 Dec 2027)
- Site, choir view: "Secúndum Lucam. Cap. 2. … Exiit edíctum a Cæsare Augústo … orbis."
- Should be: "Secúndum Joánnem. Cap. 1. In princípio erat Verbum … et sine ipso factum est nihil. Tu autem Dómine."
- Proof: p. 213 (pdf 299, image), AD PRETIOSA. (The text for one praying alone is right.)

### A10. 30 Dec Vespers: four Memoriae missing — CONFIRMED (also 30 Dec 2027)
- Site: only the Memoria of the Sunday, under a rubric that says "Ultimo".
- Should be, in this order: Nativity (Gaudeámus omnes fidéles), St Stephen (Stéphanus vidit cælos), St John (Valde honorándus), Innocents (A bimátu), then the Sunday.
- Proof: pp. 222, 226, 778–779 (pdf 308, 312, 864–865; 308 and 864 seen as images); Ordo 1913, 30 Dec: "m. Nat. Steph. Ioan. Innoc. et Dom."

### A11. 5 Jan Matins: no psalms — CONFIRMED
- Site: "Psalmi (Psalmus post Ps. 23 et Psalmus post Ps. 47) (in præparatione)."; even the full rubric names seven only (2, 18, 23, 47, 95, 96, 97), and the antiphon is not repeated at the end.
- Should be: Pss. 2, 18, 23, 44, 47, 86, 95, 96, 97 under the one antiphon Dóminus dixit ad me.
- Proof: p. 245 (pdf 331, image): "Psalmus Quare fremuérunt gentes. cum octo ceteris ut in Circumcisione, pag. 230". Is one of the 153 known "in præparatione" pieces, but it needs no new text: all nine psalms already stand on 1 Jan.

### A12. 6 Jan Matins, III Nocturn, Ps. 94: a verse missing — CONFIRMED
- Site goes from verse 5 to verse 7 (Latin 09.L94 and English 09.E94).
- Missing: "Veníte adorémus, et procidámus : et plorémus ante Dóminum, qui fecit nos. * Quia ipse est Dóminus Deus noster :" (p. 252, pdf 338, image).
- Used only on this day. I looked at all verse-number gaps in the 1909 psalter: every other one is only two verses joined, nothing else is missing.

### A13. 28 Dec Matins ℟. vij; 4 Jan ℟. j; 28 Dec 2027 ℟. vij: verse and response mixed — CONFIRMED
- Site: "℣. Sub throno Dei Sancti clamant: / ℟. Víndica Dómine sánguinem Sanctórum tuórum, * Qui effúsus est. / ℟. Qui effúsus est."
- Should be: "℣. Sub throno Dei Sancti clamant: Víndica Dómine sánguinem nostrum. ℟. Qui effúsus est." (p. 768, pdf 854, image; p. 803, pdf 889). The English is broken in the same way.

## B — wrong but minor

1. 24 Dec Matins, choir rubrics "Prosternunt se super formas" and "ad Glória Patri prosternunt se": the book, p. 195, "Non fiant Prostrationes."; Ordo 1913: "Prostr. et preces omitt." CONFIRMED.
2. Christmas night. (a) Genealogy: "Dóminus vobíscum. ℟. Et cum spíritu tuo. Inítium sancti Evangélii …" stands only in a full rubric, so the basic view lacks it, and it has no English; the same on 6 Jan before the Genealogy of St Luke. (b) Lauds: nothing says that when Mass follows Matins, Lauds begin after the Communion with the first antiphon, without ℣. Puer natus and Deus in adjutórium, and end with the Postcommunion Da nobis quǽsumus and Ite missa est (pp. 212–213, pdf 298–299, images). (c) "Tres Lectiones sequentes legantur sine titulo" (p. 203) is not shown. CONFIRMED.
3. English of the blessing of Lesson v: "Ad gáudia paradísi perdúcat nos misericórdia Christi" is beside "May the Son, the Sole-begotten, mercifully bless and keep us." On 352 Matins. Also about 12 Marian blessings (Alma Virgo, Nos cum Prole pia, Jesus Maríæ Fílius, Stella María) with another blessing's English. CONFIRMED.
4. English of the short responsories: the first line and its repeat are two different translations, cut at a different place. E.g. 21 Dec Terce: "Into all the earth * Their sound hath gone forth." / "Their sound hath * gone forth into all the earth." / "Gone forth into all the earth."; Sext of one Martyr: "Thou hast set, O Lord, * Upon his head." / "O Lord, * Thou hast set a crown of precious stones." 604 of the 1819 responsories from today (287 days). CONFIRMED.
5. 6 Jan Matins, English of ℟. viij, verse (also 9 and 13 Jan): Latin "Stella, quam víderant Magi in Oriénte, antecedébat eos, usque dum véniens staret supra ubi erat Puer"; English "and when they had opened their treasures, they presented unto Him gifts; gold, and frankincense, and myrrh." CONFIRMED.
6. Latin left in the English: "Stéphanus autem full of grace and power" (26 Dec Matins ℟. j and ij, Lauds chapter; 2 Jan; 3 Aug; 26 Dec 2027); the whole Gospel at the Pretiosa in Latin on 27, 28, 29 Dec 2026, 3, 29 Jan, 10 Feb, 2, 9 May, 27, 28, 29 Dec 2027; only its title in Latin 26, 31 Dec. CONFIRMED.
7. 23 Dec Matins, English of the hymn Iste Confessor: lines of two translations mixed ("Who, being loving, prudent, humble, chaste, / Peaceful and sober, chaste was he, and lowly. / While that life's vigour…"). CONFIRMED.
8. Lessons without the title that is read: 21 Dec Lect. j ("De Epístola prima beáti Pauli Apóstoli ad Corínthios. Cap. 2"), Lect. v ("Sermo sancti Gregórii Papæ"), source of iv, number of the Homily (pdf 830–832). The first lesson has no title on 89 of 426 days (from today 21 Dec; 2027-01-11, 17, 18, 21, 22, 23, 25, 28 …). CONFIRMED.
9. 29 Dec, title "S. Thomæ Ep. et Mart ~ Totum Duplex": the book (p. 771, pdf 857, image), its calendar and the Ordo 1913 say Simplex. Texts are right. CONFIRMED.
10. Constitutions at the Pretiosa, 2 and 4 Jan: words cut at the edge of the scan: "dicant Officiu beata Virgine", "et o alias Horas", "cum aliq Praelatus", "quam n in Ecclesia", "dicto Co torio", "Magistri Or nostri", "H madarius"; "in chorum ven inclinent", "vel inc profunde", "signo Cr et". Also in choir the Prologue "Quóniam ex præcépto Régulæ" is shown after them, though its own rubric says "outside the Choir or the Chapter" (15 days). CONFIRMED.
11. "Cónditor alme" (23 Dec Vespers, all Advent): "hágie" and "In sæculórum sæcula"; the book p. 127 (pdf 213, image) "ágie", "In sempitérna sæcula". CONFIRMED.
12. Christmas Eve Martyrology: the rubric of the prostration is full-rubrics only, so the choir's basic view does not show it. CONFIRMED (that it is hidden).
13. 22 Dec Lect. vij: "terrénis rebus símilc dícitur" → "símile". CONFIRMED.

## C — cosmetic

- Missing accents or slips: 22 Dec "visibilium"; 23, 29 Dec "accipiet"; 26 Dec Vesp. "benignus"; 27 Dec "natalitia"; 28 Dec Lauds "mortifica", "Benedictus", "diligere"; 31 Dec "Arii", "Dilectus"; 2 Jan "exciderit", "filii", "filius", "insigne", "munitus", "viderat"; 3 Jan "Homilia"; 4 Jan "figulus"; Ps. 24:1 "Deus meus. in te confído" (period for comma).
- Martyrology: stray "✠" at the end of the entry read 22 Dec (Latin and English), stray "*" "Zósimus Papa * scribit" (read 28 Dec), missing colon "décimo Ab unctióne" (24 Dec), comma "Tres Lectiones, Romæ" (1 Jan).
- Epiphany strophe, from 5 Jan Vespers on: the lines break "Qui apparuísti hódie, Cum / Patre et sancto Spíritu"; the book p. 259: "Cum Patre et sancto Spíritu" is one line.
- English endings said twice: "through the same. Through the same our Lord Jesus Christ" (all Per eúmdem prayers), "Through Christ our Lord. Through Christ our Lord." (Actiónes nostras).
- 25 Dec invitatory: "worship" and "adore" by turns; ℟. vj of Christmas: the English asterisk is not where the Latin has it; 29 Dec Lauds and 6 Jan None: a stray "*" inside the English chapter.
- No English (known kind): first strophe of the Christmas Matins hymn, 31 Dec and 1 Jan Martyrology, most antiphons and lessons of 29 Dec.

## Checked and right

- The Office of each day and where Vespers belong (except 23 Dec); no Memoria doubled; all there and in the right order except 30 Dec. BMV Memoria only from 2 Jan, none on 5 and 6 Jan.
- Matins: invitatories; hymns (except A7, A8); antiphons, psalms and their order (except A11, A12); versicles; blessings (Latin) incl. those by the day of the week on 2, 4 Jan and the three of Christmas; all lessons and responsories (except A13). Te Deum: none on 24 and 28 Dec, said on all others. 6 Jan: no invitatory, no hymn, Ps. 94 in the III Nocturn, Genealogy of St Luke.
- Lauds and Vespers: chapters, hymns and last strophes, versicles, Magnificat and Benedictus antiphons, prayers and endings; the O antiphons. Christmas Lauds without chapter, hymn and versicle.
- Terce, Sext, None: with Alleluia 25 Dec–6 Jan, without on Innocents (a Monday).
- Preces only on 2, 4, 5 Jan (Prime) and 2, 4 Jan (Compline); none on 24 Dec (Ordo 1913: "Prostr. et preces omitt."); Quicúmque on 3 Jan.
- Martyrology: each day reads the next day's entry, and the moon is right (13 … 16 for Christmas … 23 for 1 Jan … 29 for 7 Jan). Pretiosa Gospels (except A9).
- 1,353 different Latin lines (21 Dec–6 Jan) were compared by machine with the text of the book, and every difference looked at.

## Not checked

- 1 Jan: Lessons i–iii and ant. Elevámini come from 1924 (pp. 232–233 missing in our scan): known, not provable from the 1909 book.
- The text of each psalm letter by letter (only the choice, the order and missing verses).
- The full rubrics with ⟨number⟩ against the Cæremoniale, except those named above.
- How the page looks in a browser; chant.
- The laptop's Ordo scans were not needed; the Ordo 1913 was read through q.py.
- Seen in passing outside my days, not verified: 2026/2027-11-12 and 11-18 ℟. ij, 2027-04-01 ℟. ij have a doubled response line.
