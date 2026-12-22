# jobs.py (16 Dec 2026): the general task queue of the control centre (Joseph: "stuff that just uses compute but not AI
# really, like scripts, or light AI"). A task is a command in jobs/catalogue.json; this module starts them in queue order,
# one or more at a time, pauses / resumes / stops a task's whole process group, and reads its progress from its own log:
#   a task prints "PROGRESS <done> <total> <unit>" and, if it likes, "NOTE <text>" lines (see tasks/_progress.py).
# State lives in jobs/state.json, events in jobs/events.log, each task's output in jobs/logs/<id>.log.
# The runner thread lives in monitor_web.py; tasks run in their own sessions, so they outlive a restart of the server.
import json, os, re, signal, subprocess, threading, time
HERE = os.path.dirname(os.path.abspath(__file__))
JD = os.path.join(HERE, "jobs"); LOGD = os.path.join(JD, "logs")
CAT, STF, EVF = (os.path.join(JD, f) for f in ("catalogue.json", "state.json", "events.log"))
os.makedirs(LOGD, exist_ok=True)
LOCK = threading.RLock(); RUN = {}; RATE = {}

def _load(p, d):
    try: return json.load(open(p, encoding="utf-8"))
    except Exception: return d
def catalogue(): return _load(CAT, [])
def state(): return _load(STF, {})
def save(s):
    tmp = STF + ".tmp"; json.dump(s, open(tmp, "w", encoding="utf-8"), indent=1, ensure_ascii=False); os.replace(tmp, STF)
def event(msg):
    with open(EVF, "a", encoding="utf-8") as f: f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + msg + "\n")
def ctrl():
    return _load(os.path.join(HERE, "control.json"), {})
def settings():
    j = ctrl().get("jobs", {}); return {"on": j.get("on", True), "parallel": max(1, min(6, int(j.get("parallel", 2))))}
def set_settings(on=None, parallel=None):
    c = ctrl(); j = c.setdefault("jobs", {})
    if on is not None: j["on"] = bool(on)
    if parallel is not None: j["parallel"] = max(1, min(6, int(parallel)))
    json.dump(c, open(os.path.join(HERE, "control.json"), "w"), indent=1)
def everything_paused():
    try: return open(os.path.join(HERE, "control_state.txt")).read().strip() == "paused"
    except Exception: return False
def charging_pause():
    try: return open(os.path.join(HERE, "guard_state.txt")).read().strip() == "charging"
    except Exception: return False

def order():
    cat = [j["id"] for j in catalogue()]; o = [i for i in state().get("_order", []) if i in cat]
    return o + [i for i in cat if i not in o]
def job(jid): return next((j for j in catalogue() if j["id"] == jid), None)
def st(s, jid): return s.setdefault(jid, {"status": "queued", "runs": 0})

def _ps():
    """{pid: (pgid, stat, pcpu, rss_kb, etime)} for every process"""
    out = {}
    try: txt = subprocess.run(["ps", "-Ao", "pid=,pgid=,stat=,pcpu=,rss=,etime="], capture_output=True, text=True, timeout=10).stdout
    except Exception: return out
    for l in txt.splitlines():
        p = l.split()
        if len(p) == 6:
            try: out[int(p[0])] = (int(p[1]), p[2], float(p[3]), int(p[4]), p[5])
            except Exception: pass
    return out
def alive(pid, ps=None):
    ps = ps if ps is not None else _ps(); x = ps.get(pid)
    return bool(x) and "Z" not in x[1]
def group(pid, ps):
    """CPU % and memory (MB) of a task's whole process group, and how many processes it has"""
    g = [v for v in ps.values() if v[0] == pid]
    return round(sum(v[2] for v in g), 1), round(sum(v[3] for v in g) / 1024), len(g)

def tail(jid, n=40, maxbytes=96000):
    p = os.path.join(LOGD, jid + ".log")
    try:
        with open(p, "rb") as f:
            f.seek(0, 2); size = f.tell(); f.seek(max(0, size - maxbytes))
            return f.read().decode("utf-8", "replace").splitlines()[-n:]
    except Exception: return []
