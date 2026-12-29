#!/bin/bash
# after finish24.py (1954) or finish09.py (1909): the corrections settled on the page images, the numbers of the English, the rubrics of bearing.
# en_fix.py: the English corrected by the Latin line (tools/office/en_fix.json).  Every step may be run again: a second run changes nothing.   tools/office/after.sh 1954|1909
set -e; cd "$(dirname "$0")/../.."
[ "$1" = 1954 ] && python3 tools/office/pack.py 1954 --unpack      # the texts back in the days, where the tools of 1954 write
[ "$1" = 1909 ] && python3 tools/office/pack.py 1909 --unpack      # the texts back in common.json, where the tools of 1909 write (pack.py packs them again at the end)
[ "$1" = 1954 ] && python3 tools/office/fix24.py && python3 tools/office/allel24.py && python3 tools/office/martyr54.py && python3 tools/office/pretiosa54.py && python3 tools/office/obitus54.py && python3 tools/office/offices33.py   # the Gospel of the Pretiosa: Martyrologium 1925 pp. 338-395
python3 tools/office/strophe6.py "$1"; python3 tools/office/ennum.py "$1"
[ "$1" = 1909 ] && python3 tools/b09/acc09.py && python3 tools/b09/en09.py      # acc09: the words of the texts said every day, as the page of 1909 has them
[ "$1" = 1909 ] && python3 tools/office/inv09.py   # the Invitatory whole before the first verse of Psalm 94 (vol. 1 p. 1)
python3 tools/office/en_fix.py "$1"; python3 tools/office/posture.py "$1"
[ "$1" = 1954 ] && python3 tools/office/aftertp54.py    # the Allelúia of Paschaltide in what is said after the Hours (p. 623)
[ "$1" = 1954 ] && python3 tools/office/kyries54.py      # Tenebræ: the Kyries after the Benedictus as lines to sing (Triduum)
[ "$1" = 1954 ] && python3 tools/office/matend54.py      # Matins said apart from Lauds by one alone (p. 394)
python3 tools/office/unhide.py "$1"      # psalm verses that stood hidden as rubrics
python3 tools/office/typo.py "$1"      # one typography (no space before : ;, æ and œ), last of all
python3 tools/office/eve_titles.py "$1"      # which Office Vespers and Compline are of (tv)
[ "$1" = 1954 ] && python3 tools/office/scj54.py      # the last strophe of the hymns in the Octave of the Sacred Heart (needs tv)
[ "$1" = 1954 ] && node tools/office/hymntones54.js   # the tune of each hymn by Hour, season, rank and octave (Antiph. 1933, pp. 14-15)
[ "$1" = 1909 ] && python3 tools/office/telucis09.py   # the tune of Te lucis, by the Completorium of 1911 (needs tv)
python3 tools/chant/pointing/pointing.py   # where the voice bends in the prayers (data/pointing.js); it lists prayers without a pointing
python3 tools/office/antfix26.py   # four Hours of 2026 whose antiphons went against the rubrics (27 Dec 2026)
python3 tools/office/evang26.py "$1"   # the Gospel of the Pretiosa in 1909, sixteen Homilies, three Complines of our Lady; 16 Dec 2026 in 1954 (29 Dec 2026)
python3 tools/office/pack.py "$1"      # the texts where the page finds them fastest: last of all
