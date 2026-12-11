"""Esnaf Sokağı — kâğıt-kesim karakter motoru.

Her karakter katmanlı kâğıt parçalarıyla çizilir: düz renk + kâğıt dokusu +
açık renkli kesim kenarı + yumuşak gölge. Sprite'lar önbelleğe alınır.

    from karakter import ciz
    img = ciz("hayri", gorunus="on", ifade="mutlu", agiz="A", goz="acik", poz="normal")

gorunus: on | yan        ifade: normal | mutlu | kizgin | saskin | uzgun
agiz:    kapali | hafif | A | E | O | U | M      goz: acik | kapali
poz:     normal | el (el kaldırır) | tepsi (yalnız yusuf) | gozluk (yalnız nermin)
"""
from functools import lru_cache
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

W, H = 500, 900          # karakter birim tuvali (ayak y=880)
SS = 2                   # süpersampling
INK = "#3b2418"          # koyu kahve mürekkep (göz, ağız)

KARAKTERLER = {
    "hayri": dict(ad="Hayri Usta", yas=62, ten="#e8b48c", boy=600, govde=190, gobek=1.0,
                  ust="#f4efe3", katman="#7d8a80", pantolon="#4b4f57", ayakkabi="#3a2a20",
                  sac="hayri", bacak=150),
    "cemil": dict(ad="Berber Cemil", yas=38, ten="#d9a07a", boy=650, govde=140, gobek=0.0,
                  ust="#f6f2ea", katman="#8e2b33", pantolon="#2b2b30", ayakkabi="#1f1a17",
                  sac="cemil", bacak=200),
    "yusuf": dict(ad="Çaycı Yusuf", yas=19, ten="#e2ad86", boy=690, govde=118, gobek=0.0,
                  ust="#d98a3a", katman="#f7f4ee", pantolon="#3e4c5e", ayakkabi="#2e2a26",
                  sac="yusuf", bacak=230),
    "nermin": dict(ad="Nermin Abla", yas=45, ten="#e6b08a", boy=610, govde=160, gobek=0.35,
                   ust="#6f7d4a", katman="#d7a24a", pantolon="#5a4636", ayakkabi="#3a2a20",
                   sac="nermin", bacak=150, etek=True),
    "zeynep": dict(ad="Zeynep", yas=24, ten="#efc09a", boy=630, govde=130, gobek=0.0,
                   ust="#6d8fb3", katman="#e9dcc4", pantolon="#3d4a6b", ayakkabi="#efe7da",
                   sac="zeynep", bacak=190),
}
IFADELER = ["normal", "mutlu", "kizgin", "saskin", "uzgun"]
AGIZLAR = ["kapali", "hafif", "A", "E", "O", "U", "M"]


def _hex(c):
    if isinstance(c, tuple):
        return c[:3]
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def _ton(c, f):
    r, g, b = _hex(c)
    if f >= 1:
        return tuple(int(v + (255 - v) * (f - 1)) for v in (r, g, b))
    return tuple(int(v * f) for v in (r, g, b))


_RNG = np.random.default_rng(7)
_DOKU = None


