# Eye pass of the 1909 Dominican Breviary: COMMONS and VOTIVE OFFICES

Source: the two scans Joseph sent (vol. 1, Commune Sanctorum and Officia Votiva).
Part 1: PDF page N = vol. 1 pdf page 1331 + N. Part 2: PDF page N = vol. 1 pdf page 1405 + N (pdf 1332-1479).

Standard: real people pray this Office, so there must be ZERO mistakes. The page image is the only authority. Nothing is
written from memory, the Roman Breviary, Divinum Officium or the Vulgate. A word that cannot be read is listed in "not_ok".
Spelling exactly as printed (as in EYEPASS.md and TEMPORA_EYEPASS.md); misprints are kept and named in "note".

File: tools/b09/fix/commune1909_eyepass.json = {"commons": {KEY: ENTRY}, "hymns": {incipit: full text}}.
One KEY per Common by its printed title; "Aliud Evangelium", "Aliæ Lectiones" and "Tempore Paschali" forms are separate keys.
ENTRY: pages, title, rubrics, v1, mat (invit, hymn, nants, nvr, lesson_heads, lessons, gospel7, homily7, resp), laud,
prime/terce/sext/none, v2, oratio, not_ok, note. Psalms are not retyped (listed in "note"). Hymns are in "hymns", full text.
Little Hours resp = [first, after *, verse, cue, cue after Glória]. Matins resp = [first, rest, [verse], [cue, gloria-cue or false]].

Nothing on the site reads this file yet (build.py is unchanged), so merging it changes nothing that people see.
