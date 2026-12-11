"""Karakter sayfaları: python3 sheet.py <çıktı_klasörü>
Her karakter için ön/yan görünüş, 5 ifade, 7 ağız şekli + kadro görseli."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
from karakter import ciz, KARAKTERLER, IFADELER, AGIZLAR, W, H
from setler import set_ciz

F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
KAGIT = (238, 222, 190, 255)


def bas_kirp(ad, **kw):
    c = KARAKTERLER[ad]
    hcy = 880 - c["boy"] + 190 - 95
    return ciz(ad, **kw).crop((W // 2 - 150, hcy - 170, W // 2 + 150, hcy + 130))


def sayfa(ad, cikis):
    c = KARAKTERLER[ad]
    img = Image.new("RGBA", (2400, 1500), KAGIT)
    d = ImageDraw.Draw(img)
    d.text((60, 40), f"{c['ad']}  ·  {c['yas']}", font=ImageFont.truetype(F, 64), fill=(70, 40, 25))
    d.text((60, 120), "Esnaf Sokağı — karakter sayfası", font=ImageFont.truetype(FR, 30), fill=(120, 90, 60))
    f = ImageFont.truetype(FR, 26)
    for i, (g, etiket) in enumerate((("on", "ÖN"), ("yan", "YAN"))):
        im = ciz(ad, gorunus=g).resize((int(W * 1.25), int(H * 1.25)), Image.LANCZOS)
        img.alpha_composite(im, (20 + i * 560, 300))
        d.text((300 + i * 560, 1440), etiket, font=f, fill=(90, 60, 40))
    x0 = 1200
    d.text((x0, 200), "İFADELER", font=ImageFont.truetype(F, 34), fill=(90, 60, 40))
    for i, e in enumerate(IFADELER):
        im = bas_kirp(ad, ifade=e, agiz="kapali")
        img.alpha_composite(im.resize((220, 220), Image.LANCZOS), (x0 + i * 236, 250))
        d.text((x0 + i * 236 + 60, 475), e, font=f, fill=(90, 60, 40))
    d.text((x0, 560), "AĞIZ ŞEKİLLERİ (çeneyi geçmez)", font=ImageFont.truetype(F, 34), fill=(90, 60, 40))
    for i, a in enumerate(AGIZLAR):
        im = bas_kirp(ad, agiz=a)
        img.alpha_composite(im.resize((160, 160), Image.LANCZOS), (x0 + i * 168, 610))
        d.text((x0 + i * 168 + 50, 775), a, font=f, fill=(90, 60, 40))
    d.text((x0, 860), "POZLAR", font=ImageFont.truetype(F, 34), fill=(90, 60, 40))
    pozlar = ["normal", "el"] + (["tepsi"] if ad == "yusuf" else []) + (["gozluk"] if ad == "nermin" else [])
    for i, p in enumerate(pozlar):
        im = ciz(ad, poz=p, ifade="mutlu").resize((300, 540), Image.LANCZOS)
        img.alpha_composite(im, (x0 + i * 320, 910))
        d.text((x0 + i * 320 + 120, 1450), p, font=f, fill=(90, 60, 40))
    img.convert("RGB").save(os.path.join(cikis, f"sayfa_{ad}.png"))


def kadro(cikis):
    bg = set_ciz("sokak_gunduz", 2400, 1350).copy()
    for i, ad in enumerate(["hayri", "cemil", "yusuf", "nermin", "zeynep", "pasa"]):
        poz = "tepsi" if ad == "yusuf" else ("el" if ad == "zeynep" else "normal")
        im = ciz(ad, poz=poz, ifade="mutlu", agiz="kapali").resize((440, 792), Image.LANCZOS)
        bg.alpha_composite(im, (-20 + i * 400, 1350 - 792 - 20 if ad != "pasa" else 1350 - 792 + 10))
    d = ImageDraw.Draw(bg)
    d.text((60, 40), "ESNAF SOKAĞI", font=ImageFont.truetype(F, 90), fill=(250, 240, 220), stroke_width=6, stroke_fill=(70, 40, 25))
    bg.convert("RGB").save(os.path.join(cikis, "kadro.png"))


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    for ad in KARAKTERLER:
        sayfa(ad, out)
    kadro(out)
    print("bitti:", out)
