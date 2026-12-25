# How the work runs: sources, the laptop, pushing (read with /TODO.md)

Written 13 Dec 2026. Keep it current: when a path, source or procedure changes, change it here in the same push.

## Sources and where they are
| What | Where |
|---|---|
| Breviarium O.P. 1909 (Cormier), vol. 1 (1577 pdf pages) and vol. 2 (1369/1374) | Drive: "Breviarium_Cormier_1909_prior/posterior_cropped (5.18x6.5) … _text.pdf" (ids 1TCbbT9Zd8XZvWHP1a9Kb7ZZV001rh3OH, 1Wq-X2172ObfF3Xmvaly-ZE5AGjMvPs5N); laptop ~/Desktop/overnight/pdfs/breviarium_1909_v1/v2.pdf; cloud /tmp/b09/b1.pdf, b2.pdf |
| Breviarium juxta ritum S.O.P. 1924 (Theissling), basis of the 1954 Office | Drive "346_Breviarium_juxta_ritum_Sacri_Ordinis_Praedicatorum.zip" (id 1j9UO6JWPRg1WcZAhymvwDjDp3tUwqGPT; dLibra DjVu, 1097 spreads); converted to 2192 single pages (the DjVu's own full-resolution text mask): laptop pdfs/breviarium_1924.pdf |
| Martyrologium O.P. 1890 (Joseph's copy, with slips and handwritten rank changes) | laptop pdfs/martyrologium_1890.pdf (= Downloads martyrologium-op-1890-pdf43-236.pdf, book pdf pages 43–236, spreads) |
| Ordos 1884, 1890, 1913, 1916, 1944 | laptop pdfs/ordo_YYYY.pdf |
| Other Office books: Triduum 1927, Hebdomada sancta 1890, Horae diurnae 1903, Completorium 1911 and 1849, Vesperale 1900, Supplementum vesperarum 1923, Officium BMV 1895 | laptop pdfs/ |
| Antiphonarium O.P. 1862 (Jandel) t1, t2 | laptop pdfs/antiphonarium_1862_t1/t2.pdf; chant reader output overnight/omr/ |
| Older breviaries (1494, 1595, 1676, 1740), 1604 Martyrology, 1750 Officium BMV, 1758 Diurnum (BSB scans) | Drive, folder of BSB parts |
| Graduale juxta ritum S.O.P. (zip 351), Officium hebdomadae sanctae (zip 247) | Drive (dLibra zips) |
| Missale O.P. 1933 / 1939 (orations) | see tools/orat39 for the sources used |
| Online: Dominican digital library bc.dominikanie.pl/dlibra; media.churchmusicassociation.org/dominican/; GregoBase (Dominican scores first) | |
| Drive files over 10 MB: the Drive connector cannot fetch them; the laptop can: `curl -sL -o X "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t"` | |

**Scans never go on public GitHub** (no scans or images of scans in the repo, releases or branches): tools and data only.

## The laptop (Joseph's Mac, M4 Max)
Rule from Joseph: heavy work (page reading, batch jobs) runs on the laptop, as much as possible, without lowering accuracy;
Claude's own credits are kept low. Joseph says when to pause and when to start again.
- Folder: ~/Desktop/overnight (also ~/Downloads is connected). Tools: desktop-commander start_process; files in with
  device_stage_files, out with device_commit_files (≤25 MB a file from /mnt/user-data/outputs).
- **Main reading**: overnight.py, dots.mocr in Bionic at localhost:1235. Queue = JOBS in overnight.py (edit, then restart:
  it skips pages already done). Log results/log.txt; output results/<book>/pNNNN.json.
- **Second reading**: Mac Vision (omr/vocr, built into macOS) via vision_pages.py / omr_vision.py / omr_vision_brev.py →
  results/vision_<book>/pNNNN.json. About 2–2½ times the errors of dots: a witness only, never used alone.
- **Battery guard**: battery_guard.sh pauses at ≤10% and resumes at ≥50%; it matches `Python.*(overnight|omr_)[a-z_]*.py`,
  so any new reading script must be named overnight*.py or omr_<letters>.py (no digits) or the guard will not see it.
  The charger cannot keep up with the load.
- **Pause** (Joseph's word): `kill -STOP` the reading PIDs and battery_guard. **Resume**: `kill -CONT` the same.
- **Control centre** (13 Dec): monitor_web.py + control_centre.html at http://localhost:8765 (phone: http://<laptop Wi-Fi
  address>:8765; it was 192.168.11.100). Overview with estimates, queue (read next, up/down, hold), pages (text and image),
  logs, battery settings, start, second readings. Every action needs the PIN in control_pin.txt. Settings in control.json
  (overnight.py re-reads the queue before every page; battery_guard.sh reads low/high every minute); Joseph's own pause in
  control_state.txt ("paused" = the guard never resumes). Desktop "Reading Monitor.command" opens it. curl to it from
  desktop-commander needs `--noproxy '*'`. The charger is 100 W and still cannot keep up with the reading.
- Control centre, Mac tab: Mac vitals (CPU, GPU, memory, disk, heat, power, busiest programs), running apps with
  quit / force quit (Claude, Bionic, Finder protected), keep awake (caffeinate, awake.pid), screen off, lock-in mode
  (awake + screen off + second readings paused + the apps Joseph ticked closed; control.json lockinApps). Visits are
  logged in results/monitor_access.log. The reader is GPU-bound (~99%): lock-in mainly cuts charging pauses.
- Labelling (13 Dec): omr_label.py cuts the 1924 Proper of the Saints into feasts by running heads and day headings and
  has the label model (control.json models.label, Qwen3.8 27B MLX 4-bit) label each block (text never rewritten; fixed
  label list; checks); results/labels_breviarium_1924/MM-DD.json. Feasts with eye-checked texts first (labelFirst) to
  measure it (eval in the cloud: label_eval). Review tab: doubtful words where dots and Vision disagree, with the
  printed line's picture; answers in results/review_<book>.jsonl, to be applied when texts are built.
- Remote: Tailscale on the Mac and Joseph's iPhone; control centre at http://100.125.179.33:8765 from anywhere.
  Lock-in keeps Claude, Bionic, Tailscale and Finder; strict mode closes apps opened later (every 2 min); it ends by
  itself when the main reading stops. Page refreshes every 5 s. Script errors on the phone go to results/monitor_jserr.log.
- **Do not**: install packages on the laptop by any route (pip was refused); delete files there (no delete permission:
  move instead); `pkill -f` a pattern that also matches the command running it.

## The scripts and styles: change js/ and the *.css at the root, never min/ (25 Dec 2026)
The pages load min/*.js and min/*.css: the same code without notes and spaces, made by `node tools/speed/min.js` (esbuild; installs itself
in /tmp/op-esbuild on a new machine). `tools/push_files.sh` makes them afresh from the tree it pushes. To try things out run
`python3 tools/speed/serve.py 8791`, not `python3 -m http.server`: it makes min/ afresh whenever a source has changed. A new page may name
js/x.js; min.js turns the name into min/x.js. A picture handed to a style sheet through a custom property (--tile, --art) needs its whole
address (js/shell.js PD), as the browser reads a bare one from min/.

## Use it offline (js/offline.js, sw.js)
`tools/offline/build_list.py` (at every push) writes data/offline.json, the list of every file the pages use with size and fingerprint, and
data/pk/NN.json, the 6,300 chants in 64 packs. Test: `node tools/check/offline_test.js 2w` and `all`: keeps the site, stops the server, opens
every page and a number of days.

## Pushing the site
- Work in /tmp/wt-mart (branch office1909-mart2 tracking origin/main). First `git checkout -q data/hashes.json`, then
  `flock /tmp/push.lock tools/push_files.sh MSGFILE file1 file2 …` (files named one by one, never directories).
  Every push goes live and bumps the service worker version.
- Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- Not allowed: `git reset --hard` in /home/claude/dominican-liturgy; deleting remote branches (Joseph does it);
  `rm -rf *` after cd (name full paths).
- Tests: pw.py site sweep (/home/claude/rvtools: `timeout 900 python3 pw.py 8733 /tmp/pwoutN`, local server
  `python3 -m http.server 8733` from /tmp/wt-mart); WebKit iPhone checks for anything Joseph sees on his phone.

## The 1909 Office pipeline
tools/b09: proper.py (feasts from the Sanctorale; env B09_OCRDIR, B09_PROPERS_OUT), mkdots.py (dots → text),
build.py (→ data/office1909; machine texts only for titles in tools/b09/dots_ok.json, marked "not yet checked"),
fix/*.json (eye-checked texts, tools/handoff/EYEPASS format), RULINGS.md (Joseph's rulings), OFFICE_GOAL.md (history).
