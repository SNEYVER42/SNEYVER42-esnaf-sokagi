"""Esnaf Sokağı setleri (kâğıt-kesim, sıcak turuncu-yeşil).

set_ciz(ad, w, h, odak=0.5) -> RGBA w×h. Diskte önbelleğe alınır (cache/).
Setler: sokak_gunduz, sokak_aksam (5 dükkânlı panorama, odak 0..1 ile kaydırılır)
        bakkal, berber, cay_ocagi, tuhafiye, kahveci (iç mekân)
"""
import os
from functools import lru_cache
from PIL import Image, ImageFont
from karakter import Kagit, _ton

F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cache")
SURUM = 2  # set çizimi değişince artır (önbellek)
SETLER = ["sokak_gunduz", "sokak_aksam", "bakkal", "berber", "cay_ocagi", "tuhafiye", "kahveci"]
DUKKANLAR = [  # (tabela, cephe, tente1, tente2, vitrin_ici)
    ("HAYRİ BAKKAL", "#e7c27a", "#3f7a4c", "#f1e6cc", "bakkal"),
    ("BERBER CEMİL", "#d98f6a", "#8e2b33", "#f1e6cc", "berber"),
    ("ÇAY OCAĞI", "#c9b07a", "#b8461f", "#f1e6cc", "cay"),
    ("NERMİN TUHAFİYE", "#9fb07a", "#7a3b48", "#f1e6cc", "tuhafiye"),
    ("ZEYNEP KAHVE", "#e3a86a", "#2f5d62", "#f1e6cc", "kahve"),
]


def _yazi(k, txt, x, y, boy, renk):
    def f(d, s):
        fo = ImageFont.truetype(F, int(boy * s))
        tw = d.textlength(txt, font=fo)
        d.text((x * s - tw / 2, y * s), txt, font=fo, fill=255)
    k.parca(renk, f, golge=True, kenar=False)


