# caerA: the ceremonies of every day (Cæremoniale S.O.P. 1869) against both Offices
Site: /tmp/wt-qc (v606), read-only, 21 Dec 2026. One line per paragraph: ledger.tsv (391). Dates in full: dates.txt.
"1954" = the Office with the text of the Breviary of 1924; "1909" = that of 1909. Line numbers "7.2" = row 7, line 2 of the Hour. [img] = page picture seen; [text] = machine text.
"posture.py" = tools/office/posture.py. **It must be run again after every correction of the words, since it reads the headings and the words.**
Not repeated here: 24 Dec Matins and 1909 24 Mar 2027 (rub54 25, rub09 44); 1909 short responsories of Lent, Media vita, blessings, invitatory (part09a A2, A5, A8); Te lucis tune (out/chant).

## A. Wrong words (found on the way)

**1. 1954, Terce of 13 ferias: the cue is read as a word. A, CONFIRMED [img] pdf 155 p. 77.**
Site: "℟. Sana ánimam meam, * Quia peccávi tibi Sana." once, then the verse; "Sana" again after the verse. Should be: "℟. Sana ánimam meam, * Quia peccávi tibi." said twice, ℣. Ego dixi, "Quia peccávi tibi.", Glória Patri, "Sana ánimam meam, * Quia peccávi tibi."
The page has lost the full stop before the cue "Sana."; the same responsory on Ash Wednesday, pdf 536 [text], has it ("tibi. Sana."), and the site is right there. n. 217: "Bis dicitur ℟. usque ad Versum ... repetitur totum ℟."
Dates 2027: 01-26, 06-16, 06-17, 06-21, 06-23, 07-08, 08-14, 08-26, 09-07, 09-13, 10-12, 10-20, 11-10. Because the ℟. stands once, the program also gives the Lenten note ⟨660⟩ ("dum versus dicitur sedent"): wrong, it should be ⟨757⟩ ⟨663⟩.

**2. 1954, three I Vespers: the responsory stops at the ℣. A, CONFIRMED** (06-23 [img] pdf 1424 p. 1348; the others [text] pdf 1271/1277, 1596/1599). Row 7 has only the first line.
- 2027-02-03 "Vitam Catharínæ": missing ℣. "Curávit ægrótos, vitam mórtuis restítuit, et id genus multa fecit.", "Quæ vivens ...", Glória Patri, "Quæ vivens ..."
- 2027-06-23 "Inter natos mulíerum": missing ℣. "Fuit homo missus a Deo, cui nomen erat Joánnes.", "Qui viam ...", Glória Patri, "Qui viam ..."
- 2027-08-16 "Invénit Hyacínthus": missing ℣. "Gestans in mánibus státuam Vírginis, undas sub pédibus firmávit flúminis.", "Et ipse ...", Glória Patri, "Et ipse ..."
n. 185-186; Breviary of 1924 § XIX n. 1. The other 162 responsories of Vespers are whole. They also lack the notes ⟨659⟩ ⟨661⟩, and ⟨666⟩ says "deinceps non sedent".

**13. 1954: the title "Léctio sancti Evangélii secúndum N." is missing** on 2027-03-04, 03-06, 08-14, 12-12 (past 2026-12-13); only "Cap. 1" or nothing stands there. The book has it: pdf 308, 574 [text]. B, CONFIRMED for 12-12 and 03-04, the others the same pattern. n. 242. (1909: part09a B2.)

**21. 1909, 2027-05-12 Vespers** end after the psalms: no chapter, hymn, ℣., Magníficat or prayer, only an [f] line "A capítulo de sequénti: Octava Ascensiónis (in præparatióne)". The only Vespers of the year without a Magníficat. One of the known pieces "in præparatione", but here half the Hour.

## B. Notes that are wrong

**4. 1909, 156 Vespers: "do not sit again" stands before a responsory at which they sit. B, CONFIRMED.**
Site: row "Capitulum": "Stant versi ad invicem, et deinceps non sedent usque ad finem Horæ. ⟨666⟩"; the responsory follows in the same row, without a heading and without notes. Should be, as in 1954: "Stant versi ad invicem. ⟨666⟩", then before the ℟. "Stant, chorus contra chorum, usque ad versum; dum versus dicitur sedent; ad Glória Patri surgunt et inclinant usque ad genua. ⟨659⟩" and ⟨661⟩.
n. 659: "Dum Responsorium cantatur in Vesperis, stet Conventus usque ad Versum ...; et dum Versus dicitur sedeat usque ad Gloria Patri". Cause: posture.py wants the heading "Responsorium" (lines 84, 99); the 1909 data has none. Next: **24, 31 Dec 2026, 5, 9, 13 Jan 2027**.

