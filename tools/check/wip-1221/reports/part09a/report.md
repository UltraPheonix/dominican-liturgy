# part09a — particular rubrics of the Breviary of 1909, vol. 1, pdf 95-689 (pp. 9-603)

Lists 09a (252) + 09b (200) = 452 rubrics, plus 14 found on the pages. One line each: ledger.tsv. Site = /tmp/wt-qc (v606), read-only.
Book used: Breviary of 1909 only; second witnesses the Ordos of 1913 and 1916. pdf page = book page + 86. **[img]** = I saw the page picture;
[text] = machine text only. Everything below is new: not in rub09, xmas09, xmas54 or LEDGER.md (state of 22:24). Order: by the date it bites.

## A — the wrong thing would be said

**A1. 11 Jan 2027, B. Gundisalvus (Totum Duplex): Common in place of his own Office. CONFIRMED [img] pdf 891, 892, 897, 898.**
| Hour | site | book |
|---|---|---|
| Matins hymn | Iste Conféssor | Noctis excússo médiæ sopóre (p. 806) |
| Lauds chapter | Diléctus Deo (Eccli. 45) | Diréctus est divínitus (Eccli. 49), p. 811 |
| Lauds hymn | Jesu Redémptor ómnium, ending "Sit Christe Rex piíssime" | Pellit e cælo rubicúndus umbram (p. 811) |
| Terce / Sext / None chapters | Diléctus Deo / Justus cor suum / Justum dedúxit | Diréctus est / Dedit in celebratiónibus decus (Eccli. 47) / Non superávit illum verbum (Eccli. 48), p. 812 |
| Vespers hymn, ℣. | Iste Conféssor; Amávit eum | Ad sacerdótis nova Gundisálvi; Ora pro nobis beáte Gundisálve (pp. 805, 812) |
Even with the Common hymn, the ending at Lauds breaks p. 247 (pdf 333 [img]): "Hæc Stropha Glória tibi Dómine, qui apparuísti. dicatur in fine omnium Hymnorum ejusdem metri, etiam de Sanctis per
Octavam Epiphaniæ". (rub09 has the Compline and the Alleluias of this day; the rest of the Proper of Saints is part09c's.)

