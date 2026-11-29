# EP 60 — Minta tolong orang asing, kok ditolak?

Status: **sudah diproduksi** — `videos/ruang-pikir-ep60-maaf-hujan.mp4` (±54 detik, 1080×1920, dengan **lagu instrumental orisinal**), halaman web `ruangpikir.id/episode/maaf-hujan/`.
Format: seri **"kalimat yang tepat"** (rumus EP24: kalimat disensor lalu dibuka + "kirim ke …") + rumus judul pemenang **"Mau [hasil]? Coba [1 kalimat] ini"**. Ide nomor 1 dari riset 29 Nov 2026 (musim hujan), dipilih ALFA.
Perbaikan dari evaluasi 28 Nov:
- **dua tokoh** saling bicara sejak frame pertama;
- **teks hook besar sejak frame pertama**: gelembung "Boleh pinjam HP?" → stempel DITOLAK → kata 3D MAAF → 5×.

Gaya: premium **"stasiun malam hujan"**:
- peron dengan atap lampu, pilar dan papan PERON 2;
- kereta lewat dengan jendela menyala;
- lantai basah memantul + riak genangan;
- garis hujan miring;
- tokoh kehujanan vs tokoh berpayung.

## Riset
- **Sumber:** Brooks, A. W., Dai, H., & Schweitzer, M. E. (2014). I'm sorry about the rain! Superfluous apologies demonstrate empathic concern and increase trust. *Social Psychological and Personality Science, 5*(4), 467–474. https://doi.org/10.1177/1948550613506122
  - **Studi lapangan:** seorang aktor pria di stasiun kereta saat hujan minta pinjam HP ke **65 orang asing**.
    - Diawali "I'm so sorry about the rain!" (maaf soal hujan): **47%** mau meminjamkan.
    - Langsung minta: **9%** (≈ 5 kali lipat).
  - **Eksperimen lain:** 310 orang membayangkan membeli iPod bekas. Penjual yang membuka dengan "maaf ya, lagi hujan" dinilai lebih bisa dipercaya dan lebih disukai.
  - Penjelasan peneliti: maaf yang "tidak perlu" (*superfluous apology*) menunjukkan kepedulian (*empathic concern*), sehingga orang lebih percaya.
- **Jujur soal batasnya:**
  - Studi lapangannya kecil (65 orang), satu aktor, di Amerika Serikat.
  - "5 kali" = 47% dibanding 9% dari studi itu, bukan jaminan untuk semua situasi.
  - Kalimat "Duh, maaf ya, hujan-hujan gini. Boleh minta tolong sebentar?" adalah versi bahasa Indonesia sehari-hari dari kalimat yang diuji ("I'm so sorry about the rain! Can I borrow your cell phone?"). Bagian kedua ("boleh minta tolong sebentar?") disesuaikan supaya bisa dipakai untuk berbagai permintaan.
  - Isi riset dicek dari ringkasan penerbit dan liputan riset (BPS Research Digest, Freakonomics); paper lengkap diblokir jaringan dari sesi ini.
- Tidak ada data Francesca Gino (penulisnya Brooks, Dai, Schweitzer).

## Judul di layar
```
Minta tolong orang asing, kok [ditolak?]
```

## Hook (detik 0–3)
- Suara: **"Minta tolong ke orang asing, sering ditolak? Ternyata, satu kalimat maaf yang bukan salahmu, bikin orang lima kali lebih mau nolong."**
- Visual sejak frame pertama:
  - Peron stasiun malam yang hujan, kereta lewat, kamera mendorong pelan.
  - Tokoh kehujanan bertanya **"Boleh pinjam HP?"**; tokoh berpayung menggeleng "Maaf, nggak." → stempel **DITOLAK**.
  - Kata 3D emas raksasa **MAAF** + awan hujan + **BUKAN SALAHMU** → **5×** + mahkota **LEBIH MAU NOLONG**.

