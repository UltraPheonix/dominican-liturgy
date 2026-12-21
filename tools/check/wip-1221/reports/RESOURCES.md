# More resources (Joseph, 21 Dec 2026: every checker may use his laptop and his Drive)

## His laptop (Mac M4 Max, 14 cores, 36 GB): reachable now
- Two ways in, both by tool (load with ToolSearch "select:..."):
  - mcp__remote-devices__plugin_8d52a3a6-3a2d-4a54-8d1d-e08585a97642_desktop-commander__start_process (and __read_process_output): Desktop
    Commander, a real zsh on the Mac. python3 there has PIL and numpy. Use it for anything heavy: it is far faster than this cloud machine.
  - mcp__remote-devices__device_bash: a small Linux shell that sees the folder as $HOME/mnt/overnight. Good for looking and searching.
- Folder ~/Desktop/overnight : pdfs/ (all books, list below), results/ (page readings and labels of every book), chant/ and omr/ (the chant reader).
- To bring a file here: mcp__remote-devices__device_stage_files with its full path.
- To get the site's data there: curl it from https://dominicanrite.com/data/... (the live site is the version you are checking).
- Books there and not here: antiphonarium_1862_t1/t2, ordo_1884/1890/1913/1916/1944, triduo_1927, hebdomada_sancta_1890, horae_diurnae_1903,
  completorium_1849/1911, vesperale_1900, supplementum_vesperarum_1923, officium_bmv_1895, martyrologium_1890.
  Here already, /mnt/user-data/uploads/overnight/pdfs: antiphonarium_1933, matutinum_1936, martyrologium_1925, breviarium_1962 (2 parts).
- The reading model is ON (Bionic, dots.mocr) and the Mac is plugged in (20:39). A ready script gives a third reading of any crop of any book there, through
  Desktop Commander: `cd ~/Desktop/overnight/qc1221 && python3 reread.py breviarium_1924 319 0 0.5 0.5 0.75` (book name in pdfs/ without .pdf, pdf page,
  crop x0 y0 x1 y1 as fractions; --scale 4 for small print), or `python3 reread.py --list FILE > out.jsonl` for many (run it in the background, then read the
  file). A crop takes some seconds to half a minute; one request at a time, shared by all. It is a WITNESS, not the authority: on the test crop it read "vocárisum
  et benedýri" for "vocávi eum, et benedíxi". It costs nothing, so use it to sort long lists of doubtful words; look at the page image yourself before you
  CONFIRM an error.

Rules on the laptop: write only in ~/Desktop/overnight/qc1221/<your-area>/ ; never change, move or delete anything else; install nothing;
stop only processes you started; nothing that needs a password, a system setting or Screen Time; check `pmset -g batt` before a long job
and do not start one below 25%; run jobs with `nice`, no more than 4 processes for one checker, and leave nothing running when you finish.

## His Google Drive
- Tools: mcp__Google_Drive__search_files, __get_file_metadata, __read_file_content (load with ToolSearch). Read only; never change or share a file.
- What is there: /tmp/qc/drive_catalogue.txt (his catalogue of the sources) and /tmp/qc/drive_files.txt (ids and sizes). Folder: "Dominican Chant
  Propers – Source Materials". Old breviaries (1483-1740) are there: background only, never a source for the site's text.
- Files over 10 MB cannot be fetched by the Drive tool; most of the books you need are already on the laptop or here, so look there first.

Use these where they make your check more certain or faster. They do not widen your task: still read-only on the project, still report only.
