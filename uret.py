#!/usr/bin/env python3
"""Moneta Yazılım sitesini üretir.

Sayfaların içeriği `sayfalar/` klasöründedir (her dosyanın ilk satırları başlık ve açıklama).
Ortak üst çubuk, alt bilgi ve simgeler burada. Çalıştırmak: python3 uret.py
Çıktı: kök klasördeki index.html ve <sayfa>/index.html dosyaları (GitHub Pages bunları yayınlar).
"""
import pathlib
import re
import urllib.parse

KOK = pathlib.Path(__file__).parent
SITE = "https://monetayazilim.com"
TEL = "0545 410 09 16"
TEL_LINK = "tel:+905454100916"
WA = "905454100916"
INFO = "info@monetayazilim.com"
DESTEK = "destek@monetayazilim.com"

# Basit çizgi simgeler (24x24, stroke=currentColor). Moneta için çizildi.
S = {
    "takvim": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "salon": '<circle cx="12" cy="12" r="3"/><circle cx="5" cy="6" r="2"/><circle cx="19" cy="6" r="2"/><circle cx="5" cy="18" r="2"/><circle cx="19" cy="18" r="2"/>',
    "kisi": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.6 3.4-5.5 6.5-5.5s5.7 1.9 6.5 5.5"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14.8c2 .7 3.2 2.5 3.5 5.2"/>',
    "para": '<circle cx="12" cy="12" r="9"/><path d="M12 7v10M9.5 9.5c0-1.2 1.1-2 2.5-2s2.5.8 2.5 2-1.1 1.8-2.5 2.2-2.5 1-2.5 2.3 1.1 2 2.5 2 2.5-.8 2.5-2"/>',
    "zil": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
    "mesaj": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
    "yazici": '<path d="M7 9V3h10v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/>',
    "kalkan": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "bina": '<path d="M4 21V5l8-3 8 3v16"/><path d="M2 21h20M9 21v-5h6v5M8 8h2M14 8h2M8 12h2M14 12h2"/>',
    "kamu": '<path d="M3 9l9-5 9 5"/><path d="M5 9v9M9.5 9v9M14.5 9v9M19 9v9M3 21h18M3 18h18"/>',
    "defter": '<path d="M5 3h12a2 2 0 0 1 2 2v16H7a2 2 0 0 1-2-2z"/><path d="M5 17a2 2 0 0 1 2-2h12M9 7h6M9 10h4"/>',
    "bordro": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h4"/>',
    "pazar": '<path d="M3 10l2-6h14l2 6"/><path d="M3 10c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3s3-1.3 3-3"/><path d="M5 13v8h14v-8M10 21v-5h4v5"/>',
    "telefon": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2"/>',
    "eposta": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "whatsapp": '<path d="M4 20l1.3-4A8 8 0 1 1 8 18.7z"/><path d="M9 8.5c0 3.5 3 6.5 6.5 6.5l1-1.6-2-1-1 .9a4.5 4.5 0 0 1-2.3-2.3l.9-1-1-2z"/>',
    "kitap": '<path d="M3 5c3-1 6-1 9 1 3-2 6-2 9-1v14c-3-1-6-1-9 1-3-2-6-2-9-1z"/><path d="M12 6v14"/>',
    "tablet": '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M11 18h2"/>',
    "yildiz": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
    "saat": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "anahtar": '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M15 8l2 2"/>',
    "cop": '<path d="M4 7h16M9 7V4h6v3M6 7l1 14h10l1-14"/>',
}


def simge(ad: str) -> str:
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{S[ad]}</svg>')


def wa(metin: str) -> str:
    return f"https://wa.me/{WA}?text=" + urllib.parse.quote(metin)


MENU = [
    ("/", "Ana sayfa"),
    ("/rezervasyon/", "Rezervasyon"),
    ("/#yazilimlar", "Yazılımlar"),
    ("/kilavuzlar/", "Kılavuzlar"),
    ("/iletisim/", "İletişim"),
]


