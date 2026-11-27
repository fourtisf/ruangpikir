# EP 53 — Lagi marah, kok makin panas?

Status: **sudah diproduksi** — `videos/ruang-pikir-ep53-lagi-marah.mp4` (±48 detik, 1080×1920, dengan **lagu instrumental orisinal**), halaman web `ruangpikir.id/episode/lagi-marah/`.
Format: rumus hook pemenang **"[masalah]? Jangan [kebiasaan umum]. Lakukan ini"** (seperti EP13 tidur, 11,8K) + kalimat disensor (rumus EP24). Dipilih ALFA (22 Nov 2026) dengan permintaan **hook kuat + animasi visual bagus**.
Gaya: premium **"ruang uap amarah"**: tinju menghantam bantal kaca sampai layar berguncang, uap panas, tabung AMARAH, samsak berayun di rantai, dinding 154 ubin kaca yang terbang dari kedalaman, kepala kaca berisi lava yang bergolak lalu mendingin jadi air biru, dan lingkaran panduan napas.

## Riset
- **Sumber 1:** Bushman, B. J. (2002). Does venting anger feed or extinguish the flame? Catharsis, rumination, distraction, anger, and aggressive responding. *Personality and Social Psychology Bulletin, 28*(6), 724–731.
  - Peserta yang sudah dibuat kesal memukul samsak sambil memikirkan orang yang membuat kesal (ruminasi), atau sambil memikirkan kebugaran (distraksi). Ada juga kelompok kontrol yang tidak melakukan apa-apa.
  - Kelompok ruminasi **paling marah dan paling agresif**. Diam saja (kontrol) lebih efektif daripada melampiaskan.
- **Sumber 2:** Kjærvik, S. L., & Bushman, B. J. (2024). A meta-analytic review of anger management activities that increase or decrease arousal: What fuels or douses rage? *Clinical Psychology Review, 109*, 102414. https://doi.org/10.1016/j.cpr.2024.102414
  - **154 penelitian, 10.189 peserta.**
  - Aktivitas yang **menurunkan ketegangan badan** meredakan marah (g = −0,55). Contohnya napas dalam/diafragma, relaksasi, mindfulness, meditasi, yoga pelan, relaksasi otot progresif, dan time-out.
  - Aktivitas yang **menaikkan ketegangan** secara keseluruhan tidak berpengaruh. **Lari** malah paling cenderung memperparah, sedangkan olahraga yang ada unsur bermainnya bisa membantu.
  - Efeknya muncul di lab dan lapangan, daring maupun tatap muka.
- **Jujur soal batasnya:**
  - Kalimat "Tarik napas pelan, buang lebih panjang." adalah **saran praktis** dari kelompok aktivitas yang menurunkan ketegangan, bukan teknik napas tunggal yang diuji persis. Ini dicatat di web.
  - Tabung AMARAH dan kepala lava di video **ilustratif** (tanpa angka).
  - Video tidak membahas gangguan pengendalian marah; ini tips sehari-hari, bukan terapi.
- Tidak ada data Francesca Gino.

## Judul di layar
```
Lagi marah, kok [makin panas?]
```

## Hook (detik 0–3)
- Suara: **"Lagi marah, terus mukul bantal biar lega? Riset bilang: itu malah bikin makin panas."**
- Visual sejak frame pertama:
  - sarung tinju merah menghantam bantal kaca berulang kali, bantalnya penyok, ada percikan, dan layar berguncang;
  - uap panas naik dari kepala tokoh yang gemetar dengan pendar merah;
  - tabung kaca **AMARAH** naik setiap kali pukulan;
  - stempel **MAKIN PANAS**.

