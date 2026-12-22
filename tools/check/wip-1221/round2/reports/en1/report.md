# en1: the English still missing in both Offices, part 1 of 3 (first use 22 Dec 2026 to 20 March 2027)

**All 702 lines of work.json have their English** in en.json (list of {la, en, kind, src}; la exactly as in work.json, same order). 677 lines are 1909, 25 are 1954; 651 distinct lines when accents, stars and labels are left out.

| how the English was found | lines | kind |
|---|---|---|
| Scripture, word for word as in the Douay-Rheims (compared by script with bible/en) | 172 | published |
| English already published on the site or in the 1959 Missal, for the same Latin (an ending adapted in some: src says so) | 26 | published |
| Scripture, Douay-Rheims adapted to the Breviary's words | 153 | AI |
| AI English already on the site for the same Latin (most: the 1924 text without "Tu autem") | 47 | AI |
| made from English already on the site for the same or like words (Martyrology entries, headings, hymn strophes, the lessons that differ between 1909 and 1924) | 69 | AI |
| new translation | 235 | AI |

"src" says for each line where it comes from. Kind is only "published" or "AI", as asked; "AI (from Douay-Rheims)" can be told from src ("adapted to the Breviary's words").

## For the merge
- en24.json keeps one English for a Latin line without its star and label. Where the same words stand once with a star and once without (short responsories, versicles), I gave both the same word order and a small letter after the star, so that one English serves both. A few twins differ only in punctuation.
- Hymn strophes have as many <br> as the Latin. For five strophes of Iste Confessor (30 Dec, 13 Jan), "Non demum arctemur" (24 Dec) and "Ira justa" (12 March) the site's English of the same strophe stands elsewhere without <br> or mixed with lines that do not belong to the Latin; mine differs from it.
- The Martyrology's printed stars (27 Jan, 25 Feb, 18 March) refer to side-notes "* Alias ..." that the site does not show; the English keeps them as the Latin does.

## Latin (latin_doubts.tsv, 54 rows, 34 of them plain errors of the site, seen on the page image)
Most important:
1. **Constitutions read at the Pretiosa, 2 and 4 Jan 2027 (1909): the ends of the lines are cut off** in tools/b09/fix/constitutions1890.json, portions 3 and 4; once the sense is reversed ("non protrahendo vocem" has lost its "non"). The full text is in the tsv; the English is made from the full text. Portions 2, 15 and 16 of the same file also show broken words (seen only in the file, not on the page).
2. 19 March 2027, 1954 Prime: "Deus, in Túscia, beáti Ambrósii" must be **Senis**.
3. 7 March, 1954: "a misericórdia" must be "ac misericórdia"; 1 and 13 March: "Roma" must be Romæ; 17 Feb: Hjerosólymis; 1 March: a stray ")".
4. 19 Jan, 1909: "Epíscopi scopi". 22 Dec, 1909: "símilc".
5. Outside my dates, seen only in tools/office/mart25/mart1925.json, NOT checked on the page: 2 June "Roma natális", 4 Sept. "Roma sancti Bonifátii", 15 Oct. "A, in Hispánia, sanctæ Terésiæ" (first word lost).

## How it was checked
- Script: same number of <br>, labels, flags, stars; no empty line; no Latin left; length; final punctuation; every "published" Scripture line compared word by word with the Douay-Rheims.
- Second pass, Latin beside English: every line of kind "AI" (all 504) has been read a second time. Nine were corrected (thanks/favour in O Clavi; "have given" in Nostra cum solum; "the same most precious blood"; the two Martyrology places below; and others).

## Not done
- The Latin was compared with the page only where a word looked wrong; the other lines were not collated.
- Difficult places, for a reader: Ambrose on "lex maledictiónis, resolúta in terræ limum" (26 Jan); Cyril's "Eulógia mystica" left as Eulogia (5 March); Augustine's "encæniáre" (17 March).

## The site's existing Martyrology English (1954 text, en24.json): three places to look at
I did not change en24.json. In the 1909 lines I made from it:
1. 11 Feb, Saturninus: "ad Domínicum ... celebrándum" is on the site "to celebrate the Lord's day". Domínicum alone (without diem) is the Eucharist: mine has "the Lord's Supper".
2. 25 Feb, Pope Felix III: "Tharsíllæ nepti" is on the site "his niece". Felix is in the same sentence the forefather of Gregory, whose aunt Tharsilla was: mine has "his descendant".
3. 27 Jan, "in Monastério Bobacénsi" is on the site "Bèze". I believe the saint is Maurus or Marius, Abbot of Bodon (near Sisteron), not Bèze, but have no book here that proves it: Bèze is KEPT in mine, open.
