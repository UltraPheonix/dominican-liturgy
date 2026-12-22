# chk09: independent check of the 1909 Office (22 Dec 2026 to 31 Dec 2027)
Read-only. Books: Breviary of 1909 (v1 = pars prior, v2 = pars posterior; "pdf" = page of the pdf), its "Mutanda et addenda" (v1 pdf 1560 / v2 1368), Ordos 1913 and 1916. Nothing of 1924.
Site read: /tmp/wt-live (v615, 73c0446e). Script: check09.py (this folder).

## 1. Rebuild test of the 1909 builder: PASSED
In a scratch worktree at origin/main 73c0446e, `B9_FROM=2026-11-01 B9_TO=2027-12-31 tools/b09/build.py` three times: PYTHONHASHSEED 0; 12345 with os.listdir/glob.glob shuffled; 777. 447 files each,
**0 differ** (sha256 of every file). `finish09.py` on two copies (seeds 0 and 4242 + shuffle): 0 differ. The build writes nothing into the worktree (git status clean).
But the full pipeline from scratch (build.py, finish09.py, fill09.py, en_in.py, after.sh 1909, in my scratch copy) gives **1,038 gaps "in præparatione" against 148 on the live site**: 890 pieces that are live today stand only in the day files
and would be lost by a rebuild that is taken over whole (hymns of Apostles 25 July M V, versicles 184, antiphons 211, short responsories 106, Pretiosa Gospels 69, prayers 67, hymns 51, lessons 35, Martyrology 23, chapters 17). Known in kind (FIXBRIEF, NOW.md § 4), now counted: `/tmp/chk09/gaps.py`.
