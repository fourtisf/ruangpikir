# EP 55 — Udah baca berkali-kali, kok pas ujian lupa?

Status: **sudah diproduksi** — `videos/ruang-pikir-ep55-baca-ulang.mp4` (±52 detik, 1080×1920, dengan **lagu instrumental orisinal**), halaman web `ruangpikir.id/episode/baca-ulang/`.
Format: rumus hook pemenang **"[masalah]? Jangan [kebiasaan]. Coba ini"** + kalimat disensor (rumus EP24). Ini ide nomor 1 (rekomendasi utama) dari riset tren netizen Indonesia 24 Nov 2026, dipilih ALFA dengan permintaan **hook + animasi visual bagus**. Momennya musim UAS (unggah sebelum ujian akhir semester).
Gaya: premium **"meja belajar malam + kartu ingatan"**: buku terbuka yang halamannya berbalik cepat, penghitung 1x→14x, kartu ingatan yang mengorbit kepala (menyala atau jatuh memudar), balok kaca BACA/TES, timbangan 3D dengan tokoh berdiri di piringnya, dan buku yang menutup.

## Riset
- **Sumber utama:** Roediger, H. L., & Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. *Psychological Science, 17*(3), 249–255.
  - Mahasiswa mempelajari teks bacaan.
  - Eksperimen 2 punya tiga kelompok: SSSS (baca empat kali), SSST, dan STTT (baca sekali lalu menguji diri tiga kali dengan menuliskan semua yang diingat).
  - Tes 5 menit kemudian: baca ulang menang (±81% vs ±75%).
  - Tes seminggu kemudian, hasilnya **kebalik**: STTT ingat **±61%**, SSSS **±40%**.
  - Kelompok SSSS justru **paling yakin** bakal ingat.
  - Kelompok baca ulang membaca teks **±14 kali**, kelompok uji diri **±3,4 kali**.
- **Sumber angka:** rilis Washington University in St. Louis (2006), "Repeated test-taking better for retention than repeated studying, research shows". Abstrak resmi mengonfirmasi arah temuan dan efek keyakinan.
- **Pendukung:** meta-analisis Rowland, C. A. (2014), *Psychological Bulletin, 140*(6), 1432–1463: efek menguji diri g = 0,50, makin besar bila jarak ke tes lebih dari sehari.
- **Jujur soal batasnya:**
  - Paper lengkap tidak bisa dibuka dari sesi ini (diblokir jaringan), jadi angka diambil dari rilis universitas peneliti. Angka "sekitar 3 kali" di hook adalah pembulatan dari 3,4.
  - Materinya teks bacaan, pesertanya mahasiswa AS.
  - Untuk tes yang langsung (5 menit), baca ulang masih unggul. Ini ditampilkan di video.
  - Kalimat "Tutup bukunya, jelasin ulang yang kamu ingat, baru cek." **dekat dengan yang diuji** (menuliskan ulang tanpa melihat buku). Langkah "baru cek" adalah tambahan praktis, karena di eksperimen aslinya peserta tidak diberi umpan balik.
- Tidak ada data Francesca Gino.

## Judul di layar
```
Udah baca berkali-kali, kok [pas ujian lupa?]
```

## Hook (detik 0–3)
- Suara: **"Baca materi empat belas kali, kalah sama yang cuma baca sekitar tiga kali? Riset bilang: bisa banget."**
- Visual sejak frame pertama:
  - Kamera mendorong pelan. Tokoh membaca buku yang halamannya berbalik sangat cepat, penghitung **1x → 14x** naik.
  - Tokoh kedua masuk dengan penghitung **3x**, lalu muncul **VS**.
  - Kartu ingatan biru milik si pembaca ulang jatuh memudar, sedangkan kartu emas tokoh 3x menyala dan mahkota turun ke kepalanya.
  - Stempel **BISA BANGET**.