## Naskah suara (vo.py, anchor = waktu animasi, DUR 42)
```python
LINES = [
    (0.15, "Minta tolong ke orang asing, sering ditolak? Ternyata, satu kalimat maaf yang bukan salahmu, bikin orang lima kali lebih mau nolong."),
    (7.05, "Tahun dua ribu empat belas, tim Alison Wood Brooks nyuruh seorang aktor ke stasiun, pas lagi hujan."),
    (11.88, "Dia minta pinjam HP ke enam puluh lima orang asing. Kalau langsung minta, cuma sembilan persen yang mau."),
    (16.53, "Tapi kalau diawali, maaf ya, soal hujannya, empat puluh tujuh persen langsung minjemin."),
    (21.0, "Kenapa? Maaf kecil kayak gitu nunjukin kamu peduli sama keadaan dia. Jadi, kamu lebih dipercaya."),
    (26.06, "Jadi pas minta tolong, jangan langsung minta. Awali pakai kalimat ini."),
    (31.63, "Duh, maaf ya, hujan-hujan gini. Boleh minta tolong sebentar?"),
    (34.25, "Kirim ke temanmu yang hobi nebeng payung."),
    (36.6, "Follow Ruang Pikir, biar makin kenal isi kepalamu."),
]
```
- Transkripsi sesuai naskah dan instruksi gaya tidak ikut terbaca.
- Ada jeda dramatis ±1 dtk sebelum kalimat yang dibuka.

## Adegan
| Waktu animasi | Visual |
|---|---|
| 0–7.1 | **Hook:** peron hujan + kereta lewat → "Boleh pinjam HP?" → "Maaf, nggak." + **DITOLAK** → kata 3D **MAAF** + awan hujan + **BUKAN SALAHMU** → **5×** + mahkota **LEBIH MAU NOLONG**. |
| 7.1–11.9 | Kartu ARSIP RISET 2014 · Alison Wood Brooks dkk. · Social Psych. & Personality Sci. (HARVARD) → peron stasiun + tokoh **AKTOR**, kereta lewat → hujan makin deras + awan hujan. |
| 11.9–16.5 | Ponsel besar berdering **PINJAM HP?** → kerumunan **65 ORANG ASING** muncul bergelombang → "Boleh pinjam HP?" → 6 orang menyala hijau memegang HP → **9%** · LANGSUNG MINTA. |
| 16.5–21.0 | **DIAWALI…** → gelembung emas **"Maaf ya, soal hujannya!"** + awan hujan → kerumunan menyala emas sampai ±31 orang → **47%** + mahkota + chip **9% → 47%**. |
| 21.0–26.1 | Tanda tanya 3D → chip "maaf" terbang dari tokoh basah ke tokoh berpayung → hati kaca emas **PEDULI** terisi → meter **DIPERCAYA** naik + centang, kedua tokoh tersenyum. |
| 26.1–34.3 | Peron hujan + kereta → "Pinjem HP dong!" dicoret + stempel **JANGAN LANGSUNG MINTA** → kartu KALIMAT PEMBUKA buram + gembok → jeda → dibuka: **"Duh, maaf ya, hujan-hujan gini. Boleh minta tolong sebentar?"** + sinar → "Boleh, nih!" + HP berpindah tangan (layar hijau). |
| 34.3–36.6 | **KIRIM KE TEMANMU**: panel "Yang hobi nebeng payung" (Sahabat / Teman Kelas / Teman Kantor / Pacar) + ketukan + pesawat kertas → dua tokoh berbagi satu payung. |
| 36.6–42 | Outro logo + RUANG PIKIR + ruangpikir.id + tombol Follow. |

## Teks cover Reels
```
Mau dibantu orang asing? Awali pakai kalimat ini
```
Alternatif: `Satu kalimat maaf bikin orang 5x lebih mau nolong` · `Minta tolong, jangan langsung minta`

## Caption Instagram
```
Minta tolong ke orang asing, sering ditolak? 🌧️ Ternyata, satu kalimat maaf yang bukan salahmu, bikin orang 5 kali lebih mau nolong.

Tahun 2014, tim Alison Wood Brooks nyuruh seorang aktor ke stasiun, pas lagi hujan. Dia minta pinjam HP ke 65 orang asing. Kalau langsung minta, cuma 9% yang mau.

Tapi kalau diawali "maaf ya, soal hujannya", 47% langsung minjemin 📱

Kenapa? Maaf kecil kayak gitu nunjukin kamu peduli sama keadaan dia. Jadi, kamu lebih dipercaya 🧠

Jadi pas minta tolong, jangan langsung minta. Awali pakai kalimat ini:
"Duh, maaf ya, hujan-hujan gini. Boleh minta tolong sebentar?" ☔

📩 Kirim ke temanmu yang hobi nebeng payung
💬 Kamu pernah ditolongin orang asing pas hujan? Cerita di komentar
🧠 Main tes otak gratis di ruangpikir.id (link di bio)

Sumber: Brooks, Dai & Schweitzer (2014), Social Psychological and Personality Science. Studi lapangan 65 orang di AS; kalimatnya versi bahasa Indonesia sehari-hari.

#psikologi #faktapsikologi #musimhujan #mintatolong #komunikasi #ruangpikir
```

