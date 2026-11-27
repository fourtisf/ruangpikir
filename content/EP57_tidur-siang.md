# EP 57 — Tidur siang, kok bangun malah pusing?

Status: **sudah diproduksi** — `videos/ruang-pikir-ep57-tidur-siang.mp4` (±48 detik, 1080×1920, dengan **lagu instrumental orisinal**), halaman web `ruangpikir.id/episode/tidur-siang/`.
Format: rumus hook pemenang **"[masalah]? Jangan [kebiasaan]. Coba ini"** + kalimat disensor (rumus EP24), kategori tidur yang terbukti di akun (EP13 11,8K). Ide nomor 1 dari riset 27 Nov 2026, dipilih ALFA.
Gaya: premium **"kantor siang + kapsul tidur kaca"**:
- meja kaca kantor + jam dinding 14.00 yang berputar;
- baterai ENERGI;
- tokoh terkantuk-kantuk lalu rebah;
- kabut pusing berputar + bintang;
- empat kapsul tidur kaca 5/10/20/30 menit dengan timer;
- kapsul misterius bertimer buram;
- timer 10:00 yang berjalan.

## Riset
- **Sumber:** Brooks, A., & Lack, L. (2006). A brief afternoon nap following nocturnal sleep restriction: Which nap duration is most recuperative? *Sleep, 29*(6), 831–840.
  - 24 orang dewasa muda. Malamnya tidur dibatasi ±5 jam di rumah.
  - Besoknya tidur siang jam 15.00 selama 5, 10, 20, atau 30 menit (atau tidak tidur), lalu diuji 3 jam di lab.
  - **10 menit paling efektif:** langsung memperbaiki kantuk, lelah, semangat, dan kinerja, sebagian bertahan **sampai ±155 menit** (±2,5 jam).
  - **30 menit:** bangun malah pusing dulu / kinerja turun (*sleep inertia*), manfaatnya baru muncul belakangan.
  - **5 menit:** hampir tidak berpengaruh dibanding tidak tidur.
  - **20 menit:** manfaatnya baru muncul ±35 menit setelah bangun.
- **Pendukung:** Tietzel & Lack 2002: tidur 30 detik dan 90 detik tidak memberi manfaat terukur.
- **Jujur soal batasnya:**
  - Sampel kecil (24 orang) di lab, dan pesertanya sengaja dibuat kurang tidur.
  - "10 menit" di riset adalah lama **tertidur**, bukan lama berbaring. Saran praktis di caption: pasang alarm ±15 menit supaya tidurnya ±10 menit.
  - Kalimat "jangan tidur sejam" di hook adalah situasi sehari-hari. Studi ini menguji sampai 30 menit; tidur lebih lama umumnya membuat pusing saat bangun makin berat.
  - Kata "segar sampai 2,5 jam" mengacu ke sebagian ukuran yang bertahan sampai 155 menit.
- Tidak ada data Francesca Gino.
- Isi riset dicek dari abstrak resmi di PubMed; paper lengkap diblokir jaringan dari sesi ini.

## Judul di layar
```
Tidur siang, kok [bangun malah pusing?]
```

## Hook (detik 0–3)
- Suara: **"Kamu ngantuk jam dua siang, terus tidur sejam? Bangun-bangun, malah tambah pusing."**
- Visual sejak frame pertama:
  - kamera mendorong pelan ke meja kantor; tokoh terkantuk-kantuk di depan laptop LAPORAN;
  - baterai ENERGI turun ke merah; jam dinding 14.00;
  - tokoh rebah tertidur (zzz) dan jam berputar sejam ke 15.00;
  - tokoh bangun dengan kabut pusing berputar + bintang → stempel **MALAH PUSING**.

