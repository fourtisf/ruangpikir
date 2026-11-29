# EP 59 — Hening pas ngobrol, kok langsung panik?

Status: **sudah diproduksi** — `videos/ruang-pikir-ep59-hening-ngobrol.mp4` (±45 detik, 1080×1920, dengan **lagu instrumental orisinal**), halaman web `ruangpikir.id/episode/hening-ngobrol/`.
Format: seri **"psikologi ngobrol"** (pemenang views: EP14 15,8K, EP17 20,9K) + rumus **"jangan cuma [kebiasaan]. Siapin [kalimat] ini"** + kalimat disensor lalu dibuka (rumus EP24) + "kirim ke …". Dipilih ALFA dari usulan 29 Nov 2026 (nomor 3).
Perbaikan dari evaluasi 28 Nov:
- **dua tokoh ngobrol di kafe malam** sejak frame pertama;
- **teks hook raksasa sejak frame pertama**: hitungan mundur 3D **4 → 3 → 2 → 1** "DETIK HENING".

Gaya: premium **"kafe malam + aliran obrolan"**: pita cahaya emas di antara dua kepala yang mengalir saat obrolan lancar, lalu putus dan meredup saat hening.

## Riset
- **Sumber 1:** Koudenburg, N., Postmes, T., & Gordijn, E. H. (2011). Disrupting the flow: How brief silences in group conversations affect social needs. *Journal of Experimental Social Psychology, 47*(2), 512–515. https://doi.org/10.1016/j.jesp.2010.12.006
  - Peserta menonton video obrolan sambil membayangkan diri sebagai salah satu orang di video.
  - Di satu versi, obrolannya berhenti hening **±4 detik**.
  - Yang menonton versi hening merasa lebih **ditolak/tersisih**, merasa kurang **nyambung/jadi bagian** obrolan, dan lebih **kurang percaya diri**, padahal banyak yang **tidak sadar** ada hening.
- **Sumber 2:** Templeton, E. M., Chang, L. J., Reynolds, E. A., Cone LeBeaumont, M. D., & Wheatley, T. (2022). Fast response times signal social connection in conversation. *PNAS, 119*(4), e2116915119. https://doi.org/10.1073/pnas.2116915119
  - Mahasiswa ngobrol berpasangan (teman dan orang asing), lalu menilai seberapa nyambung tiap momen obrolan.
  - **Makin cepat saling menanggapi, makin terasa nyambung.**
  - Penonton luar yang menilai rekaman dengan jeda yang diubah juga menilai jeda pendek lebih nyambung.
- **Jujur soal batasnya:**
  - Koudenburg memakai video/skenario bayangan, bukan obrolan nyata peserta. Templeton meneliti mahasiswa di Amerika.
  - Kalimat "Eh, akhir-akhir ini, lagi seneng apa?" adalah **saran praktis** (pertanyaan cadangan yang terbuka), bukan kalimat yang diuji.
  - Hening sebentar itu wajar dan tidak selalu berarti ditolak. Pesannya: rasa "ditolak" itu reaksi otomatis, jadi siapin pertanyaan cadangan biar nggak panik.
  - Isi riset dicek dari abstrak resmi (penerbit/PubMed); paper lengkap diblokir jaringan dari sesi ini.
- Tidak ada data Francesca Gino.

## Judul di layar
```
Hening pas ngobrol, kok [langsung panik?]
```

## Hook (detik 0–3)
- Suara: **"Lagi ngobrol, tiba-tiba hening empat detik? Rasanya langsung kayak ditolak."**
- Visual sejak frame pertama:
  - Angka 3D raksasa **4 → 3 → 2 → 1** "DETIK HENING" dengan cincin waktu merah yang menyusut.
  - Dua tokoh di meja kafe malam. Senyum mereka berubah jadi cemas dan berkeringat.
  - Pita cahaya obrolan di antara keduanya putus dan meredup.
  - Stempel **DITOLAK?** dihantamkan, disusul kaca pembesar + **ADA RISETNYA**.

