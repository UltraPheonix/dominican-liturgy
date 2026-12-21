# Other Sacraments + Rites, step 1: saved unfinished, 21 Dec 2026
NOT live, NOT pushed, NOT fully checked. Work in /tmp/wt-rites (one local commit). Server on 8796 stopped.

## Built
- rites.html + js/rites.js; data/rites/{penance,anointing,psalms}.json, built by `python3 tools/rites/build.py` from tools/rites/{penance,anointing}.py, psalms1930_la.txt, psalms1913_fix.json (and tools/ashes psalms). `build.py tokens` and `build.py diff` print the lists below.
- Page: list of rites; one rite; Latin / Both / English; edition switch; friar / sister; one / several; name; cases as switches (priest or not, all six anointings or one, Communion now or not, blessing at the hour of death; penitent cleric / layman / woman; general absolution of friars / lay brothers / sisters); short or full rubrics; page of the book at each change; notes; source at the foot.
- Menu: js/ui.js NAV "Sacraments + Rites"; on a phone a SIXTH tab "Rites" (shell.css). Joseph has not seen or approved six tabs. Search rows in js/shell.js; files added to SHELL in sw.js.
- Editions: Anointing = Processionarium 1913 (pp. 166-174, with 162-166 and 6-13) and 1930 (pp. 162-170, with 158-161 and 6-13). Penance = Breviary 1909 vol. 1 pp. 211*-213* plus Formularium 1913 pp. 67-74, 121, 131; and Breviary 1924 pp. 180*-181*.
- unctio_1949.pdf is the Processionarium of 1913 (same scan); not used as an edition. absolutio_1949.pdf: one typed page, PDF made in 2008, no imprint; I compared it by eye only, not by a word-for-word script: same words as form I, with i for j. Not used.

## Latin: read twice on the page image (second time beside the text of the finished page or its data file)
- Anointing 1913: pp. 162-174 as far as used, and the psalms pp. 6-13. Anointing 1930: pp. 158-170 as far as used, and the psalms pp. 6-13.
- Penance: Breviary 1909 pp. 211*-213*; Breviary 1924 pp. 180*-181*; Formularium pp. 67, 69, 72, 73, 121.
- All lines were also compared by script with a machine reading (words only, accents ignored): no difference of words left that is not a misreading by the machine.
## Latin: NOT read twice
- Formularium pp. 68, 70, 71, 74, 131: read once on the image, plus the machine comparison.
- Confiteor, Pater noster and Gloria Patri from the Breviaries (1909 pp. 1, 31; 1924 pp. 1, 30): read once.
- The last corrections (below) were made at the save and not looked at on the page.
## Not checked at all
- The English: made by AI, read by nobody else. One real error was found late (f. r. = feliciter regnantis, "happily reigning", not "of happy memory"; corrected), so there may be more.
- The feminine and plural forms: from the book where it prints them, otherwise from grammar; nobody has checked them, nor read the page with Sister or Several chosen.
- Browser: only screenshots at 360, 390 and 1300 px, one of them dark; no sideways scroll there and no script errors. Not tested: every switch, the name, tablet, dark on a computer, touch sizes by measure, keyboard, print, offline, and the six-tab bar on the other pages.

## Open words and places
- 1909 p. 211*, "piissimam" or "piíssimam" (form I): the scan at high zoom seems to have no accent; the data has "piíssimam". Look again (pdf 1517, right column).
- No word was unreadable.
- Printed faults set right, each with a note on the page unless marked: 1930 p. 165 ℣/℟ reversed; 1930 p. 168 ℟ before Dóminus vobíscum; 1913 p. 11 Ps 101:23 "pópulus" for "pópulos"; Formularium p. 70 no stop before Item; 1913 p. 6 Ps 6:5 comma for full stop (no note on the page); 1930 p. 13 "tentatíónem" (no note).
- Added by us: ℣ and ℟ where the book prints none (Pax huic dómui); accents on words printed in capitals; "Per Christum..." and "Et ne nos..." completed (dimmed); section titles.
- Neither Processional says whether the pardon and Confiteor are repeated when Communion follows; the page says so.

