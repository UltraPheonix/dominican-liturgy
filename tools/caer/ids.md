# Caeremoniale O.P. 1869: anchors on caeremoniale.html (FIXED, 3 Dec 2026; page of its own since 5 Dec 2026)

Since 5 Dec 2026 the Cæremoniale has its own page, caeremoniale.html (tools/rubrics/build_rubrics.py writes both pages).
The ids did not change. An old link `rubrics.html#caer-...` still works: the page sends it on to `caeremoniale.html#caer-...`.

Book: *Caeremoniale juxta ritum S. Ordinis Praedicatorum* (Mechlin, 1869; Jandel). Its paragraphs carry ONE running number
through the whole book (1 ... ~2000), so the anchor is simply the number:

| What | Anchor | Example |
|---|---|---|
| paragraph n | `caeremoniale.html#caer-<n>` | `caeremoniale.html#caer-1281` |
| a further paragraph printed under the same number | `#caer-<n>b`, `#caer-<n>c` | `#caer-1282b` |
| footnote (k) of n | `#caer-<n>-n<k>` | `#caer-1275-n1` (k = the note's order under that paragraph; the book restarts (1) on each page) |
| a section (§) | `#caer-p<pars>-c<caput>-a<art>-s<§>` | `#caer-p3-c2-a4-s2` (Missa major, from the beginning to the Gospel) |
| an Article | `#caer-p<pars>-c<caput>-a<art>` | `#caer-p3-c2-a4` |
| the book (its contents) | `caeremoniale.html` (or `#caer`) | |

Citation text on the site: **"Caer. O.P. 1869, n. 1281, p. 372"** (pages: "pp. 369-370" when the paragraph runs over a page),
linked to `caeremoniale.html#caer-1281`. data/rubtext.js also gets each paragraph's English under the same id (caer-1281), like the
Missal's rubrics, so the Mass page can show it.

Numbers -> pages: see tools/caer/toc.md (start number of every section) and tools/handoff/state/caer.md (what is on the page now).
Only paragraphs listed as done in the state file exist on the page; do not cite others yet (or cite without the link).

Useful for the friars rubrics (once done; see state file): choir at the conventual Mass Pars II c.2 a.2 (pp. 195-202);
inclinations, genuflexions, prostration "super formas" (§ VI, p. 222), the Venia (§ VII, p. 224): Pars II c.2 a.4 (pp. 209-229);
priest at the High Mass Pars III c.2 a.4 = nn. 1273-1307; Communion Pars III c.2 a.5 = nn. 1308-1333.
DONE (live in the local build): nn. 1-338 (Pars I c.1 a.1-a.10), nn. 488-631 (Pars II c.1 a.2-a.5), 339-386, 683-707, 736-858, 932-945, 946-1079, 1195-1333, 1399-1425, 1426-1478, 1479-1518, 1519-1539, 1540-1604, 1831-1862 (Pars IV c.2 a.3).