## Naskah suara (vo.py, anchor = waktu animasi, DUR 42)
```python
LINES = [
    (0.15, "Kamu ngantuk jam dua siang, terus tidur sejam? Bangun-bangun, malah tambah pusing."),
    (5.53, "Tahun dua ribu enam, Amber Brooks dan Leon Lack nguji dua puluh empat orang yang kurang tidur."),
    (10.17, "Mereka tidur siang dengan durasi beda-beda: lima, sepuluh, dua puluh, atau tiga puluh menit."),
    (15.61, "Yang tiga puluh menit, bangun-bangun malah pusing dulu, kayak setengah sadar."),
    (19.59, "Yang lima menit, hampir nggak ngaruh. Tapi ada satu durasi, yang langsung bikin segar sampai dua setengah jam."),
    (25.89, "Jadi pas ngantuk siang, jangan tidur kelamaan. Coba ini."),
    (30.69, "Tidur siang, cukup sepuluh menit."),
    (32.9, "Kirim ke temanmu yang tiap habis makan siang, langsung tumbang."),
    (36.6, "Follow Ruang Pikir, biar makin kenal isi kepalamu."),
]
```
- Transkripsi sesuai naskah dan instruksi gaya tidak ikut terbaca.
- Ada jeda dramatis ±0,7 dtk sebelum kalimat yang dibuka.

## Adegan
| Waktu animasi | Visual |
|---|---|
| 0–5.5 | **Hook:** tokoh terkantuk-kantuk di meja + baterai ENERGI merah + jam 14.00 → rebah tidur, jam berputar ke 15.00 → bangun dengan kabut pusing → **MALAH PUSING**. |
| 5.5–10.2 | Kartu ARSIP RISET 2006 · Amber Brooks & Leon Lack · Sleep → **24 ORANG** (24 tokoh) + bulan → **MALAMNYA CUMA TIDUR ±5 JAM**. |
| 10.2–15.6 | **TIDUR SIANG JAM 3**: empat kapsul tidur kaca muncul satu per satu sesuai suara: **5 / 10 / 20 / 30 MENIT**. |
| 15.6–19.6 | Kapsul 30 MENIT (merah): tokoh keluar dengan kabut pusing → **SETENGAH SADAR**. |
| 19.6–25.9 | Kapsul 5 MENIT: baterai hampir tidak naik → **HAMPIR NGGAK NGARUH** → kapsul emas misterius bertimer buram **??:??** → tokoh bangun segar, baterai terisi penuh → **SEGAR SAMPAI ±2,5 JAM**. |
| 25.9–32.9 | Jam "1 JAM" dicoret + stempel **JANGAN KELAMAAN** → kartu DURASI TIDUR SIANG buram + gembok → jeda → dibuka: **"Tidur siang, cukup 10 menit."** + sinar → kapsul hijau dengan timer 10:00 menghitung mundur → tokoh bangun segar, baterai penuh. |
| 32.9–36.6 | **KIRIM KE TEMANMU**: panel kirim (Teman Kantor / Teman Kelas / Sahabat / Pacar) + ketukan + pesawat kertas → tokoh yang tertidur di meja bangun segar. |
| 36.6–42 | Outro logo + RUANG PIKIR + ruangpikir.id + tombol Follow. |

## Teks cover Reels
```
Tidur siang 1 jam? Pantes bangun pusing
```
Alternatif: `Ngantuk siang? Jangan tidur kelamaan` · `Durasi tidur siang paling ampuh`

## Caption Instagram
```
Kamu ngantuk jam dua siang, terus tidur sejam? Bangun-bangun, malah tambah pusing 😵‍💫

Tahun 2006, Amber Brooks dan Leon Lack nguji 24 orang yang kurang tidur. Mereka tidur siang dengan durasi beda-beda: 5, 10, 20, atau 30 menit.

Yang 30 menit, bangun-bangun malah pusing dulu, kayak setengah sadar. Yang 5 menit, hampir nggak ngaruh. Tapi ada satu durasi yang langsung bikin segar sampai 2,5 jam ⚡

Jadi pas ngantuk siang, jangan tidur kelamaan. Coba ini:
"Tidur siang, cukup 10 menit." ⏰

Tips: pasang alarm ±15 menit, karena butuh beberapa menit buat terlelap.

📩 Kirim ke temanmu yang tiap habis makan siang langsung tumbang
💬 Kamu biasanya tidur siang berapa lama? Jujur di komentar
🧠 Main tes otak gratis di ruangpikir.id (link di bio)

Sumber: Brooks & Lack (2006), Sleep. Saran alarm ±15 menit adalah saran praktis.

#psikologi #faktapsikologi #tidursiang #ngantuk #produktif #ruangpikir
```

