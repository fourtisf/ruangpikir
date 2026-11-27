# EP 56 — Hujan-hujan, kok jadi kangen masa lalu?

Status: **sudah diproduksi** — `videos/ruang-pikir-ep56-kenangan-hangat.mp4` (±48 detik, 1080×1920, dengan **lagu instrumental orisinal**), halaman web `ruangpikir.id/episode/kenangan-hangat/`.
Format: **seri 36 pertanyaan Aron** (rumus EP39 yang viral): satu pertanyaan (nomor 17) + satu riset plot twist + ajakan jawab di komentar & kirim. Ini ide nomor 2 dari riset tren netizen Indonesia 24 Nov 2026, dipilih ALFA dengan permintaan **hook + animasi visual bagus**. Momennya musim hujan Desember dan tren nostalgia "2026 is the new 2016".
Gaya: premium **"jendela hujan + polaroid hangat"**:
- kamar hujan yang berubah dari dingin biru ke hangat oranye;
- polaroid kenangan yang menyala;
- selimut cahaya keemasan;
- kartu hari bersuhu;
- mangkuk air es + stopwatch;
- menara spiral 36 kartu dan kartu emas 3D nomor 17.

## Riset
- **Sumber utama:** Zhou, X., Wildschut, T., Sedikides, C., Chen, X., & Vingerhoets, A. J. J. M. (2012). Heartwarming memories: Nostalgia maintains physiological comfort. *Emotion, 12*(4), 678–684. https://doi.org/10.1037/a0027236
  - Lima studi.
  - Orang lebih sering bernostalgia di **hari yang lebih dingin** dan di **ruangan yang dingin**.
  - Mengingat kenangan nostalgia membuat ruangan **terasa lebih hangat**.
  - Peserta yang bernostalgia **lebih lama menaruh tangan di air es**.
  - Musik yang memicu nostalgia juga dikaitkan dengan rasa hangat.
  - Para peneliti menyebut nostalgia sebagai mekanisme yang membantu menjaga rasa nyaman.
- **Pertanyaan:** Aron, A., Melinat, E., Aron, E. N., Vallone, R. D., & Bator, R. J. (1997). *Personality and Social Psychology Bulletin, 23*(4), 363–377. Pertanyaan 17: "What is your most treasured memory?" → "Apa kenangan paling berharga kamu?"
- **Jujur soal batasnya:**
  - Studi lab, sebagian besar dengan mahasiswa (Tiongkok/Belanda), dan uji ulang langsungnya tidak ditemukan.
  - Yang berubah adalah **rasa** hangat dan daya tahan terhadap dingin, bukan suhu tubuh yang diukur. Kata yang dipakai "terasa lebih hangat".
  - Kalimat "Kenangan itu kayak selimut buat pikiran" adalah **perumpamaan**, bukan klaim riset.
  - Isi riset dicek dari abstrak resmi dan rilis Universitas Southampton (paper lengkap diblokir jaringan dari sesi ini).
  - Kartu hari bersuhu (31°→15°) dan tumpukan polaroid di video **ilustratif**, bukan data asli.
  - Contoh komentar di kolom komentar adalah contoh jawaban, bukan komentar asli.
- Tidak ada data Francesca Gino.

## Judul di layar
```
Hujan-hujan, kok [jadi kangen masa lalu?]
```

## Hook (detik 0–3)
- Suara: **"Hujan-hujan, tiba-tiba kangen masa lalu? Ternyata, kenangan itu bikin badanmu terasa lebih hangat."**
- Visual sejak frame pertama:
  - Kamera mendorong ke kamar malam dengan jendela hujan besar dan embun beku di sudut layar. Tokoh menggigil dan termometer turun ke biru.
  - Polaroid kenangan terbang masuk sambil berputar, lalu menyala dan mengorbit kepala tokoh.
  - Aura oranye menyebar, selimut cahaya keemasan membungkus tokoh, tokoh tersenyum, dan termometer naik → **TERASA LEBIH HANGAT**.

