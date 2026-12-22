# Panduan merek Pedagogy Fit untuk video vertikal

Pilihan pemilik akun, 22 Desember 2026. Berlaku untuk semua konten berikutnya, jangan diubah tanpa diminta.

1. **Watermark video:** logo bersih, warna krem, **tanpa kotak**, kiri bawah, dengan `@pedagogy.fit` di kanannya. Tampil di setiap frame dan tidak bergerak.
2. **Thumbnail:** logo dan nama akun yang sama, juga **tanpa kotak**, di **tengah bawah**.
3. **Gambar yang mengalah, bukan logo.** Kaki tokoh, kursi, dan teks digeser supaya tidak menabrak watermark.

Semua digambar oleh `merek.py`. Episode baru cukup mengimpornya, jadi letak dan ukurannya tidak bisa beda antar konten.

## Letak tetap (kanvas 1080x1920)

| Elemen | Letak | Aturan |
|---|---|---|
| Logo video | x 52, y 1470 (pojok kiri atas), ukuran asli 1:1 | Setiap frame |
| Nama akun | kanan logo, huruf 24 px, sampai sekitar x 501 | Setiap frame |
| Area kosong untuk watermark | x 48-520, y 1452-1590 | Tidak ada teks lain atau kaki tokoh |
| Penanda waktu | x 60, y 286 (kiri atas) | Hanya kalau adegan perlu |
| Logo thumbnail | rata tengah, garis tengah y 1581 | Latar di belakangnya dibuat tenang |

Warna: krem `#FAF6E8` dengan bayangan tipis gelap `#0C1014`. Font: Press Start 2P.

## Cek zona aman

- Sudah dilihat di aplikasi YouTube Shorts di HP pemilik akun (layar tinggi): watermark bebas dari tombol, nama channel, dan judul.
- Di layar yang lebih pendek (9:16), nama channel dan judul tampil di atas video. Perkiraan pihak ketiga untuk Shorts biasa: 390 px terbawah (mulai y 1530), jadi bagian bawah logo mungkin ikut tertutup. Sumber: https://filmscribe.ai/en/tools/youtube-shorts-safe-zone
- Kalau video dipakai sebagai **iklan**, area ini tidak aman: Google meminta 672 px terbawah dikosongkan (https://support.google.com/google-ads/answer/9128498).

## Cara pakai

```python
sys.path.insert(0, '../../merek'); import merek
ov = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
merek.time_marker(ov, '>', 'SAAT SEGAR')   # opsional: '>', '>>', '<<'
merek.mark(ov)                             # wajib, paling akhir, setiap frame
merek.thumb_mark(ov)                       # khusus thumbnail
```
