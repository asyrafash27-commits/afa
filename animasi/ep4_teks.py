"""Masa suara, sari kata, tajuk dan muzik Episod 4 (saat)"""
MULA = [.8, 3.0, 5.3, 9.4, 15.2, 19.9, 24.2, 31.0, 37.0, 43.6]; PERLAHAN = (8, 9)
SK = [(1.1, 3.1, 'Hari ini, Adam berjumpa doktor.'), (3.5, 5.4, 'Ibu risau. Ayah pun berdebar.'), (5.6, 6.8, 'Doktor senyum.'), (6.85, 9.3, 'Jom, kita semak satu demi satu!'),
 (9.7, 11.9, 'Pertama, ada enam atau lebih tanda.'), (11.9, 14.9, 'Kurang tumpuan, atau hiperaktif dan impulsif.'), (15.8, 17.9, 'Kedua, tanda itu berterusan,'), (17.9, 19.8, 'enam bulan atau lebih.'),
 (20.5, 24.1, 'Ketiga, ia bermula sebelum umur 12 tahun.'), (25.0, 27.9, 'Keempat, berlaku di dua tempat atau lebih.'), (28.4, 30.9, 'Contohnya, di rumah dan di sekolah.'),
 (31.4, 33.7, 'Kelima, ia mengganggu kehidupan harian.'), (33.75, 36.5, 'Dan bukan berpunca daripada masalah lain.'), (37.3, 39.9, 'Doktor kata, Adam ada ADHD.'), (40.1, 42.6, 'Air mata ibu jatuh.'),
 (44.0, 45.9, 'Tapi ini bukan pengakhiran.'), (46.0, 50, 'Ini permulaan, untuk memahami Adam.')]
U, K, P = '#5A2A6B', '#FFC02E', '#FFFFFF'
TAJUK = [(0, 3.3, 'Adam Jumpa Doktor', 140, 230, K, U, 14, 12), (0, 3.3, 'DUNIA ADAM  •  EPISOD 4', 50, 525, P, U, 7, 40), (9.5, 36.7, 'Kriteria ADHD (DSM-5)', 70, 110, P, '#2A1B3D', 10, 40),
 (47.2, 60, 'Episod 5: Rutin Pagi Kelam-Kabut', 104, 230, K, U, 13, 18), (47.2, 60, 'Video ini bukan pengganti diagnosis doktor.', 44, 1610, P, '#2A1B3D', 6, 60)]
def muzik(g):
    b, s, put, boop, pluck, pad, piano = (g[k] for k in ('bahagian', 'sayu', 'put', 'boop', 'pluck', 'pad', 'piano')); C, G, A, F, E = (g[k] for k in 'CGAFE')
    b(0, 5.4, [A, F], .675, .10, [0, None, 1, None, 2, None, 1, None], .06); b(5.4, 9.3, [C, G], .4875, .13, [0, 2, 1, 2, 3, 2, 1, 2])
    b(9.3, 36.9, [F, G, A, C, F, G, C], .4929, .12, [0, 2, 1, 3, 2, 3, 1, 2], .05); s(36.9, 43.0, [A, F, G], 2.03, .13); s(43.0, 48.2, [F, G, C], 1.73, .14, .08)
    put(48.2, pad(C, 1.8), 0, .1)
    for q, n in enumerate((60, 67, 72, 76)): put(48.2+q*.1, piano(n, 1.8), 0, .13)
    for x in range(5): put(.5+x, boop(1500, 1300, .03), .3*(-1)**x, .10)          # jam berdetik
    for x in (9.35, 15.25, 19.95, 24.45, 31.05): put(x, boop(400, 900), 0, .13); put(x+.08, pluck(84, .8), .2, .06)
    for q in range(6): put(10.2+q*.42, boop(500, 800, .09), .3*(-1)**q, .09); put(12.9+q*.28, pluck(76+q*2, .6), .3, .07); 
    for q in range(5): put(15.85+q*.46, boop(1100, 500, .10), 0, .09)
    for x in (28.6, 29.9, 32.9): put(x, pluck(84, .9), 0, .10); put(x+.08, pluck(91, .9), .2, .07)
