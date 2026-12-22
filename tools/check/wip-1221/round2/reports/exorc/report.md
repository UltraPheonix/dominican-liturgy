# exorc: report

## JOB 1: READY (22 Dec 2026)
**To take over:** `/tmp/qc/out/exorc/job1/job1.patch` (tools/rites/blessings.py, need.py, blessings_brev.txt, blessings_form.txt, js/rites.js; `git apply --check` is clean on
/tmp/wt-push2), then `python3 tools/rites/build.py`. The bare text blocks: `job1/add_brev.txt`, `job1/add_form.txt`. Test build: worktree /tmp/wt-exorc (from origin/main 8be41cbd),
build and check() pass; the built file is `job1/blessings.json`. Seen in the browser at 390 and 1300 px: no errors, nothing too wide.

| id | what | book | pages (pdf) |
|---|---|---|---|
| exsat | Exorcism of Satan and the apostate angels, by order of Leo XIII | Breviary 1909 vol. 1; the same in the Formularium 1913 | 222*-224* (1528-1530); Form. 110-115 (58-60) |
| extem | Exorcism against storms of lightning and hail | Breviary 1909 vol. 1 only | **224*-226*** (1530-1532): it runs two pages further than the brief says |
| mures | Blessing, with exorcism, against mice, locusts and worms | Formularium 1913 only | 24-26 (15-16) |

- **Groups:** a new group "Exorcisms" (exsat, extem), before "Anything else"; mures in "Animals and fields". In the list there are now 61, and js/rites.js no longer says that they are "left out".
- **Who may use it:** exsat: secular priests with authority from the Ordinary of the place, priests of the Order with authority from the Master (p. 222*). mures: only with the leave of the Ordinary
  (p. 24, note, given whole with Benedict XIII and Lambertini). extem: the Breviary says nothing of it, and a note says just that.
- **Every rubric** has its full Latin, full English and short form. The two books differ in exsat by one phrase ("sanctórum Apostolórum Petri et Pauli, et ceterórum Apostolórum") and by the
  places of Scripture that the Formularium prints beside the words: both are in notes. Its "Matth. XVIII, 20" is a misprint for XXVIII, 20 (note).
- **What the book only refers to** in extem stands folded under its name, from the pages it names: the Creed of St Athanasius (pp. 29-30), Salve Regina, Sub tuum, the canticle Benedicite (pp. 18-19,
  with the Glória at every verse). The Litany (pp. 156-159) is not repeated: a note sends the reader to the page of the Processions. The Credo in Deum and Pater noster stand by their first words, as in the book.

**How it was read:** every line on the page image; then compared word by word with the machine text of 1909 vol. 1 AND vol. 2 (which prints the same pages), of the Formularium pp. 24-26, and a new machine reading of pp. 110-115.

**Doubts / small things**
1. Accents: "Spíritus sancti", "contremísce", "terríbili" are worn in vol. 1 and clear in vol. 2: given with the accent. "humiliter" (224*) and "inferi" (223*) have none in either volume: left as printed. In the
   Formularium "aliorum animalium", "expulsæ", "animalia" have none: left as printed.
2. p. 225*: the line is set so tight that it looks like "pertreméndum": given as "per treméndum" (the series is per ..., per ...).
3. Form. p. 25: the closing bracket after "expulsæ" is a broken letter: given as ")".
4. mures: the book gives the other animals in brackets. I left its brackets and made no setting, because the book does not give all the words needed for locusts alone ("hos pestíferos" would have to be feminine).
5. "Oratio." printed at the edge beside "Orémus." is not shown, as in all the other blessings; the four "Oratio." that stand as headings on p. 226* are shown.
6. The English is mine (AI), no second reader yet; psalms and Scripture Douay-Rheims.

**1 c) Breviary of 1924:** pp. 173*-214* gone through, and its whole machine text searched: it has no exorcism, nothing against storms, mice or locusts, and no blessing that the site does not have.

## JOB 2: DONE
`job2/inventory.tsv` (278 lines: book, title, page, pdf, on the site) and `job2/inventory.md` (the short list of what is not on the site, in seven groups; the site's own notes of things left out; method and limits).
Largest gaps: visiting the sick; Third Order clothing and profession; child's habit; confraternities; visitation, elections, receptions; most processions (and the whole edition of 1930 of those that are there);
preparation and thanksgiving of the Breviary; litanies of the Holy Name, Sacred Heart and St Joseph; the Angelus; the little Office; the votive Offices of 1909; the external absolution from excommunication.
Also: NOW.md:80 still says that the exorcisms are left out; the lead should correct it when job 1 goes in.
Not checked: whether any English on the site is milder than its Latin (only searched for the makers' own notes); the inventory is by machine text and headings, not a word-for-word comparison.
