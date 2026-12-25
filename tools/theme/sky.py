#!/usr/bin/env python3
"""sky.py [OUT] [Hour ...]: the skies of the eight Hours (Joseph, 25 Dec 2026: "Can you make the sun and the moon look nicer", "Maybe make it
look a little more real"). Nothing here is copied from a photograph: each sky is computed. The colour of the air is single scattering of sunlight
(Rayleigh and Mie, with ozone) along each line of sight, for the height of the sun at that Hour; the clouds are fractal noise seen in
perspective and lit from the sun's side; under them the same hills all day long, paler the further they lie. The sun and the moon are not in the
pictures: js/sky.js puts them where the light of each picture comes from (SUN below, given as parts of the picture's width and height).
Writes art/sky/<Hour>.webp (1200 x 760)."""
import sys, os, numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, zoom, gaussian_filter
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); OUT = sys.argv[1] if len(sys.argv) > 1 else R + '/art/sky'
W, H = 1200, 760; HZ = .56; TOP = 38.; WIDE = 45.5      # the horizon's height in the picture; degrees at its upper edge; degrees to each side
RE, RA, HR, HM = 6360e3, 6420e3, 7994., 1200.
BR = np.array([5.8e-6, 13.5e-6, 33.1e-6]); BM = 21e-6; OZ = np.array([.65e-6, 1.88e-6, .085e-6])
hz = int(H * HZ); EL = TOP * (1 - np.arange(hz) / hz) + .25
def atmosphere(sx, sy, mie=1., oz=1., g=.76, light=None, w=150, h=90, n=20, m=10):
    """radiance of the clear sky above the horizon; the sun stands at (sx, sy) of the picture; light: the height that gives its colour, if another"""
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
    L = 20 * (sr * BR * pr[..., None] + sm * BM * mie * pm[..., None])
    return np.stack([np.clip(zoom(L[..., c], (hz / h, W / w), order=1), 0, None) for c in range(3)], -1)
def noise(beta, seed, n=1024):
    r = np.random.default_rng(seed); f = np.fft.fftfreq(n)[:, None] ** 2 + np.fft.fftfreq(n)[None, :] ** 2; f[0, 0] = 1; a = f ** (-beta / 4); a[0, 0] = 0
    x = np.real(np.fft.ifft2(a * np.exp(2j * np.pi * r.random((n, n))))); return (x - x.mean()) / x.std()
def clouds(sky, seed, cover, soft, scale, sun, amb, saz, thick=2.2, off=(0, 0), stretch=1., op=1., silver=.0, beta=3.1):
    N = noise(beta, seed); D = noise(2.7, seed + 9); e = np.radians(EL)[:, None]; a = np.radians(np.linspace(-WIDE, WIDE, W))[None, :]
    z = 1 / np.tan(e + .05); X, Z = z * np.tan(a), z * np.ones((1, W)); far = np.clip((EL[:, None] - .8) / 4, 0, 1)
    def f(dx, dz):
        u, v = (X * scale + off[0] + dx) * 100 * stretch, (Z * scale + off[1] + dz) * 100
        w = map_coordinates(D, [v * 2.6, u * 2.6], order=1, mode='grid-wrap'); return np.clip((map_coordinates(N, [v + 5 * w, u + 7 * w], order=1, mode='grid-wrap') + .16 * w - cover) / soft, 0, 1)
    d0 = f(0, 0); lit = sum(f(np.sin(np.radians(saz)) * .035 * k, .028 * k) for k in (1, 2, 3, 4)); T = np.exp(-thick * lit * .32); al = (1 - np.exp(-3.2 * d0 * d0 - .8 * d0)) * far * op
    c = np.array(sun)[None, None] * (T + np.exp(-6 * d0) * silver)[..., None] + np.array(amb)[None, None] * (.62 + .38 * (1 - d0))[..., None]
    c = c * (.35 + .65 * far)[..., None] + sky * (.65 * (1 - far))[..., None]; return sky * (1 - al[..., None]) + c * al[..., None]
