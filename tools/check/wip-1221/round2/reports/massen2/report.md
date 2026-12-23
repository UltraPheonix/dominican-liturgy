# Mass: the exact English of the prayers (massen2)
Worktree /tmp/wt-mass, on v646 (b883d394). Local commits only.

## Delivery 1: ready (commit 30610a1c). Table: d1.tsv (214 rows)
- All 199 rows listed ("word lost or milder" 54, "collect corrected for the Office" 145) are settled: 183 changed, 16 left as they are.
  Left: 8 Psalm verses and 5 readings are the Douay word for word; the two Good Friday prayers for the Jews were done before (v643 or earlier); S0417b/or already has the words of the Office.
- 193 orations changed (170 Latin texts; every place with the same Latin has the same English), 6 Holy Week texts (with their .src), 7 readings.
- Where the Office has the same Latin the Mass now has the words of the Office (compared by script: 157 places). Kept from the Mass: capitals and spelling of the Missal (martyr, Savior), You, and the names Raymond, Lawrence, Sylvester.
- Source "dc" = "After the St Dominic Missal (1959), corrected to the Latin" (js/app.js; the credits page of js/booklet.js and js/hwset.js says it too). A prayer that was "AI" stays "AI".
- Found besides, and mended in js/app.js: at a commemoration the English ending was cut in the wrong place: live it reads "...: through; our Lord Jesus Christ, Your Son" and, when another prayer follows, "...: through." (nearly every prayer that ends "through our Lord"). Also the full stop before "Per Dominum" of a Secret was lost there.
- Quad2f Gospel and Adv3w first lesson: the opening words of the Missal had no English.
- Recorded in tools/audit/fixes/zz_en_exact_d1.json (apply_fixes.py puts them back after a rebuild).
- Checks: only the planned places differ (files parsed before and after); node --check; four Masses at 390 and 1300 px: S0128, S0810, S0120 (sung), Quad4f: right text, label, no overflow, no error.
- Files to publish: data/orations.js, data/memoriae.js, data/holyweek_text.js, data/readings33.js, data/r33/{adv,c,lent,s01,s08,s11}.js, js/app.js, js/booklet.js, js/hwset.js, tools/hw39/{Quad6,Quad6_proc,Quad6f_d,Quad6m,Quad6s_font,Quad6t}.src, tools/audit/fixes/zz_en_exact_d1.json
- For the lead: the Office itself has two English wordings for the same Latin in some collects: office_two_wordings.tsv.

Delivery 1 is live (v647, with two corrections of the lead). Deliveries 2 and 3 are rebased on v647.

## Delivery 2: ready (commit 696a731e). Table: d2.tsv (564 rows)
- The listed loose prayers and the endings that did not fit: 537 places (orations.js 460, memoriae.js 77) and 27 texts of the 1939 Holy Week.
- Holy Week: 15 prayers now have the words of the Mass of the day; of the others these said something else than the Latin: Blessing of palms ("palm branch" for a branch of olive), Exsultet ("rule, govern ... with constant protection" and "original sin" are not in the Dominican Latin; the ending), three places of the blessing of the font, the prayer before it, "servitude" at the Vigil and at the Washing of feet.
- Browser: Quad6w and Quad6 (page of Holy Week), Pasc0, S0624, S1222, at 390 and 1300 px: right text, right label, no overflow, no error.

## Delivery 3: ready (commit cb426c8a). Table: d3.tsv (466 rows)
- The rest: 419 places (orations.js 355, memoriae.js 64), 35 of the 135 Orationes ad diversa (data/addiv.js), Our Lady on Saturday in Advent and after Christmas (constants in js/app.js), "A cunctis" in Holy Week.
- js/app.js: at a sung Mass the English of the Secret now stops where the Latin stops ("forever and ever" stood there though "per omnia" is sung before the Preface).
- Read besides: the last clause of every prayer against the Latin (1,062 different ones; 7 texts mended), the 135 Orationes ad diversa (all), the 21 prayers of the 1959 Holy Week in data/holyweek.js (faithful; nothing changed).
- Browser: Dec25_1, S1102, C79s in Advent, S0825 sung, Pent21 sung, Pent6, at 390 and 1300 px: right.

## State of the whole after deliveries 1-3 (by script)
- One Latin text = one English in the Mass, but for 8 pairs that differ in a small word only (loose the bands / bonds; offering / oblation).
- No empty English, no Latin in the English, no thou-style, no wrong ending, no wrong name of a saint found.
- With the Office: 354 Latin texts have the same words, 136 differ: office_to_follow.tsv (id, places, Latin, Mass, Office, the words that differ). 73 of them are places where the Mass was corrected and the Office still has the old words or a name in another spelling.
- "our service" (servitus) in the Hanc igitur of the Canon is left: the Ordinary was not in the orders.
