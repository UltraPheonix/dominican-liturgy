# revchant: second reading of the 78 chants of chant33 (22 Dec 2026)

**78 files read against the page: 75 right, 3 to be mended (letters and one asterisk; no wrong note, clef, flat or bar found). But 9 ties of ties_ready.json must not go in as they stand.**

## 1. The chants (verdict.tsv)
How: page first, then the gabc note by note, on the sheets; the 25 `A33-...` also on the page at full resolution; the later strophes of the three long hymns by script against the Office.
- **To be mended** (corrected copies in `gabc/`): 4796 "Maríæ" (accent); 6784 "convállium" (an l lost); 7002 the asterisk before the second "Allelúia..." (the site has this file already, with the same fault).
- **A33-5ss, third "allelúia":** cannot be decided. Head on h sure; a second head is not printed. The pdf has page 5** twice (1212 and 1214): both scans the same, so it is the print. The hook at the end of the right stroke is on none of 8 plicas looked at, and is the neck of the two-note sign: "hg~" likelier, "h>" is what is on the paper. Keep h>, with the note given in verdict.tsv.
- Remarks without weight: 5309, 5386, 6060 (last cue probably a misprint of the book), 6524, A33-14s (the mode is not on the page, it is GregoBase's), A33-29s.

## 2. The ties (ties_verdict.tsv)
Letters of all 77 keys compared by script with the letters under the notes; mode with the page; the verse of the 17 short responsories with the Office. 68 may go in.
- **Pia mater (first said today, 22 Dec): do not add.** The page (107*) gives this tone "In Festis II classis" only; other days take the tones of pp. 46*-49*. It would be right on 22 and 26 July only.
- **Hujus obténtu, Quæ vox:** strophe and cut right (I compared them by eye), but the book orders another tone for lower ranks (Virgins: pp. 89*, 91*, 92*; Martyrs: pp. 60*, 62*). Most of the days are Duplex or lower.
- **This is a fault of the whole site, not only of these ties:** office.json holds one score for each hymn, whatever the rank; the scores for the lower ranks (GregoBase 5525, 5214, 6588) are not on the site. A decision is needed.
- Six more must not be added because the TEXT of the Office is at fault: 6697, 6915, 6973, A33-620 without allelúia, 6784, A33-806 with two allelúias. Once the text is mended, keys that stand already (or the other key of ties_ready) tie them.
- Classes B and C of tie_only.tsv: right as described (6040 compared with pdf 398).

## 3. Errors of the site's text (text_errors.tsv)
All 8 confirmed on the page image. Nos. 6 and 8 are faults of the printed book itself: mend with a note.
**New, no. 9:** 1909, Patronage of St Joseph, 17-18 April 2027: the five antiphons lack the allelúia that vol. 1 pp. 677 and 680 print; the site has the wording of vol. 2 p. 372.

## Not checked
- Accents: some Office texts lack accents the Antiphonary has (auditus, innocens, crucifixum, benedicite, quicumque, quæritis ...): not looked up in the Breviary.
- Classes D and E of tie_only.tsv, held.tsv, adapted/, not_in_book.tsv; match_offices.patch was not run.
- The ranks in section 2 are those of the site's day titles; whether a given Vespers belongs to the next feast was not looked at.
- Second Vespers of 18 April (p. 681) only in the machine text. No psalm endings checked. Nothing was seen in the browser.
- The height of the short bar strokes (;1 ;3 ;4 ;6) of the 53 GregoBase files was judged by eye on the sheets (half size), not measured. I read the gabc against the page; the drawing on the right I only looked over.
- Whether the book gives "Áurea luce" (Olívæ binæ) other tones for some days: no rubric found on pdf 845-847, not looked for elsewhere.