**6. 1954, prostrations. B, CONFIRMED.**
(a) 2027-02-10 None: "Prosternunt se super formas" (0.1), "Prostrati manent" (8.1), though all other Hours of the day bow and no Preces are on the page. False alarm: the program finds "Kyrie" in the rubric of the Penitential Psalms (row 10). (Whether the day has Preces at all is rub54 item 30; the Hours must at least agree.)
(b) 2027-06-15 and 08-13 Compline: "Omnes profunde inclinant" (2.4, 12.4, 15.21) after Vespers of the feria with prostrations; should be "Prosternunt se super formas" and "Prostrati manent". 1924 § XLI n. 1 "ad omnes Horas respective". Cause: posture.py line 45 answers for Vespers only.
(c) Terce, Sext, None of the ferias (29, 29, 14 days): no order to prostrate at the Pater noster ("Prosternunt se super formas, detecto capite. ⟨674⟩"), yet the next note says "Prostrati **manent** ⟨783⟩". Cause: Kyrie and "Pater noster. Et ne nos." stand in one line.

**7. Both Offices, blessing at the end of Compline, every day. B, CONFIRMED.** "descéndat super **vos**" is shown to every priest or deacon (flag cs), "super **nos**" only to one who is neither (cl). n. 222: "Si Prælatus benedicit, dicat super vos, et si alius, dicat : super nos"; the site's own line beside it says the same ("Si sit alius, omisso super vos, dicat: super nos"). A priest who is Hebdomadarian but not Prelate says "super nos". Should be: "super nos" by default, "super vos" for the Prelate.

**9. 1909, responsories of Septuagesima and Lent (Terce, Sext, None: 24 Sunday Hours and 9 of 22-24 Mar; Compline "In pace").** When the double ℟. of part09a A5 is mended, the notes must change too: ⟨660⟩ "dum versus dicitur sedent" and "deinceps non sedent" away, in place of ⟨757⟩ ⟨663⟩. For both Offices a note on the singer is missing there: [cf] "Responsorium unus cantat, in medio chori, etiam in Duplicibus. ⟨661⟩". n. 660-661 "ab uno cantentur"; Completorium 1911 p. 51 [img]: "Ad Versum sedeat Chorus. Versus autem semper cantetur ab uno ..., etiam in festis Duplicibus et Totis Duplicibus."

**10. Both, Compline 27 Feb to 12 Mar 2027 (Media vita, 14 evenings).** Site: "Stant omnes detecto capite, et sic manent usque ad finem Horæ. ⟨655⟩" and nothing at "℣. Ne projícias". n. 656: "excepto etiam Versu Antiphonæ Media vita, qui cantatur ab uno in medio Chori, sedentibus Fratribus"; Completorium 1911 p. 55 [img] "Choro sedente". Add before the ℣. [c]: "Versum cantat unus in medio chori, sedentibus Fratribus. ⟨656⟩". B, CONFIRMED.

**11. Matins: the readers and the Triduum. B, CONFIRMED.**
(a) 25-27 Mar 2027, both Offices: "Lectiones singulas singuli Fratres legunt, incipiendo a junioribus ... ⟨867⟩". n. 867b: "Ad Lamentationes, Triduo ante Pascha, notetur primo qui facit Officium, deinde alii duo ex antiquioribus Patribus."
(b) 1 Nov 2027 (2026 past), both: the same note; n. 867b: "in Festo Omnium Sanctorum ad primam Lectionem scribatur qui facit Officium; ad cæteras vero usque ad octavam inclusive notentur Fratres a majoribus ad minores ...; et ad ultimam idem qui ad primam." The opposite order.
(c) 1954, 25-27 Mar 2027, nocturns II and III (6 places): "ad Et ne nos surgunt ⟨665⟩". The day's own rubric (row 6): "non pronuntietur Et ne nos, sed facto signo a Prælato ...; et hoc etiam fiat ante quartam et septimam Lectionem". Should be: "... detecto capite; facto signo a Prælato surgunt."
(d) C: on days of three lessons (1954 130, 1909 82) "septimam Diaconus" does not fit; n. 869 has the rule.

