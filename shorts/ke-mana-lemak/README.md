# Ke mana lemak pergi?

Short edukasi olahraga, episode 4. 48 detik, 1080x1920, 30 fps, tanpa narasi (musik dan efek suara orisinal). Frame akhir menyambung ke frame awal, jadi bisa diputar berulang.

Gaya: genre sains pixel art seperti @8bit_sciences, sama dengan episode 2 dan 3. Semua gambar dibuat sendiri lewat kode.

- `ke-mana-lemak.mp4`: video siap unggah
- `thumbnail.png`: thumbnail sekaligus sampul (`src/thumb.py`)
- `src/build.sh`: render ulang (`tokoh.py` tokoh dan tempat, `lemak.py` jadwal, alur, dan label, `audio.py` suara). Memakai alat gambar, pelari, dan isi badan dari episode 2 dan 3
- Logo, nama akun, dan letaknya: `../merek/`

## Alur

| Detik | Adegan |
|---|---|
| 0-3 | Hook: Si Lemak terjepit di mulut pelari, lepas di 0,95, jadi awan gas di 1,45 |
| 3-8,5 | Mundur ke sel lemak, tempat Si Lemak ngekos, lalu alarm energi berbunyi |
| 8,5-16,7 | Salah pintu tiga kali: keringat, WC, otot |
| 16,7-24,4 | Dapur sel: ketemu oksigen, jadi CO2 dan air |
| 24,4-30,9 | 10 stoples lemak: 8,4 jadi gas, 1,6 jadi air |
| 30,9-35,6 | Paru sebagai pintu keluar utama |
| 35,6-39,9 | Napas dicepetin: cuma pusing |
| 39,9-48 | Jogging lawan muffin, lalu kembali ke hook |

## Judul

Lemakmu Keluar Lewat Mulut?! Ini Hitungannya #Shorts

## Caption

Ada di `../CAPTION.md`.

## Dasar ilmiah

Sumber utama: Meerman R, Brown AJ. When somebody loses weight, where does the fat go? BMJ 2014;349:g7257, https://doi.org/10.1136/bmj.g7257. Teks lengkapnya dibaca di situs BMJ.

| Di video | Klaim di sumber | Sumber |
|---|---|---|
| 84% keluar lewat napas, 16% jadi air | Dari massa satu molekul trigliserida, 84% keluar sebagai CO2 dan 16% jadi air | Meerman & Brown, 2014 |
| 10 kg jadi 8,4 kg gas | Dari 10 kg lemak, 8,4 kg diembuskan sebagai CO2 | Meerman & Brown, 2014 |
| Keringat dan WC cuma sedikit | Air hasil pembakaran bisa keluar lewat urine, feses, keringat, napas, air mata | Meerman & Brown, 2014 |
| Jadi otot? Nggak bisa | Lemak berubah jadi otot disebut sebagai salah paham | Meerman & Brown, 2014 |
| Lemak + oksigen: energinya lepas | C55H104O6 + 78 O2 menjadi 55 CO2 + 52 H2O + energi. Massanya tidak berubah jadi energi | Meerman & Brown, 2014 |
| Paru = pintu keluar utama | Paru adalah organ pembuangan utama untuk lemak | Meerman & Brown, 2014 |
| Jogging 1 jam: karbon keluar +20% | Mengganti 1 jam istirahat dengan jogging menaikkan karbon yang keluar dari 203 g ke 240 g sehari | Meerman & Brown, 2014 |
| 1 muffin 100 g = 20% energi sehari | Satu muffin 100 g sekitar 20% kebutuhan energi harian rata-rata orang | Meerman & Brown, 2014 |
| Napas dicepetin: cuma pusing | Napas berlebihan menurunkan kecepatan aliran darah ke otak 34-43% saat berbaring (11 orang sehat) | Thijs dkk., 2008 (PubMed), https://doi.org/10.1152/japplphysiol.00003.2008 |

## Batas bukti

- Angka 84% adalah hitungan kimia dari rumus lemak rata-rata, bukan hasil menimbang peserta. Hitungan ini mengabaikan keton dan massa tubuh nonlemak yang ikut turun.
- Persentase dihitung dari massa lemaknya saja. CO2 yang keluar totalnya lebih berat (28 kg untuk 10 kg lemak) karena ada oksigen yang dihirup.
- Angka +20% dan muffin adalah contoh untuk orang 70 kg di paper itu. Karbon yang keluar saat jogging berasal dari lemak dan karbohidrat, tidak semuanya lemak.
- "Cuma pusing" adalah penyederhanaan. Studi Thijs mengukur aliran darah otak, bukan rasa pusing atau penurunan lemak. Napas cepat tanpa gerak tidak menambah lemak yang dibakar secara berarti, karena karbonnya harus dilepas dulu dari sel lemak.
- Semua gambar di dalam tubuh adalah skema.

## Zona aman (1080x1920)

Mengikuti `../merek/README.md`. Tidak ada label di area watermark dan di kolom tombol kanan.