## Naskah suara (vo.py, anchor = waktu animasi, DUR 42)
```python
LINES = [
    (0.15, "Baca materi empat belas kali, kalah sama yang cuma baca sekitar tiga kali? Riset bilang: bisa banget."),
    (6.49, "Tahun dua ribu enam, Henry Roediger dan Jeffrey Karpicke nguji mahasiswa yang belajar satu teks."),
    (11.02, "Kelompok pertama, cuma baca ulang terus. Kelompok kedua, baca sekali, terus nguji diri tiga kali."),
    (16.02, "Lima menit kemudian, yang baca ulang menang. Tapi seminggu kemudian, hasilnya kebalik."),
    (20.73, "Yang nguji diri ingat enam puluh satu persen. Yang baca ulang cuma empat puluh, padahal mereka paling yakin."),
    (25.84, "Jadi sebelum ujian, jangan cuma baca ulang. Coba ini."),
    (30.74, "Tutup bukunya, jelasin ulang yang kamu ingat, baru cek."),
    (34.03, "Kirim ke grup kelasmu yang lagi kebut semalam."),
    (36.6, "Follow Ruang Pikir, biar makin kenal isi kepalamu."),
]
```
- Transkripsi sesuai naskah dan instruksi gaya tidak ikut terbaca.
- Ada jeda dramatis ±0,7 dtk sebelum kalimat yang dibuka.

## Adegan
| Waktu animasi | Visual |
|---|---|
| 0–6.5 | **Hook:** buku berbalik cepat + penghitung 1x→14x vs tokoh 3x + **VS** → kartu ingatan si pembaca ulang jatuh, mahkota ke tokoh 3x → **BISA BANGET**. |
| 6.5–11.0 | Kartu ARSIP RISET 2006 · Roediger & Karpicke · Psychological Science → panel kaca **TEKS BACAAN** yang baris-barisnya tertulis + 3 tokoh mahasiswa membaca. |
| 11.0–16.0 | **KELOMPOK 1**: empat balok kaca BACA jatuh berurutan. **KELOMPOK 2**: balok BACA + tiga balok emas TES. Chip **NGUJI DIRI = TULIS SEMUA YANG DIINGAT**. |
| 16.0–20.7 | Timbangan 3D dengan tokoh berdiri di kedua piring: **5 MENIT**, piring BACA ULANG turun (mahkota) → **SEMINGGU**, timbangan berbalik ke NGUJI DIRI (mahkota) → stempel **KEBALIK!** |
| 20.7–25.8 | Tokoh NGUJI DIRI dengan kartu ingatan menyala + angka **61%** menghitung naik → tokoh BACA ULANG, kartu ingatannya jatuh + **40%** → alat ukur **PALING YAKIN** naik hampir penuh. |
| 25.8–34.0 | Buku berbalik cepat dicoret + stempel **JANGAN CUMA BACA ULANG** → kartu emas CARA BELAJAR buram + gembok → jeda → dibuka: **"Tutup bukunya, jelasin ulang yang kamu ingat, baru cek."** + sinar → buku menutup (sampul MATERI), kartu ingatan menyala satu per satu → centang + **CEK YANG KELEWAT**. |
| 34.0–36.6 | **KIRIM KE GRUP KELASMU**: panel kirim (Grup Kelas / Teman Sebangku / Kakak Tingkat / Sahabat) + ketukan + pesawat kertas → tiga tokoh belajar dengan kartu ingatan menyala. |
| 36.6–42 | Outro logo + RUANG PIKIR + ruangpikir.id + tombol Follow. |

## Teks cover Reels
```
Baca 14 kali kalah sama yang baca 3 kali?
```
Alternatif: `Mau ujian? Jangan cuma baca ulang` · `Cara belajar yang bikin nggak gampang lupa`

## Caption Instagram
```
Baca materi 14 kali, kalah sama yang cuma baca sekitar 3 kali? Riset bilang: bisa banget 📚

Tahun 2006, Henry Roediger dan Jeffrey Karpicke nguji mahasiswa yang belajar satu teks. Kelompok pertama cuma baca ulang terus. Kelompok kedua baca sekali, terus nguji diri tiga kali (nulis semua yang diingat).

Lima menit kemudian, yang baca ulang menang. Tapi seminggu kemudian, hasilnya kebalik 😳
Yang nguji diri ingat 61%. Yang baca ulang cuma 40%, padahal mereka paling yakin bakal ingat.

Jadi sebelum ujian, jangan cuma baca ulang. Coba ini:
"Tutup bukunya, jelasin ulang yang kamu ingat, baru cek." ✍️

📩 Kirim ke grup kelasmu yang lagi kebut semalam
💬 Kamu tim baca ulang atau tim tes diri? Jawab di komentar
🧠 Main tes otak gratis di ruangpikir.id (link di bio)

Sumber: Roediger & Karpicke (2006), Psychological Science; meta-analisis Rowland (2014), Psychological Bulletin. Langkah "baru cek" saran praktis tambahan.

#psikologi #faktapsikologi #caraBelajar #UAS #mahasiswa #ruangpikir
```

