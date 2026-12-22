# monitor_web.py: the control centre for the overnight work (16 Dec 2026: also the general task queue, jobs.py, every process
# of the work and one feed of events), at http://localhost:8765 and from a phone on the same Wi-Fi.
# Looking is open; every action (pause, continue, start, queue order, hold, battery settings, second readings) needs the
# PIN in control_pin.txt (this Mac only). Settings live in control.json (read by overnight.py before every page and by
# battery_guard.sh every minute); Joseph's own pause lives in control_state.txt.
import json, os, re, time, statistics, secrets, subprocess, io
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import monitor as M      # helpers from monitor.py: books(), total(), done(), state(), sh(), last()

HERE, RES = M.HERE, M.RES
PINF, STATEF, CTRLF = (os.path.join(HERE, f) for f in ("control_pin.txt", "control_state.txt", "control.json"))
if not os.path.exists(PINF): open(PINF, "w").write("%06d\n" % secrets.randbelow(10**6))
BAD = []
READERS = "Python.*(overnight|omr_)[a-z_]*.py"
LINE = re.compile(r'^(\d\d):(\d\d):(\d\d) (\S+) p\d+ ')

def ctrl():
    try: return json.load(open(CTRLF))
    except Exception: return {}
def save_ctrl(c): json.dump(c, open(CTRLF, "w"), indent=1)
def wanted():
    try: return open(STATEF).read().strip() or "running"
    except Exception: return "running"
def glog(msg): open(os.path.join(HERE, "battery_guard.log"), "a").write(time.strftime("%H:%M ") + msg + "\n")

def history():
    """[(seconds ago, book)] for the page lines of the main log, newest first"""
    try: lines = open(os.path.join(RES, "log.txt"), encoding="utf-8").read().splitlines()[-4000:]
    except Exception: return []
    now = time.localtime(); nows = now.tm_hour * 3600 + now.tm_min * 60 + now.tm_sec
    out, day, prev = [], 0, None
    for l in reversed(lines):
        m = LINE.match(l)
        if not m: continue
        t = int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3])
        if prev is not None and t > prev + 60: day += 1
        prev = t; ago = nows - t + day * 86400
        if ago < 0: ago += 86400; day += 1
        out.append((ago, m[4]))
    return out

