# Kenapa muka merah saat olahraga

Short edukasi olahraga, episode 9. 47,6 detik, 1080x1920, 30 fps, tanpa narasi (musik dan efek suara orisinal). Frame akhir menyambung ke frame awal, jadi bisa diputar berulang.

Gaya: genre sains pixel art seperti @8bit_sciences. Ritme editan sama dengan episode sebelumnya, tetapi tokoh, tempat, dan perpindahan adegannya baru. Semua gambar dibuat sendiri lewat kode.

- `muka-merah.mp4`: video siap unggah
- `thumbnail.png`: thumbnail sekaligus sampul (`src/thumb.py`)
- `src/`: `rara.py` tokoh dan tempat, `merah.py` jadwal, alur, dan label, `audio.py` suara
- Render ulang: `../alat/build.sh muka-merah merah`
- Logo, nama akun, dan letaknya: `../merek/`

Judul di brief terpotong ("... Saat Olahraga?"). Dari penjelasannya soal vasodilatasi dan buang panas, topiknya dibaca sebagai "Kenapa muka merah saat olahraga?".

## Alur

| Detik | Adegan |
|---|---|
| 0-3,6 | Hook: kamera selfie Rara habis lari. Kotak pendeteksi "wajah 99%" berubah jadi "tomat 99%", terus ada tomat ikut ngos-ngosan |
| 3,6-11 | Pabrik otot: 8 bola energi di ban berjalan, 6 masuk tungku panas, 2 muter roda gerak |
| 11-20,5 | Jalan tol darah menuju kulit. Palang dibuka, jalannya melebar, sel darah membuang apinya ke udara |
| 20,5-29,4 | Peta aliran darah di muka, naik di 120, 140, dan 160 detak per menit. Bibirnya tetap kalem |
| 29,4-35,3 | Tiga teman dengan warna kulit beda, dilihat biasa dan lewat peta aliran darah |
| 35,3-40,7 | Ngadem: semprot air dan kipas angin |
| 40,7-47,6 | Layar ponsel berisi tanda bahaya dan tombol 119, lalu membesar jadi kamera selfie lagi |

## Judul

Habis Lari Kok Muka Kayak Tomat?! Ini Sebabnya #Shorts

## Caption

Ada di `../CAPTION.md`.

## Dasar ilmiah

Hayashi, Charkoudian, dan Wendt dibaca lewat abstraknya. Miyazawa terbuka di jurnalnya.

| Di video | Klaim di sumber | Sumber |
|---|---|---|
| Dari 8 energi, cuma 2 jadi gerak | Lebih dari 75% energi yang dihasilkan otot lepas jadi panas | Wendt dkk., 2007, https://doi.org/10.2165/00007256-200737080-00002 |
| Pembuluh darah di kulit melebar, dari segelas jadi 6-8 liter semenit | Aliran darah kulit sekitar 250 mL per menit saat istirahat, bisa sampai 6-8 L per menit saat tubuh sangat kepanasan | Charkoudian, 2003, https://doi.org/10.4065/78.5.603 |
| 12 orang ngayuh sepeda, makin berat makin deras, kecuali bibir | 12 orang mengayuh 15 menit di 120, 140, dan 160 detak per menit. Aliran darah di dahi, kelopak, hidung, pipi, dan telinga naik sesuai beban, bibir tidak ikut | Hayashi dkk., 2021, https://doi.org/10.1055/a-1244-9870 |
| Di kulit gelap merahnya susah kelihatan | Perubahan warna bisa lebih susah dilihat di kulit cokelat atau hitam | NHS, https://www.nhs.uk/conditions/heat-exhaustion-heatstroke/ |
| Air dan kipas: aliran darah di muka turun 64% | Kabut air dan kipas ke muka saat bersepeda menurunkan aliran darah kulit muka 64% (9 orang) | Miyazawa dkk., 2012, https://doi.org/10.3389/fphys.2012.00308 |
| Tanda bahaya: bingung, kejang, pingsan, 30 menit gak pulih | Tanda serangan panas (heatstroke) yang butuh pertolongan darurat | NHS, halaman yang sama |
| Telepon 119 | Nomor darurat medis, bisa diakses di semua kabupaten dan kota | Kemenkes, https://kemkes.go.id/id/akses-darurat-medis-119-kini-bisa-melalui-satusehat-mobile |

## Batas bukti

- "6-8 liter" itu batas atas saat tubuh sangat kepanasan. Lari santai tidak sampai segitu.
- 6 dari 8 sama dengan 75%, padahal sumbernya menulis lebih dari 75%. Dibulatkan supaya gampang dilihat.
- Studi sepeda dan studi kipas masing-masing cuma 12 dan 9 orang. Warna di peta aliran darah menggambarkan arah hasilnya, bukan data asli tiap titik.
- Alasan bibir tidak ikut naik tidak dibahas di video, karena belum dicek lebih jauh.
- Muka merah juga bisa karena hal lain, misalnya rosacea, alergi, atau kulit terbakar matahari. Kalau merahnya tidak wajar atau tidak hilang, periksa ke dokter.
- Ukuran sel darah, lebar pembuluh, dan api cuma penggambaran.

## Zona aman (1080x1920)

Mengikuti `../merek/README.md`. Tidak ada label di area watermark dan di kolom tombol kanan.