PROG = re.compile(r"^PROGRESS (\d+) (\d+) ?(.*)$"); NOTE = re.compile(r"^NOTE (.*)$")
def progress(jid):
    done = total = None; unit = ""; note = ""; lines = tail(jid, 400)
    for l in reversed(lines):
        m = PROG.match(l)
        if m and done is None: done, total, unit = int(m.group(1)), int(m.group(2)), m.group(3).strip()
        m = NOTE.match(l)
        if m and not note: note = m.group(1)
        if done is not None and note: break
    shown = [l for l in lines if not PROG.match(l)][-14:]
    return done, total, unit, note, shown
def eta(jid, done, total, running):
    if done is None or not total: return None, None
    r = RATE.setdefault(jid, []); now = time.time()
    if running and (not r or r[-1][1] != done): r.append((now, done))
    r[:] = [x for x in r if now - x[0] < 900][-200:]
    if len(r) < 2 or r[-1][1] <= r[0][1]: return None, None
    rate = (r[-1][1] - r[0][1]) / (r[-1][0] - r[0][0])   # units per second over the last 15 minutes
    return round(rate * 60, 2), (round((total - done) / rate) if rate > 0 else None)

def waiting_for(j, s):
    return [d for d in j.get("after", []) if s.get(d, {}).get("status") != "done"]

