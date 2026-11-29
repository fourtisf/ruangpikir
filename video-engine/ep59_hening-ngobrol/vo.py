import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'vo')
# Nama ditulis sesuai bunyi: Namkje Koudenburg -> 'Namkye Kaudenburg' (caption tetap ejaan asli).
# anchor = waktu animasi (dihitung ulang setelah suara jadi; ubah juga vo/lines.json). Angka & tahun ditulis dengan huruf.
TEXTS = [
    'Lagi ngobrol, tiba-tiba hening empat detik? Rasanya langsung kayak ditolak. Ternyata, itu ada risetnya.',
    'Tahun dua ribu sebelas, Namkye Kaudenburg dan timnya nunjukin video obrolan ke orang-orang.',
    'Di satu video, ada hening cuma empat detik. Penontonnya bahkan nggak sadar.',
    'Tapi mereka jadi ngerasa ditolak, nggak nyambung, dan kurang percaya diri.',
    'Tahun dua ribu dua puluh dua, Emma Templeton nemuin: makin cepat saling nyahut, obrolan makin kerasa nyambung.',
    'Jadi pas hening, jangan cuma senyum canggung. Siapin pertanyaan ini.',
    'Eh, akhir-akhir ini, lagi seneng apa?',
    'Kirim ke temanmu yang paling takut hening pas ngobrol.',
    'Follow Ruang Pikir, biar makin kenal isi kepalamu.',
]
ANCHORS = [0.15, 7.07, 11.94, 15.99, 20.32, 26.1, 31.47, 33.63, 36.6]
LINES = list(zip(ANCHORS, TEXTS))