## Caption TikTok
```
Tidur siang sejam, kok bangun malah pusing? 😵‍💫

Riset 2006 (24 orang kurang tidur): tidur siang 30 menit bikin pusing dulu, 5 menit hampir nggak ngaruh. Yang paling ampuh: 10 menit ⏰

Tips: pasang alarm ±15 menit biar tidurnya ±10 menit.

Kirim ke temanmu yang habis makan siang langsung tumbang 👇

#psikologi #tidursiang #ngantuk #produktif #ruangpikir
```

## Komentar pertama (pin)
```
Jujur aku tim "tidur bentar" tapi bangun-bangun udah maghrib 😭 Kamu biasanya tidur siang berapa lama? 👇
```

## Story promosi
```
Tidur siang sejam, kok bangun malah pusing? 😵‍💫
Ternyata ada durasi yang paling pas.
Tonton video barunya 👇
```
Stiker polling: `Tidur siangmu biasanya… Bentar doang ⏰ / Sampe sore 😴`

## Judul YouTube Shorts
```
Tidur siang sejam kok bangun pusing? Durasi paling ampuh menurut riset #shorts
```

## Waktu upload
- **Jam:** Senin–Kamis jam 12.00–13.30 WIB (jam istirahat makan siang, saat orang mulai ngantuk) atau malam 19.00–21.00.
- **Jam pertama:** balas komentar dengan "besok coba 10 menit ya, kabarin rasanya" supaya penonton mencoba triknya.

## Produksi
- **Folder:** `video-engine/ep57_tidur-siang/`, dibangun dari EP49 karena folder EP50–EP56 hilang saat kontainer sesi di-reset.
- **Render:**
  - Render ulang dengan `./build.sh`; suara sudah ada di `vo/` (9 baris di `lines.json`).
  - Buat ulang suara dengan `./build.sh --voice`.
  - `DUR` 42, jeda antarbaris 0,35 dtk, encode CRF 26.
- **Kunci Gemini:** sekarang disimpan sebagai **network secret** environment Claude Code. Host: `generativelanguage.googleapis.com`, header `x-goog-api-key`, prefix kosong. `gemini_tts.py` di folder ini memakai nilai pengganti `DISUNTIK-OLEH-PROXY` kalau `.env` tidak ada.
- **Waktu adegan** memakai daftar `AN` (anchor) di atas `b.GROUPS`, supaya mudah disesuaikan kalau suara dibuat ulang.
- **Lagu orisinal:** `audio.py` di folder ini (variasi EP22: 96 BPM, `TR = 1`).
- **Versi tanpa musik:**
  1. `python3 episode.py timeline timeline.json && MUSIC=0 python3 audio.py timeline.json audio_nomusic.wav`
  2. Mux ke video yang sudah ada (loudnorm ±−14 LUFS).
- **Helper baru:**
  - `desk()` — meja kaca kantor.
  - `drowsy_hero()` — tokoh mengangguk ngantuk / rebah tidur.
  - `dizzy()` — kabut pusing berputar + bintang.
  - `nap_pod()` — kapsul tidur kaca + tokoh berbaring + timer, bisa buram.
  - `wall_clock_ang()`.
- **Dipakai juga:** `sleeper()`, `zzz()` (EP13), `battery3d()` (EP23), `big_clock()`, `laptop()`, `moon()`, `research_card()`, `secret_card2()`, `stamp()`, `cross()`, `ui_panel()`, `avatar()`, `tap()`, `light_plane()`, `rays()`, `sparks()`, `studio()`, `extrude()`, `star4()`.