def _sokak(h, aksam):
    sw = int(h * 0.36)
    w = sw * 5
    k = Kagit(w, h, 1)
    gok = ("#f3d39a", "#ecb877") if not aksam else ("#e7925a", "#b95a45")
    k.parca(gok[0], lambda d, s: d.rectangle([0, 0, w * s, h * s], fill=255), golge=False, kenar=False)
    k.parca(gok[1], lambda d, s: d.rectangle([0, int(h * 0.35 * s), w * s, h * s], fill=255), golge=False, kenar=False)
    gunes = "#fbe3a8" if not aksam else "#f6b26b"
    k.parca(gunes, lambda d, s: d.ellipse([w * 0.7 * s, h * 0.06 * s, (w * 0.7 + h * 0.12) * s, h * 0.18 * s], fill=255), golge=False)
    # uzak çatılar + minare silueti (iki katman)
    for kat, (renk, taban, yuk) in enumerate((("#b9a77a" if not aksam else "#9c5a4a", 0.42, 0.1), ("#8fa06a" if not aksam else "#7a4a44", 0.46, 0.07))):
        pts = [(0, h)]
        x = 0
        i = 0
        while x < w:
            bw = h * (0.09 + 0.05 * ((i * 37) % 5) / 5)
            top = h * (taban - yuk * (((i * 53) % 7) / 7))
            pts += [(x, top + h * 0.02), (x + bw * 0.5, top), (x + bw, top + h * 0.02)]
            x += bw
            i += 1
        pts += [(w, h)]
        k.parca(renk, lambda d, s, pts=pts: d.polygon([(a * s, b * s) for a, b in pts], fill=255), golge=(kat == 1))
    mx = w * 0.43
    k.parca("#b9a77a" if not aksam else "#8a4f44", lambda d, s: d.rectangle([mx * s, h * 0.2 * s, (mx + h * 0.018) * s, h * 0.42 * s], fill=255))
    k.parca("#b9a77a" if not aksam else "#8a4f44", lambda d, s: d.polygon([(mx * s, h * 0.2 * s), ((mx + h * 0.009) * s, h * 0.15 * s), ((mx + h * 0.018) * s, h * 0.2 * s)], fill=255))
    zemin = h * 0.86
    for i, (tabela, cephe, t1, t2, ic) in enumerate(DUKKANLAR):
        x0, x1 = i * sw, (i + 1) * sw
        ust = h * (0.3 + 0.04 * (i % 2))
        k.parca(cephe, lambda d, s, x0=x0, x1=x1, ust=ust: d.rectangle([(x0 + 4) * s, ust * s, (x1 - 4) * s, zemin * s], fill=255))
        k.parca(_ton(cephe, 0.85), lambda d, s, x0=x0, x1=x1, ust=ust: d.rectangle([(x0 - 4) * s, (ust - h * 0.015) * s, (x1 + 4) * s, ust * s], fill=255))
        # üst kat pencereleri + panjur
        for j in range(2):
            px = x0 + sw * (0.2 + 0.4 * j)
            py = ust + h * 0.05
            cam = "#f3e2b0" if aksam else "#8fb3b0"
            k.parca("#5c7a5a", lambda d, s, px=px, py=py: d.rectangle([(px - sw * 0.1) * s, py * s, (px + sw * 0.18) * s, (py + h * 0.13) * s], fill=255))
            k.parca(cam, lambda d, s, px=px, py=py: d.rectangle([(px - sw * 0.06) * s, (py + h * 0.01) * s, (px + sw * 0.14) * s, (py + h * 0.12) * s], fill=255), golge=False)
        # tabela
        ty = h * 0.53
        k.parca("#4a2e20", lambda d, s, x0=x0, x1=x1: d.rectangle([(x0 + sw * 0.06) * s, ty * s, (x1 - sw * 0.06) * s, (ty + h * 0.055) * s], fill=255))
        _yazi(k, tabela, (x0 + x1) / 2, ty + h * 0.012, h * 0.026 * (1 if len(tabela) < 13 else 0.8), "#f4d58a")
        # tente (çizgili)
        ay = h * 0.6
        n = 7
        for j in range(n):
            a, b = x0 + sw * 0.04 + j * (sw * 0.92 / n), x0 + sw * 0.04 + (j + 1) * (sw * 0.92 / n)
            k.parca(t1 if j % 2 == 0 else t2, lambda d, s, a=a, b=b: d.polygon([(a * s, ay * s), (b * s, ay * s), ((b + 6) * s, (ay + h * 0.06) * s), ((a + 6) * s, (ay + h * 0.06) * s)], fill=255), golge=(j == 0))
        # vitrin + kapı
        vy = ay + h * 0.07
        vit = "#f6dfa0" if aksam else "#cfe0d4"
        k.parca("#4a2e20", lambda d, s, x0=x0, vy=vy: d.rectangle([(x0 + sw * 0.08) * s, vy * s, (x0 + sw * 0.58) * s, (zemin - h * 0.02) * s], fill=255))
        k.parca(vit, lambda d, s, x0=x0, vy=vy: d.rectangle([(x0 + sw * 0.1) * s, (vy + 8) * s, (x0 + sw * 0.56) * s, (zemin - h * 0.03) * s], fill=255), golge=False)
        for j in range(4):  # vitrindeki ürünler
            bx = x0 + sw * (0.15 + j * 0.1)
            k.parca(["#c8553d", "#e0a23a", "#4f8a6a", "#7a3b48"][(i + j) % 4], lambda d, s, bx=bx: d.rounded_rectangle([bx * s, (zemin - h * 0.075) * s, (bx + sw * 0.07) * s, (zemin - h * 0.035) * s], 6 * s, fill=255))
        k.parca("#6a3f28", lambda d, s, x0=x0, vy=vy: d.rectangle([(x0 + sw * 0.66) * s, vy * s, (x0 + sw * 0.9) * s, zemin * s], fill=255))
        k.parca("#e0b45a", lambda d, s, x0=x0, vy=vy: d.ellipse([(x0 + sw * 0.69) * s, (vy + h * 0.06) * s, (x0 + sw * 0.69 + 14) * s, (vy + h * 0.06 + 14) * s], fill=255), golge=False)
    # kaldırım + parke
    k.parca("#b8a58a", lambda d, s: d.rectangle([0, zemin * s, w * s, (zemin + h * 0.025) * s], fill=255))
    k.parca("#9c8a72" if not aksam else "#7d6556", lambda d, s: d.rectangle([0, (zemin + h * 0.025) * s, w * s, h * s], fill=255))
    tas = "#b09c80" if not aksam else "#8c7262"
    for r in range(4):
        y = zemin + h * (0.035 + r * 0.03)
        for c in range(int(w / (h * 0.05)) + 1):
            x = c * h * 0.05 + (r % 2) * h * 0.025
            k.parca(tas, lambda d, s, x=x, y=y: d.ellipse([x * s, y * s, (x + h * 0.042) * s, (y + h * 0.022) * s], fill=255), golge=False)
    # sokak lambası
    for lx in (sw * 1.0, sw * 3.0):
        k.parca("#2f3a36", lambda d, s, lx=lx: d.rectangle([(lx - 6) * s, h * 0.45 * s, (lx + 6) * s, zemin * s], fill=255))
        k.parca("#f7d98a" if aksam else "#2f3a36", lambda d, s, lx=lx: d.ellipse([(lx - 22) * s, h * 0.43 * s, (lx + 22) * s, (h * 0.43 + 44) * s], fill=255))
    return k.sonuc()


