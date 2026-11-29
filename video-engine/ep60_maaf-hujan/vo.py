import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'vo')
# Nama ditulis sesuai ejaan (Alison Wood Brooks). Kalimat yang dibuka: "Duh, maaf ya, hujan-hujan gini. Boleh minta tolong sebentar?"
# anchor = waktu animasi (dihitung ulang setelah suara jadi; ubah juga vo/lines.json). Angka & tahun ditulis dengan huruf.
TEXTS = [
    'Minta tolong ke orang asing, sering ditolak? Ternyata, satu kalimat maaf yang bukan salahmu, bikin orang lima kali lebih mau nolong.',
    'Tahun dua ribu empat belas, tim Alison Wood Brooks nyuruh seorang aktor ke stasiun, pas lagi hujan.',
    'Dia minta pinjam HP ke enam puluh lima orang asing. Kalau langsung minta, cuma sembilan persen yang mau.',
    'Tapi kalau diawali, maaf ya, soal hujannya, empat puluh tujuh persen langsung minjemin.',
    'Kenapa? Maaf kecil kayak gitu nunjukin kamu peduli sama keadaan dia. Jadi, kamu lebih dipercaya.',
    'Jadi pas minta tolong, jangan langsung minta. Awali pakai kalimat ini.',
    'Duh, maaf ya, hujan-hujan gini. Boleh minta tolong sebentar?',
    'Kirim ke temanmu yang hobi nebeng payung.',
    'Follow Ruang Pikir, biar makin kenal isi kepalamu.',
]
ANCHORS = [0.15, 7.05, 11.88, 16.53, 21.0, 26.06, 31.63, 34.25, 36.6]
LINES = list(zip(ANCHORS, TEXTS))