## Caption TikTok
```
Baca 14 kali kalah sama yang baca 3 kali? 📚

Riset 2006: seminggu kemudian, yang nguji diri ingat 61%, yang cuma baca ulang 40% (padahal paling yakin).

Coba sebelum ujian: tutup bukunya, jelasin ulang yang kamu ingat, baru cek ✍️

Kirim ke grup kelasmu 👇

#psikologi #caraBelajar #UAS #mahasiswa #ruangpikir
```

## Komentar pertama (pin)
```
Jujur aku tim baca ulang sampe hafal halaman 😭 ternyata malah gampang lupa. Kamu tim baca ulang atau tim tes diri? 👇
```

## Story promosi
```
Baca materi 14 kali, kalah sama yang baca 3 kali? 📚
Riset bilang: bisa banget.
Tonton sebelum UAS 👇
```
Stiker polling: `Cara belajarmu? Baca ulang 📖 / Tes diri ✍️`

## Judul YouTube Shorts
```
Baca 14 kali kalah sama yang baca 3 kali? Cara belajar sebelum ujian #shorts
```

## Waktu upload
- **Jadwal:** secepatnya, paling lambat **pekan pertama Desember** (sebelum UAS dan ujian sekolah; rapor dibagikan ±18–19 Des).
- **Jam:** Minggu malam atau Senin pagi, 19.00–21.00 / 06.00–08.00 WIB.
- **Jam pertama:** balas komentar dengan "kapan ujiannya? coba triknya malam ini ya" supaya diskusinya hidup.

## Produksi
- **Folder:** `video-engine/ep55_baca-ulang/` (dibangun dari EP54).
- **Render:**
  - Render ulang dengan `./build.sh`; suara sudah ada di `vo/` (9 baris di `lines.json`).
  - Buat ulang suara dengan `./build.sh --voice`. Kalau gagal dengan `KeyError: 'content'`, ulangi saja.
  - `DUR` 42, jeda antarbaris 0,35 dtk, encode CRF 26.
- **Adegan:** 8 kelompok (A–G, J).
- **Lagu orisinal:** `audio.py` di folder ini (variasi EP22: 102 BPM, `TR = 0`, semangat belajar).
- **Versi tanpa musik:**
  1. `python3 episode.py timeline timeline.json && MUSIC=0 python3 audio.py timeline.json audio_nomusic.wav`
  2. Mux ke video yang sudah ada (loudnorm ±−14 LUFS).
- **Helper baru:**
  - `open_book()` — buku terbuka: `flip` membuat halaman berbalik, `closed` menutupnya menjadi sampul bertuliskan judul.
  - `mem_cards()` — kartu ingatan yang mengorbit kepala: `keep` = fraksi yang tetap menyala, `drop` = sisanya jatuh memudar, `lit` = muncul satu per satu.
  - `big_count()` — angka/penghitung 3D.
- **Dipakai juga:** `scale3d()` (EP37, tokoh berdiri di piring), `glass_block()` (EP42 v2), `awk_gauge()` (EP40, label PALING YAKIN), `research_card()`, `secret_card2()`, `crown()`, `stamp()`, `cross()`, `check_mark()`, `paper_scrap()`, `ui_panel()`, `avatar()`, `tap()`, `light_plane()`, `rays()`, `sparks()`, `studio()`, `extrude()`.
- **Catatan:** elemen di luar y 260–1220 tersamarkan oleh mesin, jadi chip di y < 260 tidak terlihat (dipindah ke label alat ukur).
