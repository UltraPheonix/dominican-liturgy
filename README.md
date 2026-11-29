# Propria Missae O.P.

The sung propers of the **Dominican Rite Mass**, drawn in square notation for any day of the year, from the
*Graduale juxta ritum Sacri Ordinis Praedicatorum* (1950). It is a Dominican version of the Propers tool of
[bbloomf/jgabc](https://github.com/bbloomf/jgabc).

- Pick a date (or *Today* / *Next Sunday*) to get that day's Temporale Mass and the feasts of the Dominican calendar.
- Or pick any Mass: Proper of the Time, Proper of the Saints, Dominican Blesseds, Commons, votive Masses and the Requiem.
- Swap any chant for another from the Graduale, edit its GABC live, add chants, and share the result as a link.
- *Print / PDF* gives an A4 choir sheet.

## Run it

It is a static site with no build step and no server code.

```sh
python3 -m http.server 8000     # then open http://localhost:8000
```

**GitHub Pages:** Settings → Pages → *Deploy from a branch* → `main` / root. The site appears at
`https://<user>.github.io/<repo>/`.

## Layout

| Path | What it is |
|---|---|
| `index.html`, `style.css`, `js/app.js` | The page: Mass selection, date lookup, chant rendering, editing, print |
| `js/exsurge.min.js` | The chant engraver used by jgabc |
| `data/masses.js` | Every Mass and the GregoBase IDs of its chants (generated) |
| `gabc/<id>.gabc` | The 975 chants of the Graduale O.P., from [GregoBase source 14](https://gregobase.selapa.net/source.php?id=14) |
| `tools/` | The scripts that build `data/masses.js`, with their sources |

## How the data was built (`tools/`)

```sh
cd tools && sh build.sh
```

1. `build_temporale.py` groups the Graduale's chants into Masses (each Introit starts one) and aligns them with
   jgabc's Roman Temporale by Introit. Days where the Dominican Mass differs are listed by hand in `MANUAL`.
2. `parse_calendar.py` reads the *Calendarium O.P. reformatum* (1960): date, feast and rank.
3. `align_sanct.py` matches the proper Masses of the Sanctorale to dates in the *Missale O.P.* (1939, OCR text).
4. `build_masses.py` assembles each Mass:
   - For a Common, it takes the Missal's *Officium …, ut in Communi* reference.
   - Failing that, it chooses a Common from the saint's title.
   - It finds chants the Graduale only refers back to by their incipit.

Each Mass records how its chants were found (`conf`), and the site shows this as a badge.

**Corrections:** fix the rule or add a line to `MANUAL` / `GUESS`, run `build.sh`, and commit `data/masses.js`.

### Known gaps

- 17 saints' Masses still take their chants from a Common chosen from the saint's title, marked *Common: check Ordo*
  (S0519, S0614, S0920, S1206, S0110b, S0401b, S0417b, S0508b, S0516b, S0521b, S0704b, S0708b, S0718b, S0906b, S0907b,
  S1006b, S1209b). Their readings and prayers have been checked against the Missale O.P. 1939.
- Proper chants a saint shares with a neighbouring feast appear under *Other chants printed on these pages*, not
  in the Mass itself.
- The Holy Week chants (Palm Sunday to Holy Saturday) are on the site but not yet checked against the Graduale O.P. 1928.
- The order of the day is computed (js/mrank.js, from the Missal 1939 and the Ordo O.P. 1944), and the 2nd and 3rd prayers
  match the Ordo 1944 on every day it spells out. Still being compared with the Ordo: the Gloria and Credo, the Preface,
  the colour and the Kyriale; the day of the weekly Requiem in a few weeks.
- Rubrics printed inside a reading ("Hic genuflectitur") are not yet all marked; the English of some prayers is still
  being checked against the St Dominic Missal (1959).

## The 1960 calendar

The site opens in the **1960** calendar (Options → Calendar → 1939 switches back; Joseph, 29 Nov 2026): the Order's calendar reformed after the code of rubrics of 1960
(`js/mrank60.js`, `data/kalendar60.js`; link parameters `cal=1960`, `prov=`, `pr=`). The Kalendarium and the yearly Ordos
(media.churchmusicassociation.org/dominican, C11 and C18–C27) are read by `tools/cal60/` (parse.py → kal60.py → keys60.py →
build_js.py); the rules are the Rubricae generales of the Missale O.P. 1965 (`tools/cal60/m65_rubricae_ocr.txt`), cited
"R. n". In the years with a printed Ordo the Ordo decides the Office and the Memoriae; where the Ordos and the rubrics disagree
with no clear answer the page offers a switch under the date. Test: `node tools/cal60/test60.js [year]` (against the Ordos).
A province adds its Blesseds (the Ordo's Elencus Beatorum) or, for the four US provinces (Holy Name, St Joseph, St Albert, St
Martin de Porres), the calendar of the United States (the Ordo's bracketed "S.F.A.S." feasts), the province's own feasts and a diocese (the Ordo's
Festivitates particulares: patrons, dedications, the bishop's installation). Under one conclusion with the Collect (R. 406-412):
the prayer for the Pope (anniversary of Leo XIV's inauguration, 18 May), for the Bishop, and Pro Fidei propagatione on the
penultimate Sunday of October; on IV class days the priest may add one prayer of his choice (R. 423). Holy Week stays in the
1939 rite. Not yet on the site: the Masses "Dominica I post Epiphaniam" and "Dominica I post Pentecosten" (ferias after the
Holy Family and after Trinity), the Common of Our Lady and the Common nec virginis nec martyris (M39 pp. 1*, 36*).

## Credits and licence

- The code is released into the public domain (see `LICENSE`), as jgabc is.
- exsurge © Fr. Matthew Spencer, MIT licence.
- Chants transcribed for GregoBase by the volunteers named in each file.
- Source books: [Dominican Liturgy](https://dominican-liturgy.blogspot.com/).
