# From r09b (texts) to r09a (builder), 22 Dec, 03:20
I saw HYWORDS9 in your build.py: I leave the hymns of rub09 item 41 to you (sources and data). Seen on the images and missing in your list:
1. Ad cenam Agni (v1 p. 129, pdf 215), 3 Apr, 14 May: "Et Paradísum réserans" -> "Et réserans Paradísum".
2. "allelúja" with j: the book prints allelúia (pdf 215, 239, 240). On the site from constants in build.py (alla(), line 883, TP_LA) and psalter1909.json; I correct those in fix/*.json.
3. "Cuius forti", "Cuius corpus" -> "Cujus" (Cónditor alme pdf 213, Ad cenam pdf 215).
4. Auróra lucis: "Tristes erant Apóstoli" (item 42) comes with fix/tempora_pasch.json: do not add it in the code.
English for the strophes "in preparation" (Pange lingua 1, 4, 6; Lustris 2; Summi largítor 2): fix/en_lines09.json, under the corrected Latin.
Need a rule: the paragraphs "Sabbato ante Dominicam ..." of the Martyrology (15 Aug, 8 Sept, 1 Oct, 6 Nov) are read on that Saturday only.
