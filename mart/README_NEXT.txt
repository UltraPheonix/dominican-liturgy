WHAT TO DO (Mac Terminal)

1. Unzip this so you have a folder called "mart" on your Desktop.
   If you already have a mart folder there, copy these files into it
   and say "Replace" when asked. Keep your "out" folder.

2. Open Terminal and paste these lines, one at a time:

   cd ~/Desktop/mart
   python3 ocr_check.py merge out/ claude_decisions_1.json
   python3 ocr_check.py merge out/ claude_decisions_2.json
   python3 ocr_check.py sheets out/

   (Line 2 is harmless if you already merged file 1 before.)

3. Make the zip for Claude:

   cd out
   rm -f for_claude.zip
   zip -r for_claude.zip sheets view

4. Send Claude the file out/for_claude.zip (in Finder: Desktop > mart > out).

If anything shows an error, copy the error and send it to Claude.

handwriting_notes.txt = places where someone wrote in the book by hand.
Keep it; it is used at the final step.
