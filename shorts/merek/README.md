# Panduan merek Pedagogy Fit untuk video vertikal

Logo, nama akun, dan penanda waktu selalu digambar oleh `merek.py`. Episode baru cukup mengimpornya, jadi letak dan ukurannya tidak bisa beda antar konten.

## Letak tetap (kanvas 1080x1920)

| Elemen | Letak | Aturan |
|---|---|---|
| Kotak logo | x 120-253, y 288-403 (kiri atas) | Ada di setiap frame, tidak bergerak, ukuran asli 1:1 |
| Nama akun `@pedagogy.fit` | menempel di kanan logo, baris bawah | Ada di setiap frame |
| Penanda waktu | menempel di kanan logo, baris atas | Hanya kalau adegan perlu; ujung kanan maksimal x 888 |
| Judul dan label isi | mulai y 416 | Jangan masuk ke area logo |
| Kotak merek di thumbnail | x 296-784, y 1500-1662 (tengah bawah) | Bentuk sama di semua thumbnail |

Warna: krem `#FAF6E8` di atas gelap `#0C1014`. Font: Press Start 2P, 24 px.

## Kenapa kiri atas

Batas di bawah ini adalah area yang bisa tertutup tombol, judul, atau nama channel. Letak logo memakai batas paling ketat dari ketiganya.

| Platform | Atas | Bawah | Kiri | Kanan | Sumber |
|---|---|---|---|---|---|
| YouTube Shorts | 288 | 672 | 48 | 192 | Templat iklan vertikal Google, https://support.google.com/google-ads/answer/9128498 |
| Instagram Reels | 269 (14%) | 672 (35%) | 65 (6%) | 65 (6%) | Panduan iklan Meta |
| TikTok | 240 | 660 | 120 | 120, lalu 300 mulai y 840 | Templat In-Feed TikTok, diukur oleh https://shotstack.io/learn/vertical-video-safe-zones/ |

Angka ini dibuat untuk iklan, jadi lebih ketat daripada tampilan video biasa.

## Cara pakai

```python
sys.path.insert(0, '../../merek'); import merek
ov = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
merek.time_marker(ov, '>', 'SAAT SEGAR')   # opsional: '>', '>>', '<<'
merek.mark(ov)                             # wajib, paling akhir, setiap frame
merek.thumb_mark(ov)                       # khusus thumbnail
```