def start(jid, why="queue"):
    with LOCK:
        j = job(jid); s = state(); x = st(s, jid)
        if not j: return 404, "No such task."
        if x.get("status") in ("running", "paused") and alive(x.get("pid", -1)): return 409, "%s is already running." % j["title"]
        lf = open(os.path.join(LOGD, jid + ".log"), "a", encoding="utf-8")
        lf.write("\n=== %s start (%s) ===\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), why)); lf.flush()
        env = dict(os.environ, PYTHONUNBUFFERED="1", PYTHONWARNINGS="ignore")
        p = subprocess.Popen(["/bin/zsh", "-c", j["cmd"]], cwd=HERE, stdout=lf, stderr=subprocess.STDOUT, start_new_session=True, env=env)
        RUN[jid] = p
        x.update(status="running", pid=p.pid, started=time.time(), ended=None, rc=None, runs=x.get("runs", 0) + 1, pausedByAll=False)
        save(s); event("task started: %s (%s)" % (j["title"], why)); return 200, "Started: %s." % j["title"]
def signal_group(jid, sig):
    x = state().get(jid, {}); pid = x.get("pid")
    if not pid or not alive(pid): return False
    try: os.killpg(pid, sig); return True
    except Exception:
        try: os.kill(pid, sig); return True
        except Exception: return False
def pause(jid, by_all=False):
    with LOCK:
        s = state(); x = st(s, jid)
        if x.get("status") != "running": return 409, "That task is not running."
        signal_group(jid, signal.SIGSTOP); x.update(status="paused", pausedByAll=by_all, pausedAt=time.time()); save(s)
        event("task paused: %s%s" % (job(jid)["title"], " (pause all)" if by_all else "")); return 200, "Paused."
def resume(jid):
    with LOCK:
        s = state(); x = st(s, jid)
        if x.get("status") != "paused": return 409, "That task is not paused."
        if not signal_group(jid, signal.SIGCONT): x.update(status="stopped"); save(s); return 409, "Its process has gone; start it again."
        x.update(status="running", pausedByAll=False); save(s); event("task resumed: %s" % job(jid)["title"]); return 200, "Resumed."
def stop(jid):
    with LOCK:
        s = state(); x = st(s, jid)
        if x.get("status") not in ("running", "paused"): return 409, "That task is not running."
        signal_group(jid, signal.SIGCONT); signal_group(jid, signal.SIGTERM)
        x.update(status="stopped", ended=time.time()); save(s); event("task stopped: %s" % job(jid)["title"])
        return 200, "Stopped. Start it again to carry on (tasks skip what they have already done)."
def set_status(jid, status, msg):
    with LOCK:
        s = state(); x = st(s, jid)
        if x.get("status") in ("running", "paused"): return 409, "Stop it first."
        x["status"] = status; save(s); return 200, msg
def hold(jid, on):
    with LOCK:
        s = state(); x = st(s, jid); x["held"] = bool(on); save(s)
        return 200, ("On hold: the queue skips it." if on else "Released.")
def move(jid, how):
    with LOCK:
        s = state(); o = order()
        if jid not in o: return 404, "No such task."
        i = o.index(jid); o.pop(i)
        o.insert(0 if how == "top" else max(0, i - 1) if how == "up" else len(o) if how == "bottom" else min(len(o), i + 1), jid)
        s["_order"] = o; save(s); return 200, {"top": "Moved to the top.", "up": "Moved up.", "down": "Moved down.", "bottom": "Moved to the bottom."}[how]
def pause_all():
    for jid, x in list(state().items()):
        if jid != "_order" and isinstance(x, dict) and x.get("status") == "running": pause(jid, by_all=True)
def resume_all():
    for jid, x in list(state().items()):
        if jid != "_order" and isinstance(x, dict) and x.get("status") == "paused" and x.get("pausedByAll"): resume(jid)

def tick():
    """every few seconds: notice tasks that ended, then start the next ones in the queue"""
    with LOCK:
        s = state(); ps = _ps(); changed = False
        for jid in order():
            x = s.get(jid)
            if not x or x.get("status") not in ("running", "paused"): continue
            p = RUN.get(jid); rc = p.poll() if p else (None if alive(x.get("pid", -1), ps) else -999)
            if rc is None: continue
            RUN.pop(jid, None); j = job(jid) or {"title": jid}
            x.update(status="done" if rc == 0 else "failed", rc=rc, ended=time.time()); changed = True
            event("task %s: %s%s" % ("finished" if rc == 0 else "failed", j["title"], "" if rc == 0 else " (exit %s)" % rc))
        if changed: save(s)
        cfg = settings()
        if not cfg["on"] or everything_paused() or charging_pause(): return
        running = sum(1 for k, x in s.items() if k != "_order" and isinstance(x, dict) and x.get("status") in ("running", "paused"))
        for jid in order():
            if running >= cfg["parallel"]: break
            j = job(jid); x = st(s, jid)
            if x.get("held") or x.get("status") != "queued" or waiting_for(j, s): continue
            start(jid); running += 1; s = state()
def runner():
    def loop():
        while True:
            try: tick()
            except Exception as e:
                try: event("runner error: %s" % e)
                except Exception: pass
            time.sleep(3)
    threading.Thread(target=loop, daemon=True).start()

def listing():
    s = state(); ps = _ps(); out = []
    for n, jid in enumerate(order()):
        j = job(jid); x = s.get(jid, {"status": "queued", "runs": 0}); stt = x.get("status", "queued")
        running = stt == "running"; done, total, unit, note, lines = progress(jid)
        if stt == "done" and total and done is not None and done < total: pass
        rate, left = eta(jid, done, total, running)
        cpu = mem = nproc = 0
        if stt in ("running", "paused") and x.get("pid"): cpu, mem, nproc = group(x["pid"], ps)
        wait = waiting_for(j, s)
        shown = stt
        if stt == "queued" and x.get("held"): shown = "held"
        elif stt == "queued" and wait: shown = "waiting"
        out.append(dict({k: j.get(k) for k in ("id", "title", "what", "kind", "cmd", "outputs", "after", "group")},
                        n=n + 1, status=shown, held=bool(x.get("held")), runs=x.get("runs", 0), started=x.get("started"),
                        ended=x.get("ended"), rc=x.get("rc"), pid=x.get("pid") if stt in ("running", "paused") else None,
                        done=done, total=total, unit=unit, note=note, log=lines, perMin=rate, left=left,
                        cpu=cpu, mem=mem, nproc=nproc, waitingFor=[(job(d) or {"title": d})["title"] for d in wait]))
    return {"jobs": out, "settings": settings(), "pausedAll": everything_paused(), "charging": charging_pause()}
def full_log(jid, n=400):
    return "\n".join(tail(jid, n, 400000))
def events(n=120):
    try:
        with open(EVF, "rb") as f:
            f.seek(0, 2); size = f.tell(); f.seek(max(0, size - 60000))
            return f.read().decode("utf-8", "replace").splitlines()[-n:]
    except Exception: return []
