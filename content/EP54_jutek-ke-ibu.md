# EP 54 — Ke Ibu, kok gampang jutek?

Status: **sudah diproduksi** — `videos/ruang-pikir-ep54-jutek-ke-ibu.mp4` (±53 detik, 1080×1920, dengan **lagu instrumental orisinal**), halaman web `ruangpikir.id/episode/jutek-ke-ibu/`.
Format: seri **"kalimat yang tepat"** (rumus EP24 ±20K: konflik sehari-hari + kalimat disensor lalu dibuka + "kirim ke …") digabung **konten orang tua** (EP29–EP31) yang disukai ALFA. Dipilih ALFA dari usulan 23 Nov 2026 (nomor 1).
Gaya: premium **"rumah hangat + hati kaca Ibu"**:
- layar bergeser dari "ke orang lain" (sabar) ke "ke Ibu" (jutek);
- blok kaca kata "IYA, IYA!" dilempar sampai hati kaca Ibu retak;
- cincin kedekatan 3D dengan petir marah;
- topeng senyum jatuh;
- kubah kaca hangat "rasa aman";
- hati retak yang disambung emas;
- anak memeluk Ibu.

## Riset
- **Sumber 1:** Averill, J. R. (1983). Studies on anger and aggression: Implications for theories of emotion. *American Psychologist, 38*(11), 1145–1160.
  - Survei momen marah dalam keseharian. Kebanyakan marah ditujukan ke orang yang **dikenal dan disukai/disayang**; ke orang asing jauh lebih jarang.
  - Persentase persisnya hanya terbaca dari sumber sekunder, jadi **video tidak memakai angka**.
- **Sumber 2:** Clark, M. S., & Finkel, E. J. (2005). Willingness to express emotion: The impact of relationship type, communal orientation, and their interaction. *Personal Relationships, 12*(2), 169–180.
  - Orang lebih mau menunjukkan emosi dalam hubungan yang dekat/komunal daripada hubungan yang sekadar urusan (bisnis).
- **Sumber 3:** Von Culin, K. R., Hirsch, J. L., & Clark, M. S. (2018). Willingness to express emotion depends upon perceiving partner care. *Cognition and Emotion, 32*(3), 641–650. https://doi.org/10.1080/02699931.2017.1331906
  - Dua studi: orang lebih mau menunjukkan emosi ke orang yang **dirasa paling peduli** padanya. Ini berlaku antar-orang dan juga di dalam jaringan orang yang sama.
- **Jujur soal batasnya:**
  - Studi 2018 mengukur emosi senang, sedih, dan cemas (bukan marah). Bagian "kesal" di video bersandar pada Averill 1983 dan Clark & Finkel 2005.
  - Riset-riset ini **tidak khusus meneliti hubungan anak–ibu**.
  - "Jutek ke Ibu bisa jadi tanda kamu ngerasa aman" adalah **tafsiran** (video memakai kata "bisa jadi").
  - Kalimat "Maaf ya Bu, tadi aku capek, bukan karena Ibu." adalah **saran praktis**, bukan kalimat yang diuji. Ini dicatat di web.
  - Paper lengkap tidak bisa dibuka dari sesi ini (diblokir jaringan). Isi riset dicek dari abstrak resmi (PubMed/penerbit) dan sumber sekunder.
- Tidak ada data Francesca Gino.

## Judul di layar
```
Ke Ibu, kok [gampang jutek?]
```

## Hook (detik 0–3)
- Suara: **"Sama orang lain bisa sabar, sama Ibu kok gampang jutek? Ternyata, itu bukan karena nggak sayang."**
- Visual sejak frame pertama:
  - **KE ORANG LAIN:** tokoh tersenyum ke siluet TEMAN, blok kaca mint "IYA, SIAP!" memantul masuk, kamera mendorong pelan.
  - Layar bergeser ke **KE IBU** (sorot hangat): Ibu bertanya "Nak, udah makan?" → blok kaca merah **"IYA, IYA!"** dilempar → hati kaca di atas Ibu retak, percikan, dan layar berguncang.
  - Hati emas menyala di dada tokoh → **BUKAN KARENA NGGAK SAYANG**.

