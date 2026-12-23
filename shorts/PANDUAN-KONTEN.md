# Panduan konten Pedagogy Fit

Permintaan pemilik akun, 23 Desember 2026, berlaku mulai episode 12. Isinya dua: tokoh tetap, dan cara bercerita. Baca ini sebelum menulis naskah, bukan sesudah gambarnya jadi.

Angka di bagian tampilan dan ritme adalah patokan kerja kita sendiri, bukan hasil penelitian. Ubah kalau data penonton di YouTube Studio atau TikTok menunjukkan hal lain.

## 1. Tokoh tetap

Gambar acuan: `karakter/lembar.png` (dibuat ulang dengan `karakter/lembar.py`). Di episode 1-11 ada enam wajah manusia yang beda-beda. Mulai sekarang cukup empat orang dan satu kucing.

| Tokoh | Perwatakan | Ciri yang tidak boleh berubah | Cocok untuk | Kode gambar |
|---|---|---|---|---|
| **Jaka** (cowok utama) | Semangat, agak sok tahu, selalu jadi korban pertama | Ikat kepala merah `#d84a44`, rambut cokelat tua, kaus toska `#389498` bergaris oranye, celana navy, jam tangan | Lari, otot, pegal, kram, cedera | `nyeri-perut-samping/src/pelari.py`, wajah dekat di `ke-mana-lemak/src/tokoh.py` |
| **Dinda** (cewek utama) | Kompetitif, gampang deg-degan, tapi cepat bangkit | Bandana kuning `#ffd254`, kuncir kuda hitam, jersey biru `#3e66cc` bergaris kuning, sepatu oranye | Lomba, jantung, napas, panas dan keringat, topik khusus perempuan | `jantung-berdebar/src/tokoh.py` |
| **Neng** (cewek) | Kalem, tidak gampang percaya, bereaksi lewat lirikan | Hijab merah muda `#d4506a` dengan dalaman marun, jaket olahraga biru tua `#3a4e8c` bergaris putih | Mitos makanan dan minuman, puasa, kebiasaan harian | `mitos-air-es/src/tokoh.py` |
| **Bimo** (cowok) | Pede, kocak, pengin hasil instan | Rambut keriting, kumis tipis, singlet merah bata `#d45a4c`, celana biru | Gym, perut, berat badan, tidur, mitos hasil cepat | `sit-up-sixpack/src/perut.py` |
| **Oren** (kucingnya Jaka) | Penasaran, tidak pernah bicara, reaksinya mewakili penonton | Bulu oranye belang `#e07c28`, mata hijau, dada dan ujung kaki putih | Numpang lewat di episode mana pun, atau jadi pemandu | `otot-kedutan/src/oren.py` |

**Memilih cowok atau cewek**

1. Kalau topiknya khusus satu jenis kelamin, ikuti topiknya.
2. Selain itu, pilih dari kolom "cocok untuk".
3. Maksimal dua episode berturut-turut dengan jenis kelamin yang sama. Kalau sudah dua kali, ambil tokoh lain yang paling mendekati.
4. Kalau peserta studinya cuma laki-laki atau cuma perempuan, tulis batasan itu di README, siapa pun tokohnya.

**Aturan tokoh**

- Satu tokoh utama per video, paling banyak satu tokoh pendamping. Orang lain cuma figuran tanpa nama.
- Isi badan boleh jadi tokoh juga (organ yang punya pekerjaan, seperti Pak Diafragma). Cukup satu per video.
- Baju, rambut, dan warna kulit tetap. Yang boleh ganti cuma ekspresi, pose, dan benda yang dipegang. Kostum khusus (misalnya Oren jadi dokter) harus ada alasannya di cerita.
- Gaya wajah mengikuti episode 7-11: mata bulat besar, garis tepi tegas. Wajah Jaka di episode 3-4 masih lebih realistis, jadi digambar ulang dengan gaya ini waktu dia muncul lagi. Badan dan cara larinya tetap.
- Yang ditertawakan kebiasaan atau mitosnya, bukan bentuk badan orangnya.
- Mas Melek (episode 6) dan Rara (episode 9) tidak dipakai lagi. Kalau episodenya dibuat ulang, gantinya Bimo dan Dinda.
- Kepala dan badan diambil dari kode yang sudah ada, jangan digambar dari nol.

