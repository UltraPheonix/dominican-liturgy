#!/usr/bin/env python3
"""sky.py [OUT] [Hour ...]: the skies of the eight Hours (Joseph, 25 Dec 2026: "Can you make the sun and the moon look nicer", "Maybe make it
look a little more real", "Make the sun and moon look ablsoutely stunning"). No photograph is copied: each picture is computed as light, and only
then exposed like a film. The air is single scattering of sunlight (Rayleigh and Mie, with ozone) for the height of the sun at that Hour; the
clouds are fractal noise in perspective, brightest at their edges near the sun; a lake mirrors the sky and glitters under the light; rays fall
through the gaps of the clouds; the glare is the light itself spread in the eye. By night: the stars, the Milky Way, and a second picture
(<Hour>-moon) with only what the moon lights, shown as strongly as the moon is full that day (js/sky.js). SUN gives the place of the light.
Writes art/sky/*.webp (1920 x 1216). MOON=file also makes moon.webp from NASA's picture."""
import sys, os, numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, zoom, gaussian_filter, gaussian_filter1d
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); OUT = sys.argv[1] if len(sys.argv) > 1 else R + '/art/sky'
W, H = 1920, 1216; HZ = .56; TOP = 38.; WIDE = 45.5      # the horizon's height in the picture; degrees at its upper edge; degrees to each side
RE, RA, HR, HM = 6360e3, 6420e3, 7994., 1200.; BR = np.array([5.8e-6, 13.5e-6, 33.1e-6]); BM = 21e-6; OZ = np.array([.65e-6, 1.88e-6, .085e-6])
hz = int(H * HZ); EL = TOP * (1 - np.arange(hz) / hz) + .25
SUN = {'Laudes': (.30, .482), 'Prima': (.34, .37), 'Tertia': (.42, .30), 'Sexta': (.55, .25), 'Nona': (.68, .30), 'Vespera': (.72, .487), 'Completorium': (.34, .34), 'Matutinum': (.60, .27)}
YY, XX = np.mgrid[:H, :W].astype(float)
def atmosphere(sx, sy, mie=1., oz=1., g=.76, light=None, w=170, h=100, n=22, m=10):
    el, saz = TOP * (1 - sy / HZ), (sx - .5) * 2 * WIDE
    e = np.radians(np.linspace(TOP + .25, .3, h))[:, None] * np.ones((1, w)); a = np.radians(np.linspace(-WIDE, WIDE, w))[None, :] * np.ones((h, 1))
    v = lambda el, az: np.array([np.cos(np.radians(el)) * np.sin(np.radians(az)), np.sin(np.radians(el)), np.cos(np.radians(el)) * np.cos(np.radians(az))])
    d = np.stack([np.cos(e) * np.sin(a), np.sin(e), np.cos(e) * np.cos(a)], -1); s0 = v(el, saz); s = v(light if light is not None else el, saz)
    o = np.array([0, RE + 200., 0]); b = (d * o).sum(-1); t1 = -b + np.sqrt(b * b - (o @ o) + RA * RA); ds = t1 / n
    mu = (d * s0).sum(-1); pr = 3 / (16 * np.pi) * (1 + mu * mu); pm = 3 / (8 * np.pi) * (1 - g * g) * (1 + mu * mu) / ((2 + g * g) * (1 + g * g - 2 * g * mu) ** 1.5)
    dr = dm = 0; sr = np.zeros(d.shape); sm = np.zeros(d.shape)
    for i in range(n):
        p = o + d * ((i + .5) * ds)[..., None]; r = np.linalg.norm(p, axis=-1); hh = r - RE; hr = np.exp(-hh / HR) * ds; hm = np.exp(-hh / HM) * ds; dr = dr + hr; dm = dm + hm
        bs = (p * s).sum(-1); tl = (-bs + np.sqrt(bs * bs - r * r + RA * RA)) / m; lr = lm = 0
        for j in range(m):
            hq = np.maximum(np.linalg.norm(p + s * ((j + .5) * tl)[..., None], axis=-1) - RE, 0); lr = lr + np.exp(-hq / HR) * tl; lm = lm + np.exp(-hq / HM) * tl
        at = np.exp(-(BR * (lr + dr)[..., None] + OZ * oz * (lr + dr)[..., None] + BM * mie * 1.1 * (lm + dm)[..., None])); sr += at * hr[..., None]; sm += at * hm[..., None]
    L = 20 * (sr * BR * pr[..., None] + sm * BM * mie * pm[..., None]); return np.stack([np.clip(zoom(L[..., c], (hz / h, W / w), order=1), 0, None) for c in range(3)], -1)
