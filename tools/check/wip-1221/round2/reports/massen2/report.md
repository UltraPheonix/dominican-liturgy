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