## 2. Tampilan bersih dan tajam

- Satu kotak teks di layar, paling banyak 2 baris dan 8 kata. Boleh tambah satu angka besar kalau angkanya memang intinya.
- Kalau gambarnya sudah menjelaskan, teksnya dihapus. Tes: tutup teksnya, ceritanya masih kebaca atau tidak?
- Satu pusat perhatian per adegan. Latar lebih redup daripada tokohnya, dan yang bergerak cuma yang penting.
- Tiga warna utama per adegan ditambah satu warna penekan.
- Sumber muncul satu baris kecil di adegan akhir. Rinciannya di README. Penutup episode 8 menumpuk tiga kotak teks sekaligus, jangan diulang.
- Gambar asli 360x640, diperbesar tepat 3 kali tanpa dihaluskan. Jangan pakai perbesaran pecahan untuk hasil akhir.
- Render lewat `alat/build.sh`. Kualitasnya sudah dinaikkan dari CRF 23 ke 16. Di uji 32 frame episode 8, kemiripan dengan gambar asli naik dari 40,7 ke 47,2 dB.

## 3. Cara bercerita

| Unsur | Artinya | Patokan kita | Contoh yang sudah ada |
|---|---|---|---|
| **Visual hook** | Gambar pembuka yang bikin jempol berhenti | Kejadian anehnya sudah jalan di frame pertama dan kebaca tanpa suara maupun teks. Tidak ada judul atau logo pembuka | Neng membeku di warung es (ep 5) |
| **Pattern interrupt** | Pergantian yang memutus rasa "udah ketebak" | Tiap 5-8 detik ganti jarak kamera, tempat, atau aturan mainnya. Gantinya harus membawa info baru, bukan efek kosong | Kamera selfie jadi pabrik otot (ep 9) |
| **Match cut / match action** | Sambungan adegan lewat bentuk atau gerakan yang sama | Minimal 2 per video. Bentuk, arah, dan letaknya di layar harus nyambung | Air diminum, es batu meluncur ke lambung (ep 5) |
| **Retention** | Alasan buat nonton sampai habis | Hook membuka satu pertanyaan, jawaban lengkapnya ditahan sampai lewat separuh video. Frame akhir nyambung ke frame awal | Lingkaran di episode 3-11 |
| **Pacing** | Cepat lambatnya cerita | Adegan 2-5 detik, melambat waktu angka penting muncul. Teks tampil cukup lama buat dibaca dua kali | Detak jantung ikut tempo lagu (ep 7) |
| **Payoff** | Jawaban yang melunasi janji di hook | Muncul di sekitar 75-90% video, memakai benda atau tokoh yang sama dengan hook, plus satu hal yang bisa langsung dipraktikkan | Kolam lemak surut, otot Bimo kelihatan (ep 8) |

**Ciri khas kita:** tokoh yang sama, isi badan digambar sebagai tempat kerja, lelucon yang tetap sesuai jurnal, Oren numpang lewat, dan akhir yang nyambung ke awal.

## 4. Isi dulu sebelum menggambar

Salin ke README episode dan lengkapi:

```
Tokoh        : (nama, alasan dipilih, tokoh utama episode sebelumnya siapa)
Pertanyaan   : (satu kalimat yang dibuka hook)
Hook 0-3 dtk : (apa yang terlihat di frame pertama)
Interrupt    : (detik berapa, berubah jadi apa)
Match cut    : (dari apa ke apa, minimal 2)
Payoff       : (detik berapa, jawabannya apa)
Loop         : (frame akhir nyambung ke awal lewat apa)
```

## 5. Cek sebelum minta izin unggah

1. Tokohnya sama dengan `karakter/lembar.png`: rambut, baju, warna.
2. Tidak ada adegan dengan lebih dari satu kotak teks, dan tidak ada teks lebih dari 8 kata.
3. Hook kebaca tanpa suara dan tanpa teks.
4. Ada pergantian tiap 5-8 detik, minimal 2 match cut, dan payoff yang menjawab hook.
5. Watermark bersih di semua frame, tepi piksel tajam.
6. Angka di video sama dengan sumbernya.