## What the books do not give
- No order of confession at all: nothing on what the penitent says, the accusation, the penance, the act of contrition. The Ceremonial (nn. 543, 567, 571) gives only stole, violet, cappa. The 1924 Breviary has no general absolutions.
- The rite is written for one friar; only the 1930 blessing at the hour of death has a rule for several.
## Left out on purpose, for decision
- Formularium pp. 120-122: the same sacramental forms in slightly other words and capitals (only p. 121, sudden death, is in). Formularium pp. 122-124, absolution from excommunication in the external forum: the book itself takes it from the Roman Ritual. The Tertiaries' absolutions and blessings.
- Cæremoniale 1869 nn. 1913-1923 (pp. 578-580, pdf = page + 27) on the anointing was read but not used; its form prints a cross, "Per istam unctionem, ✠ et suam", which neither Processional prints.

## Found on the live site (not touched)
- tools/ashes/psalms_la.txt (Ash Wednesday, data/ashes.js) lacks 14 accents of the 1913 book, a comma in Ps 6:2, and keeps "pópulus" in Ps 101:23. List: tools/rites/psalms1913_fix.json.

## The nuns' book
- The web search was NOT done. The Processionarium of 1930, p. 158, names the book: "Cæremoniale de Receptione ad habitum et Professione pro Monialibus et Sororibus ejusdem Ordinis". Year, library and link unknown. The Processionarium of 1913 has the veiling, p. 152 ff.

## Next
1. Finish the second reading (list above) and "piissimam". 2. A second reader for the English and for every token. 3. Test every switch, tablet, the other pages' menu. 4. Joseph: six tabs or not. 5. Search for the nuns' book. 6. Before going live: offline list and hashes, status page, TODO, what's new.
Tools: /tmp/qc/out/rites/{pg,fo,wz,witness,witness2,shot,dump}.py; page images in img/ (never to the repo).

## Every token (one friar | one sister | several friars | several sisters)
```
== penance
{absolútus|absolúta|absolúti|absolútæ}  1909:com, 1924:com
{N}  1909:jub, 1924:jub
== anointing
{istíus Infírmi|istíus Infírmæ|istórum Infirmórum|istárum Infirmárum}  1913:in, 1930:in
{ejus|ejus|eórum|eárum}  1913:in, 1913:mort, 1930:in, 1930:mort
{eo|ea|eis|eis}  1913:in, 1913:or, 1930:in, 1930:or
{ei|ei|eis|eis}  1913:in, 1913:mort, 1913:or, 1930:in, 1930:mort, 1930:or
{restitútus et sanátus|restitúta et sanáta|restitúti et sanáti|restitútæ et sanátæ}  1913:in, 1930:in
{reparétur|reparétur|reparéntur|reparéntur}  1913:in, 1930:in
{tui|tui|vestri|vestri}  1913:ven, 1930:ven
{tibi ómnia peccáta tua|tibi ómnia peccáta tua|vobis ómnia peccáta vestra|vobis ómnia peccáta vestra}  1913:ven, 1930:ven
{te|te|vos|vos}  1913:abs, 1913:mort, 1913:ven, 1930:abs, 1930:mort, 1930:ven
{tibi|tibi|vobis|vobis}  1913:mort, 1913:ven, 1930:mort, 1930:ven
{Salvum fac servum tuum|Salvam fac ancíllam tuam|Salvos fac servos tuos|Salvas fac ancíllas tuas}  1913:or, 1930:mort, 1930:or
{sperántem|sperántem|sperántes|sperántes}  1913:mort, 1913:or, 1930:mort, 1930:or
{eum|eam|eos|eas}  1913:mort, 1913:or, 1930:mort, 1930:or
{hunc fámulum tuum|hanc fámulam tuam|hos fámulos tuos|has fámulas tuas}  1913:or, 1930:or
{fámulum tuum|fámulam tuam|fámulos tuos|fámulas tuas}  1913:or, 1930:mort, 1930:or
{laborántem|laborántem|laborántes|laborántes}  1913:or, 1930:or
{ánimam réfove, quam|ánimam réfove, quam|ánimas réfove, quas|ánimas réfove, quas}  1913:or, 1930:or
{emendáta|emendáta|emendátæ|emendátæ}  1913:or, 1930:or
{séntiat|séntiat|séntiant|séntiant}  1913:or, 1930:or
{salvátam|salvátam|salvátas|salvátas}  1913:or, 1930:or
{Infírmum nostrum|Infírmam nostram|Infírmos nostros|Infírmas nostras}  1913:or, 1930:or
{adjútus|adjúta|adjúti|adjútæ}  1913:or, 1930:or
{incólumis|incólumis|incólumes|incólumes}  1913:or, 1930:or
{mereátur|mereátur|mereántur|mereántur}  1913:mort, 1913:or, 1930:mort, 1930:or
{fámulo tuo|fámulæ tuæ|fámulis tuis|famulábus tuis}  1913:or, 1930:or
{huic fámulo tuo|huic fámulæ tuæ|his fámulis tuis|his famulábus tuis}  1913:or, 1930:or
{benedícat|benedícat|benedícant|benedícant}  1913:or, 1930:or
{tuis|tuis|vestris|vestris}  1913:abs, 1930:abs
{egísti|egísti|egístis|egístis}  1913:abs, 1930:abs
{tuórum absolútum|tuórum absolútam|vestrórum absolútos|vestrórum absolútas}  1913:abs, 1930:abs
{Fámuli tui|Ancíllæ tuæ|Famulórum tuórum|Ancillárum tuárum}  1913:mort
{Salvum fac Servum tuum|Salvam fac Ancíllam tuam|Salvos fac Servos tuos|Salvas fac Ancíllas tuas}  1913:mort
{Fámulum tuum|Fámulam tuam|Fámulos tuos|Fámulas tuas}  1913:mort
{N}  1913:mort, 1930:mort
{quem|quam|quos|quas}  1913:mort, 1930:mort
{ejus ánima|ejus ánima|eórum ánimæ|eárum ánimæ}  1913:mort, 1930:mort
{invéniat|invéniat|invéniant|invéniant}  1913:mort, 1930:mort
{ablúta|ablúta|ablútæ|ablútæ}  1913:mort, 1930:mort
{tuam, et restítuat tibi|tuam, et restítuat tibi|vestram, et restítuat vobis|vestram, et restítuat vobis}  1913:mort, 1930:mort
{recepísti|recepísti|recepístis|recepístis}  1913:mort, 1930:mort
{fámuli tui|ancíllæ tuæ|famulórum tuórum|ancillárum tuárum}  1930:mort
```

