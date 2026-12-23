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

Delivery 1 is live (v647, with two corrections of the lead). Deliveries 2, 3 and 4 are three local commits on top of origin/main c6993e0f in /tmp/wt-mass (HEAD f0b918d6).

## Delivery 2: ready (commit 71195e22). Table: d2.tsv (564 rows)
- The listed loose prayers and the endings that did not fit: 537 places (orations.js 460, memoriae.js 77) and 27 texts of the 1939 Holy Week.
- Holy Week: 15 prayers now have the words of the Mass of the day; of the others these said something else than the Latin: Blessing of palms ("palm branch" for a branch of olive), Exsultet ("rule, govern ... with constant protection" and "original sin" are not in the Dominican Latin; the ending), three places of the blessing of the font, the prayer before it, "servitude" at the Vigil and at the Washing of feet.
- Browser: Quad6w and Quad6 (page of Holy Week), Pasc0, S0624, S1222, at 390 and 1300 px: right text, right label, no overflow, no error.

## Delivery 3: ready (commit bced98cd). Table: d3.tsv (466 rows)
- The rest: 419 places (orations.js 355, memoriae.js 64), 35 of the 135 Orationes ad diversa (data/addiv.js), Our Lady on Saturday in Advent and after Christmas (constants in js/app.js), "A cunctis" in Holy Week.
- js/app.js: at a sung Mass the English of the Secret now stops where the Latin stops ("forever and ever" stood there though "per omnia" is sung before the Preface).
- Read besides: the last clause of every prayer against the Latin (1,062 different ones; 7 texts mended), the 135 Orationes ad diversa (all), the 21 prayers of the 1959 Holy Week in data/holyweek.js (faithful; nothing changed).
- Browser: Dec25_1, S1102, C79s in Advent, S0825 sung, Pent21 sung, Pent6, at 390 and 1300 px: right.

## Delivery 4: ready (commit f0b918d6). Table: d4.tsv (258 rows, 185 different readings)
The readings. Every reading was laid beside its Latin clause by clause by script; every opening and every end was read by eye. Rule: Joseph's ruling of 27 November, the English follows the Missal's Latin; the words are the Douay's.
- Lost verses given back: C64s (Hebrews 5:6-11), C62s (1 Cor 11:28-29), S0430 (Matthew 13:34-35), C82s (the Canticle), 5af (the end), "O Lord our God" and the like at some ends.
- Verses that are not in the Missal taken out: Epi, S0211, Pasc0w, EmbWedSept, C35s (12 Masses), C85s, 7a, Adv1 and others (34 rows).
- Openings as the Missal has them (142 rows): "When Jesus was come down" for "When he was come down", no "therefore" or "then" where the Latin has none.
- Misprints: "Lazareth evil things", "is not breed", "Stait", "sad desire", "when be balanced" and others.
- Latin mended: Pasc0h (half of the lesson stood twice), S0131 ("At res" for "Fratres"), S0908 (last two words lost), Pent0s (a double full stop).
- Two readings (Pent5/0, 5af/0) have words the Douay does not have ("in prayer"; "For I am merciful, the Lord thy God"): marked "AI translation".
- One verse (Hebrews 5:11, one line) and Canticle 2:1-2; 4:11-13 were set together by me: the first from memory of the Douay, the others from the Office's Douay but for "honey and milk are under thy tongue" and the order of 4:12. Please compare with a printed Douay.
- js/app.js: the prayers of the votive Mass of the Cross in Paschal time showed the source line of the other form; mended and seen in the browser (30 April and 16 July 2027).
- Browser: C64s, Pasc0h, C82s, Quad4h sung, Epi at 390 and 1300 px: right, no overflow.

## State of the whole after deliveries 1-4 (by script)
- One Latin text = one English in the Mass, but for 8 pairs that differ in a small word only (loose the bands / bonds; offering / oblation).
- No empty English, no Latin in the English, no thou-style, no wrong ending, no wrong name of a saint found.
- With the Office: 354 Latin texts have the same words, 136 differ: office_to_follow.tsv (id, places, Latin, Mass, Office, the words that differ). 73 of them are places where the Mass was corrected and the Office still has the old words or a name in another spelling.
- "our service" (servitus) in the Hanc igitur of the Canon is left: the Ordinary was not in the orders.

## Not checked
- The booklets in the browser (they read the same data); tools/check/mass_sweep.py was not run.
- The readings against a printed Douay (there is none on this computer): only against the Latin, and against each other. The four readings S0204/1, S1104/1, S1206/1, S1019/1 and those of S0501 and S0531 are the Missal of 1959 on purpose (earlier check C2): left.
- The Latin of the prayers against the printed Missal.
- The Ordinary of the Mass and the chants: not in the orders.

## Files to publish
data/orations.js, data/memoriae.js, data/holyweek_text.js, data/addiv.js, data/readings33.js, data/r33/*.js (all 19), js/app.js, tools/hw39/{Quad6,Quad6f,Quad6h,Quad6h_mand,Quad6m,Quad6s,Quad6s_font,Quad6t,Quad6w,lent_or}.src, tools/audit/fixes/zz_en_exact_{d2,d3,d4}.json. data/hashes.json and sw.js are the publisher's to renew.

## Questions
- 63 texts have a different but equally exact English in the Mass and in the Office (office_to_follow.tsv, "as before"): should they be made the same?
- "servitus" is now servitude everywhere but in the Hanc igitur ("this oblation of our service"), which is in the Ordinary.