## Naskah suara (vo.py, anchor = waktu animasi, DUR 42)
```python
LINES = [
    (0.15, "Lagi ngobrol, tiba-tiba hening empat detik? Rasanya langsung kayak ditolak. Ternyata, itu ada risetnya."),
    (7.07, "Tahun dua ribu sebelas, Namkye Kaudenburg dan timnya nunjukin video obrolan ke orang-orang."),
    (11.94, "Di satu video, ada hening cuma empat detik. Penontonnya bahkan nggak sadar."),
    (15.99, "Tapi mereka jadi ngerasa ditolak, nggak nyambung, dan kurang percaya diri."),
    (20.32, "Tahun dua ribu dua puluh dua, Emma Templeton nemuin: makin cepat saling nyahut, obrolan makin kerasa nyambung."),
    (26.1, "Jadi pas hening, jangan cuma senyum canggung. Siapin pertanyaan ini."),
    (31.47, "Eh, akhir-akhir ini, lagi seneng apa?"),
    (33.63, "Kirim ke temanmu yang paling takut hening pas ngobrol."),
    (36.6, "Follow Ruang Pikir, biar makin kenal isi kepalamu."),
]
```
- Nama ditulis sesuai bunyi di `vo.py` ("Namkye Kaudenburg"); caption memakai ejaan asli "Namkje Koudenburg".
- Transkripsi sesuai naskah dan instruksi gaya tidak ikut terbaca.
- Ada jeda dramatis ±1 dtk sebelum kalimat yang dibuka.

## Adegan
| Waktu animasi | Visual |
|---|---|
| 0–7.1 | **Hook:** hitungan mundur 3D 4-3-2-1 DETIK HENING → dua tokoh di kafe jadi cemas, pita cahaya obrolan putus → stempel **DITOLAK?** → kaca pembesar **ADA RISETNYA**. |
| 7.1–11.9 | Kartu ARSIP RISET 2011 · Namkje Koudenburg dkk. · J. Experimental Social Psych. (GRONINGEN) → layar video obrolan + tiga **PENONTON**. |
| 11.9–16.0 | Garis waktu video berhenti di bagian merah **HENING 4 DETIK**, tokoh di video diam → penonton tetap tenang → **NGGAK SADAR**. |
| 16.0–20.3 | Balok kaca **DITOLAK** / **NGGAK NYAMBUNG** / **KURANG PEDE** jatuh satu per satu sesuai suara, tokoh makin mengecil dan gemetar. |
| 20.3–26.1 | Kartu ARSIP RISET 2022 · Emma Templeton dkk. · PNAS (DARTMOUTH) → dua tokoh saling nyahut cepat ("Iya!" / "Serius?") → pita cahaya makin terang + meter **NYAMBUNG** naik. |
| 26.1–33.6 | Hening lagi (hitungan 4-3) → stempel **JANGAN CUMA SENYUM CANGGUNG** → kartu PERTANYAAN CADANGAN buram + gembok → jeda → dibuka: **"Eh, akhir-akhir ini, lagi seneng apa?"** + sinar → teman tersenyum ("Aku lagi suka masak!"), pita obrolan tersambung lagi. |
| 33.6–36.6 | **KIRIM KE TEMANMU**: panel "Yang paling takut hening" (Sahabat / Teman Kelas / Teman Kantor / Gebetan) + ketukan + pesawat kertas → dua tokoh ngobrol lancar lagi. |
| 36.6–42 | Outro logo + RUANG PIKIR + ruangpikir.id + tombol Follow. |

## Teks cover Reels
```
Hening 4 detik pas ngobrol? Siapin pertanyaan ini
```
Alternatif: `Obrolan tiba-tiba hening? Jangan panik` · `Pertanyaan cadangan pas obrolan garing`

