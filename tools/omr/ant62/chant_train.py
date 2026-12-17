# chant_train.py (17 Dec 2026): trains the small model that reads the notes of the 1862 Antiphonary, on this Mac's graphics chip, with the PyTorch that
# LM Studio brings along (chant/train.sh). Its lessons are the lines the measuring reader read and the book's own custos confirmed (chant/chant_data.npz).
# Writes chant/state.json and chant/sample.png every few seconds; the Control Centre (section "Chant reader") shows them.
import sys, os, json, time, math, zlib, struct
import numpy as np, torch, torch.nn as nn, torch.nn.functional as F
HERE = os.path.dirname(os.path.abspath(__file__)); MIN = float(sys.argv[1]) if len(sys.argv) > 1 else 40; dev = "mps" if torch.backends.mps.is_available() else "cpu"
NC, RO, NR, CW = 6, -3, 13, 384; torch.manual_seed(1); rng = np.random.default_rng(1)
Z = np.load(os.path.join(HERE, "chant_data.npz")); off, KEY = Z["off"], Z["key"]; X = Z["x"]; X = np.stack([X >> 4, X & 15], 2).reshape(80, -1).astype(np.uint8) * 17
P = [[] for _ in KEY]; B = [[] for _ in KEY]
for i, c, r, x in Z["p"]: P[int(i)].append((int(c), int(r), float(x)))
for i, c, x in Z["b"]: B[int(i)].append((int(c), float(x)))
test = [i for i, k in enumerate(KEY) if k[1] % 20 == 7]; train = [i for i, k in enumerate(KEY) if k[1] % 20 != 7]
def blk(a, b, d=1): return nn.Sequential(nn.Conv2d(a, b, 3, padding=d, dilation=d, bias=False), nn.BatchNorm2d(b), nn.ReLU(inplace=True))
class Net(nn.Module):
    def __init__(s, c=48):
        super().__init__(); s.a = nn.Sequential(nn.Conv2d(1, 24, 5, stride=2, padding=2, bias=False), nn.BatchNorm2d(24), nn.ReLU(inplace=True))
        s.b = nn.Sequential(blk(24, c), blk(c, c), blk(c, c, 2), blk(c, c), blk(c, c, (1, 4)), blk(c, c, (2, 8)), blk(c, c)); s.h = nn.Conv2d(c, NC, (3, 1), padding=(1, 0)); s.v = nn.Conv1d(c * 2, 2, 3, padding=1)
    def forward(s, x):
        f = s.b(s.a(x)); o = s.h(f); z = torch.stack([o[:, :, min(39, 31 - 3 * (r + RO))] for r in range(NR)], 2); g = f[:, :, 13:32]
        return z, s.v(torch.cat([g.mean(2), g.amin(2)], 1))