## Naskah suara (vo.py, anchor = waktu animasi, DUR 42)
```python
LINES = [
    (0.15, "Sama orang lain bisa sabar, sama Ibu kok gampang jutek? Ternyata, itu bukan karena nggak sayang."),
    (5.42, "Tahun seribu sembilan ratus delapan puluh tiga, James Averill minta orang nyeritain kapan terakhir mereka marah."),
    (9.84, "Hasilnya? Kebanyakan, marahnya ke orang yang dikenal dan disayang. Ke orang asing, malah jarang."),
    (14.46, "Lalu tim peneliti Margaret Clark nemuin: kita lebih berani nunjukin perasaan, ke orang yang kita yakin tetap peduli."),
    (20.02, "Makanya, jutek ke Ibu bisa jadi tanda kamu ngerasa aman. Tapi yang Ibu rasain, cuma juteknya."),
    (25.39, "Jadi habis jutek, jangan cuma diem. Coba bilang ini."),
    (30.33, "Maaf ya Bu, tadi aku capek, bukan karena Ibu."),
    (33.18, "Kirim ke Ibumu. Biar Ibu tahu, kamu sebenarnya sayang."),
    (36.6, "Follow Ruang Pikir, biar makin kenal isi kepalamu."),
]
```
- **Kata "ketus" diganti "jutek".** Di TTS, "ketus" terdengar "katus", dan "habis ketus" malah terdengar seperti "habis kentut". "Jutek" terdengar jelas dan lebih Gen Z.
- "Lalu tim Margaret Clark" terdengar "Lalu itu Margaret Clark", jadi diganti "Lalu tim peneliti Margaret Clark".
- Transkripsi akhir sudah dicek dengan dua model: sesuai naskah, dan instruksi gaya tidak ikut terbaca.
- Ada jeda dramatis ±0,7 dtk sebelum kalimat yang dibuka.

## Adegan
| Waktu animasi | Visual |
|---|---|
| 0–5.4 | **Hook:** KE ORANG LAIN (sabar, "IYA, SIAP!") → layar bergeser → KE IBU: "Nak, udah makan?" → blok "IYA, IYA!" menghantam hati kaca Ibu sampai retak (layar berguncang) → hati emas di dada tokoh + **BUKAN KARENA NGGAK SAYANG**. |
| 5.4–9.8 | Kartu ARSIP RISET 1983 · James Averill · American Psychologist → panel "Kapan terakhir kamu marah?" + tokoh menulis "Aku marah..." → catatan "sama Ibu / adik / sahabat / pacar / orang asing" beterbangan. |
| 9.8–14.5 | HASILNYA? → cincin kedekatan 3D di lantai: tokoh di tengah, Ibu & sahabat di cincin dalam, siluet orang asing di cincin luar. Petir marah berkali-kali ke cincin dalam (**PALING SERING KENA MARAH**), satu petir redup ke luar (**ORANG ASING: JARANG**). |
| 14.5–20.0 | Kartu ARSIP RISET 2018 · von Culin, Hirsch & Clark · Cognition and Emotion → topeng senyum retak & jatuh, kartu perasaan SEDIH/CEMAS/KESAL/CAPEK/SENANG mengorbit tokoh (**LEBIH BERANI**) → kubah kaca hangat bersama Ibu (**YAKIN TETAP PEDULI**). |
| 20.0–25.4 | Di dalam kubah hangat: **TANDA KAMU NGERASA AMAN** ✓ → kamera ke Ibu sendirian (**YANG IBU RASAIN**): hati retak + kata jutek "IYA, IYA!" / "BENTAR!" / "NANTI AJA!" melayang. |
| 25.4–33.2 | Tokoh & Ibu diam ("...") + stempel **JANGAN CUMA DIEM** → kartu emas BILANG KE IBU buram + gembok → jeda → dibuka: **"Maaf ya Bu, tadi aku capek, bukan karena Ibu."** + sinar → tokoh mendekat, Ibu tersenyum, hati retak disambung emas. |
| 33.2–36.6 | **KIRIM KE IBUMU:** panel kirim (Ibu / Grup Keluarga / Kakak / Adik) + ketukan + pesawat kertas → anak memeluk Ibu → **KAMU SEBENARNYA SAYANG**. |
| 36.6–42 | Outro logo + RUANG PIKIR + ruangpikir.id + tombol Follow. |

## Teks cover Reels
```
Ke Ibu kok gampang jutek? Ini alasannya
```
Alternatif: `Jutek ke Ibu bukan karena nggak sayang` · `Habis jutek ke Ibu, bilang kalimat ini`

