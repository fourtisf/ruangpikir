import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'vo')
# Nama ditulis sesuai bunyi: Gollwitzer -> 'Golvitser' (caption tetap ejaan asli).
# anchor = waktu animasi (dihitung ulang setelah suara jadi; ubah juga vo/lines.json). Angka & tahun ditulis dengan huruf.
TEXTS = [
    'Libur panjang, siap-siap ditanya kapan nikah? Kalau cuma nahan kesel sambil senyum, badanmu malah makin tegang.',
    'Tahun seribu sembilan ratus sembilan puluh tujuh, James Gross dan Robert Levenson nemuin: yang nahan emosi, badannya malah lebih tegang.',
    'Bahkan pas ngobrol, suasananya jadi canggung, dan tekanan darah lawan bicara ikut naik.',
    'Lalu, tim Peter Golvitser nguji cara lain: siapin rencana, kalau ini terjadi, aku ngapain.',
    'Hasilnya? Yang nyiapin rencana, lebih tenang. Yang cuma niat, aku mau sabar, nggak cukup.',
    'Jadi sebelum kumpul keluarga, siapin kalimat ini.',
    'Doain ya, Tante! Tante sendiri, gimana kabarnya?',
    'Kirim ke sepupumu yang bakal ditanya juga.',
    'Follow Ruang Pikir, biar makin kenal isi kepalamu.',
]
ANCHORS = [0.15, 4.97, 9.27, 13.9, 18.47, 23.51, 29.09, 32.6, 36.6]
LINES = list(zip(ANCHORS, TEXTS))
