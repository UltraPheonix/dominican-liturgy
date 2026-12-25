#!/usr/bin/env python3
"""The site on this machine, for trying things out:  python3 tools/speed/serve.py [port 8791]
The pages load min/*.js and min/*.css (tools/speed/min.js). A plain web server would show the scripts as they were last written there; this one
looks first whether a source (js/*.js, *.css) has changed since, and writes min/ afresh, so what is tried is always what stands in the sources."""
import glob, http.server, os, subprocess, sys, threading
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); lock = threading.Lock(); seen = [0]
def fresh():
    m = max((os.path.getmtime(f) for f in glob.glob(R + '/js/*.js') + glob.glob(R + '/*.css') + glob.glob(R + '/*.html') + [R + '/sw.js']), default=0)
    with lock:
        if m > seen[0]: subprocess.run(['node', R + '/tools/speed/min.js'], stdout=subprocess.DEVNULL); seen[0] = max([m] + [os.path.getmtime(f) for f in glob.glob(R + '/*.html') + [R + '/sw.js']])
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=R, **k)
    def do_GET(self):
        if self.path.split('?')[0].endswith(('.html', '/', 'sw.js')) or self.path.startswith('/min/'): fresh()
        super().do_GET()
    def end_headers(self): self.send_header('Cache-Control', 'no-cache'); super().end_headers()
    def log_message(self, *a): pass
if __name__ == '__main__':
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 8791; print('http://127.0.0.1:%d/today.html' % p, flush=True)
    http.server.ThreadingHTTPServer(('127.0.0.1', p), H).serve_forever()