## Naskah suara (vo.py, anchor = waktu animasi, DUR 42)
```python
LINES = [
    (0.15, "Lagi marah, terus mukul bantal biar lega? Riset bilang: itu malah bikin makin panas."),
    (5.55, "Tahun dua ribu dua, Brad Bushman nyuruh orang yang lagi kesal mukul samsak."),
    (9.56, "Hasilnya? Mereka malah lebih marah, dibanding yang diam aja."),
    (13.11, "Tahun dua ribu dua puluh empat, Bushman dan Sofi Kjervik ngerangkum seratus lima puluh empat penelitian."),
    (18.26, "Yang bikin badan makin tegang, kayak lari atau mukul, nggak bantu. Yang nurunin tegang, malah ampuh."),
    (24.24, "Jadi pas lagi marah, jangan dilampiasin. Coba ini."),
    (29.29, "Tarik napas pelan, buang lebih panjang."),
    (32.21, "Kirim ke temanmu yang gampang meledak. Biar marahnya reda, bukan makin panas."),
    (36.6, "Follow Ruang Pikir, biar makin kenal isi kepalamu."),
]
```
- Nama ditulis sesuai bunyi di `vo.py` ("Sofi Kjervik"); caption memakai ejaan asli "Sophie Kjærvik".
- Transkripsi sesuai naskah dan instruksi gaya tidak ikut terbaca. Kata "mukul" terdengar dekat dengan "pukul"; artinya sama.
- Ada jeda dramatis ±0,7 dtk sebelum kalimat yang dibuka.

## Adegan
| Waktu animasi | Visual |
|---|---|
| 0–5.6 | **Hook:** tinju menghantam bantal kaca berulang (layar berguncang, percikan) + uap dari kepala tokoh + tabung AMARAH naik → **MAKIN PANAS**. |
| 5.6–9.6 | Kartu ARSIP RISET 2002 · Brad Bushman · PSPB → samsak berayun di rantai dipukul tokoh (**MUKUL SAMSAK**). |
| 9.6–13.1 | HASILNYA? → tabung AMARAH **MUKUL SAMSAK** (merah, tinggi) vs **DIAM AJA** (biru, lebih rendah) → **LEBIH MARAH**. |
| 13.1–18.3 | Kartu ARSIP RISET 2024 · Kjærvik & Bushman · META-ANALISIS → dinding 154 ubin kaca terbang dari kedalaman → **154 PENELITIAN** + 10.000+ ORANG. |
| 18.3–24.2 | Kepala kaca berisi lava bergolak + uap, tokoh gemetar: sepatu lari & sarung tinju **BIKIN TEGANG** dicoret (**NGGAK BANTU**) vs paru-paru kaca **NURUNIN TEGANG** → lava mendingin jadi air biru, tokoh tenang (**AMPUH** ✓). |
| 24.2–32.2 | Tokoh marah + bantal & tinju dicoret + stempel **JANGAN DILAMPIASIN** → kartu CARA MEREDAKAN MARAH buram + gembok → jeda → dibuka: **"Tarik napas pelan, buang lebih panjang."** + lingkaran panduan napas TARIK/BUANG + kepala mendingin + tokoh tenang. |
| 32.2–36.6 | **KIRIM KE TEMANMU**: panel kirim (Sahabat / Pacar / Adik / Teman kos) + pesawat kertas ke tokoh, kepala lava mendingin → **BIAR REDA, BUKAN MAKIN PANAS**. |
| 36.6–42 | Outro logo + RUANG PIKIR + ruangpikir.id + tombol Follow. |

## Teks cover Reels
```
Lagi marah? Jangan mukul bantal. Coba ini
```
Alternatif: `Melampiaskan marah malah bikin makin panas` · `154 penelitian: cara meredakan marah`