def _doku(w, h):
    """Kâğıt lifi dokusu (0.90-1.0 çarpan), bir kez üretilir."""
    global _DOKU
    if _DOKU is None or _DOKU.shape[0] < h or _DOKU.shape[1] < w:
        n = _RNG.normal(0, 1, (h // 4 + 1, w // 4 + 1)).astype(np.float32)
        n = np.array(Image.fromarray(((n * 20) + 128).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32)
        lif = _RNG.normal(0, 1, (h, w)).astype(np.float32) * 6
        _DOKU = (0.95 + (n - 128) / 128 * 0.04 + lif / 255).clip(0.88, 1.0)
    return _DOKU[:h, :w]


class Kagit:
    """Parçaları sırayla gölgeli kâğıt katmanı olarak yapıştırır."""

    def __init__(self, w=W, h=H, ss=SS):
        self.s = ss
        self.img = Image.new("RGBA", (w * ss, h * ss), (0, 0, 0, 0))

    def P(self, pts):
        return [(x * self.s, y * self.s) for x, y in pts]

    def _maske(self, ciz_fn):
        m = Image.new("L", self.img.size, 0)
        ciz_fn(ImageDraw.Draw(m), self.s)
        return m

    def parca(self, renk, ciz_fn, golge=True, kenar=True):
        m = self._maske(ciz_fn)
        bb = m.getbbox()
        if not bb:
            return
        pad = 14 * self.s
        x0, y0 = max(bb[0] - pad, 0), max(bb[1] - pad, 0)
        x1, y1 = min(bb[2] + pad, m.width), min(bb[3] + pad, m.height)
        mc = m.crop((x0, y0, x1, y1))
        if golge:
            g = mc.filter(ImageFilter.GaussianBlur(4 * self.s)).point(lambda v: v * 0.42)
            gl = Image.new("RGBA", mc.size, (40, 20, 10, 0))
            gl.putalpha(g)
            self.img.alpha_composite(gl, (x0 + 3 * self.s, y0 + 5 * self.s))
        r, g_, b = _hex(renk) if isinstance(renk, str) else renk
        d = _doku(mc.width, mc.height)
        arr = np.empty((mc.height, mc.width, 4), np.uint8)
        arr[..., 0] = (r * d).astype(np.uint8)
        arr[..., 1] = (g_ * d).astype(np.uint8)
        arr[..., 2] = (b * d).astype(np.uint8)
        arr[..., 3] = np.array(mc)
        lay = Image.fromarray(arr, "RGBA")
        if kenar:  # kesik kâğıdın açık lifli kenarı
            ic = mc.filter(ImageFilter.MinFilter(2 * self.s + 1))
            rim = ImageChops.subtract(mc, ic)
            ac = Image.new("RGBA", mc.size, _ton(renk, 1.35) + (0,))
            ac.putalpha(rim.point(lambda v: v * 0.55))
            lay.alpha_composite(ac)
        self.img.alpha_composite(lay, (x0, y0))

    def cizgi(self, renk, ciz_fn):
        """Gölgesiz, kenarsız ince detay (göz, ağız, kaş)."""
        lay = Image.new("RGBA", self.img.size, (0, 0, 0, 0))
        ciz_fn(ImageDraw.Draw(lay), self.s, _hex(renk) + (255,))
        self.img.alpha_composite(lay)

    def sonuc(self):
        return self.img.resize((self.img.width // self.s, self.img.height // self.s), Image.LANCZOS)


def _el(k, x, y, ten, sol=False):
    """Eldiven el + ayrı başparmak (yuvarlak top el değil)."""
    yon = -1 if sol else 1
    k.parca(ten, lambda d, s: d.rounded_rectangle([( x - 15) * s, (y - 12) * s, (x + 15) * s, (y + 22) * s], 12 * s, fill=255))
    k.parca(ten, lambda d, s: d.ellipse([(x + yon * 13 - 7) * s, (y - 8) * s, (x + yon * 13 + 7) * s, (y + 10) * s], fill=255), golge=False)
    k.cizgi(_ton(ten, 0.7), lambda d, s, c: [d.line([((x - 6 + i * 6) * s, (y + 12) * s), ((x - 6 + i * 6) * s, (y + 20) * s)], fill=c, width=2 * s) for i in range(3)])


def _kol(k, omuz, dirsek, el, kalin, renk, ten, sol=False):
    for a, b in ((omuz, dirsek), (dirsek, el)):
        def f(d, s, a=a, b=b):
            d.line([(a[0] * s, a[1] * s), (b[0] * s, b[1] * s)], fill=255, width=int(kalin * s))
            for p in (a, b):
                d.ellipse([(p[0] - kalin / 2) * s, (p[1] - kalin / 2) * s, (p[0] + kalin / 2) * s, (p[1] + kalin / 2) * s], fill=255)
        k.parca(renk, f)
    _el(k, el[0], el[1] + 14, ten, sol)


def _yuz(k, cx, cy, r, ten, ifade, agiz, goz, yan, kac=None):
    """Göz, kaş, burun, ağız. Ağız asla çeneyi geçmez (cy+0.62r sınırı)."""
    ex = [0.42] if yan else [-0.36, 0.36]
    off = 0.28 * r if yan else 0
    gw, gh = 0.15 * r, 0.2 * r
    if ifade == "saskin":
        gw, gh = gw * 1.25, gh * 1.3
    for e in ex:
        x, y = cx + e * r + off * 0.3, cy - 0.05 * r
        if goz == "kapali" or (ifade == "mutlu" and agiz == "kapali" and False):
            k.cizgi(INK, lambda d, s, c, x=x, y=y: d.arc([(x - gw) * s, (y - gh * 0.6) * s, (x + gw) * s, (y + gh * 0.6) * s], 10, 170, fill=c, width=int(3 * s)))
        else:
            k.cizgi("#fbf7ef", lambda d, s, c, x=x, y=y: d.ellipse([(x - gw) * s, (y - gh) * s, (x + gw) * s, (y + gh) * s], fill=c))
            px = x + (0.04 * r if yan else 0)
            k.cizgi(INK, lambda d, s, c, x=px, y=y: d.ellipse([(x - 0.085 * r) * s, (y - 0.06 * r) * s, (x + 0.085 * r) * s, (y + 0.12 * r) * s], fill=c))
            k.cizgi("#ffffff", lambda d, s, c, x=px, y=y: d.ellipse([(x + 0.01 * r) * s, (y - 0.03 * r) * s, (x + 0.05 * r) * s, (y + 0.01 * r) * s], fill=c))
        # kaş: iç uç yüz merkezine bakan uç. kizgin = iç uç aşağı, uzgun = iç uç yukarı
        by = y - gh - 0.12 * r
        ic_yon = -1 if (x > cx and not yan) else 1   # iç ucun x yönü
        if yan:
            ic_yon = -1
        ic = (x + ic_yon * gw * 1.1, by)
        dis = (x - ic_yon * gw * 1.1, by)
        egim = {"kizgin": 0.11, "uzgun": -0.11}.get(ifade, 0) * r
        ic = (ic[0], ic[1] + egim)
        if ifade == "saskin":
            ic, dis = (ic[0], by - 0.08 * r), (dis[0], by - 0.08 * r)
        k.cizgi(kac or "#4a3022", lambda d, s, c, a=ic, b=dis: d.line([(a[0] * s, a[1] * s), (b[0] * s, b[1] * s)], fill=c, width=int(0.07 * r * s)))
    # burun
    if yan:
        k.parca(ten, lambda d, s: d.ellipse([(cx + 0.8 * r) * s, (cy - 0.02 * r) * s, (cx + 1.12 * r) * s, (cy + 0.3 * r) * s], fill=255))
        k.cizgi(_ton(ten, 0.78), lambda d, s, c: d.arc([(cx + 0.86 * r) * s, (cy + 0.12 * r) * s, (cx + 1.02 * r) * s, (cy + 0.28 * r) * s], 120, 250, fill=c, width=2 * s))
    else:
        k.cizgi(_ton(ten, 0.82), lambda d, s, c: d.ellipse([(cx - 0.1 * r) * s, (cy + 0.1 * r) * s, (cx + 0.1 * r) * s, (cy + 0.27 * r) * s], fill=c))
    # ağız
    mx, my = cx + (0.5 * r if yan else 0), cy + 0.45 * r
    sc = 0.75 if yan else 1.0
    if agiz in ("kapali", "M"):
        if ifade == "mutlu" and agiz == "kapali":
            k.cizgi(INK, lambda d, s, c: d.arc([(mx - 0.2 * r * sc) * s, (my - 0.12 * r) * s, (mx + 0.2 * r * sc) * s, (my + 0.1 * r) * s], 15, 165, fill=c, width=int(4 * s)))
        elif ifade == "uzgun" and agiz == "kapali":
            k.cizgi(INK, lambda d, s, c: d.arc([(mx - 0.18 * r * sc) * s, (my + 0.0 * r) * s, (mx + 0.18 * r * sc) * s, (my + 0.16 * r) * s], 200, 340, fill=c, width=int(4 * s)))
        else:
            k.cizgi(INK, lambda d, s, c: d.line([((mx - 0.15 * r * sc) * s, my * s), ((mx + 0.15 * r * sc) * s, my * s)], fill=c, width=int((5 if agiz == "M" else 4) * s)))
    else:
        w, h = {"hafif": (0.15, 0.05), "A": (0.19, 0.15), "E": (0.22, 0.08), "O": (0.11, 0.12), "U": (0.08, 0.07)}[agiz]
        w *= r * sc
        h *= r
        h = min(h, 0.17 * r)  # çene sınırı
        k.cizgi("#5a1f1c", lambda d, s, c: d.ellipse([(mx - w) * s, (my - h) * s, (mx + w) * s, (my + h) * s], fill=c))
        if agiz in ("A", "E"):
            k.cizgi("#fbf3e6", lambda d, s, c: d.chord([(mx - w * 0.85) * s, (my - h) * s, (mx + w * 0.85) * s, (my + h * 0.2) * s], 180, 360, fill=c))
        if agiz == "A":
            k.cizgi("#d2645c", lambda d, s, c: d.ellipse([(mx - w * 0.5) * s, (my + h * 0.2) * s, (mx + w * 0.5) * s, (my + h * 0.95) * s], fill=c))


def _poly(k, renk, pts, golge=True):
    k.parca(renk, lambda d, s: d.polygon(k.P(pts), fill=255), golge=golge)


def _egri(p0, p1, p2, n=12):
    """Kuadratik Bezier noktaları (yumuşak kâğıt kenarı)."""
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in np.linspace(0, 1, n)]


def _sac_arka(k, t, cx, cy, r, yan):
    """Başın ARKASINDA kalan saç/örtü. Yan görünüşte kütle başın arkasına (sola) kayar."""
    b = -0.22 * r if yan else 0
    if t == "nermin":   # başörtüsü
        k.parca("#7a3b48", lambda d, s: d.ellipse([(cx + b - 1.2 * r) * s, (cy - 1.24 * r) * s, (cx + b + (1.0 if yan else 1.2) * r) * s, (cy + 1.18 * r) * s], fill=255))
        if yan:
            _poly(k, "#7a3b48", [(cx - 1.3 * r, cy + 0.1 * r), (cx + 0.2 * r, cy + 0.7 * r), (cx + 0.55 * r, cy + 2.0 * r), (cx - 1.45 * r, cy + 2.0 * r)])
        else:
            _poly(k, "#7a3b48", [(cx - 1.15 * r, cy + 0.2 * r), (cx + 1.15 * r, cy + 0.2 * r), (cx + 1.35 * r, cy + 2.0 * r), (cx - 1.35 * r, cy + 2.0 * r)])
    elif t == "zeynep":
        k.parca("#4a2e20", lambda d, s: d.ellipse([(cx + b - 1.12 * r) * s, (cy - 1.05 * r) * s, (cx + b + (0.9 if yan else 1.12) * r) * s, (cy + 1.0 * r) * s], fill=255))
        x0, x1 = (cx - 1.2 * r, cx + 0.1 * r) if yan else (cx - 1.05 * r, cx + 1.05 * r)
        k.parca("#4a2e20", lambda d, s: d.rounded_rectangle([x0 * s, (cy - 0.1 * r) * s, x1 * s, (cy + 1.2 * r) * s], int(0.4 * r * s), fill=255))


# Varyantlar: kostüm/saç değişen aynı karakter (konuşma eşleşmesi id'nin "_" öncesine bakar)
def _varyant(ana, **ek):
    d = dict(KARAKTERLER[ana]); d.update(ek); return d


def _biyik(k, renk, mx, cy, r, yan, kalin):
    for sx in ((1,) if yan else (-1, 1)):
        g = 0.62 if yan else 1.0
        _poly(k, renk, [(mx - (0.12 * r if yan else 0), cy + 0.28 * r), (mx + sx * 0.42 * r * g, cy + 0.3 * r + kalin * 0.03 * r),
                        (mx + sx * 0.5 * r * g, cy + (0.33 + 0.15 * kalin) * r), (mx + sx * 0.08 * r * g, cy + (0.33 + 0.07 * kalin) * r)], golge=False)


def _sac_on(k, t, cx, cy, r, yan, ten):
    """Yüzün ÖNÜNDE/ÜSTÜNDE kalan saç, bıyık, aksesuar."""
    mx = cx + (0.58 * r if yan else 0)   # ağız/bıyık hizası
    if t == "hayri":
        kx = cx - 0.3 * r if yan else cx + 0.95 * r
        # kalem: kulak üstüne sıkıştırılmış, saç tutamının arkasında
        _poly(k, "#e8b83a", [(kx - 0.04 * r, cy - 0.62 * r), (kx + 0.06 * r, cy - 0.66 * r), (kx + 0.2 * r, cy - 0.02 * r), (kx + 0.1 * r, cy + 0.02 * r)])
        _poly(k, "#f3d9b0", [(kx + 0.2 * r, cy - 0.02 * r), (kx + 0.1 * r, cy + 0.02 * r), (kx + 0.19 * r, cy + 0.12 * r)], golge=False)
        tutam = ((cx - 0.42 * r,),) if yan else ((cx - 0.88 * r,), (cx + 0.88 * r,))
        for (x,) in tutam:
            k.parca("#eeeae2", lambda d, s, x=x: d.ellipse([(x - 0.24 * r) * s, (cy - 0.5 * r) * s, (x + 0.24 * r) * s, (cy + 0.28 * r) * s], fill=255))
        _biyik(k, "#f2eee6", mx, cy, r, yan, 1.0)
    elif t == "cemil":
        if yan:
            pts = [(cx - 1.0 * r, cy + 0.15 * r), (cx - 1.02 * r, cy - 0.7 * r), (cx - 0.45 * r, cy - 1.2 * r), (cx + 0.45 * r, cy - 1.36 * r),
                   (cx + 1.0 * r, cy - 1.02 * r), (cx + 0.82 * r, cy - 0.74 * r), (cx + 0.15 * r, cy - 0.8 * r), (cx - 0.38 * r, cy - 0.45 * r), (cx - 0.5 * r, cy + 0.15 * r)]
        else:
            pts = [(cx - 1.0 * r, cy - 0.15 * r), (cx - 0.95 * r, cy - 0.85 * r), (cx - 0.3 * r, cy - 1.25 * r), (cx + 0.5 * r, cy - 1.4 * r),
                   (cx + 1.05 * r, cy - 1.0 * r), (cx + 1.0 * r, cy - 0.3 * r), (cx + 0.75 * r, cy - 0.7 * r), (cx - 0.7 * r, cy - 0.72 * r)]
        _poly(k, "#1c1614", pts)
        _biyik(k, "#1c1614", mx, cy, r, yan, 0.15)
    elif t == "yusuf":
        pts = [(-0.95, -0.3), (-0.85, -0.75), (-0.5, -1.05), (0.0, -1.18), (0.5, -1.05), (0.85, -0.75), (0.95, -0.3), (-0.25, -0.95), (0.25, -0.95)]
        if yan:
            pts = [(-0.98, -0.1), (-1.0, -0.55), (-0.8, -0.92), (-0.38, -1.15), (0.1, -1.18), (0.55, -1.02), (0.82, -0.78), (-0.4, -0.7), (-0.6, 0.15)]
        for px, py in pts:
            k.parca("#5a3a24", lambda d, s, px=px, py=py: d.ellipse([(cx + px * r - 0.3 * r) * s, (cy + py * r - 0.3 * r) * s, (cx + px * r + 0.3 * r) * s, (cy + py * r + 0.3 * r) * s], fill=255), golge=False)
    elif t == "kel":  # sıfır traş: parlak kafa
        k.parca("#f6d2b4", lambda d, s: d.ellipse([(cx - 0.35 * r) * s, (cy - 0.98 * r) * s, (cx + 0.15 * r) * s, (cy - 0.72 * r) * s], fill=255), golge=False)
    elif t == "bere":  # kel kafa + Zeynep'in yedek beresi
        k.parca("#2f5d62", lambda d, s: d.ellipse([(cx - 1.08 * r) * s, (cy - 1.42 * r) * s, (cx + 0.98 * r) * s, (cy - 0.55 * r) * s], fill=255))
        k.parca("#2f5d62", lambda d, s: d.ellipse([(cx - 0.1 * r) * s, (cy - 1.6 * r) * s, (cx + 0.1 * r) * s, (cy - 1.38 * r) * s], fill=255), golge=False)
    elif t == "nermin":  # alın bandı + çene altı sargısı
        if yan:
            def ort(d, s):  # başı saran örtü, yüz açıklığı oyulmuş
                d.ellipse([(cx - 1.25 * r) * s, (cy - 1.24 * r) * s, (cx + 1.0 * r) * s, (cy + 1.15 * r) * s], fill=255)
                d.ellipse([(cx - 0.4 * r) * s, (cy - 0.85 * r) * s, (cx + 1.3 * r) * s, (cy + 0.98 * r) * s], fill=0)
            k.parca("#7a3b48", ort)
            _poly(k, "#8c4a57", _egri((cx + 0.78 * r, cy + 0.72 * r), (cx + 0.1 * r, cy + 1.3 * r), (cx - 1.0 * r, cy + 1.0 * r)) + [(cx - 1.15 * r, cy + 1.4 * r), (cx + 0.6 * r, cy + 1.4 * r)])
        else:
            k.parca("#7a3b48", lambda d, s: d.chord([(cx - 1.05 * r) * s, (cy - 1.2 * r) * s, (cx + 1.05 * r) * s, (cy - 0.1 * r) * s], 180, 360, fill=255), golge=False)
            _poly(k, "#8c4a57", [(cx - 0.95 * r, cy + 0.55 * r), (cx, cy + 1.25 * r), (cx + 0.95 * r, cy + 0.55 * r), (cx + 1.15 * r, cy + 1.3 * r), (cx - 1.15 * r, cy + 1.3 * r)])
    elif t == "zeynep":
        if yan:
            def sac(d, s):  # başın arka yarısını saran saç, yüz oyulmuş
                d.ellipse([(cx - 1.12 * r) * s, (cy - 1.1 * r) * s, (cx + 0.98 * r) * s, (cy + 0.85 * r) * s], fill=255)
                d.ellipse([(cx - 0.3 * r) * s, (cy - 0.62 * r) * s, (cx + 1.4 * r) * s, (cy + 1.2 * r) * s], fill=0)
            k.parca("#4a2e20", sac)
            k.parca("#8e2b3a", lambda d, s: d.ellipse([(cx - 1.15 * r) * s, (cy - 1.45 * r) * s, (cx + 0.75 * r) * s, (cy - 0.62 * r) * s], fill=255))
            k.parca("#8e2b3a", lambda d, s: d.ellipse([(cx - 0.3 * r) * s, (cy - 1.62 * r) * s, (cx - 0.1 * r) * s, (cy - 1.4 * r) * s], fill=255), golge=False)
        else:
            k.parca("#4a2e20", lambda d, s: d.chord([(cx - 1.02 * r) * s, (cy - 1.08 * r) * s, (cx + 1.02 * r) * s, (cy + 0.1 * r) * s], 180, 360, fill=255), golge=False)
            k.parca("#8e2b3a", lambda d, s: d.ellipse([(cx - 1.05 * r) * s, (cy - 1.45 * r) * s, (cx + 0.95 * r) * s, (cy - 0.6 * r) * s], fill=255))
            k.parca("#8e2b3a", lambda d, s: d.ellipse([(cx - 0.1 * r) * s, (cy - 1.62 * r) * s, (cx + 0.1 * r) * s, (cy - 1.4 * r) * s], fill=255), golge=False)


def _govde_pts(cx, gw, omuz_y, kalca, gob, yan):
    """Gövde kontürü. Yanda göbek tek parça halinde öne (sağa) çıkar; ayrı disk yok."""
    if yan:
        arka = _egri((cx - gw / 2 + 6, kalca + 5), (cx - gw / 2 - 6, (omuz_y + kalca) / 2), (cx - gw / 2 + 10, omuz_y - 4))
        on = _egri((cx + gw / 2 - 12, omuz_y - 4), (cx + gw / 2 + gob * 95, (omuz_y + kalca) / 2 + 30), (cx + gw / 2 - 4, kalca + 5))
        return arka + on
    sol = _egri((cx - gw / 2 + 4, kalca + 5), (cx - gw / 2 - gob * 60, kalca - 70), (cx - gw / 2, omuz_y + 30))
    sag = _egri((cx + gw / 2, omuz_y + 30), (cx + gw / 2 + gob * 60, kalca - 70), (cx + gw / 2 - 4, kalca + 5))
    return sol + [(cx - gw / 2 + 18, omuz_y - 6), (cx + gw / 2 - 18, omuz_y - 6)] + sag


KARAKTERLER["yusuf_kel"] = _varyant("yusuf", sac_cizim="kel")
KARAKTERLER["yusuf_bere"] = _varyant("yusuf", sac_cizim="bere")
KARAKTERLER["hayri_yelek"] = _varyant("hayri", katman="#b5562f")


@lru_cache(maxsize=512)
def ciz(ad, gorunus="on", ifade="normal", agiz="kapali", goz="acik", poz="normal"):
    if ad == "pasa":
        return kedi(goz, ifade)
    if ad == "sayfa":
        return sayfa()
    if ad in NESNELER:
        return nesne(ad)
    c = KARAKTERLER[ad]
    yan = gorunus == "yan"
    k = Kagit()
    cx, ayak = W / 2, 880
    bacak, gw = c["bacak"], c["govde"] * (0.74 if yan else 1.0)
    kalca = ayak - bacak
    omuz_y = ayak - c["boy"] + 190
    r = 78
    hcx, hcy = cx + (14 if yan else 0), omuz_y - 95
    gob = c["gobek"]
    t, kat = c["sac"], c["katman"]
    sac = c.get("sac_cizim", t)
    k.parca("#000000", lambda d, s: d.ellipse([(cx - 120) * s, (ayak - 12) * s, (cx + 120) * s, (ayak + 14) * s], fill=255), golge=False, kenar=False)
    k.img.putalpha(k.img.getchannel("A").point(lambda v: v * 0.25))
    _sac_arka(k, sac, hcx, hcy, r, yan)
    # bacaklar / etek + ayakkabı
    bacaklar = (-0.05,) if yan else (-0.26, 0.26)
    if c.get("etek"):
        e = 0.75 if yan else 1.0
        _poly(k, c["pantolon"], [(cx - gw * 0.48 * e, kalca - 40), (cx + gw * 0.48 * e, kalca - 40), (cx + gw * 0.6 * e, ayak - 22), (cx - gw * 0.62 * e, ayak - 22)])
    else:
        for sx in bacaklar:
            x = cx + sx * gw
            k.parca(c["pantolon"], lambda d, s, x=x: d.rounded_rectangle([(x - 26) * s, (kalca - 30) * s, (x + 26) * s, (ayak - 18) * s], 14 * s, fill=255))
    for sx in bacaklar:
        x = cx + sx * gw
        x0, x1 = (x - 26, x + 52) if yan else (x - 30, x + 34)
        k.parca(c["ayakkabi"], lambda d, s, x0=x0, x1=x1: d.rounded_rectangle([x0 * s, (ayak - 30) * s, x1 * s, ayak * s], 12 * s, fill=255))
    # arka kol (yalnız önden)
    if not yan:
        os_ = (cx - gw / 2 - 4, omuz_y + 20)
        _kol(k, os_, (os_[0] - 14, omuz_y + 120), (os_[0] - 10, omuz_y + 205), 34, c["ust"], c["ten"], sol=True)
    # gövde
    gpts = _govde_pts(cx, gw, omuz_y, kalca, gob, yan)
    _poly(k, c["ust"], gpts)
    k.parca(c["ten"], lambda d, s: d.rounded_rectangle([(hcx - 22 - (6 if yan else 0)) * s, (omuz_y - 42) * s, (hcx + 22 - (6 if yan else 0)) * s, (omuz_y + 6) * s], 8 * s, fill=255), golge=False)
    # katman giysi
    on_x = max(x for x, _ in gpts)          # gövdenin en ön noktası
    if t == "hayri":  # yelek
        if yan:
            _poly(k, kat, [(cx - gw / 2 + 4, omuz_y), (cx + gw * 0.18, omuz_y), (cx + gw * 0.18 + gob * 40, kalca - 40), (cx - gw / 2 + 2, kalca - 40)])
            for i in range(3):
                bx = cx + gw * 0.18 + gob * 40 * (i + 1) / 4 - 6
                k.cizgi("#3a3a3a", lambda d, s, c_, i=i, bx=bx: d.ellipse([bx * s, (omuz_y + 60 + i * 55) * s, (bx + 10) * s, (omuz_y + 70 + i * 55) * s], fill=c_))
        else:
            for sx in (-1, 1):
                _poly(k, kat, [(cx + sx * 12, omuz_y + 4), (cx + sx * (gw / 2 - 16), omuz_y - 4), (cx + sx * (gw / 2 + 2), omuz_y + 30),
                               (cx + sx * (gw / 2 + gob * 40), kalca - 50), (cx + sx * 16, kalca - 8)])
            for i in range(3):
                k.cizgi("#3a3a3a", lambda d, s, c_, i=i: d.ellipse([(cx - 24) * s, (omuz_y + 60 + i * 55) * s, (cx - 14) * s, (omuz_y + 70 + i * 55) * s], fill=c_))
    elif t in ("cemil", "yusuf", "zeynep"):  # önlük
        if yan:
            on = [p for p in gpts if p[0] > cx and omuz_y + 30 < p[1]]
            _poly(k, kat, [(cx + gw * 0.12, omuz_y + 40)] + [(x + 3, y) for x, y in on] + [(on_x + 4, kalca + 60), (cx + gw * 0.1, kalca + 60)])
            k.cizgi(_ton(kat, 0.75), lambda d, s, c_: d.line([((cx + gw * 0.14) * s, (omuz_y + 42) * s), ((hcx - 10) * s, (omuz_y - 4) * s)], fill=c_, width=5 * s))
        else:
            _poly(k, kat, [(cx - gw * 0.3, omuz_y + 40), (cx + gw * 0.3, omuz_y + 40), (cx + gw * 0.42, kalca + 60), (cx - gw * 0.42, kalca + 60)])
            for sx in (-1, 1):
                k.cizgi(_ton(kat, 0.75), lambda d, s, c_, sx=sx: d.line([((cx + sx * gw * 0.3) * s, (omuz_y + 40) * s), ((cx + sx * gw * 0.12) * s, (omuz_y - 2) * s)], fill=c_, width=5 * s))
        if t == "cemil":  # makas cebi
            px = (cx + gw * 0.22) if yan else (cx + 6)
            k.parca(_ton(kat, 0.8), lambda d, s: d.rectangle([px * s, (omuz_y + 90) * s, (px + 34) * s, (omuz_y + 130) * s], fill=255), golge=False)
            k.cizgi("#c9c9cf", lambda d, s, c_: d.line([((px + 12) * s, (omuz_y + 70) * s), ((px + 18) * s, (omuz_y + 100) * s)], fill=c_, width=4 * s))
    elif t == "nermin":  # uzun hırka
        if yan:
            _poly(k, kat, [(cx - gw / 2 - 2, omuz_y - 2), (cx + gw * 0.2, omuz_y - 2), (cx + gw * 0.2 + gob * 50, (omuz_y + kalca) / 2 + 30), (cx + gw * 0.26 + gob * 40, kalca + 70), (cx - gw / 2 - 14, kalca + 70)])
        else:
            for sx in (-1, 1):
                _poly(k, kat, [(cx + sx * 8, omuz_y + 30), (cx + sx * (gw / 2 + 4), omuz_y - 2), (cx + sx * (gw / 2 + 16 + gob * 30), kalca + 70), (cx + sx * 30, kalca + 70)])
            if poz != "gozluk":  # zincirli gözlük göğüste
                k.cizgi("#b08a3a", lambda d, s, c_: d.arc([(cx - 46) * s, (omuz_y + 20) * s, (cx + 46) * s, (omuz_y + 128) * s], 20, 160, fill=c_, width=2 * s))
                for sx in (-1, 1):
                    k.cizgi("#cfe3e6", lambda d, s, c_, sx=sx: d.ellipse([(cx + sx * 17 - 13) * s, (omuz_y + 118) * s, (cx + sx * 17 + 13) * s, (omuz_y + 138) * s], fill=c_))
                    k.cizgi("#2f2a26", lambda d, s, c_, sx=sx: d.ellipse([(cx + sx * 17 - 13) * s, (omuz_y + 118) * s, (cx + sx * 17 + 13) * s, (omuz_y + 138) * s], outline=c_, width=3 * s))
                k.cizgi("#2f2a26", lambda d, s, c_: d.line([((cx - 4) * s, (omuz_y + 126) * s), ((cx + 4) * s, (omuz_y + 126) * s)], fill=c_, width=3 * s))
    # baş + kulak
    k.parca(c["ten"], lambda d, s: d.ellipse([(hcx - r) * s, (hcy - r * 1.05) * s, (hcx + r) * s, (hcy + r * 1.02) * s], fill=255))
    kulak = [hcx - 0.12 * r] if yan else [hcx - r, hcx + r]
    if t == "nermin" or (t == "zeynep" and yan):
        kulak = []  # örtü / saç kulağı kapatır
    for x in kulak:
        k.parca(_ton(c["ten"], 0.95), lambda d, s, x=x: d.ellipse([(x - 14) * s, (hcy - 16) * s, (x + 14) * s, (hcy + 22) * s], fill=255), golge=yan)
        k.cizgi(_ton(c["ten"], 0.78), lambda d, s, c_, x=x: d.arc([(x - 7) * s, (hcy - 8) * s, (x + 7) * s, (hcy + 14) * s], 100, 260 if x < hcx or yan else 280, fill=c_, width=2 * s))
    _yuz(k, hcx, hcy, r, c["ten"], ifade, agiz, goz, yan, kac="#ece6dc" if t == "hayri" else None)
    _sac_on(k, sac, hcx, hcy, r, yan, c["ten"])
    if t == "nermin" and poz == "gozluk":
        xs = [hcx + 0.5 * r] if yan else [hcx - 0.36 * r, hcx + 0.36 * r]
        for x in xs:
            k.cizgi("#2f2a26", lambda d, s, c_, x=x: d.ellipse([(x - 0.24 * r) * s, (hcy - 0.27 * r) * s, (x + 0.24 * r) * s, (hcy + 0.15 * r) * s], outline=c_, width=3 * s))
        if not yan:
            k.cizgi("#2f2a26", lambda d, s, c_: d.line([((hcx - 0.12 * r) * s, (hcy - 0.08 * r) * s), ((hcx + 0.12 * r) * s, (hcy - 0.08 * r) * s)], fill=c_, width=3 * s))
    # ön kol (yanda omuz gövdenin ortasında)
    of = (cx + 2, omuz_y + 22) if yan else (cx + gw / 2 + 4, omuz_y + 20)
    if poz == "el":
        _kol(k, of, (of[0] + 60, omuz_y + 60), (of[0] + 70, omuz_y - 30), 34, c["ust"], c["ten"])
    elif poz == "telefon":  # telefonu izleyiciye çevirir; ekranda uyuyan Paşa
        _kol(k, of, (of[0] + 62, omuz_y + 70), (of[0] + 78, omuz_y - 10), 34, c["ust"], c["ten"])
        px, py = of[0] + 78, omuz_y - 40
        k.parca("#2b2b30", lambda d, s: d.rounded_rectangle([(px - 34) * s, (py - 62) * s, (px + 34) * s, (py + 58) * s], 10 * s, fill=255))
        k.parca("#f3d39a", lambda d, s: d.rectangle([(px - 28) * s, (py - 52) * s, (px + 28) * s, (py + 46) * s], fill=255), golge=False, kenar=False)
        k.parca("#d9822b", lambda d, s: d.ellipse([(px - 20) * s, (py - 6) * s, (px + 20) * s, (py + 30) * s], fill=255), golge=False)
        k.parca("#d9822b", lambda d, s: d.ellipse([(px - 14) * s, (py - 24) * s, (px + 10) * s, (py) * s], fill=255), golge=False)
        k.cizgi("#c8553d", lambda d, s, c_: d.polygon([((px - 6) * s, (py + 34) * s), ((px + 6) * s, (py + 40) * s), ((px - 6) * s, (py + 46) * s)], fill=c_))
        _el(k, of[0] + 78, omuz_y + 4, c["ten"])
    elif poz == "tepsi" and t == "yusuf":
        el = (of[0] + (70 if yan else 40), omuz_y + 105)
        _kol(k, of, (of[0] + (20 if yan else 12), omuz_y + 100), el, 32, c["ust"], c["ten"])
        tx, ty = el[0] + 10, el[1] + 2
        k.parca("#c9a24a", lambda d, s: d.ellipse([(tx - 80) * s, (ty - 10) * s, (tx + 80) * s, (ty + 12) * s], fill=255))
        for gx in (-45, 0, 45):
            _poly(k, "#b8461f", [(tx + gx - 12, ty - 48), (tx + gx + 12, ty - 48), (tx + gx + 8, ty - 6), (tx + gx - 8, ty - 6)], golge=False)
            k.cizgi("#f3e9d6", lambda d, s, c_, gx=gx: d.ellipse([(tx + gx - 12) * s, (ty - 52) * s, (tx + gx + 12) * s, (ty - 44) * s], fill=c_))
    else:
        dx = 18 if yan else 14
        _kol(k, of, (of[0] + dx, omuz_y + 120), (of[0] + dx - 4, omuz_y + 205), 34, c["ust"], c["ten"])
    return k.sonuc()


NESNELER = ["menu", "defter", "makara", "cay", "su", "cam", "dugme", "ocak", "kargo", "pasta_kutusu", "hediye", "zarf", "agac", "koltuk"]
F_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def _yazi_k(k, txt, x, y, boy, renk):
    from PIL import ImageFont
    def f(d, s, c):
        fo = ImageFont.truetype(F_BOLD, int(boy * s))
        tw = d.textlength(txt, font=fo)
        d.text((x * s - tw / 2, y * s), txt, font=fo, fill=c)
    k.cizgi(renk, f)


@lru_cache(maxsize=16)
def nesne(ad):
    """Sahne nesneleri (500x900 tuval, taban y=880)."""
    k = Kagit()
    if ad == "menu":  # ayaklı kara tahta menü
        for x0, x1 in ((150, 175), (325, 350)):
            k.parca("#6a4a30", lambda d, s, x0=x0, x1=x1: d.polygon(k.P([(x0, 420), (x1, 420), (x1 + 10, 880), (x0 - 10, 880)]), fill=255))
        k.parca("#6a4a30", lambda d, s: d.rounded_rectangle([110 * s, 300 * s, 390 * s, 700 * s], 10 * s, fill=255))
        k.parca("#2f3a36", lambda d, s: d.rectangle([125 * s, 315 * s, 375 * s, 685 * s], fill=255), golge=False)
        _yazi_k(k, "MENU", 250, 330, 40, "#f1e6cc")
        for i, t in enumerate(["LATTE", "FLAT WHITE", "COLD BREW", "MATCHA", "MOCHA"]):
            _yazi_k(k, t, 250, 400 + i * 54, 26, ["#e9c46a", "#f1e6cc", "#8fc0c8", "#b9d08a", "#e8a07a"][i])
    elif ad == "defter":  # kalın veresiye defteri, tezgâh üstü
        k.parca("#efe4c8", lambda d, s: d.rounded_rectangle([90 * s, 760 * s, 410 * s, 875 * s], 8 * s, fill=255))
        for i in range(9):
            k.cizgi("#cdbf9e", lambda d, s, c, i=i: d.line([(96 * s, (772 + i * 11) * s), (404 * s, (772 + i * 11) * s)], fill=c, width=2 * s))
        k.parca("#7a2e22", lambda d, s: d.rounded_rectangle([80 * s, 730 * s, 420 * s, 772 * s], 8 * s, fill=255))
        k.parca("#7a2e22", lambda d, s: d.rounded_rectangle([80 * s, 862 * s, 420 * s, 882 * s], 6 * s, fill=255))
        k.parca("#e8c46a", lambda d, s: d.rectangle([180 * s, 736 * s, 320 * s, 764 * s], fill=255), golge=False)
        _yazi_k(k, "VERESİYE", 250, 738, 20, "#5a2a1a")
    elif ad == "makara":  # iki ip makarası
        for cx, renk in ((200, "#c8553d"), (300, "#3f6f8a")):
            k.parca("#c9a26a", lambda d, s, cx=cx: d.rectangle([(cx - 42) * s, 760 * s, (cx + 42) * s, 772 * s], fill=255))
            k.parca(renk, lambda d, s, cx=cx: d.rounded_rectangle([(cx - 34) * s, 772 * s, (cx + 34) * s, 866 * s], 10 * s, fill=255))
            for i in range(6):
                k.cizgi(_ton(renk, 0.8), lambda d, s, c, cx=cx, i=i: d.line([((cx - 34) * s, (782 + i * 15) * s), ((cx + 34) * s, (786 + i * 15) * s)], fill=c, width=2 * s))
            k.parca("#c9a26a", lambda d, s, cx=cx: d.rectangle([(cx - 42) * s, 866 * s, (cx + 42) * s, 880 * s], fill=255))
        k.cizgi("#c8553d", lambda d, s, c: d.line([(234 * s, 820 * s), (270 * s, 860 * s), (330 * s, 872 * s)], fill=c, width=3 * s, joint="curve"))
    elif ad in ("cay", "su"):  # ince belli bardak + tabak
        k.parca("#e9e2d2", lambda d, s: d.ellipse([170 * s, 858 * s, 330 * s, 884 * s], fill=255))
        dolgu = "#b8461f" if ad == "cay" else "#d6e9ee"
        k.parca("#eef6f8", lambda d, s: d.polygon(k.P([(215, 730), (285, 730), (270, 800), (285, 865), (215, 865), (230, 800)]), fill=255))
        k.parca(dolgu, lambda d, s: d.polygon(k.P([(219, 748), (281, 748), (267, 800), (281, 860), (219, 860), (233, 800)]), fill=255), golge=False)
        k.cizgi("#ffffff", lambda d, s, c: d.line([(226 * s, 755 * s), (236 * s, 850 * s)], fill=c, width=3 * s))
    elif ad == "dugme":  # 12 düğmeli karton kart, tezgâh üstü
        k.parca("#f1e6cc", lambda d, s: d.rounded_rectangle([120 * s, 700 * s, 380 * s, 876 * s], 10 * s, fill=255))
        renkler = ["#c8553d", "#3f6f8a", "#e9c46a", "#6a8f4e"]
        for i in range(12):
            cx, cy = 160 + (i % 4) * 60, 735 + (i // 4) * 50
            r = renkler[i // 3 % 4]
            k.parca(r, lambda d, s, cx=cx, cy=cy: d.ellipse([(cx - 19) * s, (cy - 19) * s, (cx + 19) * s, (cy + 19) * s], fill=255), golge=False)
            for dx, dy in ((-5, -5), (5, -5), (-5, 5), (5, 5)):
                k.cizgi(_ton(r, 0.6), lambda d, s, c, cx=cx, cy=cy, dx=dx, dy=dy: d.ellipse([(cx + dx - 3) * s, (cy + dy - 3) * s, (cx + dx + 3) * s, (cy + dy + 3) * s], fill=c))
    elif ad == "ocak":  # tüplü ocak + çaydanlık + mavi alev
        k.parca("#4f6f8a", lambda d, s: d.rounded_rectangle([170 * s, 770 * s, 330 * s, 880 * s], 22 * s, fill=255))      # tüp
        k.parca("#2e2a26", lambda d, s: d.rectangle([150 * s, 752 * s, 350 * s, 770 * s], fill=255))                      # ızgara
        k.parca("#7ec8f0", lambda d, s: d.polygon(k.P([(215, 752), (230, 722), (245, 748), (255, 716), (268, 748), (282, 724), (288, 752)]), fill=255), golge=False)
        k.parca("#b8461f", lambda d, s: d.rounded_rectangle([185 * s, 600 * s, 315 * s, 715 * s], 30 * s, fill=255))      # çaydanlık
        k.parca("#d9a05b", lambda d, s: d.rounded_rectangle([210 * s, 545 * s, 290 * s, 605 * s], 18 * s, fill=255))      # demlik
        k.cizgi("#2e2a26", lambda d, s, c: d.arc([218 * s, 515 * s, 282 * s, 585 * s], 200, 340, fill=c, width=6 * s))
    elif ad == "kargo":  # koca kargo kutusu
        k.parca("#c49a62", lambda d, s: d.rectangle([90 * s, 560 * s, 410 * s, 880 * s], fill=255))
        k.parca("#a87d48", lambda d, s: d.polygon(k.P([(90, 560), (410, 560), (380, 520), (120, 520)]), fill=255))
        k.parca("#e9dcb8", lambda d, s: d.rectangle([225 * s, 520 * s, 275 * s, 880 * s], fill=255), golge=False)
        k.parca("#f7f2e6", lambda d, s: d.rectangle([130 * s, 640 * s, 215 * s, 700 * s], fill=255), golge=False)
        _yazi_k(k, "KARGO", 330, 760, 30, "#5a3a20")
    elif ad == "pasta_kutusu":  # açık, boş pasta kutusu + kırıntı
        k.parca("#f4ece0", lambda d, s: d.rectangle([150 * s, 790 * s, 350 * s, 880 * s], fill=255))
        k.parca("#f4ece0", lambda d, s: d.polygon(k.P([(150, 790), (350, 790), (380, 700), (180, 700)]), fill=255))
        k.parca("#e07a8a", lambda d, s: d.rectangle([150 * s, 820 * s, 350 * s, 836 * s], fill=255), golge=False)
        for x, y in ((380, 872), (400, 866), (130, 874)):
            k.parca("#fff8ee", lambda d, s, x=x, y=y: d.ellipse([(x - 7) * s, (y - 7) * s, (x + 7) * s, (y + 7) * s], fill=255), golge=False)
    elif ad == "hediye":  # üç paket
        for x0, w, h, r1, r2 in ((80, 130, 150, "#c8553d", "#e9c46a"), (220, 110, 210, "#2f5d62", "#f1e6cc"), (340, 100, 120, "#6a8f4e", "#e07a8a")):
            k.parca(r1, lambda d, s, x0=x0, w=w, h=h: d.rectangle([x0 * s, (880 - h) * s, (x0 + w) * s, 880 * s], fill=255))
            k.parca(r2, lambda d, s, x0=x0, w=w, h=h: d.rectangle([(x0 + w / 2 - 9) * s, (880 - h) * s, (x0 + w / 2 + 9) * s, 880 * s], fill=255), golge=False)
            k.parca(r2, lambda d, s, x0=x0, w=w, h=h: d.ellipse([(x0 + w / 2 - 26) * s, (880 - h - 24) * s, (x0 + w / 2 + 26) * s, (880 - h + 4) * s], fill=255), golge=False)
    elif ad == "zarf":  # açık zarf + döküm kâğıdı
        k.parca("#fbf6ea", lambda d, s: d.rectangle([170 * s, 620 * s, 330 * s, 800 * s], fill=255))
        for i in range(6):
            k.cizgi("#8a7a66", lambda d, s, c, i=i: d.line([(185 * s, (645 + i * 22) * s), ((315 - (i % 2) * 40) * s, (645 + i * 22) * s)], fill=c, width=3 * s))
        k.parca("#d9b98a", lambda d, s: d.rectangle([140 * s, 740 * s, 360 * s, 880 * s], fill=255))
        k.parca("#c9a87a", lambda d, s: d.polygon(k.P([(140, 740), (250, 820), (360, 740)]), fill=255), golge=False)
    elif ad == "agac":  # yılbaşı çam ağacı (kâğıt)
        k.parca("#6a4a30", lambda d, s: d.rectangle([232 * s, 800 * s, 268 * s, 880 * s], fill=255))
        for i, (y0, y1, w) in enumerate(((560, 690, 90), (640, 760, 130), (720, 820, 170))):
            k.parca("#3f7a4c", lambda d, s, y0=y0, y1=y1, w=w: d.polygon(k.P([(250, y0), (250 + w, y1), (250 - w, y1)]), fill=255))
        for x, y, c2 in ((220, 680, "#e9c46a"), (290, 720, "#c8553d"), (200, 780, "#8fc0c8"), (300, 795, "#e9c46a"), (250, 640, "#c8553d")):
            k.parca(c2, lambda d, s, x=x, y=y: d.ellipse([(x - 12) * s, (y - 12) * s, (x + 12) * s, (y + 12) * s], fill=255), golge=False)
        k.parca("#e9c46a", lambda d, s: d.polygon(k.P([(250, 520), (262, 552), (296, 552), (268, 572), (278, 604), (250, 584), (222, 604), (232, 572), (204, 552), (238, 552)]), fill=255))
    elif ad == "koltuk":  # berber koltuğu, yandan
        k.parca("#8e2b33", lambda d, s: d.rounded_rectangle([140 * s, 600 * s, 190 * s, 790 * s], 18 * s, fill=255))
        k.parca("#8e2b33", lambda d, s: d.rounded_rectangle([140 * s, 740 * s, 370 * s, 800 * s], 18 * s, fill=255))
        k.parca("#c9c3b8", lambda d, s: d.rectangle([240 * s, 800 * s, 270 * s, 860 * s], fill=255))
        k.parca("#9a948a", lambda d, s: d.ellipse([170 * s, 850 * s, 340 * s, 884 * s], fill=255))
    elif ad == "cam":  # dükkân camı: çerçeve + yarı saydam cam (arkası görünür)
        def cerceve(d, s):
            d.rectangle([40 * s, 160 * s, 460 * s, 880 * s], fill=255)
            d.rectangle([62 * s, 182 * s, 438 * s, 858 * s], fill=0)
        k.parca("#6a4a30", cerceve)
        cam = Image.new("RGBA", k.img.size, (0, 0, 0, 0))
        ImageDraw.Draw(cam).rectangle([62 * k.s, 182 * k.s, 438 * k.s, 858 * k.s], fill=(200, 228, 232, 70))
        ImageDraw.Draw(cam).polygon([(90 * k.s, 182 * k.s), (160 * k.s, 182 * k.s), (90 * k.s, 330 * k.s)], fill=(255, 255, 255, 90))
        k.img.alpha_composite(cam)
    return k.sonuc()


@lru_cache(maxsize=1)
def sayfa():
    """Yere düşmüş çizgili defter sayfası (sahne nesnesi)."""
    k = Kagit()
    k.parca("#f6efdc", lambda d, s: d.polygon(k.P([(120, 846), (390, 830), (410, 880), (110, 892)]), fill=255))
    for i in range(4):
        k.cizgi("#8fb3c8", lambda d, s, c, i=i: d.line([((128 + i * 2) * s, (856 + i * 8) * s), ((395 + i * 3) * s, (842 + i * 8) * s)], fill=c, width=2 * s))
    k.cizgi("#c8553d", lambda d, s, c: d.line([(150 * s, 846 * s), (146 * s, 890 * s)], fill=c, width=2 * s))
    return k.sonuc()


@lru_cache(maxsize=16)
def kedi(goz="acik", ifade="normal"):
    """Paşa: oturan turuncu tekir, yandan."""
    k = Kagit()
    tur, kyu = "#d9822b", "#a85a1a"
    k.parca(tur, lambda d, s: d.ellipse([170 * s, 690 * s, 360 * s, 880 * s], fill=255))           # gövde
    kuyruk = [(330 + 110 * math.sin(t * 1.6), 865 - 130 * t ** 1.3) for t in np.linspace(0, 1, 24)]
    k.parca(tur, lambda d, s: d.line([(x * s, y * s) for x, y in kuyruk], fill=255, width=24 * s, joint="curve"))  # kuyruk
    k.parca(tur, lambda d, s: d.ellipse([150 * s, 600 * s, 290 * s, 720 * s], fill=255))           # baş
    for x0 in (158, 232):
        k.parca(tur, lambda d, s, x0=x0: d.polygon(k.P([(x0, 630), (x0 + 22, 572), (x0 + 50, 618)]), fill=255), golge=False)
    for i in range(4):
        k.cizgi(kyu, lambda d, s, c, i=i: d.arc([(195 + i * 30) * s, 720 * s, (235 + i * 30) * s, 800 * s], 200, 340, fill=c, width=6 * s))
    k.parca("#f4e6cf", lambda d, s: d.ellipse([195 * s, 668 * s, 255 * s, 712 * s], fill=255), golge=False)  # ağız beyazı
    for x in (190, 250):
        if goz == "kapali":
            k.cizgi("#2a1a10", lambda d, s, c, x=x: d.arc([(x - 13) * s, 640 * s, (x + 13) * s, 662 * s], 10, 170, fill=c, width=4 * s))
        else:
            k.cizgi("#c8d24a", lambda d, s, c, x=x: d.ellipse([(x - 13) * s, 638 * s, (x + 13) * s, 662 * s], fill=c))
            k.cizgi("#1a120c", lambda d, s, c, x=x: d.ellipse([(x - 4) * s, 639 * s, (x + 4) * s, 661 * s], fill=c))
    k.cizgi("#c25a5a", lambda d, s, c: d.polygon([(214 * s, 672 * s), (230 * s, 672 * s), (222 * s, 682 * s)], fill=c))
    for sy in (684, 694):
        k.cizgi("#f8f2e8", lambda d, s, c, sy=sy: [d.line([(200 * s, sy * s), (140 * s, (sy - 6) * s)], fill=c, width=2 * s), d.line([(244 * s, sy * s), (304 * s, (sy - 6) * s)], fill=c, width=2 * s)])
    k.parca(tur, lambda d, s: d.rounded_rectangle([190 * s, 820 * s, 240 * s, 880 * s], 20 * s, fill=255))  # ön pati
    if ifade == "krema":  # bıyıkta pasta kreması
        for x, y, rr in ((168, 690, 13), (186, 700, 9), (262, 688, 12), (280, 698, 8), (226, 712, 10)):
            k.parca("#fff8ee", lambda d, s, x=x, y=y, rr=rr: d.ellipse([(x - rr) * s, (y - rr) * s, (x + rr) * s, (y + rr) * s], fill=255), golge=False)
    return k.sonuc()


if __name__ == "__main__":
    import sys, time
    t = time.time()
    ciz(sys.argv[1] if len(sys.argv) > 1 else "hayri").save("/tmp/k.png")
    print("ok", time.time() - t)
