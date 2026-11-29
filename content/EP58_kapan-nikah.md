# EP 58 — Ditanya "kapan nikah?", kok langsung bete?

Status: **sudah diproduksi** — `videos/ruang-pikir-ep58-kapan-nikah.mp4` (±52 detik, 1080×1920, dengan **lagu instrumental orisinal**), halaman web `ruangpikir.id/episode/kapan-nikah/`.
Format: seri **"kalimat yang tepat"** (rumus EP24: konflik sehari-hari + kalimat disensor lalu dibuka + "kirim ke …") untuk momen **libur panjang Nataru / kumpul keluarga**. Dipilih ALFA dari usulan 29 Nov 2026 (nomor 4).
Perbaikan dari evaluasi 28 Nov:
- **teks hook raksasa sejak frame pertama** (balok kaca "KAPAN NIKAH?" yang jatuh menghantam meja);
- **dua tokoh** (anak + Tante).

Gaya: premium **"meja makan keluarga + pertanyaan yang jatuh"**.

## Riset
- **Sumber 1:** Gross, J. J., & Levenson, R. W. (1997). Hiding feelings: The acute effects of inhibiting negative and positive emotion. *Journal of Abnormal Psychology, 106*(1), 95–103.
  - Menahan ekspresi emosi (sedih maupun senang) membuat sistem stres jantung-pembuluh darah lebih aktif.
  - Video menyebutnya "badannya malah lebih tegang".
- **Sumber 2:** Butler, E. A., Egloff, B., Wilhelm, F. H., Smith, N. C., Erickson, E. A., & Gross, J. J. (2003). The social consequences of expressive suppression. *Emotion, 3*(1), 48–67.
  - Pasangan perempuan yang belum saling kenal mendiskusikan topik yang bikin sedih.
  - Saat satu orang menahan emosinya, tekanan darah dia dan lawan bicaranya naik.
  - Keakraban juga berkurang.
- **Sumber 3:** Schweiger Gallo, I., Keil, A., McCulloch, K. C., Rockstroh, B., & Gollwitzer, P. M. (2009). Strategic automation of emotion regulation. *Journal of Personality and Social Psychology, 96*(1), 11–31.
  - Rencana "kalau [situasi], aku [tindakan]" berhasil meredam rasa jijik dan takut.
  - Sekadar niat ("aku mau tetap tenang") kurang efektif.
- **Jujur soal batasnya:**
  - Riset-riset ini **tidak meneliti pertanyaan "kapan nikah?"**. Gross & Levenson memakai film, Butler memakai diskusi topik sedih, dan Schweiger Gallo memakai gambar menjijikkan/menakutkan.
  - Kaitannya ke kumpul keluarga adalah **penerapan**.
  - Kalimat "Doain ya, Tante! Tante sendiri, gimana kabarnya?" adalah **saran praktis** (bentuk rencana "kalau ditanya…, aku jawab…"), bukan kalimat yang diuji.
  - Isi riset dicek dari abstrak resmi (PubMed/penerbit); paper lengkap diblokir jaringan dari sesi ini.
- Tidak ada data Francesca Gino.

## Judul di layar
```
Ditanya "kapan nikah?", kok [langsung bete?]
```

## Hook (detik 0–3)
- Suara: **"Libur panjang, siap-siap ditanya kapan nikah? Kalau cuma nahan kesel sambil senyum, badanmu malah makin tegang."**
- Visual sejak frame pertama:
  - Balok kaca merah raksasa **KAPAN NIKAH?** jatuh menghantam meja makan keluarga: layar berguncang + percikan.
  - Menyusul **KERJA DI MANA?** dan **KAPAN LULUS?**.
  - Tokoh tersenyum terpaksa sambil gemetar dan berkeringat, Tante tersenyum di seberang meja.
  - Termometer **TEGANG** naik merah.