def ground(sky, light, dark=1., haze=.8):
    """the hills: ridge behind ridge, each taking the colour of the air at the horizon by its distance"""
    im = np.zeros((H, W, 3)); im[:hz] = sky; hc = gaussian_filter(sky[-14:].mean(0), (110, 0), mode='nearest'); g_ = hc.mean(-1, keepdims=True); hc = (hc * .72 + g_ * .28) * haze; im[hz:] = hc[None]; y = np.arange(H)[:, None]; x = np.arange(W) / W
    tex = noise(1.7, 77)[:H, :] * .55 + noise(1.2, 78)[:H, :] * .45; tex = np.tile(tex, (1, 2))[:, :W]
    for k, (base, amp, rough, mix) in enumerate([(HZ - .008, .020, 1.9, .80), (HZ + .008, .030, 1.8, .56), (HZ + .040, .040, 1.75, .32), (HZ + .090, .045, 1.7, .15), (HZ + .175, .055, 1.6, .05), (HZ + .300, .060, 1.55, .0)]):
        r = np.random.default_rng(300 + k); L = sum(np.sin(2 * np.pi * (x * q * .9 + r.random())) / q ** (rough * .55 + .35) * r.normal(1, .3) for q in range(1, 9)); L = (L - L.mean()) / np.abs(L).max()
        t = gaussian_filter(r.normal(0, 1, W), 1.2) * (.0006 + .0011 * k) + gaussian_filter(r.normal(0, 1, W), 5) * .0022 * k ** .6; line = (base - amp * L * .8 - np.abs(t)) * H
        inside = np.clip(y - line[None] + .5, 0, 1); depth = np.clip((y - line[None]) / (H * .10), 0, 1); g = np.array([.055, .075, .050]) * dark * (1 + .16 * tex * (.3 + .17 * k))[..., None] * np.array(light)[None, None] * (1.12 - .42 * depth)[..., None]
        mixd = (mix * (1 + .22 * depth))[..., None]; c = g * (1 - mixd) + hc[None] * mixd; im = im * (1 - inside[..., None]) + c * inside[..., None]
    return im
def grade(L, k, sat, gam=2.2):
    L = np.clip(1 - np.exp(-L * k), 0, 1) ** (1 / gam); m = (L * np.array([.3, .59, .11])).sum(-1, keepdims=True); L = np.clip(m + (L - m) * sat, 0, 1); return L * (1 - .12 * (1 - L)) # a touch more depth