def strip(i): return X[:, off[i]:off[i + 1]] if off[i + 1] <= X.shape[1] else X[:, off[i]:]
def batch(ids):
    n = len(ids); A = np.zeros((n, 1, 80, CW), np.float32); Y = np.zeros((n, NC, NR, CW // 2), np.float32); V = np.zeros((n, 2, CW // 2), np.float32); xs = np.arange(CW // 2)
    for q, i in enumerate(ids):
        a = strip(i); w = a.shape[1]; s = int(rng.integers(0, max(1, w - CW + 1))) & ~1; c = a[:, s:s + CW]; A[q, 0, :, :c.shape[1]] = c / 255.
        for k, r, x in P[i]:
            x -= s / 2; m = int(round(x))
            if -3 < x < CW // 2 + 3 and 0 <= r - RO < NR: l, h = max(0, m - 6), min(CW // 2, m + 7); Y[q, k, r - RO, l:h] = np.maximum(Y[q, k, r - RO, l:h], np.exp(-(xs[l:h] - x) ** 2 / 3.4))
        for k, x in B[i]:
            x -= s / 2; m = int(round(x))
            if -3 < x < CW // 2 + 3: l, h = max(0, m - 6), min(CW // 2, m + 7); V[q, k, l:h] = np.maximum(V[q, k, l:h], np.exp(-(xs[l:h] - x) ** 2 / 2))
    return [torch.from_numpy(t).to(dev) for t in (A, Y, V)]
def spoil(x):
    """the faults of the bad pages: specks, faded or swollen ink, dirt, blur, a torn piece"""
    n = x.shape[0]; u = torch.rand(n, 1, 1, 1, device=dev); g = F.interpolate(torch.rand(n, 1, 40, CW // 2, device=dev), size=(80, CW), mode="nearest"); h = torch.rand_like(x)
    lv = torch.rand(n, 1, 1, 1, device=dev) * .45
    x = torch.where(u < .25, x * (g > lv), x); x = torch.where((u >= .25) & (u < .4), x * (h > lv * .9), x)
    x = torch.where((u >= .4) & (u < .5), -F.max_pool2d(F.pad(-x, (0, 1, 0, 1)), 2, 1), x); x = torch.where((u >= .5) & (u < .62), F.max_pool2d(F.pad(x, (0, 1, 0, 1)), 2, 1), x)
    x = torch.where((u >= .62) & (u < .72), torch.maximum(x, (h > .985).float()), x); b = F.avg_pool2d(F.pad(x, (1, 1, 1, 1), mode="replicate"), 3, 1)
    w = torch.rand(n, 1, 1, 1, device=dev); x = torch.where(w < .35, b, x); p = torch.rand(n, 1, 1, 1, device=dev) * CW; col = torch.arange(CW, device=dev).view(1, 1, 1, -1); t = ((col > p) & (col < p + 18)) & (w > .8)
    x = torch.where(t, x * .35, x); sh = int(torch.randint(-1, 2, (1,))); return torch.roll(x, sh, 2) if torch.rand(1) < .4 else x
def focal(p, y):
    p = torch.sigmoid(p).clamp(1e-5, 1 - 1e-5); o = (y > .93).float(); return -((o * (1 - p) ** 2 * p.log()).sum() + ((1 - o) * (1 - y) ** 4 * p ** 2 * (1 - p).log()).sum()) / o.sum().clamp(min=1)
def peaks(z, th=.4):
    """heatmap (classes, places, x) -> [(class, place, x, strength)]"""
    z = torch.sigmoid(z); hd = torch.cat([z[:2].amax(0, keepdim=True), z[2:]], 0); m = (hd == F.max_pool2d(hd[None], (3, 5), 1, (1, 2))[0]) & (hd > th); o = []
    for c, r, x in m.nonzero().tolist():
        k = (0 if z[0, r, x] >= z[1, r, x] else 1) if c == 0 else c + 1; o.append((k, r + RO, x, float(hd[c, r, x])))
    return sorted(o, key=lambda q: q[2])
def read(net, i):
    a = strip(i); w = a.shape[1] // 2 * 2; t = torch.from_numpy(a[:, :w].astype(np.float32) / 255.)[None, None].to(dev); z, v = net(t); return peaks(z[0].cpu()), v[0]
def judge(net, ids):
    net.eval(); tot = miss = extra = place = kind = whole = 0
    with torch.no_grad():
        for i in ids:
            R = [p for p in read(net, i)[0] if p[0] < 2]; T = [p for p in P[i] if p[0] < 2]; used = set(); ok = True
            for k, r, x in T:
                tot += 1; c = [(abs(q[2] - x), j) for j, q in enumerate(R) if j not in used and abs(q[2] - x) <= 2.6 and abs(q[1] - r) <= 1]
                c = sorted(c, key=lambda q: (R[q[1]][1] != r, q[0]))
                if not c: miss += 1; ok = False; continue
                j = c[0][1]; used.add(j)
                if R[j][1] != r: place += 1; ok = False
                elif R[j][0] != k: kind += 1
            e = len(R) - len(used); extra += e; whole += ok and e == 0
    net.train(); return {"notes": tot, "miss": miss, "extra": extra, "place": place, "kind": kind, "acc": round(100 * (1 - min(1, (miss + extra + place) / max(1, tot))), 3), "lines": round(100 * whole / len(ids), 2)}
def png(a, f):
    h, w, _ = a.shape; raw = b"".join(b"\0" + a[y].tobytes() for y in range(h)); c = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    open(f + ".tmp", "wb").write(b"\x89PNG\r\n\x1a\n" + c(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + c(b"IDAT", zlib.compress(raw, 6)) + c(b"IEND", b"")); os.replace(f + ".tmp", f)
SHOW = [i for i in test if len(P[i]) > 28][:60:20]
def picture(net):
    net.eval(); L = []
    with torch.no_grad():
        for i in SHOW:
            a = 255 - strip(i); im = np.repeat(np.repeat(np.stack([a] * 3, 2), 2, 0), 2, 1).copy()
            for k, r, x, s in read(net, i)[0]:
                if k > 1: continue
                y, xx = (62 - 6 * r) * 2, int(x * 4 + 2); col = (200, 30, 35) if k == 0 else (30, 90, 220); im[max(0, y - 5):y + 5, max(0, xx - 5):xx + 5] = col
            L.append(im)
    w = max(m.shape[1] for m in L); png(np.concatenate([np.pad(m, ((0, 10), (0, w - m.shape[1]), (0, 0)), constant_values=255) for m in L], 0), os.path.join(HERE, "sample.png")); net.train()
def save(d): f = os.path.join(HERE, "state.json"); json.dump(d, open(f + ".tmp", "w")); os.replace(f + ".tmp", f)
net = Net().to(dev); opt = torch.optim.AdamW(net.parameters(), 3e-3, weight_decay=1e-4); t0 = time.time(); T = MIN * 60; it = 0; hist = []; L = []; last = -99; best = 0
S = {"phase": "training", "device": "this Mac's graphics chip" if dev == "mps" else "processor", "minutes": MIN, "train_lines": len(train), "test_lines": len(test), "train_notes": sum(p[0] < 2 for i in train for p in P[i]), "weights": sum(p.numel() for p in net.parameters()), "started": time.time()}
sub = test[::max(1, len(test) // 60)]
while True:
    el = time.time() - t0; u = min(1, el / T)
    for g in opt.param_groups: g["lr"] = 3e-3 * min(1, (it + 1) / 100) * (.5 * (1 + math.cos(math.pi * u)) + .004)
    if el - last > (6 if el < 120 else 15) or u >= 1:
        last = el; full = u >= 1; j = judge(net, test if full else sub); hist.append([round(el), j["acc"], round(float(np.mean(L[-50:])) if L else 0, 4), j["lines"]]); picture(net); sd = {k: v.cpu() for k, v in net.state_dict().items()}
        torch.save(sd, os.path.join(HERE, "model.pt"))
        if j["acc"] > best: best = j["acc"]; torch.save(sd, os.path.join(HERE, "model_best.pt"))
        S.update(step=it, elapsed=round(el), result=j, best=best, hist=hist, updated=time.time(), phase="finished" if full else "training"); save(S); print("PROGRESS %d %d minutes" % (round(el / 60), round(MIN)), flush=True); print("NOTE %.2f%% of the notes right on lines it has never seen" % j["acc"], flush=True)
        if full: break
    x, Y, V = batch(rng.choice(train, 48)); p, v = net(spoil(x)); l = focal(p, Y) + .5 * focal(v, V); opt.zero_grad(); l.backward(); nn.utils.clip_grad_norm_(net.parameters(), 5); opt.step(); it += 1
    if it % 5 == 0: L.append(float(l.detach()))
np.savez(os.path.join(HERE, "model.npz"), **{k: v.float().cpu().numpy() for k, v in net.state_dict().items()}); print("done", it)
