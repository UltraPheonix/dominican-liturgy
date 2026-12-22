s=open('monitor_web.py',encoding='utf-8').read()
def R(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90]); s=s.replace(a,b)
R("def PAGE():",'''# ---------- 21 Dec 2026 (Joseph: "make sure the web view is online ... improve the web view a lot"): the project itself, first on the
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
    ips = re.findall(r"inet (\\d+\\.\\d+\\.\\d+\\.\\d+)", M.sh("ifconfig"))
    ts = [i for i in ips if i.startswith("100.") and 64 <= int(i.split(".")[1]) <= 127]     # Tailscale's own range
    return {"lan": [i for i in ips if not i.startswith("127.") and not i.startswith("169.254.") and i not in ts], "tailscale": ts[0] if ts else None}
def project():
    try: check = json.load(open(os.path.join(HERE, "project.json"), encoding="utf-8"))
    except Exception: check = None
    return {"check": check, "site": SITE, "addr": addresses()}

def PAGE():''')
R('            if u.path == "/vitals":','            if u.path == "/project": return s.send(200, json.dumps(project(), ensure_ascii=False).encode(), "application/json")\n            if u.path == "/vitals":')
R("lockin_watch(); temp_watch(); J.runner()","lockin_watch(); temp_watch(); J.runner(); site_watch()")
open('monitor_web_new.py','w',encoding='utf-8').write(s)