**A2. Blessings before the lessons. CONFIRMED [img] pdf 86 and 381 (p. 295).**
(a) Our Lady's own blessings are not used on her feasts: "nisi quando Officium est de B. Maria V., cujus propriæ Benedictiones positæ sunt ante Psalterium"; also printed in the feasts themselves (p. 878, pdf 964 [img]; pdf 792,
804, 823, 984, 1299, 1309; v2 pdf 569, 648, 773, 842, 850, 1075, 1117 [text]). Site: Benedictióne perpétua … Book: j Alma Virgo vírginum, ij Sancta Dei Génitrix, iij Nos cum Prole pia, iv Ab hoste malígno, v Jesus Maríæ Fílius,
vj Stella María maris, vij Evangélica léctio, viij In omni tribulatióne, ix Ad societátem … Regína Angelórum. From today 15 Matins: 2027-02-02, 02-11, 05-24, 07-02, 07-16, 08-05, 08-15, 08-22, 09-08, 09-24, 11-21, 12-08, 12-10, 12-15, 12-18.
Past: 2026-11-21, 12-08, 12-10, 12-11, 12-12, 12-15, 12-18. Right: 2027-03-20, 04-05 (three lessons), 06-06, 10-03. Cause: build.py line 1228 takes them only from a feast's own "benedictiones" field.
(This corrects rub09's "Blessings … are right everywhere else".)
(b) Three-lesson Offices, "tres secundæ Feria iij. et Feria vj., ultimæ vero tres Feria iv. et Sabbato": Tue 23 Mar 2027 has the first three (should be Deus Pater omnípotens, Ad gáudia, Ignem sui amóris); Wed 24 Mar too (should be Ille nos benedícat,
Divínum auxílium, Ad societátem). Ordo 1916, 18 and 19 Apr: "Ben. ex II. Noct.", "ex III. Noct." Past: 2026-11-10, 11-28 (and 12-11, 12-12, three-lesson days of the Conception octave, where Our Lady's own set of the weekday is due). Cause: build.py line 2974. Test: ben.py.

**A3. Paschaltide: the two strophes "Quǽsumus, Auctor ómnium" and "Glória tibi Dómine, Qui surrexísti" are missing at Prime, Terce, Sext and None, 4 Apr to 5 May 2027: 32 days, 128 hymns. CONFIRMED [img] pdf 108, 593.**
Site: "Deo Patri sit glória", "Præsta, Pater piíssime". Book p. 22: "Istæ duæ Strophæ dicantur in fine omnium Hymnorum ejusdem metri usque ad j. Vesperas Ascensionis Domini, nisi aliter notetur". Prime by name, p. 507 (Low Sunday): "In fine Hymni Jam lucis., omissa Stropha Deo Patri., hæ duæ dicuntur … Duæ prædictæ Strophæ dicantur in fine omnium Hymnorum ejusdem metri, etiam in festis Sanctorum, usque ad j. Vesperas Ascensionis Domini".
Ordo 1916, 29 Apr: "In omnibus Hymnis eiusd. metri duae ult. strophae ppr. usque ad Ascens., nisi aliter notetur"; Ordo 1913, 29 Mar, the same. In the Annunciation's octave (5-12 Apr) three: Quǽsumus, María Mater, Glória … Qui natus, p. 1037 (pdf 1123 [img]): "dicantur in fine omnium Hymnorum ejusdem metri per totam Octavam Annuntiationis etiam in festis Sanctorum" (also pdf 1120 [text]);
Matins and Lauds of 5 Apr lack Quǽsumus too. Cause: build.py, dox9(), has no rule for Paschaltide. Test: str.py.
Proper hymns lack the strophes printed under them "Tempore Resurrectionis" (their own words, not the common ones): S. Peter Martyr 28 Apr V, 29 Apr M L ("Per ipsíus suffrágium, Crescat nostra devótio"; "Et fortes in certámine, Sertis ornas perpétuis"; pdf 1200 [img], 1201, 1203 [text]); S. Pius V 4 May V, 5 May M L (pdf 1222 [img], 1225 [text]);
and under "Tempore Ascensionis" (Tu esto nostrum gáudium, Qui scandis) S. Antoninus 9 May V, 10 May M L (pdf 1238 [img], 1239, 1241 [text]). These may also be in part09c.

**A4. Lessons closed twice. CONFIRMED [img] pdf 334, 489, 499.** 6 Jan 2027 lessons i-iii; 14 Feb i, iii; 14 Mar i-iii; 21 Mar i-iii; 23 Mar i; 24 Mar i (14 lessons).
Site: "Hæc dicit Dóminus Deus: Convertímini ad me, et salvi éritis." and then also "Tu autem, Dómine, miserére nostri." Book p. 295: "nisi ubi loco Tu autem. erit signatum ut dicatur: Hæc dicit Dóminus Deus." Leave out "Tu autem"; ℟. Deo grátias stays.

**A5. Short responsories of Lent. CONFIRMED [img] pdf 422, 238, 239, 126.**
- Sundays 24, 31 Jan, 7, 14, 21, 28 Feb, 14, 21 Mar 2027, Terce, Sext, None (24 places): the ℟. is said again after the cantor. Book p. 336: "Non repetatur ℟. (et sic in aliis ℟℟. quæ ad Tertiam, Sextam et Nonam deinceps notabuntur in Dominicis usque ad Dominicam in Ramis palmarum inclusive), sed immediate sequitur ℣."
- 22, 23, 24 Mar, the same Hours (9 places): repeated at the start, and not begun again at the end. Psalter p. 40: "… Et de manu. ℟. Erue a frámea."
- Compline 13 Feb to 12 Mar (28 evenings), "In pace": p. 152 "Non repetatur, sed immediate dicatur ℣. Si dédero".
- Compline 14 to 24 Mar (11 evenings): site ends "℟. Comméndo spíritum meum." Book p. 153: "Et omisso Glória Patri., reincipitur ℟. In manus. (In Festis tamen Sanctorum dicitur ℟. In manus. cum Glória Patri.)": Glória Patri on the feasts (to 20 Mar), ℟. In manus begun again always.
- Compline 27 Feb to 12 Mar: "Média vita" lacks its "℣. Ne projícias nos in témpore senectútis: cum defécerit virtus nostra, ne derelínquas nos Dómine. Sancte Deus" (pp. 152-153).

**A6. Prime: Preces missing on 22, 23, 24 Mar and 15 May 2027. CONFIRMED [img] pdf 506, 509, 512, 645.** pp. 420, 423, 426: "Deinde dicantur Preces et Oratio Dómine Deus omnípotens." Eve of Pentecost, p. 559: Preces printed out, then "Dómine Deus omnípotens"; the site has "In hac hora" there.

**A7. Memoriae.**
- Of Wednesday's votive Office (St Thomas, or a Saint of the Order): missing at Lauds 10 Feb, Vespers 23 Mar, Lauds 24 Mar 2027. pp. 354, 423, 425 (pdf 440, 509, 511 [img]): "fiat Memoria de Officio votivo in Feriis quartis celebrari solito"; Ordos 1913, 1916 the same three days. CONFIRMED.
- Rogation days, pp. 534-535 (pdf 620, 621 [img]). 3 May Vespers: site prayer "Præsta … in afflictióne nostra"; should be "Deus, a quo bona cuncta procédunt". 4 May Lauds: site "Deus, a quo bona", antiphon in præparatione; should be Ant. "Pétite, et dábitur vobis", prayer "Præsta …". 4 May Vespers: antiphon in præparatione; it is "Omnis, qui petit, áccipit". All these texts already stand on 3 May. CONFIRMED.
- Of the Cross: missing at Lauds 23 Apr (S. George, Simplex) and 27 Apr (octave day of S. Agnes, Simplex). p. 507: "quotidie … exceptis festis Duplicibus ac Totis Duplicibus et diebus infra Octavas Solemnes"; Rubr. gen. § XXXII the same. CONFIRMED [img] pdf 593. (rub09 had only 14 May.)
- Superfluous within the octave of the Ascension: SS. Gordian and Epimachus, 9 May V, 10 May L; SS. Nereus etc., 11 May V, 12 May L. p. 544 (pdf 630 [img]): "Infra Octavam Ascensionis omittitur Memoria de festo trium Lectionum et de festo habente solam Memoriam."
  The page of S. Antoninus (p. 1152, pdf 1238 [img]) orders the Memoria of SS. Gordian and Epimachus for every year; the rubric of the octave is the exception to such pages. The Ordos bear it out: 3 May 1916, outside the octave, "In L. m. SS. Alexandri et Soc."; 3 May 1913, within it, only "m. Asc. Cath. et Petri". CONFIRMED. (The Memoria of the octave itself, missing on these days, is rub09 item 22.)

**A8. Passiontide, Triduum, Easter Saturday. CONFIRMED [img] pdf 488, 493, 499, 528, 533, 563, 565, 590.**
- Invitatory 14, 21, 22, 23, 24 Mar 2027: site has Glória Patri, then half and whole. Book pp. 402, 407, 413: "prætermisso Glória Patri., bis ex integro repetatur Invitatorium"; on Palm Sunday the last verse stops at "Semper hi errant corde".
- 25 to 27 Mar, all Hours after Matins to None of Saturday (19 Hours): "℟. Amen." after "Réspice, quǽsumus Dómine". pp. 442, 447, 477: "Non dicatur Qui tecum., neque Amen., neque Benedicámus Dómino."
- 27 Mar Compline: Salve Regína is missing. p. 479: "dicatur Aña Salve Regína., superaddendo Allelúia. in fine, sicut et post Versiculum Dignáre."
- 3 Apr, Prime, Terce, Sext, None: no responsory in the normal view, only a full-rubrics note. p. 504: "loco Responsorii, dicatur semel: Allelúia. Deinde ℣. Hæc dies, quam fecit Dóminus: exsultémus, et lætémur in ea."

**A9. 17 and 18 Dec, Vespers, Memoria of Advent. CONFIRMED [img] pdf 272, 820, 821.** 17 Dec 2027: site "Beáta es María"; should be "O Sapiéntia". 17 and 18 Dec 2027: ℣. should be "Ex Sion spécies decóris ejus. ℟. Deus noster maniféste véniet", not Roráte (pp. 734-735; Ordos 1913, 1916).
Past: 17 Dec 2026 (Lætámini cum Jerúsalem), 18 Dec 2026 (Beáta es María; should be O Adónai). The other O antiphons are right.

## B — wrong but minor
- **B1.** 10 Jan 2027 Vespers: the Memoria of B. Gundisalvus should stand before the octave's. § XXXIII n. 1; Ordo 1916, 9 Jan, same case: "In V. m. seq. et oct." CONFIRMED.
- **B2.** "Léctio sancti Evangélii secúndum N." missing before the homily's Gospel: 2027-01-11, 03-19, 06-24, 07-02, 09-17 (past 2026-11-10). p. 297: "Verba Léctio sancti Evangélii secúndum N. dicantur semper prius quam incipiatur Evangelium ante Homiliam, nisi aliter signetur." CONFIRMED [img] pdf 383.
- **B3.** 28 Mar to 21 May, after each Hour but Compline: Salve Regína, Pie Pater Domínice and their versicles without Allelúia. p. 508 (pdf 594 [img]): "In omni Officio usque ad festum Trinitatis exclusive … addatur Allelúia. in fine … Antiphonarum … et Versiculorum"; Compline has it. p. 147 itself prints no "T. P. Allelúia", so SUSPECTED.
- **B4.** 10 Feb 2027 None: no note on the seven Penitential Psalms in choir. p. 355 (pdf 441 [img]). CONFIRMED.
- **B5.** 26 and 27 Mar 2027 Prime: the Pretiosa is only a full-rubrics note; the Martyrology is absent 25-27 Mar. pp. 443, 463, 477 (pdf 529, 549, 563 [img]): "Pronuntiatis Luna et quæ de … Martyrologio pronuntianda sunt, Pretiósa. dicatur". CONFIRMED.
- **B6.** 27 Mar Compline: the antiphon Allelúia (four times) belongs after Nunc dimíttis, p. 479 [img]; the site puts it round the psalms. CONFIRMED.

## Mixed books
finish09.py line 80 begins every short responsory again "as the book of 1924 prints it". Outside Lent the 1909 book does the same; in Lent it forbids it in words. This is the cause of A5.

## Checked and right, 21 Dec to 13 Jan
O antiphons 19-23 Dec; Vigil and Christmas octave by day and weekday (30 Dec 2026 Wednesday, 2027 Thursday responsories); psalms, antiphons, Compline antiphons to 4 Jan; Epiphany octave: psalms with Ps 86, versicle, responsories and blessings by weekday, the transfer of B. Gundisalvus, 12-13 Jan,
last strophes (but 11 Jan), Prime's ℣. Qui apparuísti.

## Not checked
- The three rubrics on obits and anniversaries at the Pretiosa (site has none to act on) and the clock time of Lenten Vespers.
- Notes that show in choir only were read only where a rubric asked for one. The English was not checked. Pages marked [text] were not seen as pictures.
- The site was read from its data, not in a browser. Laptop and Drive not used.
