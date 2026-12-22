# Kenapa jantung berdebar kencang sebelum mulai

Short edukasi olahraga, episode 7. 48 detik, 1080x1920, 30 fps, tanpa narasi (musik dan efek suara orisinal). Frame akhir menyambung ke frame awal, jadi bisa diputar berulang.

Gaya: genre sains pixel art seperti @8bit_sciences. Ritme editan dan rasa musiknya sama dengan episode sebelumnya, tetapi tokoh, tempat, sudut gambar, dan perpindahan adegannya baru. Semua gambar dibuat sendiri lewat kode.

- `jantung-berdebar.mp4`: video siap unggah
- `thumbnail.png`: thumbnail sekaligus sampul (`src/thumb.py`)
- `src/build.sh`: render ulang (`tokoh.py` tokoh dan tempat, `debar.py` jadwal, alur, dan label, `audio.py` suara). Memakai alat gambar dasar dari episode 2 dan 3
- Logo, nama akun, dan letaknya: `../merek/`

## Alur

| Detik | Adegan |
|---|---|
| 0-3,5 | Hook: lensa rontgen di dada Dinda, jantungnya ngebut, kamera mundur dan ternyata dia masih diam di balok start |
| 3,5-12,7 | Palang pemindai turun. Tubuh tembus pandang: aba-aba masuk telinga, otak kirim sinyal lewat saraf, adrenalin nyusul lewat darah dari kelenjar di atas ginjal |
| 12,7-18,6 | Jantung besar dan garis EKG: 67 jadi 148 detak per menit |
| 18,6-20,9 | Kaki yang masih diam di balok start, yang gerak cuma semut |
| 20,9-26 | Dua pelari dilihat dari atas: sprinter 148, jarak jauh 108 |
| 26-35,3 | Papan skor LED: dadakan 119 detik, pakai aba-aba 135 detik |
| 35,3-41,2 | Dinda deg-degan, lalu ganti pikiran dari "takut gagal" ke "badanku siap" |
| 41,2-48 | Tanda bahaya dan sumber, lalu posisi "siap" dan kembali ke hook |

Jantung di gambar, bunyi dug-dug, garis EKG, dan tempo lagunya memakai hitungan detak yang sama.

## Judul

Belum Lari Kok Udah Deg-degan?! Ini Sebabnya #Shorts

## Caption

Ada di `../CAPTION.md`.

## Dasar ilmiah

Miyamoto dibaca teks lengkapnya di PubMed Central. French, Moore, dan Gourine dibaca lewat abstrak atau halaman jurnalnya. Angka McArdle diambil dari kutipan di Miyamoto, karena makalah aslinya berbayar.

| Di video | Klaim di sumber | Sumber |
|---|---|---|
| Sprinter 67 jadi 148, jarak jauh 108 | Detak jantung tepat sebelum start naik dari 67 ke 148 per menit pada pelari sprint, dan dari 59 ke 108 pada pelari jarak jauh | McArdle dkk., 1967, https://doi.org/10.1152/jappl.1967.23.4.566, dikutip di Miyamoto dkk., 2022 |
| Makin ngebut larinya nanti, makin kenceng deg-degannya | Detak sebelum start paling tinggi di lomba paling pendek, makin rendah di lomba yang lebih panjang. Di sepeda, kenaikannya juga ikut beban yang akan dikerjakan | McArdle dkk., 1967; Miyamoto dkk., 2022, https://doi.org/10.14814/phy2.15210 |
| Otak kasih kode, jantung dikabarin lewat saraf | Penyesuaian sebelum mulai diatur dari otak (feedforward). Saat mulai bergerak, rem dari saraf vagus berkurang, lalu saraf simpatis ikut mendorong | Miyamoto dkk., 2022; Gourine dan Ackland, 2019, https://doi.org/10.1152/physiol.00041.2018 |
| Adrenalin nyusul lewat darah | Adrenalin di darah 270% di atas hari kontrol, diukur sebelum latihan squat berat dimulai (10 pria terlatih) | French dkk., 2007, https://doi.org/10.1152/japplphysiol.00586.2006 |
| 15 orang ngayuh 2 kali: 119 dan 135 detik | Waktu sampai tidak kuat lagi 135 detik dengan hitung mundur, 119 detik tanpa hitung mundur (p = 0,003) | Miyamoto dkk., 2022 |
| Badanmu lagi siap-siap | Orang yang diajak menganggap debarannya sebagai bantuan memukul bola golf lebih akurat di bawah tekanan daripada kelompok kontrol (50 orang) | Moore dkk., 2015, https://doi.org/10.1123/jsep.2014-0186 |
| Nyeri dada, sesak, mau pingsan: berhenti, terus periksa | Berdebar dengan nyeri dada, sesak, atau rasa mau pingsan perlu pertolongan segera | NHS, https://www.nhs.uk/symptoms/heart-palpitations/ |

## Batas bukti

- Brief awal menyebut adrenalin sebagai penyebabnya. Video menaruh saraf lebih dulu, karena sinyal saraf sampai lebih cepat daripada hormon yang harus ikut aliran darah.
- Angka 67 ke 148 berasal dari pelari sprint terlatih di tahun 1967. Detak orang lain bisa beda jauh. Di Miyamoto, kenaikan pada menit terakhir sebelum mulai cuma sekitar 24%.
- Uji sepeda itu kecil: 15 pria muda sehat, umur rata-rata 21 tahun. Hasilnya belum tentu sama untuk perempuan, orang yang lebih tua, atau olahraga lain. Penelitinya menulis penyesuaian awal ini "mungkin" berperan.
- Moore menguji pukulan golf, jadi manfaatnya untuk lari belum dibuktikan di studi itu.
- Deg-degan sebelum mulai tidak menggantikan pemanasan.
- Garis EKG, warna organ, dan butiran adrenalin cuma penggambaran, ukurannya dibesarkan supaya kelihatan.

## Zona aman (1080x1920)

Mengikuti `../merek/README.md`. Tidak ada label di area watermark dan di kolom tombol kanan.