## Naskah suara (vo.py, anchor = waktu animasi, DUR 42)
```python
LINES = [
    (0.15, "Libur panjang, siap-siap ditanya kapan nikah? Kalau cuma nahan kesel sambil senyum, badanmu malah makin tegang."),
    (5.97, "Tahun seribu sembilan ratus sembilan puluh tujuh, James Gross dan Robert Levenson nemuin: yang nahan emosi, badannya malah lebih tegang."),
    (12.59, "Bahkan pas ngobrol, suasananya jadi canggung, dan tekanan darah lawan bicara ikut naik."),
    (16.99, "Lalu, tim Peter Golvitser nguji cara lain: siapin rencana, kalau ini terjadi, aku ngapain."),
    (22.11, "Hasilnya? Yang nyiapin rencana, lebih tenang. Yang cuma niat, aku mau sabar, nggak cukup."),
    (27.36, "Jadi sebelum kumpul keluarga, siapin kalimat ini."),
    (31.6, "Doain ya, Tante! Tante sendiri, gimana kabarnya?"),
    (34.33, "Kirim ke sepupumu yang bakal ditanya juga."),
    (36.6, "Follow Ruang Pikir, biar makin kenal isi kepalamu."),
]
```
- Nama ditulis sesuai bunyi di `vo.py` ("Golvitser"); caption memakai ejaan asli "Gollwitzer".
- Transkripsi sesuai naskah dan instruksi gaya tidak ikut terbaca. Kata "tim" terdengar samar, tapi kalimatnya tetap benar.
- Ada jeda dramatis ±0,7 dtk sebelum kalimat yang dibuka.

## Adegan
| Waktu animasi | Visual |
|---|---|
| 0–6.0 | **Hook:** balok raksasa **KAPAN NIKAH?** menghantam meja makan (guncangan) → **KERJA DI MANA?** / **KAPAN LULUS?** → tokoh senyum terpaksa + keringat → termometer **TEGANG** naik. |
| 6.0–12.6 | Kartu ARSIP RISET 1997 · James Gross & Robert Levenson · Journal of Abnormal Psychology → tokoh **NAHAN EMOSI** + monitor **SISTEM STRES BADAN** makin merah → **BADAN LEBIH TEGANG**. |
| 12.6–17.0 | Dua tokoh ngobrol di meja kecil → garis tegang bergetar **CANGGUNG** → monitor **TEKANAN DARAH** milik **LAWAN BICARA** naik. |
| 17.0–22.1 | Kartu ARSIP RISET 2009 · Schweiger Gallo & Gollwitzer · JPSP → balok kaca **KALAU…** (situasinya) tersambung benang emas ke **AKU…** (yang aku lakukan) → **RENCANA KALAU–AKU**. |
| 22.1–27.4 | **PUNYA RENCANA**: perisai kaca naik dan menangkis balok KAPAN NIKAH?, monitor TENANG + mahkota (**LEBIH TENANG**) vs **CUMA NIAT "AKU MAU SABAR"**: kena hantam, monitor TEGANG → dicoret **NGGAK CUKUP**. |
| 27.4–34.3 | Meja makan lagi → kartu KALIMAT SIAP PAKAI buram + gembok → jeda → dibuka: **"Doain ya, Tante! Tante sendiri, gimana kabarnya?"** + sinar → balok KAPAN NIKAH? jatuh menghilang, Tante tersenyum ("Aamiin! Kabar baik, Nak."). |
| 34.3–36.6 | **KIRIM KE SEPUPUMU**: panel kirim (Sepupu / Kakak / Grup Keluarga / Sahabat) + ketukan + pesawat kertas → dua tokoh berpelukan. |
| 36.6–42 | Outro logo + RUANG PIKIR + ruangpikir.id + tombol Follow. |

## Teks cover Reels
```
Ditanya "kapan nikah?" jawab pakai kalimat ini
```
Alternatif: `Libur panjang? Siapin jawaban ini` · `Nahan kesel sambil senyum bikin makin tegang`