def noise(beta, seed, n=1024):
    r = np.random.default_rng(seed); f = np.fft.fftfreq(n)[:, None] ** 2 + np.fft.fftfreq(n)[None, :] ** 2; f[0, 0] = 1; a = f ** (-beta / 4); a[0, 0] = 0
    x = np.real(np.fft.ifft2(a * np.exp(2j * np.pi * r.random((n, n))))); return (x - x.mean()) / x.std()
def layer(sun, seed, cover, soft, scale, thick=2.2, off=(0, 0), stretch=1., op=1., beta=3.1, detail=.16):
    """one sheet of cloud: how much it hides, how much light comes through it to its near side, how thin it is"""
    N = noise(beta, seed); D = noise(2.7, seed + 9); e = np.radians(EL)[:, None]; a = np.radians(np.linspace(-WIDE, WIDE, W))[None, :]
    z = 1 / np.tan(e + .05); X, Z = z * np.tan(a), z * np.ones((1, W)); far = np.clip((EL[:, None] - .8) / 4, 0, 1); sa = np.sin(np.radians((sun[0] - .5) * 2 * WIDE))
    def f(dx, dz):
        u, v = (X * scale + off[0] + dx) * 100 * stretch, (Z * scale + off[1] + dz) * 100
        w = map_coordinates(D, [v * 2.6, u * 2.6], order=1, mode='grid-wrap'); w2 = map_coordinates(D, [v * 7.1, u * 7.1], order=1, mode='grid-wrap')
        return np.clip((map_coordinates(N, [v + 5 * w, u + 7 * w], order=1, mode='grid-wrap') + detail * w + detail * .45 * w2 - cover) / soft, 0, 1)
    d0 = f(0, 0); lit = sum(f(sa * .035 * k, .028 * k) for k in (1, 2, 3, 4)); return (1 - np.exp(-3.2 * d0 * d0 - .8 * d0)) * far * op, np.exp(-thick * lit * .32), np.exp(-5 * d0), far
def toward(sun, tight):
    dx, dy = (XX[:hz] / W - sun[0]) * W, (YY[:hz] / H - sun[1]) * H; return np.exp(-np.hypot(dx, dy) / (tight * W))
def bars(L, sun, r, B, cl, lin):
    """long thin bars of cloud that cross the low sun: (height in radii from its middle, thickness, how much they hide, seed)"""
    for dy, th, op, sd in B:
        q = np.random.default_rng(sd); w1 = gaussian_filter1d(q.normal(0, 1, W + 400), 90)[200:-200]; w1 = w1 / np.abs(w1).max(); w2 = gaussian_filter1d(q.normal(0, 1, W + 400), 26)[200:-200]; w2 = w2 / np.abs(w2).max()
        y0 = sun[1] * H + dy * r + 5 * w1; t = th * (1 + .55 * w2) * np.exp(-((np.arange(W) - sun[0] * W + 60 * dy) / (W * .20)) ** 2) + .6; a = op * np.exp(-((YY[:hz] - y0[None]) / t[None]) ** 2); a = (a * np.clip(t[None] / th * 1.3, 0, 1))[..., None]
        d = np.exp(-np.hypot(XX[:hz] - sun[0] * W, (YY[:hz] - sun[1] * H) * 1.5) / (r * 2.2))[..., None]; L = L * (1 - a) + (np.array(cl) + np.array(lin) * d) * a
    return L
def disc(sun, r, soft=1.2):
    return np.clip((r - np.hypot(XX - sun[0] * W, YY - sun[1] * H)) / soft + .5, 0, 1)
def conifers(line, r, n, lo, hi):
    """a wood along a ridge: each tree a narrow spire with uneven boughs"""
    t = np.zeros(W); xs = np.sort(r.random(n) * W)
    for x in xs:
        h = lo + (hi - lo) * r.random() ** 2.2; w = h * r.uniform(.17, .26); i0, i1 = max(0, int(x - w)), min(W, int(x + w) + 1); q = np.arange(i0, i1); p = np.clip(1 - np.abs(q - x) / w, 0, 1) ** 1.25
        t[i0:i1] = np.maximum(t[i0:i1], h * p * (1 - .16 * r.random(i1 - i0)))
    return line - t