**12. 1909, the Martyrology at Prime. B.**
(a) **24 Dec 2026** and 2027 (10.5): "Prosternant se fratres, et facto signo a Prælato, surgant." is shown only with Full rubrics (flag f), without a number; the 1954 Office shows it in choir always, with ⟨1347⟩ and with the lines on standing and sitting. n. 792: "Venia ... facienda est ab omnibus Fratribus ... in Vigilia Nativitatis Domini postquam dictum fuerit ...: Jesus Christus.... factus Homo". CONFIRMED.
(b) The Annunciation (kept 5 Apr 2027): the 1909 page announces it on 24 March ("Festum totum Duplex"), not on 4 April, and has no venia on either day. 1954 announces it on 4 April with "Omnes prosternunt se ... ⟨792⟩". n. 792-293. The missing venia CONFIRMED; the day SUSPECTED (the front rubrics of the Martyrology of 1890 would settle it).

**14. 1909, Preces of Compline (2027-01-02, 01-04, and all days to be added by rub09).** "et secreto Pater noster" and "Secreto dicatur: Credo in Deum" are [f] only (12.4, 12.9); in the Basic view the page goes from Kyrie to "Et ne nos", and the bow ⟨672⟩ is missing. Prime has the plain lines. B, CONFIRMED.

**15. 1909, 2,108 places: an old English note in the Latin column.** End of Lauds, Terce, Sext, None (421 days) and Vespers (424): "In choir (Cæremoniale n. 669, p. 190): the Prelate or the Hebdomadarian says Fidélium gravely ...", beside the new Latin notes that say the same. Cause: posture.py line 53 removes "⟦cf⟧<n>In choir (Cæremoniale", but these lines are ⟦ncf⟧. C, CONFIRMED.

**19. The tunes (with notes on). B, CONFIRMED by data and code; both Offices.**
(a) Benedicámus Dómino at Lauds and Vespers: the ferial tone (7994) on every day that is not a Sunday, **Christmas and Epiphany included** (1954 753 of 852, 1909 802 of 852 Lauds and Vespers), and the lesser Sunday tone on all Sundays. n. 734: "cantetur secundum differentias tonorum diversis diebus attributas". Cause: js/office.js makeToneCtx looks for "I. classis" as in the calendar of 1960; the titles now read "~ Totum Duplex I classis" or "~ Duplex", so the rank is always 4.
(b) The hymns of Prime, Terce, Sext, None have one tune each (4869, 4718, 7033, 4753) all the year: the tune of the ferias (Antiphonarium 1933 pp. 143, 148 [img] "In Feriis extra Tempus Paschale"). n. 717-722: on Sundays of Advent and Lent the tune of Lauds, at Christmas, Passiontide and Easter that of Vespers, on feasts that of the feast or its Common. The Antiphonary of 1933 pp. 14-15 [img] prints the same rule for the later Office. Right only on ferias (1954 29 days, 1909 5).
(c) The hymns of the Commons also have one tune per text: 26-29 Dec "Deus tuórum mílitum", "Exsúltet cælum", "Martyr Dei" etc. in the tune of the Common; n. 720: "A Nativitate Domini usque ad Octavam Epiphaniæ inclusive, omnes prædicti Hymni communes ejusdem metri cantantur ad omnes Horas sub tono de Tempore"; the same in Paschaltide, n. 721.

**20. Both, end of Compline:** the bow ⟨669b⟩ has the flag n, the "Pater noster, et Credo" under it has not; with "another Hour follows" the bow disappears and the Pater stays. n. 223: Fidelium and Pater are said there "etiamsi sequatur Matutinum". Flag c. C.

**17. The invitatory note ⟨650⟩** (every day, both): Vigils and days within simple octaves (the versicularian) and simple octave days (two) are not named; n. 648-649 (two and two sing the verses, and bow to each other after "Quóniam ipsíus est" and Glória Patri) are not said. Proposed: "In Duplicibus et supra quatuor Fratres Invitatorium inchoant, in medio chori, et bini versus psalmi alternatim dicunt; in Dominicis, in diebus Octavis et infra Octavas solemnes duo; in Feriis, Vigiliis, festis trium Lectionum et infra Octavas simplices Versicularius. ⟨650⟩" For the Simplex feast (= Semiduplex of 1924) the book gives no number: a question, or say nothing. C.

## C. Notes that are missing

