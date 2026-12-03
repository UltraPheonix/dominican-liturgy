# English chant (BETA), 3 Dec 2026 — main session

## Done (v320)
- Readings: Latin | English (beta) switch on every sung Lesson, Epistle and Gospel on the Mass page (not canticles or
  psalms: Joseph 18:40). localStorage readEn. js/app.js enSeg/enTone/enLoad; English loads lazily.
  - js/entone.js: English syllables + stress (OPEnglish.syls, same records as the Latin syls).
  - data/en_stress.js: built by tools/enchant/build_stress.py from cmudict + pyphen + overrides; fallbacks listed in
    tools/check/out/en_fallback.txt (300 words, mostly names: review).
  - js/mtones.js: EN flag; readingProcEn, lessonProcEn, epistleTitleProcEn; English SAYS/QW lists; medAccents English rule
    (secondary stress, or the monosyllable before a one-stress last word).
  - Test: node tools/check/en_chant_run.js OLD_MTONES → Latin byte-identical on 1012 readings; English 1012 + 324 lessons ok.
- Passions: same switch inside the Passion fold on Holy Week (Matthew, Luke, John). tools/passion/en_import.py →
  gabc/op-passio-en-{mt,lc,jo}-NN.gabc + data/passion_en.js. Matthew: Joseph's GABC; Luke and John: Fr Innocent Smith OP,
  GradualeOP (Joseph's Luke is notated only at the start; Joseph chose Smith's for now). Smith's "The Gospel of the Lord"
  ending removed.

## RESUME HERE
- Mark: Joseph will send the GABC → add to SRC in en_import.py ('mc'), passEn() in app.js, rerun.
- Joseph's Luke when finished: switch SRC 'lc' back to en_src/luke_joseph.gabc.txt.
- Review the fallback words; Harrison's rules on English questions/final monosyllables are adaptations: list for Joseph.
- Not in the booklets yet.
