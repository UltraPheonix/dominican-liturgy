# § n | orders | verdict | dates where broken | how checked
import re,glob
R='''
I|1|Office of the Season except feasts, octaves and votive days|followed|-|title of every day against my own occurrence engine (occ.py) and the Calendarium image
I|2|what is not noted elsewhere is taken from the first Sunday after the octave of Epiphany and its week|followed|-|psalms of every ferial and Sunday Hour (t1.py, psv.py)
I|3|nine lessons on Sundays outside Paschaltide, three on ferias, All Souls apart|followed|-|t1.py, 426 days (All Souls: known gap)
II|1|Paschaltide: 3 psalms, 3 lessons; Alleluia added to antiphons, versicles, responsories; double Alleluia in the short responsories|broken|2027-04-18 (three nocturns); without Alleluia: 04-04 V, 04-05, 04-06, 04-12, 04-17 V, 04-18, 04-19 V, 04-20, 04-25, 04-27, 04-28 V, 04-29, 04-30, 05-01, 05-02 V, 05-03, 05-05, 05-07 V, 05-08, 05-09 V, 05-10; Compline: report items 2, 3, 43; Benedicamus: item 40|t1.py, t5.py, compl.py
III|1|Sunday equals a Duplex, from Matins; yields only to Duplex and above, solemn octaves and the named octave days|followed|-|occ.py
III|2|Simplex and octave days kept on Sunday have the solemnity of Sunday|broken|Athanasian Creed missing 2027-07-04, 2027-08-22 (2026-11-08 past)|t1.py T6; v1 p. 29 image; Ordo 12 Oct 1913 has Q. (Ordo 6 July 1913 prints none)
III|3|feasts on Sundays of Advent and from Septuagesima to Low Sunday are transferred|followed|-|occ.py
III|4|Purification kept on its day; on Septuagesima its homily is dropped|not applicable|-|2 Feb 2027 is a Tuesday
III|5|St Thomas, St Joseph, Conception, Annunciation, Patron kept on most Sundays|followed|-|7 Mar 2027 St Thomas on the fourth Sunday of Lent
III|6|Sunday within solemn octaves: refers to § XXII|see XXII 5-6|-|-
III|7|Septuagesima early; more or fewer than 22 Sundays after Trinity|broken|2027-10-31 (all Hours; Memoria at Vespers 10-30); 2027-01-18 or 19 (report item 26)|v2 pp. 358-359 images; v1 pp. 289-290
IV|1|which Sunday is the first of the month|followed|-|Scripture of 2027-09-12, 10-17, 10-31 and 2026-11 against the rule
V|1|Collect of the Sunday from Saturday Vespers; not before the Sundays within the Lord's octaves|followed|-|prayers of all Saturdays and Sundays (facts.json)
V|2|same Collect on the ferias of the week; the resumed Sunday's Collect at Lauds and Vespers of the day its homily is read|broken|2027-01-18 or 19 (Memoria missing)|mem.py; every other feria of 2027 has a feast
V|3|proper Collects in Lent, vigils, Easter and Pentecost weeks; Ember and Rogation days only at Lauds|followed|-|ferias 2027-02-10, 03-22..24, 03-29..04-03, 05-15, 05-17..22, vigils; 2026-12-19
VI|1|Sunday homily read on Sunday, else on a free feria of the week|followed on Sundays|no free feria in 2027: see VI 3; 2026-11-10 past|lessons of the Sundays and octave days
VI|2|order of ferias for the homily: Fri, Mon, Wed, Tue, Thu, Sat|not applicable|-|no free feria left in 2027 outside Lent
VI|3|no free feria: homily on the octave day or first day of an octave|broken|2027-04-12, 04-27, 08-11, 09-04, 10-11|as VI 1
VI|4|that day the Office is of the feria, or of the octave with the Sunday's homily|broken|same dates|as VI 1
VI|5|Sundays without homily or Memoria: St Silvester, before Ascension, Circumcision, octave days of Christmas week, vigil and octave of Epiphany|followed|-|2027-01-03 has no Memoria of the Sunday; 2027-05-02 has it
VI|6|Purification on Septuagesima: no homily|not applicable|-|2 Feb 2027 is a Tuesday
VI|7|two homilies on one feria: the feria's wins|not applicable|-|no case
VI|8|homilies of Lent never moved|followed|-|2027-03-07: homily of the fourth Sunday dropped
VII|1|responsories of the Sunday Historia through the ferias of Advent and Lent, by nocturns|followed|-|2026-12-19, 2027-02-10, 03-22..24
VII|2|Historia of impeded Sundays divided over free ferias|not applicable|-|no free feria
VII|3|the same in Paschaltide|not applicable|-|no free feria from 5 Apr to 14 May 2027
VII|4|other times: see the first Sunday after Epiphany|followed|-|as I 2; Historia responsory of 30 Jan 2027 missing (XXV 15)
VIII|1|first Sunday of Advent nearest St Andrew|followed|-|2026-11-29, 2027-11-28
IX|1|feasts with the rank and day of the Calendar|broken|2027-10-19 (Duplex for Simplex); 12-29 both years (title Totum Duplex for Simplex); three feasts missing: 2027-08-22, 09-12, 11-14 (2026-11-08 past)|calcmp.py against the Calendarium images v2 pdf 23-35
IX|2|guests follow the convent|not applicable|-|does not touch the page
X|1|pieces proper or from the Common|followed|-|commons of every feast by class (t1.py, psv.py); words not proofread
X|2|three nocturns, three psalms, antiphons, lessons and responsories each; one nocturn in Paschaltide|broken|2027-04-18|t1.py
X|3|psalms of Lauds on feasts|followed|-|t1.py T12, all feasts
X|4|Little Hours take antiphons 1, 2, 3, 5 of Lauds|followed|-|t1.py T11, all feasts
X|5|first Nocturn from Scripture: the feast's own, else the current feria; the Common only when the feria has a homily|broken|64 days, 2027-01-14 to 12-04: full list in report item 39|noct1.py, noct1b.py: every feast's own page against the lesson shown; six pages seen as images
X|6|on Sundays the first Nocturn is from St Paul|broken|2027-06-13, 09-19; doubtful where the page names the Common: 07-11, 08-08, 09-05, 09-26, 11-07, 11-14|as X 5
X|7|second and third Nocturns proper or Common|followed|-|presence only
X|8|feasts of three lessons: first (and second) lesson from Scripture; octaves too|broken|2027-04-27 (homily due); placeholders 04-12|as X 5; the rest of the Paschal first lessons agree with the pages where the page names them
XI|1|the kinds of feasts|followed|-|calcmp.py
XI|2|equivalence with Roman ranks|not applicable|-|does not touch the page
XI|2b|the same, continued|not applicable|-|does not touch the page
XII|1|a Memoria: at Lauds only, or at I Vespers and Lauds, as its page says|followed|-|memv.py; 26 such feasts, all against the Ordo 1913
XII|2|left out where three-lesson feasts cannot be kept nor remembered|followed|-|memv.py; Ordo 1913 differs on 19 May (audit Q2)
XII|3|a joined Memoria moves with the feast|not checked|-|no case found in the table of transfers
XIII|1|three lessons: from the Chapter of I Vespers to None; Preces at Compline and Prime|not applicable|2026-11-10 past: right|no feast of three lessons is kept in 2027
XIII|2|its Matins|followed|-|2026-11-10
XIII|3|its form in Paschaltide; one Alleluia at Benedicamus|not applicable|-|none in 2027
XIII|4|no Te Deum; one antiphon at Lauds; Little Office|followed, Little Office not built|-|2026-11-10
XIII|5|only a Memoria at I Vespers after Sunday or Simplex; none after a Duplex|not applicable|-|2026-11-09: none, right
XIII|6|when it has only a Memoria|broken|see XIII 8|memv.py
XIII|7|left out in the Triduum to Low Sunday, and Ascension, Pentecost, Trinity, Corpus Christi with octaves|followed|-|memv.py
XIII|8|impeded three-lesson feast: Memoria at I Vespers and at Lauds|broken|2027-04-15/16, 06-14/15, 06-15/16, 06-19/20, 07-16/17, 10-19/20, 10-24/25, 11-09/10|memv.py, Ordo 1913
XIII|9|Friday and the Sunday homily|not applicable|-|no case
XIII|10|transfer within fifteen days|not applicable|-|no free feria within fifteen days in 2027
XIV|1|Simplex: from the Chapter of I Vespers|followed|-|conc.py
XIV|2|its Matins; Te Deum, but from Septuagesima the ninth responsory repeated|broken|2027-01-30, 02-03 (not repeated)|t1.py T2 and by hand
XIV|3|its Paschal form; double Alleluia at Benedicamus|broken|Benedicamus: Lauds 2027-04-04..05-05, 05-07..15; Vespers 04-04..05-04, 05-07..12, 05-14 (all Sundays and feasts, v1 p. 483)|bened.py
XIV|4|five antiphons at Lauds; Preces at Prime and both Complines; psalms of II Vespers from the Common; Little Office|followed, Little Office not built|doubtful: Compline 2027-06-19, 06-26 without Preces|t2.py, psv.py
XIV|5|Simplex from Palm Sunday to Wednesday: Memoria|not applicable|-|none in 2027
XIV|6|transfer within fifteen days|not applicable|-|no free feria; Simplex feasts on Sundays only remembered
XV|1|Duplex: I Vespers with one antiphon and a responsory; no Preces; Te Deum|broken|Vespers of 2026-12-23 and 2027-12-23 taken from the feast|conc.py, resp.py, t1.py, t2.py; all other Duplex feasts right
XV|2|Creed of St Athanasius on Sunday|followed|-|t1.py T6
XVI|1|Totum Duplex: psalms Laudate at I Vespers, one antiphon, responsory; not on the Passion feasts|followed|-|psv.py, resp.py
XVI|2|no Creed on Sunday except Trinity; double Alleluia in the responsories of the Hours; one antiphon at II Vespers|broken|Creed 2027-01-10, 05-16; Alleluia: report item 3 (Prime 145, Terce to None 75, Compline 222 days); after Septuagesima wrongly there 02-02, 02-11|t1.py T6, t3d.py, compl.py, t4.py
XVII|1|Our Lady on free Saturdays; fifteen Gradual Psalms before Matins|not applicable|2026-12-05 past: Gradual Psalms not on the page|no such Saturday in 2027
XVII|2|St Dominic on free Tuesdays|not applicable|-|no free Tuesday in range
XVII|3|Blessed Sacrament on free Thursdays|followed|-|2026-12-17; none in 2027
XVII|4|St Thomas on Wednesdays where there is a house of studies|not applicable|-|no free Wednesday in range
XVII|5|another Saint of the Order by custom|not applicable|-|no free feria
XVII|6|if impeded, a Memoria|followed|-|mem.py
XVII|7|St Vincent once a month|not applicable|-|no free Monday or Friday in range
XVII|8|votive Offices end at None; Te Deum outside Septuagesima|followed|-|2026-12-05, 12-17
XVIII|1|kinds of octaves|followed|-|mem.py, occ.py
XVIII|2|most solemn: Nativity, Easter, Pentecost, Corpus Christi|followed|-|occ.py
XVIII|3|solemn octaves, list|broken|Annunciation: 2027-04-06..12|occ.py; all others right
XVIII|4|Simplex octaves, list|followed|-|mem.py
XVIII|5|octaves of three lessons|followed|-|2027-01-02..04
XVIII|6|octaves with a Memoria only: St Andrew, St Vincent Martyr|followed|-|memv.py
XVIII|7|no octave of the mother church or patron|followed|-|none shown
XIX|1|such an octave: Memoria at Vespers and Lauds, ends at Lauds of the octave day|followed|-|memv.py
XIX|2|left out on Duplex feasts and in solemn octaves; the octave day always remembered|broken|2027-01-24, 12-05 (within the octave at I Vespers of a Totum Duplex or Sunday)|memv.py; Ordo 3 Dec 1916 keeps it on Sundays, so minor
XX|1|octave days of three lessons: Preces, responsories with Alleluia, Te Deum|broken|Prime to None right; Compline 2027-01-02..04 without Alleluia|t3d.py, compl.py; Completorium 1911 pp. 40, 42
XXI|1|Simplex octave kept daily|followed|-|occ.py
XXI|2|its Matins|followed|-|2027-01-07..12
XXI|3|one antiphon at Lauds; Preces at Prime and Compline; responsories without Alleluia|broken|Preces: Prime 2027-01-07, 08, 09, 12, 13; Compline 01-07, 08, 12. (Epiphany has the Alleluia by its own rubric, p. 257)|t2.py; Completorium 1911 p. 45
XXI|4|octave day as the feast, Magnificat of I Vespers|broken|a responsory too many at I Vespers of solemn octave days 2027-07-05, 08-21, 09-03, 11-07, 12-14|resp.py; Ordo "sine R."
XXI|5|Paschal form of octaves|followed|-|t1.py T1
XXI|6|on Duplex feasts only a Memoria; none at Pentecost, Corpus Christi, Ascension, Assumption|followed|-|mem.py
XXI|7|the same within solemn octaves; a Simplex octave day within one is kept|followed|-|2027-07-01 kept; mem.py
XXI|8|Saturday and Sunday within them|followed|-|2027-09-11; conc.py
XXI|9|Sunday homily within them|broken|2027-04-27|by hand; Ordo 1913
XXI|10|Little Office within them|not built|-|see XXXVII
XXII|1|solemn octaves like the Simplex, with exceptions|followed|-|occ.py
XXII|2|no Preces; Te Deum; responsories with Alleluia even on feasts; Simplex and Duplex moved off the octave day|broken|Alleluia missing on the days of solemn octaves in report item 3; the rest followed|t2.py, t3d.py, compl.py, occ.py
XXII|3|Memoriae within them; none in Ascension and Trinity octaves|followed|-|memv.py
XXII|4|octave of St Thomas in Lent|broken|the octave takes no day in 2027; Compline "In pace" missing 2027-03-08..12|occ.py; v1 p. 152 image
XXII|5|solemn octaves in Advent and Lent: the Sunday is of the Sunday|followed|doubtful: Compline 2027-12-11 is of the Sunday though its Vespers are whole of the Duplex|2026-12-12, 12-13, 2027-12-12; Ordo 14 Dec 1913, 10 Dec 1916
XXII|6|Sunday within them: first Nocturn from St Paul, third from the Sunday homily|placeholders|2027-07-04, 08-22|lessons in præparatione
XXII|7|homily of the preceding Sunday within them|broken|2027-04-12, 08-11, 09-04, 10-11|by hand; Ordo 1913
XXII|8|homily on the solemn octave day when no feria is left|broken|same dates|by hand
XXII|9|a Simplex feast within them is kept, even on Sunday|followed|-|2027-08-03, 10-08; no Simplex on such a Sunday
XXII|10|Vespers within solemn octaves|followed|-|conc.py
XXIII|1|most solemn octaves: no Saint; Trinity remembered on Friday and Saturday within Corpus Christi|broken|Trinity octave missing before Corpus Christi: Lauds 2027-05-24..26, Vespers 05-24, 05-25. 05-28, 05-29 right|mem.py
XXIII|2|refers to § XXIV, XXV|see XXIV 5, XXV 9|-|-
XXIV|1|feasts on Sundays: refers to § III|see III 3-5|-|-
XXIV|2|Passion feasts stay in Lent; Compassion; Holy Week and Pentecost to Trinity transferred|broken|2027-02-20: Passion on the octave day of St Catherine de Ricci; belongs to 02-27|occ.py
XXIV|3|Simplex feasts from Palm Sunday transferred or remembered|not applicable|-|none
XXIV|4|feasts from Corpus Christi to the Friday after its octave transferred|followed|-|occ.py
XXIV|5|John Baptist, Peter and Paul within Corpus Christi|not applicable|-|Corpus Christi is 27 May
XXIV|6|Ash Wednesday|followed|-|St Scholastica transferred
XXIV|7|vigil of Pentecost|followed|-|Conversion of St Augustine transferred
XXIV|8|Ascension and its octave day|followed|-|St John before the Latin Gate, B. Albert transferred
XXIV|9|Pure Heart; Name of Mary; All Saints of the Order; St Joachim|broken|2027-08-22 (St Joachim), 09-12 (Name of Mary), 11-14 (Patronage)|Calendarium images; v2 pdf 787
XXIV|10|the octave goes with the feast|broken|2027-04-06..12 (Annunciation); St Vincent right|occ.py; Ordo 7 Apr 1913
XXIV|11|Simplex on a Simplex octave day|not applicable|-|no case
XXIV|12|Simplex on Sundays transferred, but Innocents, St Thomas, St Silvester stay|followed|-|2026-12-28, 29, 31; 2027-10-08
XXIV|13|transfer in the order of arrival; fixed seats of Annunciation, Joseph, Sacred Heart, Francis|broken|27 days of 2027: 02-20, 02-27, 03-03, 03-11, 03-13, 04-07, 04-08, 04-16, 04-19, 04-22, 06-07, 06-15, 06-16, 06-17, 06-21, 06-25, 06-28, 07-08, 07-10, 07-17, 09-09, 09-11, 09-13, 10-16, 10-20, 12-17, 12-23|occ.py; Ordo 1913
XXIV|13b|Apostles, Saints of the Order, feasts with an octave go first among equal rite|broken|the same 27 days: the build puts rank first|occ.py; build.py pending.sort
XXIV|14|Simplex after Duplex|not applicable|-|no Simplex transferred
XXIV|15|no limit of time for Duplex; fifteen days for Simplex|doubtful|2026-12-23|the build's list starts empty 40 days before 1 Nov 2026
XXIV|16|which feria is free|broken|2027-02-20|occ.py
XXIV|17|no free feria: Simplex octave days, Simplex feasts, then a Memoria|not applicable now|if items 8 and 10 are corrected, two feasts are left over (B. Massias, B. Licius)|occ.py
XXIV|18|two homilies: refers to § VI|not applicable|-|-
XXV|1|what concurrence is|followed|-|-
XXV|2|the greater feast has both Vespers|broken|2026-12-23, 2027-12-23|conc.py, all 426 evenings
XXV|3|two Totum Duplex: the first keeps II Vespers, but each has one whole Vespers|broken|2027-04-29|conc.py
XXV|4|feasts that always have both Vespers|followed|-|conc.py
XXV|5|Apostles and Saints of the Order over ordinary feasts|followed|-|2027-01-20..23
XXV|6|Saints of the Order beside Apostles and the greatest feasts|broken|2027-04-29: St Catherine has no Vespers|conc.py; Ordo 29 Apr 1913
XXV|7|two Saints of the Order|followed|-|conc.py
XXV|8|feasts of Our Lady|followed|-|conc.py
XXV|9|after the octave day of a most solemn octave|followed|-|2027-04-04, 06-03
XXV|10|two or more Duplex feasts|followed|-|conc.py, with the chains of three and more
XXV|11|Duplex between two Totum Duplex|followed|-|conc.py
XXV|12|Duplex on Saturday and Monday|followed|-|conc.py
XXV|13|Duplex after a Simplex or an octave|broken|2027-05-14 (feria shown for II Vespers of B. Ægidius)|conc.py; Ordo 9 May 1913
XXV|14|Simplex after Simplex|followed|-|conc.py
XXV|15|Simplex on Saturday; the Historia responsory|broken|2027-01-30|v1 p. 340; 06-19 and 06-26 right
XXVI|1|local feasts|not applicable|-|no local calendar on the site
XXVII|1|Patron|not applicable|-|no local calendar
XXVII|2|Patron and Rosary, St Dominic|not applicable|-|no local calendar
XXVII|3|Patron's Vespers|not applicable|-|no local calendar
XXVII|4|Patron of kingdom, province, city|not applicable|-|no local calendar
XXVII|5|less principal Patrons|not applicable|-|no local calendar
XXVII|6|their concurrence|not applicable|-|no local calendar
XXVIII|1|Dedication of our church|not applicable|-|no local calendar
XXVIII|2|its octave within another|not applicable|-|no local calendar
XXVIII|3|Dedication of the cathedral|not applicable|-|no local calendar
XXVIII|4|its transfer and Vespers|not applicable|-|no local calendar
XXIX|1|Titular Saint|not applicable|-|no local calendar
XXIX|2|its transfer|not applicable|-|no local calendar
XXIX|3|its precedence|not applicable|-|no local calendar
XXIX|4|Titular and less principal Patron|not applicable|-|no local calendar
XXX|1|Saint whose body is in our church|not applicable|-|no local calendar
XXX|2|only in that church|not applicable|-|no local calendar
XXX|3|only Saints of the Martyrology|not applicable|-|no local calendar
XXX|4|companions|not applicable|-|no local calendar
XXX|5|dividing the lessons|not applicable|-|no local calendar
XXX|6|notable relic: Duplex|not applicable|-|no local calendar
XXXI|1|other local feasts: consult the Congregation|not applicable|-|no local calendar
XXXI|2|no Office not granted to the Order|followed|-|every feast of the site is in the Calendarium (calcmp.py)
XXXI|3|feasts of a kingdom or province|not applicable|-|no local calendar
XXXI|4|their occurrence|not applicable|-|no local calendar
XXXI|5|their fixed days|not applicable|-|no local calendar
XXXII|1|Memoria of the Sunday when it is impeded; and of the Sunday left over after Epiphany|broken|2027-01-18 or 19; 05-09|mem.py
XXXII|2|Memoria of the feria in Advent, Lent, Rogation days|followed|-|mem.py
XXXII|3|Memoria of impeded feasts and of octaves|broken|2027: Ascension, St Pius V, S. Antoninus 05-07..14; 05-05 V, 05-06 V, 05-13 V, 05-23 V, 05-26 V; Annunciation 04-06..11; 2026-12-30 and 2027-12-30 V (Nativity, Stephen, John, Innocents); 2027-02-10 V (St Joseph)|mem.py, memv.py; Ordo 1913
XXXII|4|Memoria of three-lesson feasts and small octaves|broken|see XIII 8|memv.py
XXXII|5|antiphon, versicle and prayer|placeholders|2027-01-15 V, 01-26 L V, 01-28 V, 01-29 L, 02-17..19, 04-13 V, 04-15 V, 05-01 V, 05-02 V, 05-04, 05-07 V, 05-09 V, 08-03 V, 08-14 V, 10-01 V, 10-03 L V|t1.py T9
XXXII|6|several Memoriae from one Common: which antiphon each takes|broken|L 2027-01-27, 03-01, 04-28, 06-16, 06-28, 07-17, 07-31, 09-16, 10-22, 11-13, 12-02; V 04-27, 06-16, 07-17, 09-15|rota.py
XXXII|7|weekday Memoriae of Our Lady, St Dominic, Blessed Sacrament|broken|2027-03-23 L: St Dominic twice|mem.py
XXXII|8|Our Lady: from 2 Jan to the octave of Epiphany; Easter; every Sunday|broken|2027-03-21 L and V: twice|mem.py; all others right
XXXII|9|the Cross in Paschaltide, not on Duplex feasts|broken|2027-05-14 V (superfluous)|mem.py
XXXII|10|St Dominic and all Saints of the Order in the Little Office|not built|-|see XXXVII
XXXII|11|St Francis on Tuesdays when St Dominic has the Office|not applicable|-|no such Tuesday in range
XXXIII|1|order: Duplex, solemn octave, Sunday; Simplex before a Simplex octave|broken|2027-10-08 V|ord.py
XXXIII|2|order of the lesser Memoriae; tomorrow's Office first|broken|2027-02-15..20, 05-03..05, 11-29..12-02, 09-26 V, 10-07 V (2026-11-30..12-02 past)|ord.py; Ordo 1913 "Cath. et fer."
XXXIII|3|the Cross and Our Lady last|followed|-|ord.py
XXXIV|1|the prayer of I Vespers at all Hours but Prime and Compline; vigils with their own prayer|followed|-|t1.py T10, 426 days
XXXV|1|homilies of vigils of Peter and Paul, Simon and Jude, All Saints|not applicable|-|2027-06-28 and 10-27 hold transferred feasts, 10-31 is a Sunday
XXXV|2|when it is left out|followed|-|as above
XXXVI|1|Matins the evening before; when Pretiosa is said|not applicable|-|the page stands under its own day; Pretiosa stands after Prime
XXXVII|1|Little Office of Our Lady before the Hours; her Compline before Salve|not built|-|no page has it
XXXVII|2|when it is left out|not built|-|-
XXXVII|3|vigil of Pentecost|not built|-|2027-05-15
XXXVIII|1|Litany of the Saints after Compline when tomorrow is a feria|broken|2027-02-09, 03-21..23, 05-14: no note on the page (choir); 2026-12-18 past|by hand; v1 p. 421, 156; Completorium 1911 pp. 50, 80
XXXVIII|2|posture at it; those absent not bound|see XXXVIII 1|-|choir only
XXXVIII|3|prayer added for a need|not applicable|-|-
XXXVIII|4|Confiteor and Miserere with the discipline|broken|same evenings: no note (choir)|by hand
XXXVIII|5|the discipline elsewhere; those absent say Miserere|broken|same evenings: no note|by hand
XXXVIII|6|prostrations only on ferias outside Paschaltide; not at None on Saturdays|broken|2026-12-24 and 2027-12-24 Matins, 2027-03-24 Vespers and Compline (notes that should not be there); 2026-12-19 None past|all choir notes searched for prostrations; v1 pdf 281, 512
XXXVIII|7|prostrations in the Office of the Dead|not checked|-|known gap
XXXIX|1|Preces at all Hours on ferias|followed|-|2026-12-19, 2027-02-10, 03-22..24; but see 03-24 V in the particular rubrics
XXXIX|2|Paschaltide: only Prime and Compline|not applicable|-|no feria in Paschaltide outside the great weeks
XXXIX|3|not at None on Saturdays and vigils outside Lent|broken|2026-12-19 past; no other case|t2.py
XXXIX|4|Preces daily at Prime and Compline but on Sundays, Duplex feasts, solemn octaves|broken|2027-01-07..13 (XXI 3), 03-22 and 03-23 Compline|t2.py; v1 p. 421 image
XXXIX|5|Holy Saturday: Pater before Vespers, not after|broken|2027-03-27 V: Fidélium, Pater and Salve follow|by hand; v1 pdf 565
XXXIX|6|Pater after Requiescant in pace|not checked|-|Office of the Dead: known gap
MOD|1|prayers end as follows|followed|-|fin.py
MOD|2|Per: long for the first, last, only; short in the middle|broken|46 middle prayers on 29 days (2027-01-17 V, 04-13 V, 08-16..21, 10-04, 10-05 and others: python3 fin.py); 2027-04-03 V and 05-14 V the other way|fin.py, every prayer of Lauds and Vespers
MOD|3|Per eumdem|broken|within the same 46|fin.py
MOD|4|Qui tecum vivit|followed|-|fin.py
MOD|5|Qui vivis|broken|within the same 46|fin.py
MOD|6|in unitate ejusdem|followed|-|fin.py
MOD|7|short endings after Salve, O lumen, Pretiosa, Gradual Psalms, Little Office|followed|-|Compline and Pretiosa of 2027-01-21; the pieces are shared by all days
MOD|8|several prayers without antiphons: only the last has an ending|not checked|-|Office of the Dead and Litany are not on the page
MOD|9|Respice, quæsumus: long on Wednesday, none in the Triduum|broken|2027-03-24 V has another prayer; 03-25..27 right|fin.py; v1 p. 426 image
MOD|10|exceptions in their own places|not checked|-|particular rubrics
'''
rows=[l.split('|') for l in R.strip().split('\n')]
bad=[r for r in rows if len(r)!=6];assert not bad,bad
have={(r[0],r[1]) for r in rows}
want=set()
for f in glob.glob('/tmp/wt-qc/tools/office/rubrics/text/1909-*.txt'):
    s=re.search('1909-(.*).txt',f).group(1);k=0
    for l in open(f):
        m=re.match(r'\[([^ |]+)',l)
        if m:
            k+=1;n=m.group(1);want.add((s,str(k) if s=='MOD' else '1' if n=='-' else n))
print('paragraphs',len(want),'rows',len(rows),'missing',sorted(want-have),'extra',sorted(have-want))
with open('/tmp/qc/out/rub09/ledger.tsv','w') as g:
    g.write('section\tnumber\twhat it orders\tverdict 2026-11-01..2027-12-31\tdates where broken\thow checked\n')
    for r in rows: g.write('\t'.join(r)+'\n')
import collections;print(collections.Counter(r[3] for r in rows))
