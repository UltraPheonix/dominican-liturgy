# Brief for the fixers (21 Dec 2026)
Joseph wants the errors corrected, Christmas first. You now FIX what you (or a fellow checker) confirmed on the page. You do not push: you prepare, the
coordinator checks and publishes. Work ONLY in your own worktree (given in your message; it is at the live version, v606). Never touch /tmp/wt-push2,
/tmp/wt-qc, another fixer's worktree, or GitHub. No other agents.

Rules (RULES.md): fix the CAUSE in the builder or its source files, by a rule with § and page in the comment, never only the data file of a day, so that a rebuild gives
the same; quote the page; Dominican books only; never invent Latin; never edit the checker (tools/check/check54.py, rubric_spec54.json) to make it pass;
Latin follows the printed page. English: a published or already filed English first (Douay-Rheims for Scripture), otherwise your own translation filed like
Duet's AI English; never Latin in the English column.

1954 pipeline: `python3 tools/office/b24/sancti24.py DATE` (or build_year54.py DATE DATE DATE --dry; at least 3 dates) writes tools/office/b24/dry/YYYY/MM-DD.json ->
`python3 tools/check/check54.py DATE --file DRY` must give 0 errors but EN-LATIN (which is a false alarm on some English) -> copy to data/office ->
`python3 tools/office/b24/finish24.py FILES` -> `bash tools/office/after.sh 1954` -> `python3 tools/office/en_in.py 1954`. 24 Dec-1 Jan are built by proper24.py/advent24.py through
assemble24.py. tools/office/posture.py holds the choir directions, tools/office/martyr54.py + tools/office/mart25/mart1925.json the Martyrology.
1909 pipeline: `B9_FROM=2026-11-01 B9_TO=2027-12-31 B9_OUT=/tmp/<you>/FA python3 tools/b09/build.py` (about 3 minutes; always the whole year, transferred feasts depend on it) ->
`F9_BASE=/tmp/<you>/FA python3 tools/b09/finish09.py` -> `python3 tools/b09/merge09.py /tmp/<you>/FA DATES` (takes over only those dates; M9_HOURS=Completorium,... only those Hours) ->
fill09.py, en_in.py 1909, after.sh 1909. DANGER: some fills live only in data/office1909, not in the builder (NOW.md § 4, "Data-only patches"): after merging, compare old
and new line by line for every touched date and Hour, and put back anything lost that is not part of your correction. A rebuild of the unchanged builder first (FB) tells you
which differences are yours. Helpers with the paths of /tmp/wt-push2 in them are in /tmp/qc/t (post.sh, phcmp.py, ldiff.py, ldiff54.py): copy them and change the path to your worktree.

When done, check: (1) line diff of ALL days against HEAD: only the lines you meant to change are changed; list them by kind with counts; (2) tools/check/qc_office.py for your rite: no new
fault; (3) node tools/check/orank_rules54.js: 0 failures; (4) for 1954, check54 on every rebuilt day; (5) re-read each corrected place on the site text beside the page image.
Hand back in at most 400 words: what is fixed (finding -> file and line -> number of places), what is not and why, the check results, and the command
`git -C <your worktree> status --short` summary. Leave the changes uncommitted in your worktree.