## Caption Instagram
```
Lagi ngobrol, tiba-tiba hening empat detik? Rasanya langsung kayak ditolak 😶 Ternyata, itu ada risetnya.

Tahun 2011, Namkje Koudenburg dan timnya nunjukin video obrolan ke orang-orang. Di satu video, ada hening cuma 4 detik. Penontonnya bahkan nggak sadar. Tapi mereka jadi ngerasa ditolak, nggak nyambung, dan kurang percaya diri.

Tahun 2022, Emma Templeton nemuin: makin cepat saling nyahut, obrolan makin kerasa nyambung 🧠

Jadi pas hening, jangan cuma senyum canggung. Siapin pertanyaan ini:
"Eh, akhir-akhir ini, lagi seneng apa?" ✨

Tenang, hening sebentar itu wajar kok. Pertanyaan ini cuma biar kamu nggak panik.

📩 Kirim ke temanmu yang paling takut hening pas ngobrol
💬 Pertanyaan cadangan andalanmu apa? Tulis di komentar
🧠 Main tes otak gratis di ruangpikir.id (link di bio)

Sumber: Koudenburg, Postmes & Gordijn (2011), J. Experimental Social Psychology; Templeton dkk. (2022), PNAS. Pertanyaannya saran praktis.

#psikologi #faktapsikologi #ngobrol #canggung #introvert #ruangpikir
```

## Caption TikTok
```
Obrolan tiba-tiba hening, kok langsung panik? 😶

Riset 2011: hening cuma 4 detik udah bikin orang ngerasa ditolak, padahal nggak sadar ada hening. Riset 2022: makin cepat saling nyahut, makin nyambung.

Siapin pertanyaan cadangan: "Eh, akhir-akhir ini, lagi seneng apa?" ✨

Kirim ke temanmu yang paling takut hening 👇

#psikologi #ngobrol #canggung #introvert #ruangpikir
```

## Komentar pertama (pin)
```
Pertanyaan cadanganku kalau obrolan mulai hening: "eh, akhir-akhir ini lagi seneng apa?" 😆 Kalau kamu, pertanyaan andalanmu apa? 👇
```

## Story promosi
```
Obrolan tiba-tiba hening 4 detik… 😶
Ternyata otak langsung ngerasa ditolak.
Tonton video barunya 👇
```
Stiker polling: `Pas obrolan hening, kamu… Panik cari topik 😵 / Santai aja 😌`

## Judul YouTube Shorts
```
Obrolan tiba-tiba hening? Siapin pertanyaan ini #shorts
```

## Waktu upload
- **Jam:** malam 19.00–21.00 WIB (jam nongkrong/chatting), hari Kamis–Sabtu.
- **Jam pertama:** balas komentar "pertanyaan andalanmu" dengan "nah ini juga bagus, simpen buat cadangan 😆" supaya penonton saling berbagi pertanyaan.
- **Ide balas komentar dengan video** (evaluasi 28 Nov): kumpulkan pertanyaan cadangan terbaik dari komentar jadi video lanjutan.

## Produksi
- **Folder:** `video-engine/ep59_hening-ngobrol/` (dibangun dari EP58).
- **Render:**
  - Render ulang dengan `./build.sh`; suara sudah ada di `vo/` (9 baris di `lines.json`).
  - Buat ulang suara dengan `./build.sh --voice`.
  - `DUR` 42, jeda antarbaris 0,35 dtk, encode CRF 26.
- **Waktu adegan** memakai daftar `AN` (anchor) di atas `b.GROUPS`.
- **Lagu orisinal:** `audio.py` di folder ini (variasi EP22: 98 BPM, `TR = 0`, kafe santai).
- **Versi tanpa musik:**
  1. `python3 episode.py timeline timeline.json && MUSIC=0 python3 audio.py timeline.json audio_nomusic.wav`
  2. Mux ke video yang sudah ada (loudnorm ±−14 LUFS).
- **Helper baru:**
  - `flow_ribbon()` — pita cahaya aliran obrolan di antara dua kepala; bisa putus/meredup (`broken`) dan diatur tingginya (`lift`).
  - `countdown()` — angka 3D hitungan mundur + cincin waktu + label DETIK HENING.
  - `video_screen()` — layar video obrolan dengan dua tokoh mini + garis waktu dan bagian hening yang disorot.
  - `cafe_pair()` — dua tokoh di meja kafe.
- **Dipakai juga:** `cafe_bg()`, `table()`, `conn_meter()` (EP14), `fall_block()` (EP58), `hero()`, `say()`, `research_card()`, `secret_card2()`, `stamp()`, `magnifier()`, `chip()`, `mono()`, `studio()`, `ui_panel()`, `ui_text()`, `avatar()`, `tap()`, `check_mark()`, `light_plane()`, `rays()`, `sparks()`, `star4()`, `extrude()`.