## Differences 1913 / 1930 (Anointing)
```
ad | [('infirmum', 'Infirmum'), ('162.;', '158;')]
ad | [('Sacrista,', 'Sacrista')]
in | [('164;', '159;')]
in | [('me Dómine', 'me, Dómine,')]
in | [('Orémus.', 'Orémus')]
in | [('Presbyteros', 'Presbýteros'), ('quæsumus,', 'quǽsumus,'), ('sancti,', 'Sancti,')]
ven | [('*Amen.*,', '*Amen,*'), ('164.,', '160,')]
ven | [('*Confíteor.*', '*Confíteor,*'), ('164.', '160.')]
ven | [('*Confíteor.*;', '*Confíteor;*')]
ven | [('et', 'Et')]
ven | [('*Confíteor.*;', '*Confíteor;*'), ('*Misereátur.*', '*Misereátur,*'), ('*Confíteor.* etc.;', '*Confíteor,* etc.,'), ('vestri.*', 'vestri,*'), ('*Absolutiónem.*', '*Absolutiónem,*')]
ps | [('orátio.*', 'orátio,*'), ('furóre.*;', 'furóre;*'), ('6.,', '6,')]
ps | [('sancto.', 'Sancto.')]
un | [('dicens:', 'dicens'), ('unctiónem.*', 'unctiónem,*'), ('Sacerdos:', 'Sacerdos;')]
un | [('dicitur:', 'dicitur'), ('unctiónem.*', 'unctiónem,*')]
un | [('Unctionis.', 'Unctionis')]
un | [('oculos.', 'oculos')]
un | [('unctiónem', 'unctiónem,')]
un | [('aures.', 'aures')]
un | [('unctiónem', 'unctiónem,')]
un | [('nares.', 'nares')]
un | [('unctiónem', 'unctiónem,')]
un | [('os.', 'os')]
un | [('unctiónem', 'unctiónem,'), ('misericórdiam,', 'misericórdiam')]
un | [('manus.', 'manus')]
un | [('unctiónem', 'unctiónem,')]
un | [('pedes.', 'pedes')]
un | [('unctiónem', 'unctiónem,')]
or | [('nostras', 'nostras,')]
or | [('noster.*,', 'noster,*')]
or | [('ei Dómine', 'ei, Dómine,')]
or | [('Orémus.', 'Orémus')]
or | [('Quæsumus,', 'Quǽsumus,')]
or | [('Orémus.', 'Orémus')]
or | [('Réspice Dómine', 'Réspice, Dómine,')]
or | [('Orémus.', 'Orémus')]
or | [('Orémus.', 'Orémus')]
or | [('Orémus.', 'Orémus')]
or | [('præmia', 'prǽmia')]
or | [('Orémus.', 'Orémus')]
or | [('Orémus.', 'Orémus')]
abs | [('cælis;', 'cælis:'), ('quæcumque', 'quæcúmque'), ('sancti', 'Sancti'), ('sæcula', 'sǽcula')]
mort | [('Formula', 'Ritus Benedictionis Apostolicæ in articulo mortis')]
mort | ('1913: Benedictionis impertiendæ in articulo mortis constitutis, ab iis qui facultatem habent a Sede apostolica, præscripta a S', '1930: a Benedicto XIV præscripta')
mort | ('1913: Quæ formula (ex Brevi Apostolico *Quo univérsi.* Leonis Papæ XIII. sub die 7. Julii 1882.) retineri debet quoad omnes, e', '1930: Sacerdos Infirmi cubiculum ingressus dicat')
mort | ('1913: ', '1930: Pax huic dómui.')
mort | ('1913: ', '1930: Et ómnibus habitántibus in ea.')
mort | ('1913: ', '1930: Mox Infirmum et lectum ejus et cubiculum aspergat Aqua benedicta, dicens Ant.')
mort | ('1913: ', '1930: Aspérges me, Dómine, hyssópo, et mundábor: lavábis me, et super nivem dealbábor.')
mort | ('1913: ', '1930: Quod si ægrotus voluerit confiteri, audiat illum, et absolvat.')
mort | ('1913: ', '1930: Si confessionem non petat, excitet illum ad eliciendum actum contritionis; de hujus Benedictionis efficacia ac virtute, ')
mort | ('1913: ', '1930: Tum piis ipsum verbis consoletur, in spem erigens, fore ut ex divinæ munificentiæ largitate eam pœnarum remissionem, et ')
mort | ('1913: ', '1930: Quando hujusmodi Benedictio Apostolica pluribus simul Infirmis impertitur, omnia dicantur semel ut infra singulari tantu')
mort | ('1913: ', '1930: Postea dicat:')
mort | [('reminiscáris Dómine', 'reminiscáris, Dómine,'), ('Fámuli', 'fámuli')]
mort | [('Kyrie', 'Kýrie,'), ('Christe', 'Christe,'), ('Kyrie', 'Kýrie,')]
mort | [('Servum', 'servum')]
mort | [('Orémus.', 'Orémus')]
mort | [('credéntem', 'credéntem,'), ('sperántem,', 'sperántem:'), ('Fámulum', 'fámulum'), ('N', 'N,'), ('Fides', 'fides,'), ('Spes', 'spes'), ('et,', 'et'), ('Passiónem', 'passiónem'), ('Mortem,', 'mortem,'), ('indúlge,', 'indúlge:'), ('Júdicem', 'júdicem'), ('Sánguine', 'sánguine')]
mort | [('*Confíteor.*,', '*Confíteor,*')]
mort | [('Christus', 'Christus,'), ('recepísti;', 'recepísti:'), ('concédo:', 'concédo.'), ('Patris ✠,', 'Pa ✠ tris,'), ('sancti.', 'Sancti.')]
mort | [('Pater ✠,', 'Pa ✠ ter,'), ('sanctus.', 'Sanctus.')]
mort | [('', 'vero'), ('Benedictionem', 'benedictionem'), ('noster Jesus Christus.*,', 'noster,*')]
mort | [('Indulgéntiam', 'Ego, facultáte mihi ab Apostólica Sede tribúta, indulgéntiam'), ('', 'Pa'), ('Patris,', 'tris,'), ('sancti.', 'Sancti.')]
mort | ('1913: ', '1930: *Per sacrosáncta,* etc. ut supra.')
mort | ('1913: ', '1930: *Benedícat te,* etc. ut supra.')
mort | ('1913: ', '1930: In casu vero necessitatis sufficit dicere:')
mort | ('1913: ', '1930: Ego, facultáte mihi ab Apostólica Sede tribúta, Indulgéntiam plenáriam et remissiónem ómnium peccatórum tibi concédo, et')
fin | [('Orémus.', 'Orémus')]
fin | [('Crux,', 'Crux')]
com | [('prædicta', 'prædicta,'), ('164.', '160')]
com | [('*Credo.*,', '*Credo,*')]
com | [('Orémus.', 'Orémus')]
obit | [('*Subveníte.*,', '*Subveníte,*'), ('182.', '180.')]
```

## Commit
6896d3e3a15b325eef1a955d27a58e6775bc8434 in /tmp/wt-rites, on a detached HEAD (no branch holds it: name one before the worktree is removed). Not pushed.