## Naskah suara (vo.py, anchor = waktu animasi, DUR 42)
```python
LINES = [
    (0.15, "Hujan-hujan, tiba-tiba kangen masa lalu? Ternyata, kenangan itu bikin badanmu terasa lebih hangat."),
    (6.29, "Tahun dua ribu dua belas, tim Sinyue Jou nemuin: orang lebih sering bernostalgia pas hari lagi dingin."),
    (11.94, "Pas disuruh ngingat kenangan berharga, ruangan yang dingin malah terasa lebih hangat."),
    (15.94, "Bahkan, mereka lebih tahan masukin tangan ke air es."),
    (19.25, "Jadi kalau hujan bikin kamu kangen, itu wajar. Kenangan itu kayak selimut buat pikiran."),
    (25.17, "Nah, ini pertanyaan nomor tujuh belas, dari tiga puluh enam pertanyaan yang bikin akrab."),
    (31.17, "Apa kenangan paling berharga kamu?"),
    (33.0, "Jawab di komentar. Terus kirim ke orang yang ada di kenangan itu."),
    (36.6, "Follow Ruang Pikir, biar makin kenal isi kepalamu."),
]
```
- Nama ditulis sesuai bunyi di `vo.py` ("Sinyue Jou"); caption memakai ejaan asli "Xinyue Zhou".
- Transkripsi sesuai naskah dan instruksi gaya tidak ikut terbaca. Nama terdengar seperti "Si Nyojo", mendekati lafal Mandarin.
- Ada jeda dramatis ±0,7 dtk sebelum pertanyaan dibuka.

## Adegan
| Waktu animasi | Visual |
|---|---|
| 0–6.3 | **Hook:** kamar hujan dingin + embun beku, tokoh menggigil, termometer turun → polaroid terbang masuk & menyala → aura hangat + selimut cahaya, termometer naik → **TERASA LEBIH HANGAT**. |
| 6.3–11.9 | Kartu ARSIP RISET 2012 · Xinyue Zhou dkk. · Emotion → 5 kartu hari bersuhu 31°→15° (cerah → hujan) dengan tumpukan polaroid yang makin tinggi saat makin dingin → **MAKIN DINGIN, MAKIN KANGEN**. |
| 11.9–15.9 | Ruangan beku: tokoh di tengah dengan polaroid mengorbit; termometer **SUHU ASLI** tetap dingin vs **TERASA** naik → **RUANGAN TERASA LEBIH HANGAT**. |
| 15.9–19.3 | Dua tokoh dengan tangan di mangkuk air es + stopwatch: **KENANGAN BIASA** menarik tangan duluan (stopwatch berhenti) vs **KENANGAN NOSTALGIA** (polaroid menyala, stopwatch terus) → **LEBIH TAHAN**. |
| 19.3–25.2 | Tokoh di depan jendela hujan dengan polaroid mengorbit → **WAJAR KOK** ✓ → selimut cahaya keemasan membungkus tokoh → **KENANGAN = SELIMUT PIKIRAN**. |
| 25.2–33.0 | Lab hologram hangat: **36 PERTANYAAN** + menara spiral 36 kartu → kartu **17** melesat keluar + sinar + **PSIKOLOG ARTHUR ARON · 1997** → kartu emas 3D "?" → jeda → dibalik: **"Apa kenangan paling berharga kamu?"** + sinar + polaroid mengorbit kartu. |
| 33.0–36.6 | Kolom komentar mengetik (contoh: "liburan bareng keluarga pas kecil", "main hujan sama sahabat SD", "dibonceng Bapak keliling kota") → polaroid terbang ke dua tokoh yang berpelukan → **KIRIM KE ORANG DI KENANGAN ITU**. |
| 36.6–42 | Outro logo + RUANG PIKIR + ruangpikir.id + tombol Follow. |

## Teks cover Reels
```
Hujan-hujan kok jadi kangen masa lalu?
```
Alternatif: `Kenangan bikin badan terasa lebih hangat` · `Apa kenangan paling berharga kamu?`