def sablon(yol: str, baslik: str, aciklama: str, govde: str, kok: str, gizli: bool = False) -> str:
    robots = '\n<meta name="robots" content="noindex">' if gizli else ""
    menu = "".join(
        f'<a href="{kok}{h.lstrip("/")}"' + (' aria-current="page"' if h == yol else "") + f">{a}</a>"
        for h, a in MENU
    )
    tam_baslik = baslik if yol == "/" else f"{baslik} · Moneta Yazılım"
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{tam_baslik}</title>
<meta name="description" content="{aciklama}">
<link rel="canonical" href="{SITE}{yol}">
<meta property="og:title" content="{tam_baslik}">
<meta property="og:description" content="{aciklama}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{yol}">
<meta property="og:image" content="{SITE}/img/logo-512.png">
<meta name="theme-color" content="#5A3E8E">{robots}
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="{kok}img/sikke-192.png" type="image/png" sizes="192x192">
<link rel="icon" href="{kok}img/sikke.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{kok}img/sikke-256.png">
<link rel="preload" href="{kok}fonts/Lora-Bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{kok}css/site.css">
</head>
<body>
<header class="ust">
  <div class="kap">
    <a class="marka" href="{kok}"><img src="{kok}img/sikke.svg" alt="" width="44" height="44"><span>Moneta<small>YAZILIM</small></span></a>
    <nav class="menu" aria-label="Ana menü">{menu}</nav>
  </div>
</header>
<main>
{govde}
</main>
<footer class="alt">
  <div class="kap">
    <div class="izgara">
      <div>
        <a class="marka" href="{kok}"><img src="{kok}img/sikke.svg" alt="" width="44" height="44"><span>Moneta<small>YAZILIM</small></span></a>
        <p style="margin-top:12px">İşletmeler ve kamu kurumları için sade, güvenilir yazılımlar.</p>
      </div>
      <div>
        <h4>Yazılımlar</h4>
        <ul>
          <li><a href="{kok}rezervasyon/">Moneta Rezervasyon</a></li>
          <li><a href="{kok}on-muhasebe/">Ön Muhasebe</a></li>
          <li><a href="{kok}bordro/">Memur ve İşçi Bordro</a></li>
          <li><a href="{kok}pazar-yeri/">Pazar Yeri Yönetimi</a></li>
        </ul>
      </div>
      <div>
        <h4>Destek</h4>
        <ul>
          <li><a href="{kok}kilavuzlar/">Kılavuzlar</a></li>
          <li><a href="{kok}gizlilik/">Gizlilik ve KVKK</a></li>
          <li><a href="{kok}hesap-silme/">Hesap silme</a></li>
        </ul>
      </div>
      <div>
        <h4>İletişim</h4>
        <ul>
          <li><a href="{TEL_LINK}">{TEL}</a></li>
          <li><a href="{wa("Merhaba, Moneta yazılımları hakkında bilgi almak istiyorum.")}">WhatsApp</a></li>
          <li><a href="mailto:{INFO}">{INFO}</a></li>
          <li><a href="mailto:{DESTEK}">{DESTEK}</a></li>
        </ul>
      </div>
    </div>
    <div class="telif">© 2026 Moneta Yazılım · Ali Gündoğan</div>
  </div>
</footer>
</body>
</html>
"""


def uret():
    sayfalar = sorted((KOK / "sayfalar").glob("*.html"))
    adresler = []
    for dosya in sayfalar:
        ham = dosya.read_text(encoding="utf-8")
        ust, govde = ham.split("\n---\n", 1)
        bilgi = dict(re.findall(r"^(\w+):\s*(.*)$", ust, re.M))
        yol = bilgi["yol"]
        derinlik = 0 if yol in ("/", "/404.html") else yol.strip("/").count("/") + 1
        kok = "/" if yol == "/404.html" else ("./" if derinlik == 0 else "../" * derinlik)
        # Gövdedeki {{...}} yer tutucuları
        govde = re.sub(r"\{\{simge:(\w+)\}\}", lambda m: simge(m.group(1)), govde)
        govde = re.sub(r"\{\{wa:([^}]+)\}\}", lambda m: wa(m.group(1)), govde)
        govde = (govde.replace("{{kok}}", kok).replace("{{tel}}", TEL).replace("{{tel_link}}", TEL_LINK)
                 .replace("{{info}}", INFO).replace("{{destek}}", DESTEK))
        gizli = bilgi.get("gizli") == "evet" or yol == "/404.html"
        html = sablon(yol, bilgi["baslik"], bilgi["aciklama"], govde.strip(), kok, gizli)
        if yol == "/404.html":
            hedef = KOK / "404.html"
        else:
            hedef = KOK / yol.strip("/") / "index.html" if yol != "/" else KOK / "index.html"
            if not gizli:
                adresler.append(yol)
        hedef.parent.mkdir(parents=True, exist_ok=True)
        hedef.write_text(html, encoding="utf-8")
        print("yazıldı:", hedef.relative_to(KOK))
    (KOK / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{SITE}{a}</loc></url>\n" for a in adresler)
        + "</urlset>\n", encoding="utf-8")


if __name__ == "__main__":
    uret()