COL = {}
def save(name, im, q=72):
    r = np.random.default_rng(3); im = np.clip(im * 255 + (r.random(im.shape) - .5) * 1.4, 0, 255).astype('uint8'); COL[name] = ['#%02x%02x%02x' % tuple(im[a:b].reshape(-1, 3).mean(0).astype(int)) for a, b in ((0, 60), (hz - 40, hz - 5), (H - 90, H))]; os.makedirs(OUT, exist_ok=True); p = '%s/%s.webp' % (OUT, name); Image.fromarray(im).save(p, quality=q, method=6); print(name, os.path.getsize(p) // 1024, 'KB')
SUN = {'Laudes': (.30, .482), 'Prima': (.34, .37), 'Tertia': (.42, .30), 'Sexta': (.55, .25), 'Nona': (.68, .30), 'Vespera': (.72, .495), 'Completorium': (.34, .34), 'Matutinum': (.60, .27)}
if __name__ == '__main__':
    C = dict
    J = {   # haze, ozone, the height of the light, exposure, colour, light on the hills, darkness of the hills and the haze over them; then the cloud layers
      'Laudes': (1.0, 5, 3.5, 1.7, 1.55, (1.0, .62, .55), .5, .42, [C(seed=21, cover=.35, soft=1.5, scale=.75, sun=(1.35, .52, .30), amb=(.20, .15, .25), thick=2.8, silver=.55, stretch=.42, op=.8), C(seed=5, cover=.85, soft=1.2, scale=.6, sun=(1.5, .66, .38), amb=(.24, .18, .27), thick=2.2, silver=.4, off=(3, 1), op=.75)]),
      'Prima': (.5, 3, None, 1.0, 1.5, (1.7, 1.25, .85), .9, .62, [C(seed=33, cover=.45, soft=1.4, scale=.8, sun=(1.35, 1.0, .72), amb=(.40, .42, .56), thick=2.4, silver=.2, stretch=.55, op=.88, off=(2, 0))]),
      'Tertia': (.25, 1, 34, .92, 1.5, (2.5, 2.35, 1.8), 1., .66, [C(seed=8, cover=.5, soft=1.0, scale=.95, sun=(1.35, 1.28, 1.18), amb=(.44, .55, .76), thick=2.6, op=.95, off=(5, 2))]),
      'Sexta': (.18, 1, 62, .88, 1.5, (3.0, 2.95, 2.3), 1., .66, [C(seed=44, cover=.85, soft=.95, scale=1.0, sun=(1.5, 1.46, 1.4), amb=(.44, .57, .80), thick=2.4, op=.95), C(seed=12, cover=.3, soft=3.2, scale=.5, sun=(1.0, 1.0, 1.0), amb=(.3, .4, .55), thick=.4, stretch=.3, op=.3)]),
      'Nona': (.32, 1, 36, .94, 1.5, (2.6, 2.2, 1.6), 1., .66, [C(seed=61, cover=.62, soft=1.05, scale=.9, sun=(1.4, 1.24, 1.02), amb=(.42, .50, .68), thick=2.8, op=.95, off=(3, 3))]),
      'Vespera': (1.1, 6, 2.6, 1.9, 1.6, (1.0, .5, .45), .45, .30, [C(seed=72, cover=.25, soft=1.4, scale=.8, sun=(1.5, .44, .20), amb=(.19, .11, .20), thick=2.8, silver=.6, stretch=.4, op=.85), C(seed=17, cover=.8, soft=1.2, scale=.55, sun=(1.4, .48, .24), amb=(.19, .12, .22), thick=2.2, silver=.4, off=(1, 4), op=.75)])}
    want = sys.argv[2:]
    for n, (mie, oz, light, ex, sat, gl, dk, hh, CL) in J.items():
        if want and n not in want: continue
        L = atmosphere(*SUN[n], mie=mie, oz=oz, light=light)
        for c in CL: L = clouds(L, saz=(SUN[n][0] - .5) * 2 * WIDE, **c)
        save(n, grade(ground(L, gl, dk, hh), ex, sat))
    # the night: deep blue, a little lighter over the hills; stars by their brightness; thin cloud in the moon's light
    for n, top, bot, seed, op, st in (('Matutinum', (.0035, .0065, .022), (.020, .030, .066), 91, .55, 5), ('Completorium', (.008, .009, .030), (.075, .046, .085), 57, .6, 8)):
        if want and n not in want: continue
        y = np.linspace(0, 1, hz)[:, None, None] * np.ones((1, W, 1)); L = np.array(top) * (1 - y ** 1.7) + np.array(bot) * y ** 1.7; r = np.random.default_rng(st); S = np.zeros((hz, W, 3))
        band = np.exp(-((np.arange(W)[None] * .42 + np.arange(hz)[:, None] - 380) / 90.) ** 2) * (1 + .5 * gaussian_filter(noise(2.6, 19)[:hz, :].repeat(2, 1)[:, :W], 1)); L = L + np.clip(band, 0, None)[..., None] * np.array([.0032, .0036, .0052])
        for i in range(900):
            xx, yy = r.integers(1, W - 1), int(r.random() ** 1.15 * (hz - 40)); b = .012 * (r.random() + .02) ** -1.05; c = np.array([(1, .9, .78), (.82, .9, 1), (1, 1, 1)][i % 3]) * min(b, .9); fade = 1 - (yy / hz) ** 4
            S[yy, xx] += c * fade
            if b > .10: S[yy - 1:yy + 2, xx - 1:xx + 2] += c * fade * .30
        S = gaussian_filter(S, (.55, .55, 0)) * 2.6; L = clouds(L + S, seed, .35, 2.2, .7, (.060, .068, .10), (.012, .016, .034), (SUN[n][0] - .5) * 2 * WIDE, thick=1.4, stretch=.4, op=op)
        save(n, grade(ground(L, (.16, .19, .28), .5), 1.35, 1.15), 80)
    # the moon: NASA/Goddard Space Flight Center Scientific Visualization Studio, "Full Moon" (Lunar Reconnaissance Orbiter), GSFC_20171208_Archive_e001861; in the public domain
    f = os.environ.get('MOON')
    if f:
        m = Image.open(f).convert('RGB'); a = np.asarray(m).astype(float); g = a.max(-1) > 18; ys, xs = np.where(g); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); m = m.crop((x0, y0, x1 + 1, y1 + 1)).resize((224, 224), Image.LANCZOS)
        a = np.asarray(m).astype(float) / 255; a = np.clip(a * 1.22, 0, 1) ** .92 * np.array([1.0, .985, .945]); yy, xx = np.mgrid[:224, :224] - 111.5; al = np.clip(111.2 - np.hypot(yy, xx), 0, 1)
        Image.fromarray(np.dstack([np.clip(a, 0, 1) * 255, al * 255]).astype('uint8'), 'RGBA').save(OUT + '/moon.webp', quality=84, method=6); print('moon', os.path.getsize(OUT + '/moon.webp') // 1024, 'KB')
    print(COL)
