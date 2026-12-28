# monetayazilim.com

Moneta Yazılım'ın internet sitesi. Düz HTML + CSS; GitHub Pages yayınlar.

- Sayfa içerikleri: `sayfalar/*.html` (ilk satırlar: yol, başlık, açıklama).
- Ortak üst çubuk, alt bilgi, simgeler ve iletişim bilgileri: `uret.py`.
- Değişiklikten sonra `python3 uret.py` çalıştırılır; üretilen `index.html` dosyaları da depoya eklenir.
- Logo `img/` altında, Moneta logo standardındaki Tip 2 (`marka/` klasöründen kopya; yeniden çizilmez).
- Yazı tipi Lora (SIL OFL, `fonts/Lora_OFL.txt`).

- `indir/`: programların kurulum dosyaları. Yeni sürümde aynı adla üstüne yazılır.

## Alan adı (Cloudflare DNS)
- `monetayazilim.com` A kayıtları: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 (DNS only)
- `www` CNAME → `<github-kullanıcı>.github.io` (DNS only)
- GitHub: Settings → Pages → Custom domain `monetayazilim.com`, "Enforce HTTPS".