IC = {  # duvar, lambri, zemin, tabela
    "bakkal": ("#e9c98a", "#7a9a6a", "#9a6a44", "HAYRİ BAKKAL"),
    "berber": ("#e6b99a", "#8e2b33", "#d9d2c4", "BERBER CEMİL"),
    "cay_ocagi": ("#d9b47a", "#6a4a30", "#8a5a3a", "ÇAY OCAĞI"),
    "tuhafiye": ("#c9d1a0", "#7a3b48", "#a07a5a", "NERMİN TUHAFİYE"),
    "kahveci": ("#efd6b0", "#2f5d62", "#b98a5a", "ZEYNEP KAHVE"),
}


def _ic(ad, w, h):
    duvar, lam, zem, tabela = IC[ad]
    k = Kagit(w, h, 1)
    k.parca(duvar, lambda d, s: d.rectangle([0, 0, w * s, h * s], fill=255), golge=False, kenar=False)
    zemin = h * 0.8
    k.parca(lam, lambda d, s: d.rectangle([0, (zemin - h * 0.14) * s, w * s, zemin * s], fill=255))
    k.parca(zem, lambda d, s: d.rectangle([0, zemin * s, w * s, h * s], fill=255))
    for i in range(int(w / (h * 0.08)) + 1):  # parke
        x = i * h * 0.08
        k.cizgi(_ton(zem, 0.85), lambda d, s, c, x=x: d.line([(x * s, zemin * s), ((x - h * 0.06) * s, h * s)], fill=c, width=3 * s))
    # pencere ışığı
    k.parca("#f8e6b6", lambda d, s: d.rectangle([w * 0.06 * s, h * 0.14 * s, w * 0.34 * s, h * 0.42 * s], fill=255))
    k.cizgi("#6a4a30", lambda d, s, c: [d.line([(w * 0.2 * s, h * 0.14 * s), (w * 0.2 * s, h * 0.42 * s)], fill=c, width=8 * s), d.line([(w * 0.06 * s, h * 0.28 * s), (w * 0.34 * s, h * 0.28 * s)], fill=c, width=8 * s)])
    # duvar tabelası
    k.parca("#4a2e20", lambda d, s: d.rectangle([w * 0.42 * s, h * 0.08 * s, w * 0.94 * s, h * 0.14 * s], fill=255))
    _yazi(k, tabela, w * 0.68, h * 0.093, h * 0.03 * (1 if len(tabela) < 13 else 0.8), "#f4d58a")
    # raflar
    for r in range(3):
        y = h * (0.24 + r * 0.12)
        k.parca("#6a4a30", lambda d, s, y=y: d.rectangle([w * 0.42 * s, y * s, w * 0.96 * s, (y + h * 0.012) * s], fill=255))
        for j in range(7):
            x = w * (0.44 + j * 0.073)
            renk = ["#c8553d", "#e0a23a", "#4f8a6a", "#7a3b48", "#3f6f8a", "#d98a3a", "#8fa06a"][(r * 3 + j) % 7]
            if ad == "tuhafiye":  # yumak + kumaş topu
                k.parca(renk, lambda d, s, x=x, y=y: d.ellipse([x * s, (y - h * 0.05) * s, (x + w * 0.06) * s, y * s], fill=255))
            elif ad == "cay_ocagi":  # ince belli bardaklar
                k.parca("#b8461f", lambda d, s, x=x, y=y: d.polygon([(x * s, (y - h * 0.05) * s), ((x + w * 0.04) * s, (y - h * 0.05) * s), ((x + w * 0.032) * s, y * s), ((x + w * 0.008) * s, y * s)], fill=255))
            elif ad == "berber":  # şişeler
                k.parca(renk, lambda d, s, x=x, y=y: d.rounded_rectangle([(x + w * 0.01) * s, (y - h * 0.055) * s, (x + w * 0.04) * s, y * s], 6 * s, fill=255))
            else:  # kavanoz / kutu
                k.parca(renk, lambda d, s, x=x, y=y: d.rounded_rectangle([x * s, (y - h * 0.05) * s, (x + w * 0.055) * s, y * s], 8 * s, fill=255))
    # tezgâh ya da mekân öğesi
    if ad == "berber":
        k.parca("#c9d6d4", lambda d, s: d.rectangle([w * 0.06 * s, h * 0.47 * s, w * 0.36 * s, h * 0.62 * s], fill=255))  # ayna
        k.parca("#8e2b33", lambda d, s: d.rounded_rectangle([w * 0.1 * s, h * 0.6 * s, w * 0.32 * s, h * 0.72 * s], 20 * s, fill=255))  # koltuk
        k.parca("#3a3a3a", lambda d, s: d.rectangle([w * 0.2 * s, h * 0.72 * s, w * 0.22 * s, zemin * s], fill=255))
    else:
        k.parca(_ton(lam, 0.8), lambda d, s: d.rectangle([w * 0.5 * s, h * 0.6 * s, w * 1.0 * s, zemin * s], fill=255))
        k.parca(_ton(lam, 1.15), lambda d, s: d.rectangle([w * 0.48 * s, h * 0.585 * s, w * 1.0 * s, h * 0.61 * s], fill=255))
        if ad == "cay_ocagi":  # demlik
            k.parca("#c9c9cf", lambda d, s: d.ellipse([w * 0.6 * s, h * 0.5 * s, w * 0.74 * s, h * 0.59 * s], fill=255))
            k.parca("#b8461f", lambda d, s: d.ellipse([w * 0.62 * s, h * 0.45 * s, w * 0.72 * s, h * 0.52 * s], fill=255))
        elif ad == "kahveci":
            k.parca("#2f3a36", lambda d, s: d.rectangle([w * 0.06 * s, h * 0.47 * s, w * 0.36 * s, h * 0.62 * s], fill=255))
            _yazi(k, "MENÜ", w * 0.21, h * 0.49, h * 0.025, "#f1e6cc")
            k.parca("#c9c9cf", lambda d, s: d.rounded_rectangle([w * 0.6 * s, h * 0.5 * s, w * 0.75 * s, h * 0.59 * s], 10 * s, fill=255))
        elif ad == "bakkal":  # terazi
            k.parca("#c9a24a", lambda d, s: d.ellipse([w * 0.6 * s, h * 0.55 * s, w * 0.76 * s, h * 0.59 * s], fill=255))
            k.parca("#3a3a3a", lambda d, s: d.rectangle([w * 0.67 * s, h * 0.5 * s, w * 0.69 * s, h * 0.56 * s], fill=255))
        elif ad == "tuhafiye":
            for j in range(3):
                k.parca(["#d7a24a", "#7a3b48", "#6f7d4a"][j], lambda d, s, j=j: d.rounded_rectangle([(w * 0.56 + j * w * 0.12) * s, h * 0.54 * s, (w * 0.66 + j * w * 0.12) * s, h * 0.59 * s], 14 * s, fill=255))
    # sarkan lamba
    k.cizgi("#3a3a3a", lambda d, s, c: d.line([(w * 0.38 * s, 0), (w * 0.38 * s, h * 0.42 * s)], fill=c, width=4 * s))
    k.parca("#e9a23a", lambda d, s: d.chord([w * 0.345 * s, h * 0.41 * s, w * 0.415 * s, h * 0.47 * s], 180, 360, fill=255))
    return k.sonuc()


@lru_cache(maxsize=16)
def _ham(ad, w, h):
    os.makedirs(CACHE, exist_ok=True)
    yol = os.path.join(CACHE, f"{ad}_{w}x{h}_v{SURUM}.png")
    if os.path.exists(yol):
        return Image.open(yol).convert("RGBA")
    if ad.startswith("sokak"):
        im = _sokak(h, ad == "sokak_aksam")
    else:
        im = _ic(ad, w, h)
    im.save(yol)
    return im


def set_ciz(ad, w, h, odak=0.5):
    """Sokakta odak: 0=bakkal … 1=kahveci. İç mekânlarda yok sayılır."""
    im = _ham(ad, w, h)
    if im.width == w:
        return im
    x = int(max(0, min(im.width - w, odak * (im.width - w))))
    return im.crop((x, 0, x + w, h))


if __name__ == "__main__":
    import sys
    for a in SETLER:
        set_ciz(a, 1440, 2560).convert("RGB").resize((360, 640)).save(f"/tmp/set_{a}.png")
    print("ok")