**5. The note exists, but the program does not find its place. B, CONFIRMED (dates.txt).**
| what | where | how many | why |
|---|---|---|---|
| ⟨654⟩ and ⟨770⟩ (kneel at Te ergo) at the Te Deum | 1954 **21, 22, 23 Dec 2026**, 21, 22 Dec 2027 | 5 | heading "Canticum Te Deum" |
| ⟨665c⟩ blessing, stand at the Gospel of the Pretiosa | 1954 Prime, heading "Evangelium"; next 31 Dec, 2, 3 Jan | 329 days | wants "Lectio" |
| ⟨665c⟩ stand at the Gospel of Matins | 1954 17, 1909 20 days; next 1909 11 Jan | 37 | "Lectio" without accent, or no title |
| ⟨757⟩ ⟨663⟩ None, "Magna est glória ejus" | 1954 24, 1909 27 days; next **26, 29 Dec**, 1909 2 Jan | 51 | ℣. "Glóriam et magnum" taken for Glória Patri (`(?!Glória)`) |
| ⟨664⟩ "℣. Glória et honóre coronásti" | 1954 15, 1909 21 places; next 26, 29 Dec, 1909 2 Jan | 36 | the same |
| ⟨664⟩ "℣. Adjutórium nostrum" at Lauds | 1954 3 Jan, 1909 15 Jan | 2 | left out by the same rule |
| ⟨757⟩ ⟨663⟩ Terce, Sext, None | 1909 | 31 days | ℟. in the row of the chapter |
| ⟨668⟩ Benedicámus at Prime | 1909 | 418 days | stands in the row "Oratio" |
| ⟨669⟩ Fidélium at Prime | both | 417, 423 | after the Pretiosa |
| ⟨757⟩ Glória Patri of the Pretiosa | both | 417, 424 | none written |
| ⟨758⟩ bow at the blessing before the Rule or the Constitutions; head covered while they are read (n. 743) | 1954 58, 1909 15 days; next 4 Jan | 73 | only "Ad lectionem sedent" |

**8. Kneeling and bowing at certain words. B, CONFIRMED.**
- "Quos Sánguine mercátus es" (Christe, qui lux): kneel. n. 770 "Item ad verba ... et ad illa: Quos sanguine mercatus es"; Completorium 1911 p. 53 [img] "Ad sequentem Versum genuflectatur". Both, Compline 13 Feb-24 Mar 2027, 40 evenings. Add to the list in posture.py line 130.
- "Sub tuum præsídium": kneel for the whole antiphon. n. 771 "Similiter ad totam Antiphonam: Sub tuum"; Completorium 1911 p. 20 [img] "Hic genuflectitur. Antiphona. Sub tuum". Lauds, Memoria of our Lady: 1954 16, 1909 22 Sundays (next 24 Jan); Compline: 1954 14-22 Aug, 14-15 Sept, 1909 9-10 Dec. [c] "Ad totam antiphonam Sub tuum genua flectunt. ⟨771⟩"
- "Sit nomen Dómini benedíctum" (Ps 112) and "Sanctum et terríbile nomen ejus" (Ps 110): the note ⟨749⟩ stands only where the antiphon has the same words. Missing at Ps 112 on 174 Vespers of 1954 and 359 of 1909; at Ps 110 always (83, 68). Cause: posture.py line 148 looks for the words in the page, but the psalm is only a reference (§...). Next: every Vespers from 21 Dec (Ps 112) and 25 Dec (Ps 110).
- 1954 Lauds, Ps 148 (197 days, next 21 Dec): "Ad hunc psalmum stant omnes. ⟨652⟩" missing; the program does it for 1909 only (line 149). n. 652: "usque ad Ps. Laudate Dominum de Cœlis cum duobus sequentibus, ad quos manemus erecti". SUSPECTED for Ps 149 and 150 on Saturdays (33 days), where they are first and last.

**3. Both, Pretiosa: the obits of the Masters of the Order and the four Anniversaries. B, CONFIRMED [img].**
Each Breviary prints its own list: 1909 vol. 1 pp. xxxiv-xxxvj (pdf 38-40), 66 days; 1924 pp. 217*-220* (pdf 2115-2118), 67 days (17 Dec, Fr. Cormier, is new). The site has nothing. n. 298: "Si vero illo die mensis qui pronuntiatus est in Martyrologio, aliquis Magister Ordinis obierit ..., dicitur: Obitus Venerabilis Fratris N. Magistri Ordinis", before "Item Commemorátio Fratrum"; then n. 300 Ps. De profúndis, "A porta ínferi", prayer. In choir only ("præsente Conventu").
As the Martyrology is that of the morrow, the next are: **Prime of 22 Dec** (23 Dec, "Pii Joséphi Gaddi Foroliviénsis, Sexagesimiséxti Magístri Ordinis"), **7 Jan 2027** (8 Jan, Larróca), 17 Jan.