## Caption Instagram
```
Sama orang lain bisa sabar, sama Ibu kok gampang jutek? Ternyata, itu bukan karena nggak sayang 🥺

Tahun 1983, James Averill minta orang nyeritain kapan terakhir mereka marah. Hasilnya? Kebanyakan, marahnya ke orang yang dikenal dan disayang. Ke orang asing, malah jarang.

Lalu tim peneliti Margaret Clark nemuin: kita lebih berani nunjukin perasaan ke orang yang kita yakin tetap peduli 🏠

Makanya, jutek ke Ibu bisa jadi tanda kamu ngerasa aman. Tapi yang Ibu rasain, cuma juteknya 💔

Jadi habis jutek, jangan cuma diem. Coba bilang ini:
"Maaf ya Bu, tadi aku capek, bukan karena Ibu." 💛

📩 Kirim ke Ibumu. Biar Ibu tahu, kamu sebenarnya sayang
💬 Jujur, kamu paling sering jutek ke Ibu pas kapan? Tulis di komentar
🧠 Main tes otak gratis di ruangpikir.id (link di bio)

Sumber: Averill (1983), American Psychologist; Clark & Finkel (2005), Personal Relationships; von Culin, Hirsch & Clark (2018), Cognition and Emotion. Kalimatnya saran praktis, bukan kalimat yang diuji dalam riset.

#psikologi #faktapsikologi #ibu #keluarga #anakdanibu #ruangpikir
```

## Caption TikTok
```
Sama orang lain sabar, sama Ibu kok gampang jutek? 🥺

Riset: kita paling berani nunjukin perasaan ke orang yang kita yakin tetap peduli. Jadi bisa jadi itu tanda kamu ngerasa aman. Tapi yang Ibu rasain cuma juteknya 💔

Coba bilang: "Maaf ya Bu, tadi aku capek, bukan karena Ibu." 💛

Kirim ke Ibumu 👇

#psikologi #ibu #keluarga #anakdanibu #ruangpikir
```

## Komentar pertama (pin)
```
Aku paling sering jutek pas baru pulang dan Ibu langsung nanya-nanya 😭 Kamu paling sering jutek ke Ibu pas kapan? 👇
```

## Story promosi
```
Sama orang lain sabar, sama Ibu kok gampang jutek? 🥺
Ternyata bukan karena nggak sayang.
Tonton video barunya 👇
```
Stiker polling: `Pernah jutek ke Ibu terus nyesel? Pernah banget 😭 / Nggak pernah 😇`

## Judul YouTube Shorts
```
Ke Ibu kok gampang jutek? Bukan karena nggak sayang (psikologi) #shorts
```

## Waktu upload
- **Waktu tayang:** Jumat atau Minggu malam, jam 19.00–21.00 WIB, saat banyak orang sedang di rumah bersama keluarga.
- **Hari Ibu:** posting ulang di story pada **22 Desember** dengan ajakan "kirim ke Ibumu hari ini".
- **Jam pertama:** balas komentar dengan "udah dikirim ke Ibu belum? 🥺" supaya video ikut dikirim ke keluarga.

## Produksi
- **Folder:** `video-engine/ep54_jutek-ibu/` (dibangun dari EP53).
- **Render:**
  - Render ulang dengan `./build.sh`; suara sudah ada di `vo/` (9 baris di `lines.json`).
  - Buat ulang suara dengan `./build.sh --voice`. Kalau gagal dengan `KeyError: 'content'`, ulangi saja.
  - `DUR` 42, jeda antarbaris 0,35 dtk, encode CRF 26.
- **Adegan:** 8 kelompok (A–G, J).
- **Lagu orisinal:** `audio.py` di folder ini (variasi EP22: 88 BPM, `TR = 2`, hangat).
- **Versi tanpa musik:**
  1. `python3 episode.py timeline timeline.json && MUSIC=0 python3 audio.py timeline.json audio_nomusic.wav`
  2. Mux ke video yang sudah ada (loudnorm ±−14 LUFS).
- **Helper baru:**
  - `safe_dome()` — kubah kaca hangat "rasa aman" (pendar keemasan, kilau berjalan, cincin cahaya di lantai).
  - `close_ring()` + `ring_pt()` — cincin kedekatan perspektif di lantai.
  - `anger_bolt()` — petir marah yang melesat.
  - `hug_ibu()` — anak dan Ibu berpelukan.
- **Dipakai juga:** `ibu()` (EP29), `crack_heart()` (EP24, retak lalu disambung emas), `word_block()` (EP49), `smile_mask()` (EP51), `thought_ring()`, `ghost_fig()`, `paper_scrap()`, `say()`, `hero()`, `research_card()`, `secret_card2()`, `stamp()`, `ui_panel()`, `avatar()`, `tap()`, `light_plane()`, `rays()`, `sparks()`, `studio()`, `extrude()`.
