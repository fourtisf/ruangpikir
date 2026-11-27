import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'vo')
# anchor = waktu animasi (dihitung ulang setelah suara jadi; ubah juga vo/lines.json). Angka & tahun ditulis dengan huruf.
TEXTS = [
    'Kamu ngantuk jam dua siang, terus tidur sejam? Bangun-bangun, malah tambah pusing.',
    'Tahun dua ribu enam, Amber Brooks dan Leon Lack nguji dua puluh empat orang yang kurang tidur.',
    'Mereka tidur siang dengan durasi beda-beda: lima, sepuluh, dua puluh, atau tiga puluh menit.',
    'Yang tiga puluh menit, bangun-bangun malah pusing dulu, kayak setengah sadar.',
    'Yang lima menit, hampir nggak ngaruh. Tapi ada satu durasi, yang langsung bikin segar sampai dua setengah jam.',
    'Jadi pas ngantuk siang, jangan tidur kelamaan. Coba ini.',
    'Tidur siang, cukup sepuluh menit.',
    'Kirim ke temanmu yang tiap habis makan siang, langsung tumbang.',
    'Follow Ruang Pikir, biar makin kenal isi kepalamu.',
]
ANCHORS = [0.15, 4.97, 9.27, 13.9, 18.47, 23.51, 29.09, 32.6, 36.6]
LINES = list(zip(ANCHORS, TEXTS))