**16. Notes the site has nowhere (both Offices). C, but the reader's bow and the names are of every day.** Mostly [cf].
| n. | line | proposed Latin |
|---|---|---|
| 639-640 | head of each Hour | Hora incipit in ea parte chori in qua pendet tabella; in Duplicibus et supra Vesperæ, Matutinæ et Laudes in parte dextra. |
| 646 | ℣. before Lauds | Versiculum præmittit Hebdomadarius, absque signo crucis. |
| 654 | hymn of Prime, Terce, Sext, None, Compline; Nunc dimittis | Unus inchoat; et dicitur alternatim. |
| 659 | the ninth or third ℟. begun again (28 Dec; Sundays of Advent and from Septuagesima) | [c] Dum responsorium reincipitur, stant donec totum fuerit percantatum. |
| 664 | ℣. of Prime, Terce, Sext, None | as at Lauds ("et post ℟℟. Horarum") |
| 672-674 | ℣. Carnis at Compline, ℣. Dignáre at Prime, Et ne nos at the others | Hebdomadarius solus erectus, versus ad altare, dicit versus et orationem. |
| 742 | first antiphon, lesson j | Qui legunt vel inchoant aliquid, detecto capite id faciunt. |
| 748 | first Glória Patri, flag a | Qui solus recitat, ad Glória Patri caput inclinat. ("sive cum Fratres recitant privatim divinum Officium": the one bearing ordered outside choir) |
| 748 | same place, [cf] | Quoties nomen Jesu, Maríæ vel Domínici pronuntiatur, caput inclinant. |
| 750 | same | Qui inchoat vel dicit, caput inclinat; Hebdomadarius etiam ad Dóminum nostrum Jesum Christum. |
| 751 | Invitatorium | Accedentes ad medium chori, vel recedentes, caput inclinant versus crucem altaris. |
| 752, 760 | Salve Regína after Compline | [c] Ad nomina Jesu et Maríæ inclinant usque ad genua; ad aspersionem aquæ benedictæ caput inclinant. |
| 766 | lesson j of Matins | Lector, finita lectione, profunde inclinat, inter pulpitum et gradus presbyterii. (now only on 2 Nov) |
| 784 | same, days of prostrations (1954 29, 1909 5) | Lector, finita lectione, prosternit se. |
| 797 | first psalm | Qui ad Glória Patri primi psalmi non adfuerit, veniam facit. |
| 871 | Martyrologium | Calendas legit unus novitiorum, vel alius. |

**18. 1909, Litany and discipline after Compline** (the five evenings of rub09: 9 Feb, 21-23 Mar, 14 May 2027). When the text is added: "Genuflexi, vel, si in Completorio factæ fuerunt prostrationes, prostrati usque ad ultimam Orationem inclusive. ⟨675⟩"; "Caput discooperiunt usque ad Sancta María, et ab Agnus Dei usque ad finem. ⟨678⟩". On 14 May (eve of the Vigil of Pentecost) only the psalm, Preces and prayers, no discipline (n. 328, 330). In the Office of 1924 all this is abolished (§ XXXIX n. 2).

## Where the Cæremoniale and the Breviary of 1924 differ (the Breviary wins; the site follows it)
Psalms and antiphons of all Hours (nn. 181-182, 228-235, 288-290, 301-303, 311); Memoriae (149-169); Scripture on feasts (255-257); Quicúmque (303); the Rule in place of the Constitutions (297); Preces with a Memoria of a Duplex or Semiduplex (323-324); Litany, discipline, Gradual Psalms and Little Office no longer said (316-334, 675-682). The Breviary of 1909 agrees with the book of 1869 almost word for word; it keeps Glória Patri in the responsories of Duplex feasts in Passiontide (§ XV, against n. 186).

## Checked and right
All days, both Offices, by script: ⟨642⟩ ⟨642b⟩ ⟨643⟩ ⟨644⟩ ⟨645⟩ ⟨646⟩ ⟨647⟩ ⟨651⟩ ⟨652⟩ ⟨655⟩ ⟨656⟩ ⟨667b⟩ ⟨669b⟩ ⟨743⟩ ⟨758⟩ ⟨764⟩ ⟨771⟩ on their lines (except as above), none in the Triduum or on 2 Nov where the book excludes them; Benedícite in all 194 and 416 Lauds; Ps 116 everywhere; Veni Creátor, Tantum ergo, O Crux ave, Ave maris stella, Adsúmus on every day they are said; None without prostration on Saturdays and eves of feasts outside Lent; Vespers with the O antiphons without prostrations. The English of the notes is one per Latin line and right in sense.

## Not checked
54 paragraphs that only choose words (strophes, versicles, lessons, Little Office): "not-checked" in the ledger; the rubric checkers have them. How the notes look on the screen. The six old days of 1954. 2 Nov belongs to another part; in passing: the 1909 page of 2 Nov lacks the sign of the cross of ⟨1686⟩, ⟨1977⟩ ⟨1978⟩ and the antiphon notes ⟨1685⟩ that 1954 has.