## Caption TikTok
```
Minta tolong orang asing, kok ditolak terus? 🌧️

Riset 2014: aktor minta pinjam HP di stasiun pas hujan. Langsung minta: 9% mau. Diawali "maaf ya, soal hujannya": 47% mau 📱

Coba: "Duh, maaf ya, hujan-hujan gini. Boleh minta tolong sebentar?" ☔

Kirim ke temanmu yang hobi nebeng payung 👇

#psikologi #musimhujan #mintatolong #ruangpikir
```

## Komentar pertama (pin)
```
Jujur aku tim "permisi kak, maaf ganggu" tiap minta tolong 😆 Kamu pernah ditolongin orang asing pas hujan? Cerita dong 👇
```

## Story promosi
```
Minta tolong orang asing sering ditolak? 🌧️
Ternyata ada 1 kalimat yang bikin orang 5x lebih mau nolong.
Tonton video barunya 👇
```
Stiker polling: `Kalau minta tolong, kamu… Langsung to the point 🎯 / Basa-basi dulu ☔`

## Judul YouTube Shorts
```
Minta tolong orang asing? Awali pakai kalimat ini (5x lebih mau nolong) #shorts
```

## Waktu upload
- **Jam:** sore/malam 17.00–21.00 WIB, paling pas **saat hari hujan** (jam pulang kerja/kuliah, orang lagi nunggu hujan reda).
- **Jam pertama:** balas komentar cerita "ditolongin orang asing" dengan "orang baik masih banyak ya 🥹", supaya penonton saling bercerita.
- **Versi 30 detik** (evaluasi 28 Nov): bisa dipotong jadi hook → 9% vs 47% → kalimat → ajakan kirim.

## Produksi
- **Folder:** `video-engine/ep60_maaf-hujan/` (dibangun dari EP59).
- **Render:**
  - Render ulang dengan `./build.sh`; suara sudah ada di `vo/` (9 baris di `lines.json`).
  - Buat ulang suara dengan `./build.sh --voice`.
  - `DUR` 42, encode CRF 26.
  - **Jeda antarbaris 0,30 dtk** (di `base.py`) + `tighten.py 0.16` supaya video ≤ 55 dtk.
- **Waktu adegan** memakai daftar `AN` (anchor) di atas `b.GROUPS`.
- **Lagu orisinal:** `audio.py` di folder ini (variasi EP22: 94 BPM, `TR = 2`, malam hujan).
- **Versi tanpa musik:**
  1. `python3 episode.py timeline timeline.json && MUSIC=0 python3 audio.py timeline.json audio_nomusic.wav`
  2. Mux ke video yang sudah ada (loudnorm ±−14 LUFS).
- **Helper baru:**
  - `station_bg()` — peron stasiun malam: atap + lampu, pilar, rel, kereta lewat (`train`), lantai basah, riak genangan, papan PERON 2 (`sign`).
  - `rain()` — garis hujan miring, bukan titik.
  - `umb_hero()` — tokoh berpayung (payung digambar di belakang tokoh).
  - `wet_hero()` — tokoh kehujanan.
  - `crowd65()` — kerumunan 65 orang; `lit` = jumlah yang menyala + HP kecil.
  - `fly_chip()` — chip kata yang terbang melengkung.
  - `pair_station()`.
- **Dipakai juga:** `umbrella()`, `rain_cloud()` (EP37), `mini_phone()` (EP29), `mini_person()`, `glass_heart()` (label angka dimatikan, diganti teks PEDULI), `conn_meter()`, `crown()`, `hero()`, `say()`, `research_card()`, `secret_card2()`, `stamp()`, `chip()`, `mono()`, `studio()`, `ui_panel()`, `ui_text()`, `avatar()`, `tap()`, `check_mark()`, `light_plane()`, `rays()`, `sparks()`, `extrude()`.