def speed(h):
    """seconds per page for the book being read (median gap between its pages), share of the last 6 h spent reading,
    pages per hour for the last 12 hours"""
    cur = h[0][1] if h else None
    # pages now finish two at a time (two are read at once), so take the average gap over the last 60 pages, pauses left out
    gaps = [h[i + 1][0] - h[i][0] for i in range(min(len(h) - 1, 60)) if h[i][1] == cur == h[i + 1][1] and 0 <= h[i + 1][0] - h[i][0] < 300]
    spp = sum(gaps) / len(gaps) if len(gaps) >= 5 else None
    win, busy, oldest = 6 * 3600, 0.0, 0
    for i in range(len(h) - 1):
        if h[i + 1][0] > win: break
        g = h[i + 1][0] - h[i][0]; oldest = h[i + 1][0]
        if 0 < g < 300: busy += g
    span = win if oldest > win - 600 else max(oldest, 1)
    duty = max(0.05, min(1.0, busy / span)) if busy else None
    hours = [0] * 12
    for a, _ in h:
        if a < 12 * 3600: hours[11 - int(a // 3600)] += 1
    return spp, duty, hours

def charger():
    out = M.sh("ioreg -rw0 -c AppleSmartBattery | grep -o '\"Watts\"=[0-9]*' | head -1")
    w = re.findall(r"=(\d+)", out); return int(w[0]) if w else None

import label_jobs as LJ
import jobs as J      # 16 Dec 2026: the general task queue (scripts and light AI), jobs/catalogue.json
def ordered(books):
    c = ctrl(); names = [n for n, _ in books] + LJ.IDS; first = [n for n in c.get("order", []) if n in names]
    return first + [n for n in names if n not in first], set(c.get("hold", []))

# ---------- Mac vitals (13 Dec 2026), cached for 10 s: CPU, GPU, memory, disk, heat, power in and out, busiest processes
VIT = {"t": 0, "d": None}
def num(pat, txt):
    m = re.search(pat, txt); return m.group(1) if m else None
def vitals():
    if VIT["d"] and time.time() - VIT["t"] < 4: return VIT["d"]
    import shutil
    io = M.sh("ioreg -rw0 -c AppleSmartBattery")
    def i64(k):
        x = num(r'"%s"=(\d+)' % k, io)
        if x is None: return None
        x = int(x); return x - 2**64 if x >= 2**63 else x
    cpu = num(r"([\d.]+)% idle", M.sh("top -l 1 -n 0 | grep 'CPU usage'"))
    gpu = num(r'"Device Utilization %"=(\d+)', M.sh("ioreg -r -d 1 -w 0 -c IOAccelerator"))
    free = num(r"(\d+)%", M.sh("memory_pressure -Q | tail -1"))
    therm = M.sh("pmset -g therm")
    du = shutil.disk_usage("/"); boot = num(r"sec = (\d+)", M.sh("sysctl -n kern.boottime"))
    raw, des = i64("AppleRawMaxCapacity"), i64("DesignCapacity")
    pin, bpow = i64("SystemPowerIn"), i64("BatteryPower")
    procs = []
    for l in M.sh("ps -Aceo pcpu=,rss=,comm= -r | head -6").splitlines():
        p = l.split(None, 2)
        if len(p) == 3: procs.append({"cpu": float(p[0]), "mem": round(int(p[1]) / 1048576, 1), "name": p[2]})
    d = {"cpu": round(100 - float(cpu), 1) if cpu else None, "gpu": int(gpu) if gpu else None,
         "memUsed": 100 - int(free) if free else None, "memGB": round(int(M.sh("sysctl -n hw.memsize") or 0) / 2**30),
         "diskFreeGB": round(du.free / 1e9), "diskPct": round(100 * du.used / du.total),
         "hot": not ("No thermal warning" in therm and "No performance warning" in therm),
         "heat": " ".join(l.strip() for l in therm.splitlines() if "=" in l or "warning" in l.lower())[:160],
         "health": round(100 * raw / des) if raw and des else None, "powerIn": round(pin / 1000, 1) if pin is not None else None,
         "battW": round(bpow / 1000, 1) if bpow is not None else None, "upDays": round((time.time() - int(boot)) / 86400, 1) if boot else None,
         "procs": procs, "temps": TEMPS[-1] if TEMPS else read_temps(),
         "tempHist": [[round(x["t"]), x["chip"], x["battery"]] for x in TEMPS[::2]]}
    VIT.update(t=time.time(), d=d); return d

# ---------- Temperatures (13 Dec 2026): omr/vtemp (built here with swiftc) reads the sensors; sampled every 30 s, 2 h kept
TEMPS = []
def read_temps():
    try: d = json.loads(M.sh(os.path.join(HERE, "omr", "vtemp")))
    except Exception: return None
    sn = d.get("sensors", {})
    die = [v for k, v in sn.items() if "tdie" in k]
    pick = lambda key: next((round(v, 1) for k, v in sn.items() if key in k.lower()), None)
    return {"t": time.time(), "chip": round(max(die), 1) if die else None, "chipAvg": round(sum(die) / len(die), 1) if die else None,
            "battery": pick("battery"), "ssd": pick("nand"), "state": d.get("thermal")}
def temp_watch():
    import threading
    def loop():
        while True:
            r = read_temps()
            if r: TEMPS.append(r); del TEMPS[:-240]
            time.sleep(30)
    threading.Thread(target=loop, daemon=True).start()

# ---------- Review of doubtful words, labelling progress, model downloads (13 Dec 2026)
import review as RV
MODELS_DL = {"Qwen3.8-27B-MLX-4bit": 16.08, "Qwen3.6-35B-A3B-MLX-4bit": 20.4, "Qwen4-35B-A3B-MLX-4bit": 32.2}
def downloads():
    base = os.path.expanduser("~/.lmstudio/models/lmstudio-community"); out = []
    for m, gb in MODELS_DL.items():
        d = os.path.join(base, m)
        if not os.path.isdir(d): continue
        size = sum(os.path.getsize(os.path.join(d, f)) for f in os.listdir(d)) / 1e9
        part = any(f.endswith(".part") for f in os.listdir(d))
        out.append({"name": m.replace("-MLX-4bit", ""), "gb": round(size, 2), "of": gb, "done": not part, "wanted": m.startswith("Qwen3.8")})
    return out
def labelling():
    d = os.path.join(RES, "labels_breviarium_1924")
    files = [f for f in os.listdir(d) if f.endswith(".json") and not f.startswith("_")] if os.path.isdir(d) else []
    probs = 0
    for f in files:
        try: probs += bool(json.load(open(os.path.join(d, f), encoding="utf-8")).get("problems"))
        except Exception: pass
    last = M.last(os.path.join(RES, "label_log.txt"))
    try: x = labels(); extra = {"avg": x["avg"], "eta": x["eta"], "ok": x["ok"], "bad": x["bad"], "goldDone": x["goldDone"], "goldOf": x["goldOf"], "failed": len(x["run"]["failed"])}
    except Exception: extra = {}
    return dict({"done": len(files), "of": _total(), "problems": probs, "last": last[0] if last else "", "state": M.state("Python.*omr_labe[l].py")}, **extra)
# ---------- Labelling detail for the Labels tab (14 Dec 2026)
import re as _re, unicodedata as _ud, collections as _co
LDIR = os.path.join(RES, "labels_breviarium_1924"); _GOLD = None; _LD = {}
def gold():
    """the 38 test feasts, keyed by the 1924 feast that holds their texts (gold_map.json: the 1924 book moved some days)"""
    global _GOLD
    if _GOLD is None:
        try:
            g = json.load(open(os.path.join(HERE, "gold.json"), encoding="utf-8"))
            try: mp = json.load(open(os.path.join(HERE, "gold_map.json")))
            except Exception: mp = {}
            _GOLD = {mp.get(k, k): v for k, v in g.items()}
        except Exception: _GOLD = {}
    return _GOLD
def _toks(t):
    t = _re.sub(r"(\w)-\s+(\w)", r"\1\2", t)          # words broken at a line end: "honorí- fico"
    t = _re.sub(r"\W+", " ", "".join(c for c in _ud.normalize("NFD", t.lower()) if not _ud.combining(c)))
    return [x for x in t.split() if len(x) >= 3]
def expected(blocks, pieces):
    """the label each block should have, where the eye-checked text says (None where it says nothing)"""
    P = {k: set(_toks(v)) for k, v in pieces.items()}; out = []
    for b in blocks:
        tk = _toks(b[2]); best = None
        if len(tk) >= 4:
            sc = sorted(((sum(1 for x in tk if x in s) / len(tk), -len(s), k) for k, s in P.items() if s), reverse=True)
            if sc and sc[0][0] >= 0.8: best = sc[0][2]
        out.append(best)
    return out
def _title(L):
    t = " ".join(b[2] for b in L["blocks"][:4] if b[0] == "title") or (L["blocks"][0][2] if L["blocks"] else "")
    return _re.sub(r"^\s*Die \d+ \w+\s*", "", t.replace("\n", " ")).strip()[:90]
def label_files():
    fs = sorted(f for f in os.listdir(LDIR) if f.endswith(".json") and not f.startswith("_")) if os.path.isdir(LDIR) else []
    sig = tuple((f, os.path.getmtime(os.path.join(LDIR, f))) for f in fs)
    if _LD.get("sig") == sig: return _LD["v"]
    G = gold(); feasts = []; ok = bad = 0; conf = _co.Counter(); counts = _co.Counter()
    for f in fs:
        try: L = json.load(open(os.path.join(LDIR, f), encoding="utf-8"))
        except Exception: continue
        key = f[:-5]; got = [b[0] for b in L["blocks"]]; counts.update(got)
        e = {"key": key, "title": _title(L), "pages": L.get("pages"), "blocks": len(got),
             "problems": L.get("problems") or [], "t": os.path.getmtime(os.path.join(LDIR, f))}
        if key in G:
            e["title"] = G[key][0]; o = b = 0
            for x, g in zip(expected(L["blocks"], G[key][1]), got):
                if x is None: continue
                if x == g: o += 1
                else: b += 1; conf[(x, g)] += 1
            ok += o; bad += b; e["gold"] = [o, b]
        feasts.append(e)
    v = {"feasts": feasts, "ok": ok, "bad": bad, "conf": [[a, b, n] for (a, b), n in conf.most_common(8)],
         "counts": counts.most_common(14), "goldDone": sum(1 for e in feasts if "gold" in e), "goldOf": len(G)}
    _LD.update(sig=sig, v=v); return v
def label_log():
    lines = M.last(os.path.join(RES, "label_log.txt"), 5000)
    i = max([j for j, l in enumerate(lines) if "feasts found" in l] or [0]); run = lines[i:]
    secs = []; retries = 0; failed = {}
    for l in run:
        m = _re.match(r"\S+ (\S+) pdf \d+-\d+: (\d+) blocks labelled in (\d+) s", l)
        if m: secs.append((int(m.group(3)), int(m.group(2)))); failed.pop(m.group(1), None); continue
        if ": retry (" in l: retries += 1; continue
        m = _re.match(r"\S+ (\S+): failed \((.*)\)", l)
        if m: failed[m.group(1)] = m.group(2)
    return {"started": run[0][:8] if run else "", "done": len(secs), "secs": secs, "retries": retries,
            "failed": [[k, v] for k, v in failed.items()], "tail": lines[-14:]}
def _total():
    """how many feasts the labeller found (its log says "N feasts found")"""
    for l in reversed(M.last(os.path.join(RES, "label_log.txt"), 3000)):
        m = _re.search(r"(\d+) feasts found", l)
        if m and "[test" not in l: return int(m.group(1))
    return 292
def labels():
    f = label_files(); g = label_log(); rec = g["secs"][-20:]
    avg = sum(s for s, _ in rec) / len(rec) if rec else None
    left = max(0, _total() - len(f["feasts"]) - len(g["failed"]))
    last = M.last(os.path.join(RES, "label_log.txt"))
    return dict(f, of=_total(), state=M.state("Python.*omr_labe[l].py"), last=last[0] if last else "",
                avg=avg, left=left, eta=(avg * left if avg is not None else None), run=dict(g, secs=None, n=len(g["secs"])),
                waiting="waiting" in (last[0] if last else ""))
def label_feast(key):
    p = os.path.join(LDIR, os.path.basename(key) + ".json")
    if not os.path.exists(p): return None
    L = json.load(open(p, encoding="utf-8")); G = gold()
    exp = expected(L["blocks"], G[key][1]) if key in G else [None] * len(L["blocks"])
    return {"key": key, "title": G[key][0] if key in G else _title(L), "pages": L.get("pages"), "model": L.get("model"),
            "problems": L.get("problems") or [], "blocks": [[b[0], b[2][:260], e] for b, e in zip(L["blocks"], exp)]}
def review_page(book, page, letters):
    pdf = dict(M.books()).get(book)
    dec = RV.decided(book)
    if page: n, ds = page, [x for x in RV.doubts(book, page) if (page, x["id"]) not in dec]
    else: n, ds = None, []
    if not ds: n, ds = RV.next_page(book, (page or 0) + (1 if page else 1))
    if letters: ds = [x for x in ds if RV.plain(x["dots"]) != RV.plain(x["vision"])] or ds
    return {"book": book, "page": n, "pages": RV.page_count(book), "doubts": ds, "stats": RV.stats(book), "pdf": bool(pdf)}

def status():
    batt = M.sh("pmset -g batt | tail -1"); pct = (re.findall(r"(\d+)%", batt) or ["?"])[0]
    charging = "charging" if "; charging" in batt else ("on charger, not charging" if "AC" in batt or "not charging" in batt else "on battery")
    log = M.last(os.path.join(RES, "log.txt")); g = M.last(os.path.join(HERE, "battery_guard.log"))
    h = history(); spp, duty, hours = speed(h); books = M.books(); order, hold = ordered(books); pdfs = dict(books)
    vis_running = M.sh("pgrep -fl 'Python.*omr_vision[a-z_]*.py'")
    rows, left = [], 0
    for name in order:
        if name in LJ.IDS:
            j = LJ.job(name); dn, tt, fin = LJ.state(name); src = next((r for r in rows if r["id"] == j[1]), None)
            srcdone = M.done(j[1]) >= M.total(pdfs.get(j[1], "")) if j[1] in pdfs else False
            rows.append({"id": name, "kind": "label", "name": j[3], "done": dn, "total": tt or 0, "fails": 0, "hold": name in hold,
                         "ready": j[4], "finished": fin, "source": j[1].replace("_", " "), "sourceRead": srcdone})
            continue
        d, t = M.done(name), M.total(pdfs[name])
        fails = len([f for f in os.listdir(os.path.join(RES, name)) if f.endswith(".fail")]) if os.path.isdir(os.path.join(RES, name)) else 0
        if name not in hold: left += max(0, t - d - fails)
        rows.append({"id": name, "name": name.replace("_", " "), "done": d, "total": t, "fails": fails, "hold": name in hold,
                     "vision": M.done("vision_" + name), "visionNow": name in vis_running})
    cur = h[0][1] if h else None
    curleft = next((max(0, r["total"] - r["done"] - r["fails"]) for r in rows if r["id"] == cur), 0)
    c = ctrl()
    try: bionic = [m.get("id") for m in json.loads(M.sh("curl --noproxy '*' -s -m 3 http://127.0.0.1:1235/v1/models")).get("data", [])]
    except Exception: bionic = None
    return {"time": time.strftime("%H:%M:%S"), "main": M.state(READERS.replace("(overnight|omr_)[a-z_]*", "overnight")),
            "guard": M.state("battery_guard.sh"), "battery": pct, "charging": charging, "watts": charger(),
            "now": log[0][9:] if log else "", "guardlast": g[0] if g else "", "books": rows, "current": cur, "spp": spp,
            "duty": duty, "hours": hours, "curleft": curleft, "left": left, "wanted": wanted(),
            "low": int(c.get("low", 10)), "high": int(c.get("high", 50)), "bionic": bionic, "labelling": labelling(), "downloads": downloads(), "review": RV.stats("breviarium_1924")}

def logs(which):
    f = {"main": os.path.join(RES, "log.txt"), "guard": os.path.join(HERE, "battery_guard.log"),
         "vision": os.path.join(RES, "vision_log.txt")}.get(which)
    return "\n".join(M.last(f, 80)) if f else ""

def page_text(book, n):
    f = os.path.join(RES, book, "p%04d.json" % n)
    try: raw = open(f, encoding="utf-8").read()
    except Exception: return None
    try:
        return "\n\n".join(b.get("text", "") for b in json.loads(raw) if b.get("category") not in ("Page-header", "Page-footer", "Picture"))
    except Exception: return raw

def page_png(book, n):
    import fitz
    pdf = dict(M.books()).get(book)
    if not pdf: return None
    d = fitz.open(os.path.join(HERE, "pdfs", pdf))
    if not 1 <= n <= len(d): return None
    return d[n - 1].get_pixmap(dpi=90).tobytes("png")

# ---------- Mac controls (13 Dec 2026): running apps, quit / force quit, keep awake, screen off, lock-in mode
PROTECT = {"com.anthropic.claudefordesktop", "com.apple.finder", "com.apple.loginwindow", "com.apple.dock", "com.apple.systemuiserver",
           "com.apple.WindowManager", "com.apple.controlcenter", "com.apple.notificationcenterui", "com.apple.Spotlight"}
def apps():
    """regular apps (with a Dock icon) now running: name, bundle, pid, CPU %, memory GB, protected"""
    out, cur = [], None
    for l in M.sh("lsappinfo list").splitlines():
        m = re.match(r'\s*\d+\) "(.*?)"', l)
        if m: cur = {"name": m.group(1)}; continue
        if cur is None: continue
        m = re.search(r'bundleID="([^"]*)"', l)
        if m: cur["bundle"] = m.group(1)
        m = re.search(r'pid = (\d+).*type="(\w+)"', l)
        if m:
            if m.group(2) == "Foreground": cur["pid"] = int(m.group(1)); out.append(cur)
            cur = None
    if out:
        ps = {int(p[0]): p for p in (l.split() for l in M.sh("ps -o pid=,pcpu=,rss= -p " + ",".join(str(a["pid"]) for a in out)).splitlines()) if len(p) == 3}
        for a in out:
            p = ps.get(a["pid"]); a["cpu"] = float(p[1]) if p else 0.0; a["mem"] = round(int(p[2]) / 1048576, 2) if p else 0.0
            b = a.get("bundle", ""); low = (b + a["name"]).lower()
            a["protected"] = b in PROTECT or any(k in low for k in ("bionic", "claude", "tailscale", "lmstudio", "lm studio"))
    return sorted(out, key=lambda a: -a["cpu"])
AWAKE = os.path.join(HERE, "awake.pid")
def awake_on():
    try: os.kill(int(open(AWAKE).read()), 0); return
    except Exception: pass
    p = subprocess.Popen(["caffeinate", "-ims"]); open(AWAKE, "w").write(str(p.pid))
def awake_off():
    try: os.kill(int(open(AWAKE).read()), 15)
    except Exception: pass
    open(AWAKE, "w").write("")
def awake():
    try: os.kill(int(open(AWAKE).read()), 0); return True
    except Exception: return False
def quit_app(pid, force=False):
    a = next((x for x in apps() if x["pid"] == pid), None)
    if not a: return 404, "That app is no longer running."
    if a["protected"]: return 403, "%s is needed for the reading or for Claude, so it can't be quit from here." % a["name"]
    if force:
        os.kill(pid, 15); return 200, "%s was told to close at once (unsaved work in it may be lost)." % a["name"]
    r = subprocess.run(["osascript", "-e", 'tell application id "%s" to quit' % a.get("bundle", "")], capture_output=True, text=True, timeout=15)
    if r.returncode: return 409, "%s did not quit (it may be asking to save something, or macOS needs permission). You can force quit it." % a["name"]
    return 200, "%s quit." % a["name"]
def pages_done():
    return sum(M.done(n) for n, _ in M.books())
def power_mode():
    m = re.search(r"(lowpowermode|powermode)\s+(\d)", M.sh("pmset -g")); return (m.group(1), int(m.group(2))) if m else (None, None)
def lockin(on):
    c = ctrl(); c["lockin"] = on
    if on: c["lockinSince"], c["lockinPages"] = time.time(), pages_done()
    save_ctrl(c); msg = []
    if on:
        awake_on(); msg.append("the Mac stays awake")
        subprocess.run(["pmset", "displaysleepnow"]); msg.append("the screen is off")
        vp = M.sh("pgrep -f 'Python.*omr_vision[a-z_]*.py'").split()
        if vp: subprocess.run(["kill", "-STOP"] + vp); msg.append("second readings paused")
        keep = set(c.get("lockinKeep", [])); gone = []
        for a in apps():
            if a.get("bundle") not in keep and not a["protected"]:
                code, m = quit_app(a["pid"]); gone.append(a["name"] if code == 200 else a["name"] + " (did not quit)")
        if gone: msg.append("closed " + ", ".join(gone))
        glog("lock-in mode ON (Joseph)"); return 200, "Lock-in mode on: " + "; ".join(msg) + "."
    awake_off()
    vp = M.sh("pgrep -f 'Python.*omr_vision[a-z_]*.py'").split()
    if vp and wanted() != "paused": subprocess.run(["kill", "-CONT"] + vp)
    glog("lock-in mode off (Joseph)"); return 200, "Lock-in mode off: the Mac may sleep normally again."
TRIED = set()
def lockin_watch():
    """while lock-in is on: every 2 minutes keep the Mac awake, close apps opened since (strict mode), and end lock-in
    by itself once the main reading has finished"""
    import threading
    def loop():
        while True:
            time.sleep(120)
            try:
                c = ctrl()
                if not c.get("lockin"): continue
                if M.state("Python.*overnight.py") == "not running":
                    lockin(False); glog("lock-in ended by itself: the main reading is not running (finished or stopped)"); continue
                awake_on()
                if c.get("strict", True):
                    keep = set(c.get("lockinKeep", []))
                    for a in apps():
                        if not a["protected"] and a.get("bundle") not in keep and a["pid"] not in TRIED:
                            code, m = quit_app(a["pid"]); glog("lock-in (strict): " + m)
                            if code != 200: TRIED.add(a["pid"])   # asked once; don't repeat every 2 minutes
            except Exception as e:
                glog("lock-in check failed: %s" % e)
    threading.Thread(target=loop, daemon=True).start()

def retry_failed(book):
    d = os.path.join(RES, book)
    if not os.path.isdir(d): return 404, "Nothing read yet in that book."
    n = 0
    for f in os.listdir(d):
        if f.endswith(".fail"): os.rename(os.path.join(d, f), os.path.join(d, f + ".tried-" + time.strftime("%m%d%H%M"))); n += 1
    return 200, "%d failed pages will be tried again." % n

def start_missing():
    """start reading and/or labelling if they are not running and have work left (each in its own session)"""
    out = []
    try:
        if M.state("Python.*overnigh[t].py") == "not running" and status()["left"] > 0:
            subprocess.Popen(["python3", "-W", "ignore", "overnight.py"], cwd=HERE, start_new_session=True,
                             stdout=open(os.path.join(RES, "run2.log"), "a"), stderr=subprocess.STDOUT); out.append("reading")
        lb = labelling()
        if M.state("Python.*omr_labe[l].py") == "not running" and lb.get("done", 0) < lb.get("of", 0):
            subprocess.Popen(["python3", "-W", "ignore", "omr_label.py"], cwd=HERE, start_new_session=True,
                             stdout=open(os.path.join(RES, "label_run.log"), "a"), stderr=subprocess.STDOUT); out.append("labelling")
    except Exception as e: glog("start_missing: %s" % e)
    return out


# ---------- 16 Dec 2026 (Joseph: "make it clear what's going on"): every process that belongs to this work, and one feed of
# everything that happened, from every log
FRIENDLY = [("overnight.py", "Book reading queue (dots.ocr)"), ("omr_label", "Labelling (AI model)"), ("omr_vision", "Second reading (Mac Vision)"),
            ("vision_pages", "Second reading (Mac Vision)"), ("battery_guard", "Battery guard"), ("monitor_web", "This control centre"),
            ("caffeinate", "Keep-awake"), ("tesseract", "Tesseract reader"), ("vocr", "Mac Vision reader"), ("vtemp", "Temperature sensor"),
            ("zoomcheck", "Close-up re-reading"), ("eyesheet", "Eye-check sheets"), ("eyechain", "Eye-check chain"), ("settle_zoom", "Settle re-read words"),
            ("readbook", "Book reading task"), ("pageindex", "Page index task"), ("agree.py", "Reading comparison task"), ("doubtcount", "Doubt count task"),
            ("LM Studio", "AI model server (LM Studio)"), ("lmstudio", "AI model server (LM Studio)"), ("Bionic", "AI model server (Bionic)")]
WATCH = re.compile(r"python|Python|tesseract|vocr|vtemp|battery_guard|caffeinate|lmstudio|LM Studio|Bionic|eyechain")
def procs():
    s_ = J.state(); jobpg = {x.get("pid"): (k, (J.job(k) or {}).get("title", k)) for k, x in s_.items()
                             if isinstance(x, dict) and x.get("status") in ("running", "paused") and x.get("pid")}
    out = []; me = os.getpid()
    for l in M.sh("ps -Ao pid=,ppid=,pgid=,stat=,etime=,pcpu=,rss=,command=").splitlines():
        p = l.split(None, 7)
        if len(p) < 8: continue
        pid, ppid, pgid = int(p[0]), int(p[1]), int(p[2]); cmd = p[7]
        if not (WATCH.search(cmd) or pgid in jobpg) or "Claude" in cmd or "desktop-commander" in cmd or "ps -Ao" in cmd: continue
        name = next((n for k, n in FRIENDLY if k in cmd), cmd.split("/")[-1][:40])
        job = jobpg.get(pgid)
        out.append({"pid": pid, "ppid": ppid, "pgid": pgid, "stat": p[3], "paused": "T" in p[3], "etime": p[4], "cpu": float(p[5]),
                    "mem": round(int(p[6]) / 1024), "cmd": cmd[:400], "name": name, "job": job[1] if job else None, "jobId": job[0] if job else None,
                    "control": pid != me and (HERE in cmd or pgid in jobpg) and "monitor_web" not in cmd})
    return sorted(out, key=lambda x: -x["cpu"])
def proc_signal(pid, how):
    x = next((p for p in procs() if p["pid"] == pid), None)
    if not x: return 404, "That process is no longer running."
    if not x["control"]: return 403, "Only processes of this work (in the overnight folder) can be controlled from here."
    sig = {"pause": "STOP", "resume": "CONT", "stop": "TERM"}[how]
    if how == "stop": subprocess.run(["kill", "-CONT", str(pid)])
    subprocess.run(["kill", "-" + sig, str(pid)]); glog("process %d (%s) %s by Joseph (control centre)" % (pid, x["name"], {"pause": "paused", "resume": "resumed", "stop": "stopped"}[how]))
    return 200, "%s (%d) %s." % (x["name"], pid, {"pause": "paused", "resume": "resumed", "stop": "told to stop"}[how])
LOGS = {"main": ("Book reading", os.path.join(RES, "log.txt")), "guard": ("Battery guard and your actions", os.path.join(HERE, "battery_guard.log")),
        "vision": ("Second reading (Vision)", os.path.join(RES, "vision_log.txt")), "label": ("Labelling", os.path.join(RES, "label_log.txt")),
        "eyechain": ("Eye-check chains", os.path.join(RES, "eyechain.log")), "tasks": ("Task queue events", J.EVF),
        "jserr": ("Control-centre page errors", os.path.join(RES, "monitor_jserr.log"))}
TIME = re.compile(r"^(?:(\d{4}-\d\d-\d\d) )?(\d\d):(\d\d)(?::(\d\d))?\s+(.*)$")
def events(n=160):
    import datetime as dt
    out = []
    for src, (title, f) in LOGS.items():
        if src == "jserr" or not os.path.exists(f): continue
        day = dt.date.fromtimestamp(os.path.getmtime(f)); prev = None
        for l in reversed(M.last(f, 60)):
            m = TIME.match(l)
            if not m: continue
            hh, mm, ss = int(m.group(2)), int(m.group(3)), int(m.group(4) or 0)
            if m.group(1): day = dt.date.fromisoformat(m.group(1))
            elif prev is not None and (hh, mm, ss) > prev: day -= dt.timedelta(days=1)
            prev = (hh, mm, ss)
            out.append({"t": dt.datetime(day.year, day.month, day.day, hh, mm, ss).timestamp(), "src": src, "srcName": title, "text": m.group(5)[:300]})
    for k in [j["id"] for j in J.catalogue()]:
        f = os.path.join(J.LOGD, k + ".log")
        if os.path.exists(f):
            for l in M.last(f, 400):
                if l.startswith("NOTE "): out.append({"t": os.path.getmtime(f), "src": "task:" + k, "srcName": (J.job(k) or {}).get("title", k), "text": l[5:300]})
    return sorted(out, key=lambda e: -e["t"])[:n]
def any_log(which, n=300):
    if which.startswith("task:"): return J.full_log(which[5:], n)
    f = LOGS.get(which, (None, None))[1]
    return "\n".join(M.last(f, n)) if f else ""

def control(q):
    BAD[:] = [t for t in BAD if time.time() - t < 600]
    if len(BAD) >= 5: return 429, "Too many wrong PINs: try again in 10 minutes."
    if str(q.get("pin", "")).strip() != open(PINF).read().strip(): BAD.append(time.time()); return 403, "Wrong PIN."
    a = q.get("action"); pids = M.sh("pgrep -f '%s'" % READERS).split()
    if a == "check": return 200, "PIN accepted."
    jid = q.get("id", "")
    if a == "jobstart": return J.start(jid, "started by Joseph")
    if a == "jobpause": return J.pause(jid)
    if a == "jobresume": return J.resume(jid)
    if a == "jobstop": return J.stop(jid)
    if a == "jobhold": return J.hold(jid, True)
    if a == "jobunhold": return J.hold(jid, False)
    if a == "jobqueue": return J.set_status(jid, "queued", "Queued: it runs when its turn comes.")
    if a == "jobskip": return J.set_status(jid, "done", "Marked as done (skipped).")
    if a in ("jobup", "jobdown", "jobtop", "jobbottom"): return J.move(jid, a[3:])
    if a == "jobsettings":
        J.set_settings(q.get("on"), q.get("parallel")); c = J.settings()
        return 200, "Task queue %s, up to %d at a time." % ("on" if c["on"] else "off (nothing new starts)", c["parallel"])
    if a in ("procpause", "procresume", "procstop"):
        try: return proc_signal(int(q.get("pid")), a[4:])
        except Exception as e: return 400, "Bad process: %s" % e
    if a == "lockin": return lockin(bool(q.get("on")))
    if a == "awake":
        (awake_on if q.get("on") else awake_off)(); return 200, "The Mac stays awake." if q.get("on") else "The Mac may sleep normally again."
    if a == "screenoff": subprocess.run(["pmset", "displaysleepnow"]); return 200, "Screen off (it saves power, so fewer charging pauses)."
    if a in ("quit", "forcequit"):
        try: return quit_app(int(q.get("pid")), a == "forcequit")
        except subprocess.TimeoutExpired: return 409, "The app did not answer. You can force quit it."
    if a == "lockinapps":
        c = ctrl(); c["lockinKeep"] = [b for b in q.get("apps", []) if isinstance(b, str)][:50]; save_ctrl(c); return 200, "Saved: lock-in mode keeps the ticked apps open and closes everything else."
    if a == "retry": return retry_failed(q.get("book", ""))
    if a == "fix":
        rec = {k: q.get(k) for k in ("book", "page", "id", "dots", "vision", "chosen", "line")}
        if not rec["book"] or not rec["page"] or rec["chosen"] is None: return 400, "Missing word."
        RV.save(rec["book"], rec); return 200, "Saved."
    if a == "strict":
        c = ctrl(); c["strict"] = bool(q.get("on")); save_ctrl(c)
        return 200, "Strict lock-in on: apps opened while locked in are closed too." if c["strict"] else "Strict lock-in off: only the apps open when you lock in are closed."
    if a == "pause":
        open(STATEF, "w").write("paused")
        if pids: subprocess.run(["kill", "-STOP"] + pids)
        J.pause_all()
        glog("paused by Joseph (control centre)"); return 200, "Paused: the book reading, the labelling and every running task stop where they are, and nothing new starts until you press Continue."
    if a == "resume":
        open(STATEF, "w").write("running"); open(os.path.join(HERE, "guard_state.txt"), "w").write("ok")   # your Continue overrides a charging pause
        if pids: subprocess.run(["kill", "-CONT"] + pids)
        J.resume_all()
        glog("continued by Joseph (control centre)")
        started = start_missing()
        pct = int((re.findall(r"(\d+)%", M.sh("pmset -g batt | tail -1")) or ["100"])[0]); low = int(ctrl().get("low", 10))
        return 200, "Continuing" + (" (started: %s)" % ", ".join(started) if started else "") + "." + (" The battery is at %d%%, so the battery guard will pause it again within a minute." % pct if pct <= low else "")
    if a == "start":
        if M.state(READERS.replace("(overnight|omr_)[a-z_]*", "overnight")) != "not running": return 409, "The main reading is already running."
        subprocess.Popen("cd '%s' && nohup python3 -W ignore overnight.py >> results/run2.log 2>&1 &" % HERE, shell=True)
        glog("main reading started by Joseph (control centre)"); return 200, "Started. It carries on from where it stopped."
    if a in ("up", "down", "top", "hold", "unhold"):
        names = [n for n, _ in M.books()] + LJ.IDS; book = q.get("book")
        if book not in names: return 400, "Unknown book or job."
        c = ctrl(); order, hold = ordered(M.books()); hold = set(hold)
        if a in ("up", "down", "top"):
            i = order.index(book); order.pop(i)
            order.insert(0 if a == "top" else max(0, i - 1) if a == "up" else min(len(order), i + 1), book)
            c["order"] = order
        else:
            (hold.add if a == "hold" else hold.discard)(book); c["hold"] = sorted(hold)
        save_ctrl(c); return 200, {"top": "Next in the queue (it switches at the next page).", "hold": "On hold: skipped until you release it.",
                                   "unhold": "Released.", "up": "Moved up.", "down": "Moved down."}[a]
    if a == "battery":
        try: low, high = int(q.get("low")), int(q.get("high"))
        except Exception: return 400, "Numbers please."
        if not (5 <= low <= 40 and low + 10 <= high <= 100): return 400, "Pause between 5 and 40%, and resume at least 10 points higher."
        c = ctrl(); c["low"], c["high"] = low, high; save_ctrl(c)
        glog("battery settings: pause at %d%%, resume at %d%% (Joseph)" % (low, high)); return 200, "Saved: pause at %d%%, resume at %d%%." % (low, high)
    if a == "vision":
        book = q.get("book")
        if book not in dict(M.books()): return 400, "Unknown book."
        subprocess.Popen("cd '%s' && nohup python3 -W ignore omr_vision_one.py '%s' >> results/omr_vision_one.log 2>&1 &" % (HERE, book), shell=True)
        return 200, "Second reading started for %s." % book.replace("_", " ")
    return 400, "Unknown action."

# ---------- 21 Dec 2026 (Joseph: "make sure the web view is online ... improve the web view a lot"): the project itself, first on the
# Overview: the check now running (project.json, written by Claude), the live site's own figures, and where this page can be opened
SITE = {}
def site_watch():
    """every 5 minutes: is dominicanrite.com answering, and its status figures (never waited for by a page)"""
    import threading
    def loop():
        while True:
            txt = M.sh("curl -s -m 20 https://dominicanrite.com/data/status.json")
            try: SITE.update(up=True, status=json.loads(txt), t=time.time())
            except Exception: SITE.update(up=False, t=time.time())
            time.sleep(300 if SITE.get("up") else 60)
    threading.Thread(target=loop, daemon=True).start()
def addresses():
    ips = re.findall(r"inet (\d+\.\d+\.\d+\.\d+)", M.sh("ifconfig"))
    ts = [i for i in ips if i.startswith("100.") and 64 <= int(i.split(".")[1]) <= 127]     # Tailscale's own range
    return {"lan": [i for i in ips if not i.startswith("127.") and not i.startswith("169.254.") and i not in ts], "tailscale": ts[0] if ts else None}
def project():
    try: check = json.load(open(os.path.join(HERE, "project.json"), encoding="utf-8"))
    except Exception: check = None
    return {"check": check, "site": SITE, "addr": addresses()}

def PAGE():   # read fresh on every visit (a file opened once can only be read once)
    with open(os.path.join(HERE, "control_centre.html"), encoding="utf-8") as f: return f.read()

def summary_html():
    """the key facts as plain HTML, written by the Mac, so the page shows them even if the phone's script fails"""
    try:
        d = status(); cur = next((b for b in d["books"] if b["id"] == d["current"]), None)
        eta = ""
        if d["spp"]:
            sec = d["curleft"] * d["spp"] / (d["duty"] or 1)
            eta = "; this book done about " + time.strftime("%a %H:%M", time.localtime(time.time() + sec))
        st = "paused by you" if d["wanted"] == "paused" else d["main"]
        book = ("%s: %d of %d pages" % (cur["name"], cur["done"], cur["total"])) if cur else "—"
        return ('<div class="card" id="static"><div class="lab">Status at %s</div><div class="big" style="font-size:17px">Reading %s</div>'
                '<div class="small">%s%s<br>Battery %s%% (%s)</div><div class="small" id="jsnote">Loading the live page…</div></div>'
                % (d["time"][:5], st, book, eta, d["battery"], d["charging"]))
    except Exception as e:
        return '<div class="card" id="static"><div class="small">Status unavailable: %s</div></div>' % e

class H(BaseHTTPRequestHandler):
    def send(s, code, body, typ):
        s.send_response(code); s.send_header("Content-Type", typ); s.send_header("Cache-Control", "no-store")
        s.send_header("Content-Length", str(len(body))); s.end_headers(); s.wfile.write(body)
    def do_GET(s):
        u = urlparse(s.path); q = {k: v[0] for k, v in parse_qs(u.query).items()}
        try:
            if u.path == "/status": return s.send(200, json.dumps(status()).encode(), "application/json")
            if u.path == "/apps": return s.send(200, json.dumps({"apps": apps(), "awake": awake(), "lockin": bool(ctrl().get("lockin")), "lockinApps": ctrl().get("lockinKeep", []), "strict": ctrl().get("strict", True), "since": ctrl().get("lockinSince"), "pagesAtLock": ctrl().get("lockinPages"), "pagesNow": pages_done(), "power": power_mode()}).encode(), "application/json")
            if u.path == "/review":
                return s.send(200, json.dumps(review_page(q.get("book", "breviarium_1924"), int(q.get("page") or 0), q.get("letters") == "1"), ensure_ascii=False).encode(), "application/json")
            if u.path == "/reviewimg":
                book = q.get("book", ""); pdf = dict(M.books()).get(book)
                box = [float(x) for x in q.get("box", "0,0,10,10").split(",")]
                return s.send(200, RV.crop(book, pdf, int(q.get("page", 1)), box), "image/png")
            if u.path == "/labels": return s.send(200, json.dumps(labels(), ensure_ascii=False).encode(), "application/json")
            if u.path == "/labelfeast":
                x = label_feast(q.get("key", ""))
                return s.send(200 if x else 404, json.dumps(x or {}, ensure_ascii=False).encode(), "application/json")
            if u.path == "/project": return s.send(200, json.dumps(project(), ensure_ascii=False).encode(), "application/json")
            if u.path == "/vitals": return s.send(200, json.dumps(vitals()).encode(), "application/json")
            if u.path == "/chant":
                p = os.path.join(HERE, "chant", "state.json"); return s.send(200, open(p, "rb").read() if os.path.exists(p) else b"{}", "application/json")
            if u.path == "/chantimg": return s.send(200, open(os.path.join(HERE, "chant", "sample.png"), "rb").read(), "image/png")
            if u.path == "/jobs": return s.send(200, json.dumps(J.listing(), ensure_ascii=False).encode(), "application/json")
            if u.path == "/procs": return s.send(200, json.dumps({"procs": procs()}).encode(), "application/json")
            if u.path == "/events": return s.send(200, json.dumps({"events": events(), "logs": [[k, v[0]] for k, v in LOGS.items()] + [["task:" + j["id"], "Task: " + j["title"]] for j in J.catalogue()]}, ensure_ascii=False).encode(), "application/json")
            if u.path == "/anylog": return s.send(200, any_log(q.get("which", "main"), int(q.get("n", 300))).encode(), "text/plain; charset=utf-8")
            if u.path == "/log": return s.send(200, logs(q.get("which", "main")).encode(), "text/plain; charset=utf-8")
            if u.path == "/text":
                t = page_text(q.get("book", ""), int(q.get("n", 0)))
                return s.send(200 if t is not None else 404, (t or "not read yet").encode(), "text/plain; charset=utf-8")
            if u.path == "/img":
                p = page_png(q.get("book", ""), int(q.get("n", 0)))
                return s.send(200, p, "image/png") if p else s.send(404, b"", "text/plain")
            if u.path == "/jserr":
                open(os.path.join(RES, "monitor_jserr.log"), "a").write(time.strftime("%H:%M:%S ") + json.dumps(q) + "\n")
                return s.send(204, b"", "text/plain")
            page = PAGE().replace("<!--STATIC-->", summary_html())
            return s.send(200, page.encode(), "text/html; charset=utf-8")
        except Exception as e:
            return s.send(500, ("error: %s" % e).encode(), "text/plain")
    def do_POST(s):
        try: q = json.loads(s.rfile.read(min(int(s.headers.get("Content-Length", 0)), 4000)) or b"{}")
        except Exception: q = {}
        code, msg = control(q) if s.path == "/control" else (404, "?")
        s.send(code, json.dumps({"msg": msg}).encode(), "application/json")
    def log_message(s, fmt, *a):
        try: open(os.path.join(RES, 'monitor_access.log'), 'a').write(time.strftime('%H:%M:%S ') + s.client_address[0] + ' ' + (fmt % a) + '\n')
        except Exception: pass

if __name__ == "__main__":
    lockin_watch(); temp_watch(); J.runner(); site_watch()
    ThreadingHTTPServer(("0.0.0.0", 8765), H).serve_forever()   # 0.0.0.0: reachable from phones on the same Wi-Fi
