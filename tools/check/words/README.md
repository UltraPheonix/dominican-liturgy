# Every word of an Office against the readings of its own Breviary

Made on 24 Dec 2026 for the word-by-word proofreading. The machine readings of the books (`/tmp/w09`, `/home/claude/b1924`) are not in the project; the paths stand at the top of each file.

1. `tri.py 1909|1954`: each Latin word with its neighbour; what neither reading of the book has.
2. `cross.py`: leaves out what the other book's readings support.
3. `ask.py RITE`: what each reading has at that place, found by the words around it.
4. `sus.py RITE S|N`: the list to judge. `mk.py RITE` and `crop.py OUT.png items.json`: the line of the page for each word.

Nothing is corrected from this list alone: each word is read on the page image first. 1909 corrections: `tools/b09/fix/r2_rules.json` (`_words`); 1954: `tools/office/fix24.py` (`FIX`).
