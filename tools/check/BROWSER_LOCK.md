# Browser lock (the machine has 2 CPUs and 8 GB; parallel browsers crashed it twice)
Every helper runs EVERY Chrome/Playwright/WebKit script, every mass_sweep and every batch tesseract under one shared lock:

    flock /tmp/browser.lock python3 your_script.py

Keep each locked run short (under ~5 minutes); release, then take it again. Never start a browser outside the lock.
