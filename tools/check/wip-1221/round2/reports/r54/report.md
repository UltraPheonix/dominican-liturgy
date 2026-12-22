# r54: corrections of the 1954 Office, second round (worktree /tmp/wt-r54, base v615)
Each line: finding -> § and page (pdf) -> file and function -> dates. "image" = I saw the page itself on 22 Dec 2026.
Work files: /tmp/r54 (diff tool dl.py, viewer v.py, line cropper wcrop.py, montage mon.py); on the laptop ~/Desktop/overnight/qc1221/r54 (par.py builds the year in 4 minutes, fin.py checks and finishes).

## Method
- The unchanged builder rebuilds v615 letter for letter in Latin, except 26 days: 24 whose rule (rub54 no. 18, eve of an impeded feast) was already in the code but not in the data, 2027-08-26
  (hymn "Iste Conféssor" of a day that is not the day of death, rule of v600) and 2027-01-23 (Benedicámus with double Allelúia, rub54 no. 28, not settled: left as live).

## Corrections (all year unless dates are named)
1. rub54 17, 18, 19 (Memoriæ of one Common) -> § XXXII.7 (p. [42], pdf 62); lists pp. 42*, 50*, 53*, 59*, 68*, 70*, 76*, 84*, 87*, 100*, 109*, 111* (images); Ordo 1944, 14 Jan., 6 and 20 Oct.
   -> b24/sancti24.py assign_mems, settle_mems, PLURES, plures. The lead's ruling of 17 Dec is withdrawn.
2. part54a A3 (Our Lady at Saturday Vespers) -> p. 398 (pdf 476, image) "in ij Vesperis"; Ordo 1944 -> js/orank.js day().
3. part54a A4 (Our Lady beside a Duplex at II Vespers) -> p. 398, p. 45 (images) -> js/orank.js day().
4. Mutanda et corrigenda (pdf 2129, image, read whole):
   - § XXVI.4, § XXXII.9 and the Psalter's rubrics: Our Lady and the Cross on Sundays within a solemn octave -> js/orank.js laudsMemoriae: 18 Apr. (and the Cross on 17 Apr. Vespers), 4 July Lauds, 7 Nov. Lauds.
   - § XXXIX.1: Athanasian Creed -> js/orank.js: 4 July, 7 Nov.
   - pp. 9*, 74*, 96*, title of the Homily -> b24/assemble24.py mutanda().
   - p. 50* "Nos solve": was right. Calendar 24 July (S. Christina at Lauds only): was right. § XXXIII.1, titles of Lauds, title p. 193: no place on the site changes.
5. rub54 21 (last responsory begun twice; third responsory of ferias and of the I Nocturn) -> pp. 213, 399, 435 (pdf 291, 477, 513, images) -> b24/finish24.py one_reprise.
6. rub54 24 ("T P. Allelúia" after Sub tuum) -> p. 20 (pdf 98, image) -> b24/sancti24.py bvm_sun.
7. rub54 7 / part54a A6, 2027-01-20 -> p. 384 (pdf 462, image), pp. 407-409 (pdf 485-487), § VII.2-4, XXXII.3 -> js/orank.js lostEpi; b24/sancti24.py lost_sunday_mem, dom_homily, feast_office.
8. part54a A7 / part54c A13, 2027-02-01 Vespers, Prosa Invioláta -> p. 1064 (pdf 1140, image) -> b24/sancti24.py prosa_inviolata, slips24.py; English (AI) in en24.json, batch r54.
9. part54a A8, 2027-02-03 (also 06-23, 08-16): verse of the Vespers responsory -> pp. 1193-1194, 1348 (images) -> b24/sancti24.py resp_whole.
10. rub54 13 / part54c A17, 2027-02-12 Hours -> p. 1099 (pdf 1175, image), p. 68* -> b24/sancti24.py hours_common, big_office.
11. rub54 14 / part54c A16, 2027-07-06 Hours -> p. 1407 (pdf 1483, image), p. 38* (image) -> hours_common, octave_office.
12. part54a B13, Pretiosa of the Anniversaries -> p. 22 (pdf 100, image), p. 146* (pdf 2044) -> b24/sancti24.py anniversary; 2027-02-04, 07-12, 09-06 (5 Sept. is a Sunday), 11-10.
13. part54a C17, Lenten Vespers "ante prandium" -> p. 459 (pdf 537, image) -> b24/finish24.py lent_vespers; 10 Feb. - 27 Mar. but Sundays (with Full rubrics).
14. lat54: every word seen on its page line -> b24/fix/reading.json (words, split), MISPRINTS (lumen vitæ, p. 50*).
15. rub54 6 (16 Aug.) -> § XXVIII.1 b and "Festa feriata" (p. [35]) -> js/orank.js feriata.
16. rub54 10, 29 Nov. -> § XXXVII.1 -> js/orank.js. 17. rub54 11 -> § XXIX.9, Notanda 7 -> js/orank.js.