## Caption Instagram
```
Libur panjang, siap-siap ditanya "kapan nikah?" 😅 Kalau cuma nahan kesel sambil senyum, badanmu malah makin tegang.

Tahun 1997, James Gross dan Robert Levenson nemuin: yang nahan emosi, badannya malah lebih tegang. Bahkan pas ngobrol, suasananya jadi canggung, dan tekanan darah lawan bicara ikut naik.

Lalu tim Peter Gollwitzer nguji cara lain: siapin rencana, "kalau ini terjadi, aku ngapain." Hasilnya? Yang nyiapin rencana, lebih tenang. Yang cuma niat "aku mau sabar", nggak cukup 🧠

Jadi sebelum kumpul keluarga, siapin kalimat ini:
"Doain ya, Tante! Tante sendiri, gimana kabarnya?" 😊

📩 Kirim ke sepupumu yang bakal ditanya juga
💬 Pertanyaan kumpul keluarga yang paling bikin bete apa? Tulis di komentar
🧠 Main tes otak gratis di ruangpikir.id (link di bio)

Sumber: Gross & Levenson (1997); Butler dkk. (2003), Emotion; Schweiger Gallo, Gollwitzer dkk. (2009), JPSP. Risetnya tidak khusus soal "kapan nikah"; kalimatnya saran praktis.

#psikologi #faktapsikologi #kapannikah #liburpanjang #keluarga #ruangpikir
```

## Caption TikTok
```
Ditanya "kapan nikah?" pas kumpul keluarga? 😅

Riset: nahan kesel sambil senyum bikin badan makin tegang. Yang ampuh: siapin rencana jawaban dari awal.

Coba: "Doain ya, Tante! Tante sendiri, gimana kabarnya?" 😊

Kirim ke sepupumu yang bakal ditanya juga 👇

#psikologi #kapannikah #liburpanjang #keluarga #ruangpikir
```

## Komentar pertama (pin)
```
Pertanyaan yang paling aku takutin bukan "kapan nikah", tapi "gajinya berapa?" 😭 Kalau kamu, pertanyaan kumpul keluarga yang paling bikin bete apa? 👇
```

## Story promosi
```
Libur panjang, siap-siap ditanya "kapan nikah?" 😅
Siapin jawaban ini dari sekarang.
Tonton video barunya 👇
```
Stiker polling: `Pertanyaan paling bikin bete? Kapan nikah 💍 / Kerja di mana 💼`

## Judul YouTube Shorts
```
Ditanya "kapan nikah?" pas kumpul keluarga? Siapin kalimat ini #shorts
```

## Waktu upload
- **Jadwal:** Rabu 23 Desember 2026 (sehari sebelum libur panjang), jam 19.00–21.00 WIB. Simpan untuk diunggah ulang menjelang Lebaran 2027.
- **Jam pertama:** balas komentar dengan "siapin jawabannya dari sekarang ya 😆".
- **Hindari:** mengejek kerabat. Bingkainya "libur panjang", bukan khusus satu hari raya.

## Produksi
- **Folder:** `video-engine/ep58_kapan-nikah/` (dibangun dari EP57).
- **Render:**
  - Render ulang dengan `./build.sh`; suara sudah ada di `vo/` (9 baris di `lines.json`).
  - Buat ulang suara dengan `./build.sh --voice`.
  - `DUR` 42, jeda antarbaris 0,35 dtk, encode CRF 26.
- **Waktu adegan** memakai daftar `AN` (anchor) di atas `b.GROUPS`.
- **Lagu orisinal:** `audio.py` di folder ini (variasi EP22: 100 BPM, `TR = 3`, ceria keluarga).
- **Versi tanpa musik:**
  1. `python3 episode.py timeline timeline.json && MUSIC=0 python3 audio.py timeline.json audio_nomusic.wav`
  2. Mux ke video yang sudah ada (loudnorm ±−14 LUFS).
- **Helper baru:**
  - `dining_table()` — meja makan keluarga dengan taplak, piring, gelas.
  - `fall_block()` — balok kata yang jatuh dan memantul.
  - `tense_label()` — termometer TEGANG.
- **Dipakai juga:** `word_block()`, `glass_shield()`, `tension_line()` (EP49), `monitor()` (EP27), `ibu()` (EP29) sebagai Tante, `glass_block()`, `bond()`, `crown()`, `cross()`, `table()`, `research_card()`, `secret_card2()`, `say()`, `hug_pair()`, `ui_panel()`, `avatar()`, `tap()`, `light_plane()`, `rays()`, `sparks()`, `studio()`, `extrude()`.