def ridge(k, base, amp, rough, seed):
    r = np.random.default_rng(seed); x = np.arange(W) / W; L = sum(np.sin(2 * np.pi * (x * q * .9 + r.random())) / q ** (rough * .55 + .35) * r.normal(1, .3) for q in range(1, 10)); L = (L - L.mean()) / np.abs(L).max()
    return (base - amp * L) * H - np.abs(gaussian_filter1d(r.normal(0, 1, W), 3)) * (1.2 + k), r
def land(sky, sun, sunrgb, glit, water, light, haze, spread=1.):
    """far hills, the lake with the sky in it, the near shores with their woods; all still light, not colour"""
    global MASK; mw_ = np.zeros((H, W)); ms_ = np.ones((H, W)); im = np.zeros((H, W, 3)); im[:hz] = sky; hc = gaussian_filter(sky[-20:].mean(0), (150, 0), mode='nearest') * haze; im[hz:] = hc[None]; g0 = np.array([.05, .07, .05]) * np.array(light)
    def put(line, col, soft=.5):
        a = np.clip(YY - line[None] + soft, 0, 1)[..., None]; im[:] = im * (1 - a) + col * a; mw_[:] = mw_ * (1 - a[..., 0]); ms_[:] = ms_ * (1 - a[..., 0])
    for k, (base, amp, mix) in enumerate([(HZ - .006, .020, .80), (HZ + .006, .022, .58), (HZ + .016, .017, .38)]):
        line, r = ridge(k, base, amp, 1.8, 310 + k); dep = np.clip((YY - line[None]) / (H * .05), 0, 1)[..., None]; put(line, g0 * (1 - mix) + hc[None] * mix * (.94 + .16 * dep))
    # the lake: each row the mirrored sky, drawn out by the ripples; then the glitter
    y0 = int((HZ + .030) * H); rows = np.arange(y0, H); dist = 1 / (rows - hz + 6.)[:, None]; rp = noise(2.0, 400); rp2 = noise(1.5, 401); u = np.arange(W)[None]
    px, pz = (u - W / 2) * dist * 9, dist * 9000 * np.ones((1, W)); wav = map_coordinates(rp, [pz * 3.2, px * 9], order=1, mode='grid-wrap') + .6 * map_coordinates(rp2, [pz * 9, px * 30], order=1, mode='grid-wrap')
    src = 2 * hz - rows[:, None] * 1.0 - (rows - hz)[:, None] * .7 + wav * (2.5 + (rows - hz)[:, None] * .055); soft_ = gaussian_filter(im[:hz + 14], (2.2, 5, 0)); mir = np.stack([map_coordinates(soft_[..., c], [np.clip(src, 0, hz + 12), np.clip(u + wav * 3, 0, W - 1)], order=1) for c in range(3)], -1)
    fres = np.clip(1.0 - (rows - y0) / (H * .55), .42, .95)[:, None, None]; W_ = mir * fres * water + np.array([.004, .010, .014]) * np.array(light) * (1 - fres)
    wid = (.012 + .10 * (rows - hz)[:, None] / (H * .3)) * W * spread; col = np.exp(-((u - sun[0] * W) / wid) ** 2); th = 1.35 - .5 * col + .22 * (rows - y0)[:, None] / (H * .25); sp = np.clip(wav - th, 0, None) ** 1.25 * col
    W_ = W_ + (sp * 9 + col * .10)[..., None] * np.array(sunrgb) * glit;
    shore = y0 + gaussian_filter1d(np.random.default_rng(5).normal(0, 1, W), 40) * 9; a = np.clip(rows[:, None] - shore[None] + .5, 0, 1)[..., None]; im[y0:] = im[y0:] * (1 - a) + W_ * a; mw_[y0:] = np.maximum(mw_[y0:], a[..., 0]); ms_[y0:] = ms_[y0:] * (1 - a[..., 0])
    x = np.arange(W) / W
    for k, (base, slope, amp, mix, n, lo, hi, bright) in enumerate([(HZ + .108, .085, .018, .07, 420, 6, 20, .66), (HZ + .175, -.13, .026, .045, 300, 12, 50, .50), (HZ + .285, .05, .03, .012, 260, 18, 64, .26)]):
        line, r = ridge(3, base, amp, 1.7, 340 + k); line = line + np.where(slope > 0, np.clip((x - .20) / .42, 0, 1), np.clip((.80 - x) / .42, 0, 1)) * abs(slope) * H
        if n: line = conifers(line, r, n, lo, hi)
        tx = noise(1.1, 77 + k); tx = .6 * np.tile(tx, (2, 2))[:H, :W] + .55 * np.tile(noise(2.4, 87 + k), (2, 2))[:H, :W]; dep = np.clip((YY - line[None]) / (H * .12), 0, 1); put(line, g0[None, None] * (bright * np.clip(1 + .20 * tx, .3, 2) * (1.12 - .72 * dep))[..., None] * (1 - mix) + hc[None] * mix, .5)
    MASK = np.stack([mw_, ms_, np.zeros_like(mw_)], -1); return im