## Caption Instagram
```
Hujan-hujan, tiba-tiba kangen masa lalu? Ternyata, kenangan itu bikin badanmu terasa lebih hangat 🌧️

Tahun 2012, tim Xinyue Zhou nemuin: orang lebih sering bernostalgia pas hari lagi dingin. Pas disuruh ngingat kenangan berharga, ruangan yang dingin malah terasa lebih hangat. Bahkan, mereka lebih tahan masukin tangan ke air es 🧊

Jadi kalau hujan bikin kamu kangen, itu wajar. Kenangan itu kayak selimut buat pikiran 🧡

Nah, ini pertanyaan nomor 17 dari 36 pertanyaan yang bikin akrab:
"Apa kenangan paling berharga kamu?" 📸

💬 Jawab di komentar
📩 Terus kirim ke orang yang ada di kenangan itu
🧠 Main tes otak gratis di ruangpikir.id (link di bio)

Sumber: Zhou, Wildschut, Sedikides, Chen & Vingerhoets (2012), Emotion; Aron dkk. (1997), Personality and Social Psychology Bulletin.

#psikologi #faktapsikologi #nostalgia #musimhujan #36pertanyaan #ruangpikir
```

## Caption TikTok
```
Hujan-hujan kok jadi kangen masa lalu? 🌧️

Riset 2012: kita lebih sering bernostalgia pas dingin, dan kenangan bikin ruangan terasa lebih hangat 🧡

Pertanyaan 17 dari 36 pertanyaan yang bikin akrab: "Apa kenangan paling berharga kamu?" 📸

Jawab di komentar, terus kirim ke orang yang ada di kenangan itu 👇

#psikologi #nostalgia #musimhujan #36pertanyaan #ruangpikir
```

## Komentar pertama (pin)
```
Kenangan paling berharga aku: main hujan-hujanan sama sepupu pas lebaran 🥹 Kamu apa? Ceritain di sini 👇
```

## Story promosi
```
Hujan-hujan kok jadi kangen masa lalu? 🌧️
Ternyata kenangan bikin badan terasa lebih hangat.
Tonton video barunya 👇
```
Stiker pertanyaan: `Apa kenangan paling berharga kamu?`

## Judul YouTube Shorts
```
Hujan-hujan kok kangen masa lalu? Kenangan bikin terasa lebih hangat #shorts
```

## Waktu upload
- **Jadwal:** 7–13 Desember, malam hari saat hujan (19.00–21.00 WIB). Alternatif: 31 Desember sebagai kilas balik akhir tahun.
- **Jam pertama:** balas komentar dengan cerita kecil ("ih sama, aku juga…") supaya orang mau bercerita panjang. Format ini cocok untuk komentar yang panjang dan dikirim ke teman/keluarga.

## Produksi
- **Folder:** `video-engine/ep56_kenangan-hangat/` (dibangun dari EP54).
- **Render:**
  - Render ulang dengan `./build.sh`; suara sudah ada di `vo/` (9 baris di `lines.json`).
  - Buat ulang suara dengan `./build.sh --voice`. Kalau gagal dengan `KeyError: 'content'`, ulangi saja.
  - `DUR` 42, jeda antarbaris 0,35 dtk, encode CRF 26.
- **Adegan:** 8 kelompok (A–G, J).
- **Lagu orisinal:** `audio.py` di folder ini (variasi EP22: 86 BPM, `TR = -2`, hangat sendu).
- **Versi tanpa musik:**
  1. `python3 episode.py timeline timeline.json && MUSIC=0 python3 audio.py timeline.json audio_nomusic.wav`
  2. Mux ke video yang sudah ada (loudnorm ±−14 LUFS).
- **Helper baru:**
  - `cozy_room()` — kamar malam dengan jendela hujan besar, `warm` 0 = biru dingin sampai 1 = oranye hangat.
  - `warm_aura()` — aura hangat.
  - `light_blanket()` — selimut cahaya keemasan yang membungkus tokoh.
  - `ice_bowl()` — mangkuk kaca berisi air es + balok es + lengan dari bahu tokoh.
  - `weather_icon()` + `day_card()` — kartu hari bersuhu + tumpukan polaroid.
  - `QLINES` diisi pertanyaan 17 untuk `q_card3d()`.
- **Dipakai juga:** `rain_window()`, `polaroid()` (EP50), `thermo()` (EP24), `frost()`, `stopwatch()`, `holo_bg()`, `helix_cards()`, `mini_q()`, `q_card3d()` (EP39/EP40), `comment()`, `hug_pair()`, `research_card()`, `chip()`, `check_mark()`, `rays()`, `sparks()`, `hero()`.