## Caption Instagram
```
Lagi marah, terus mukul bantal biar lega? Riset bilang: itu malah bikin makin panas 🔥

Tahun 2002, Brad Bushman nyuruh orang yang lagi kesal mukul samsak. Hasilnya? Mereka malah lebih marah, dibanding yang diam aja 🥊

Tahun 2024, Bushman dan Sophie Kjærvik ngerangkum 154 penelitian. Yang bikin badan makin tegang, kayak lari atau mukul, nggak bantu. Yang nurunin tegang, malah ampuh 🧊

Jadi pas lagi marah, jangan dilampiasin. Coba ini:
"Tarik napas pelan, buang lebih panjang." 🌬️

📩 Kirim ke temanmu yang gampang meledak. Biar marahnya reda, bukan makin panas
💬 Kamu kalau lagi marah biasanya ngapain? Jujur di komentar
🧠 Main tes otak gratis di ruangpikir.id (link di bio)

Sumber: Bushman (2002), Personality and Social Psychology Bulletin; Kjærvik & Bushman (2024), Clinical Psychology Review. Pola napasnya saran praktis dari aktivitas yang terbukti menurunkan ketegangan.

#psikologi #faktapsikologi #marah #emosi #kontrolemosi #ruangpikir
```

## Caption TikTok
```
Lagi marah? Jangan mukul bantal 🥊

Riset: melampiaskan marah malah bikin makin panas. Rangkuman 154 penelitian (2024): yang ampuh justru nurunin ketegangan badan.

Coba: tarik napas pelan, buang lebih panjang 🌬️

Kirim ke temanmu yang gampang meledak 👇

#psikologi #marah #emosi #kontrolemosi #ruangpikir
```

## Komentar pertama (pin)
```
Jujur aku kalau marah suka banting pintu 😭 ternyata malah bikin makin panas ya. Kamu kalau marah biasanya ngapain? 👇
```

## Story promosi
```
Lagi marah, mukul bantal biar lega? 🥊
Riset bilang: itu malah bikin makin panas.
Tonton video barunya 👇
```
Stiker polling: `Kalau marah kamu tim… Meledak 🔥 / Diem dulu 🧊`

## Judul YouTube Shorts
```
Lagi marah? Jangan mukul bantal, coba ini (154 penelitian) #shorts
```

## Waktu upload
Kamis atau Jumat malam, jam 19.00–21.00 WIB, setelah orang pulang kerja/kuliah dan capek. Di jam pertama, balas komentar dengan "udah coba tarik napas pelan belum? kabarin ya hasilnya" supaya penonton mencoba triknya.

## Produksi
- **Folder:** `video-engine/ep53_lagi-marah/` (dibangun dari EP52).
- **Render:**
  - Render ulang dengan `./build.sh`; suara sudah ada di `vo/` (9 baris di `lines.json`).
  - Buat ulang suara dengan `./build.sh --voice`. Kalau gagal dengan `KeyError: 'content'`, ulangi saja.
  - `DUR` 42, jeda antarbaris 0,35 dtk, encode CRF 26.
- **Adegan:** 8 kelompok (A–G, J).
- **Lagu orisinal:** `audio.py` di folder ini (variasi EP22: 94 BPM, `TR = -1`).
- **Versi tanpa musik:**
  1. `python3 episode.py timeline timeline.json && MUSIC=0 python3 audio.py timeline.json audio_nomusic.wav`
  2. Mux ke video yang sudah ada (loudnorm ±−14 LUFS).
- **Helper baru:**
  - `lava_head()` — kepala profil kaca berisi cairan: lava merah bergolak + uap (`heat` 1) sampai air biru tenang (`heat` 0).
  - `steam()` — uap panas meliuk (garis, bukan titik).
  - `pillow()` — bantal kaca yang bisa penyok.
  - `glove()` — sarung tinju merah.
  - `punch_bag()` — samsak bergantung di rantai yang berayun.
  - `tile_wall()` — dinding 154 ubin kaca yang terbang dari kedalaman.
  - `shoe_icon()` — sepatu lari.
- **Dipakai juga:** `head_solid()` (EP31), `lungs()` & `breath_circle()` (EP34), `tube()`, `chain()`, `hero()`, `research_card()`, `secret_card2()`, `stamp()`, `cross()`, `check_mark()`, `ui_panel()`, `avatar()`, `tap()`, `light_plane()`, `rays()`, `sparks()`, `studio()`, `extrude()`.