def rays(im, sun, k, n=72, reach=.62, thr=1.0):
    """light through the gaps: the bright sky drawn out along the lines that run from the sun"""
    q = 4; s = np.clip(im[::q, ::q] - thr, 0, 6); s[hz // q:] = 0; h, w = s.shape[:2]; y, x = np.mgrid[:h, :w].astype(float); cx, cy = sun[0] * w, sun[1] * h; acc = np.zeros_like(s); f = 1.
    for i in range(n):
        t = 1 - reach * i / n; pts = [cy + (y - cy) * t, cx + (x - cx) * t]
        acc += f * np.stack([map_coordinates(s[..., c], pts, order=1, mode='nearest') for c in range(3)], -1); f *= .968
    acc /= n; fade = np.clip(1 - (YY - (HZ + .03) * H) / (H * .05), 0, 1)[..., None]; return im + k * fade * np.stack([zoom(gaussian_filter(acc[..., c], 1.2), (H / h, W / w), order=1)[:H, :W] for c in range(3)], -1)
def glare(im, k=1., star=0., sun=None, c0=None):
    """what a very bright light does in the eye and the lens: a tight bloom, a wide veil, and at noon a faint star"""
    b = np.clip(im - 1.1, 0, 40); o = im.copy()
    for s, a in ((3, .30), (9, .20), (26, .13), (70, .085), (190, .050)):
        q = max(1, s // 6); t = b[::q, ::q]; o += k * a * np.stack([zoom(gaussian_filter(t[..., c], s / q), (H / t.shape[0], W / t.shape[1]), order=1)[:H, :W] for c in range(3)], -1)
    if star:
        dx, dy = XX - sun[0] * W, YY - sun[1] * H; rr = np.hypot(dx, dy) + 1; st = 0; r = np.random.default_rng(2)
        for i in range(9):
            a = np.pi * i / 9 + .17; d = np.abs(dx * np.sin(a) - dy * np.cos(a)); st = st + np.exp(-(d / (1.0 + rr * .006)) ** 1.1) * np.exp(-rr / (W * r.uniform(.035, .085))) * r.uniform(.5, 1)
        o += star * st[..., None] * np.array(c0)
    return o
def film(L, ex, sat=1.12, lift=0.):
    x = L * ex; x = x * (2.51 * x + .03) / (x * (2.43 * x + .59) + .14); x = np.clip(x, 0, 1) ** (1 / 2.2); m = (x * np.array([.3, .59, .11])).sum(-1, keepdims=True); return np.clip(m + (x - m) * sat + lift, 0, 1)
COL = {}; MASK = None
def save(name, im, q=70):
    r = np.random.default_rng(3); im = np.clip(im * 255 + (r.random((H, W, 1)) - .5) * 2.2, 0, 255).astype('uint8'); os.makedirs(OUT, exist_ok=True); p = '%s/%s.webp' % (OUT, name); Image.fromarray(im).save(p, quality=q, method=6)
    COL[name] = ['#%02x%02x%02x' % tuple(im[a:b].reshape(-1, 3).mean(0).astype(int)) for a, b in ((0, 90), (hz - 60, hz - 5), (H - 140, H))]; print(name, os.path.getsize(p) // 1024, 'KB')
C = dict
DAY = {   # haze, ozone, the height that gives the light its colour; the sun: size, light, colour; the clouds' light, shade, lining; the lake; the land's light; haze on it; rays, glare, star, exposure, colour
  'Laudes': C(mie=1.0, oz=5, light=3.2, r=60, sun=(12, 5.6, 1.5), bars=[(-.34, 7, .80, 3), (.20, 11, .90, 4), (.66, 8, .85, 6), (1.7, 7, .7, 7), (-1.6, 6, .5, 8)], cl=(1.35, .50, .27), sh=(.17, .13, .22), lin=(9, 4.2, 1.7), tight=.13, glit=3.6, water=.92, land=(1.0, .62, .62), haze=.55, rays=.6, glare=2.3, star=0, ex=.74, sat=1.12,
     clouds=[C(seed=21, cover=.40, soft=1.45, scale=.75, thick=2.8, stretch=.42, op=.82), C(seed=5, cover=.80, soft=1.1, scale=.6, thick=2.2, off=(3, 1), op=.8)]),
  'Prima': C(mie=.55, oz=3, light=None, r=34, sun=(60, 48, 30), cl=(1.5, 1.08, .76), sh=(.34, .38, .52), lin=(5, 3.8, 2.4), tight=.11, glit=1.3, water=.9, land=(1.5, 1.25, 1.0), haze=.7, rays=.35, glare=.55, star=.5, ex=.60, sat=1.18,
     clouds=[C(seed=33, cover=.42, soft=1.3, scale=.8, thick=2.4, stretch=.5, op=.9, off=(2, 0)), C(seed=5, cover=.95, soft=1.0, scale=.7, thick=2.4, op=.9, off=(6, 1))]),
  'Tertia': C(mie=.22, oz=1, light=34, r=28, sun=(80, 76, 66), cl=(1.75, 1.66, 1.52), sh=(.44, .56, .78), lin=(3, 2.8, 2.4), tight=.10, glit=1.2, water=.86, land=(2.4, 2.4, 1.9), haze=.72, rays=.2, glare=.5, star=.9, ex=.60, sat=1.2,
     clouds=[C(seed=8, cover=.52, soft=.95, scale=.95, thick=2.7, op=.97, off=(5, 2)), C(seed=61, cover=1.0, soft=.9, scale=.9, thick=2.6, op=.95, off=(1, 1))]),
  'Sexta': C(mie=.16, oz=1, light=62, r=28, sun=(90, 88, 80), cl=(1.9, 1.84, 1.74), sh=(.46, .60, .86), lin=(3, 2.9, 2.6), tight=.10, glit=1.2, water=.86, land=(3.0, 3.0, 2.3), haze=.74, rays=.2, glare=.5, star=1.1, ex=.58, sat=1.2,
     clouds=[C(seed=44, cover=.80, soft=.9, scale=1.0, thick=2.6, op=.97), C(seed=12, cover=.4, soft=3.2, scale=.5, thick=.4, stretch=.3, op=.25)]),
  'Nona': C(mie=.30, oz=1, light=36, r=29, sun=(80, 70, 52), cl=(1.75, 1.52, 1.2), sh=(.42, .50, .68), lin=(3.4, 2.8, 2.0), tight=.11, glit=1.35, water=.88, land=(2.5, 2.2, 1.6), haze=.72, rays=.3, glare=.55, star=.75, ex=.60, sat=1.2,
     clouds=[C(seed=61, cover=.55, soft=1.0, scale=.9, thick=2.8, op=.97, off=(3, 3)), C(seed=33, cover=.9, soft=1.0, scale=.8, thick=2.6, op=.9, off=(4, 2))]),
  'Vespera': C(mie=1.05, oz=6, light=2.5, r=70, sun=(12, 4.2, .85), bars=[(-.46, 7, .80, 13), (.06, 13, .92, 14), (.54, 9, .88, 16), (-1.5, 7, .65, 17), (1.35, 6, .6, 18)], cl=(1.5, .42, .18), sh=(.16, .10, .19), lin=(9.5, 3.4, 1.2), tight=.15, glit=4.4, water=.95, land=(.9, .5, .55), haze=.45, rays=.75, glare=2.5, star=0, ex=.80, sat=1.14,
     clouds=[C(seed=72, cover=.30, soft=1.3, scale=.8, thick=2.8, stretch=.4, op=.88), C(seed=17, cover=.72, soft=1.1, scale=.55, thick=2.2, off=(1, 4), op=.82)])}
def day(n, p):
    s = SUN[n]; L = atmosphere(*s, mie=p['mie'], oz=p['oz'], light=p['light']); low = p['r'] > 50
    lim = np.clip(1 - (np.hypot(XX[:hz] - s[0] * W, YY[:hz] - s[1] * H) / p['r']) ** 2, 0, 1) ** .22; down = np.clip((YY[:hz] - s[1] * H) / p['r'] * .5 + .5, 0, 1)[..., None] if low else 0
    L = L + (disc(s, p['r'])[:hz] * lim)[..., None] * np.array(p['sun']) * (1 - np.array([.18, .48, .66]) * down)
    near = toward(s, p['tight'])[..., None]
    for c in p['clouds']:
        al, T, thin, far = layer(s, **c); col = np.array(p['cl']) * T[..., None] + np.array(p['sh']) * (.6 + .4 * thin)[..., None] + np.array(p['lin']) * near * (thin ** .7 * .9 + .10)[..., None]
        fa = far[..., None] * np.ones((1, W, 1)); col = col * (.35 + .65 * fa) + L * np.clip(1 - fa, 0, 1) * .65; L = L * (1 - al[..., None]) + col * al[..., None]
    if low: L = bars(L, s, p['r'], p['bars'], np.array(p['cl']) * .42, np.array(p['lin']) * .16)
    im = land(L, s, np.array(p['sun']) / 12, p['glit'], p['water'], p['land'], p['haze']); im = rays(im, s, p['rays'], thr=1.3 if low else 2.2); im = glare(im, p['glare'], p['star'], s, np.array(p['sun']) / max(p['sun'])); save(n, film(im, p['ex'], p['sat']))
def night(n, top, bot, seed, st, warm):
    s = SUN[n]; y = (np.arange(hz) / hz)[:, None, None] * np.ones((1, W, 1)); L = np.array(top) * (1 - y ** 1.5) + np.array(bot) * y ** 1.5; r = np.random.default_rng(st)
    ax = (XX[:hz] * .50 + YY[:hz] * 1.0 - H * (.62 if n == 'Matutinum' else .74)) / (H * .135); cl = np.tile(noise(2.5, 19), (1, 2))[:hz, :W]; du = np.tile(noise(2.2, 23), (1, 2))[:hz, :W]
    band = np.exp(-ax ** 2) * np.clip(1 + .55 * cl, 0, None); dust = np.exp(-((ax + .12 * du) / .30) ** 2) * np.clip(.55 + .5 * du, 0, 1); mw = np.clip(band * (1 - .75 * dust), 0, None) * (1 - y[..., 0] ** 3); L = L + mw[..., None] * np.array([.0125, .0120, .0165]) + (np.exp(-(ax / .5) ** 2) * mw)[..., None] * np.array([.008, .0055, .004])
    S = np.zeros((hz, W, 3)); G = np.zeros((hz, W, 3))
    for i in range(5200):
        x, yy = r.integers(3, W - 3), int(r.random() * (hz - 60)) + 1
        if i > 2200 and r.random() > mw[yy, x] * 1.3: continue
        b = min(.010 * (r.random() + .006) ** -1.0, 1.4); c = np.array([(1, .86, .70), (.76, .86, 1), (1, 1, 1), (.88, .94, 1)][i % 4]) * b * (1 - (yy / hz) ** 5); S[yy, x] += c
        if b > .09: G[yy, x] += c
    L = L + gaussian_filter(S, (.7, .7, 0)) * 4.4 + gaussian_filter(G, (1.2, 1.2, 0)) * 3.2 + gaussian_filter(G, (5, 5, 0)) * 3.0
    al, T, thin, far = layer(s, seed, .55, 1.8, .7, thick=1.6, stretch=.4, op=.62); L = L * (1 - al[..., None]) + np.array([.004, .005, .010]) * al[..., None]
    dark = (.012, .017, .028); im = land(L, s, (0, 0, 0), 0, .8, dark, .85); save(n, film(glare(im, .4), 1.9, 1.24), 78)
    # what the moon lights: the edges of the clouds, the haze about it, the path on the lake, a breath on the hills
    near, wide = toward(s, .10)[..., None], toward(s, .30)[..., None]; m = np.array([.92, .95, 1.0]); M = m * (near * .085 + wide ** 2 * .020); M = M + al[..., None] * (m * near * (.50 * thin + .16)[..., None] + m * wide * (.10 * T + .05 * thin)[..., None])
    im = land(M, s, m * .60, 1.0, 1.0, (.10, .13, .19), .6); save(n + '-moon', np.clip(film(glare(im, .8), 1.0, 1.0) - .055, 0, 1) * 1.058, 62)
if __name__ == '__main__':
    want = sys.argv[2:]
    for n, p in DAY.items():
        if not want or n in want: day(n, p)
    for n, a in (('Matutinum', ((.0018, .0036, .0125), (.013, .022, .046), 91, 5, 0)), ('Completorium', ((.0030, .0042, .0165), (.034, .026, .052), 57, 8, 1))):
        if not want or n in want: night(n, *a)
    if MASK is not None: Image.fromarray((MASK * 255).astype('uint8')).resize((960, 608), Image.LANCZOS).save(OUT + '/mask.webp', quality=60, method=6); print('mask', os.path.getsize(OUT + '/mask.webp') // 1024, 'KB')
    # the moon: NASA/Goddard Space Flight Center Scientific Visualization Studio, "Full Moon" (Lunar Reconnaissance Orbiter), GSFC_20171208_Archive_e001861; in the public domain
    f = os.environ.get('MOON')
    if f:
        Z = 420; m = Image.open(f).convert('RGB'); a = np.asarray(m).astype(float); g = a.max(-1) > 18; ys, xs = np.where(g); m = m.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)).resize((Z, Z), Image.LANCZOS)
        a = np.asarray(m).astype(float) / 255; l = gaussian_filter(a, (1.1, 1.1, 0)); a = np.clip(a + .55 * (a - l), 0, 1); a = np.clip((a - .16) * 1.42 + .13, 0, 1) ** .90; yy, xx = np.mgrid[:Z, :Z] - (Z - 1) / 2; rr = np.hypot(yy, xx) / (Z / 2)
        a = a * np.array([1.0, .978, .925]) * (1 - .22 * rr[..., None] ** 6); al = np.clip((1 - rr) * Z / 2 - .3, 0, 1); Image.fromarray(np.dstack([np.clip(a, 0, 1) * 255, al * 255]).astype('uint8'), 'RGBA').save(OUT + '/moon.webp', quality=84, method=6); print('moon', os.path.getsize(OUT + '/moon.webp') // 1024, 'KB')
    # small pictures of the Hours, for Today and for the way to the next Hour
    for n in SUN:
        if os.path.exists('%s/%s.webp' % (OUT, n)):
            t = Image.open('%s/%s.webp' % (OUT, n)).convert('RGB')
            if n in ('Matutinum', 'Completorium'):
                b = Image.open('%s/%s-moon.webp' % (OUT, n)).convert('RGB'); from PIL import ImageChops; t = ImageChops.screen(t, b.point(lambda v: int(v * .8))).convert('RGBA'); q = int(W * .062); mo = Image.open(OUT + '/moon.webp').convert('RGBA').resize((q, q), Image.LANCZOS)
                yy, xx = np.mgrid[:H, :W]; gl = np.exp(-(np.hypot(xx - SUN[n][0] * W, yy - SUN[n][1] * H) / (W * .040)) ** 1.1) * 150; t = Image.fromarray(np.clip(np.asarray(t.convert('RGB')).astype(float) + gl[..., None] * np.array([.80, .84, 1.0]), 0, 255).astype('uint8')).convert('RGBA')
                t.alpha_composite(mo, (int(SUN[n][0] * W - q / 2), int(SUN[n][1] * H - q / 2))); t = t.convert('RGB')
            t.crop((int(W * max(0, min(.42, SUN[n][0] - .29))), int(H * .10), int(W * (max(0, min(.42, SUN[n][0] - .29)) + .58)), int(H * .74))).resize((528, 369), Image.LANCZOS).save('%s/%s-s.webp' % (OUT, n), quality=70, method=6)
    print(COL)
