"""Masa suara, sari kata, tajuk dan muzik Episod 7 (saat)"""
MULA = [.5, 4.9, 8.6, 14.3, 20.6, 25.6, 31.6, 37.5, 43.9]; PERLAHAN = (8,)
SK = [(1.3, 4.5, 'Ramai yang nampak, apa yang Adam tak boleh buat.'), (5.3, 8.6, 'Tapi ibu nampak, siapa Adam sebenarnya.'), (9.35, 11.2, 'Dia sangat kreatif.'), (11.5, 14.4, 'Kotak kosong pun, jadi kapal angkasa!'),
 (14.75, 16.2, 'Dia penuh tenaga.'), (16.25, 19.2, 'Bila jatuh, dia bangun semula.'), (21.1, 22.0, 'Dia penyayang.'), (22.05, 24.6, 'Dia tahu, bila kawan bersedih.'),
 (26.0, 28.1, 'ADHD tak hilang begitu saja.'), (28.15, 31.0, 'Tapi dengan sokongan, Adam boleh berjaya.'), (32.5, 36.6, 'Suatu hari nanti, dia akan terbang tinggi!'),
 (38.0, 39.2, 'Adam berbisik...'), (39.55, 41.3, 'Terima kasih, ibu.'), (41.4, 43.4, 'Terima kasih, ayah.'), (44.2, 47.3, 'Fahami. Sokong. Sayangi.')]
U, K, P, H = '#5A2A6B', '#FFC02E', '#FFFFFF', '#2A1B3D'
TAJUK = [(0, 4.8, 'DUNIA ADAM  •  EPISOD AKHIR', 50, 80, P, U, 7, 40), (9.4, 14.4, 'Kreatif', 100, 110, K, H, 12, 40), (14.8, 20.2, 'Penuh tenaga', 100, 110, K, H, 12, 40), (20.8, 25.6, 'Penyayang', 100, 110, K, H, 12, 40),
 (47.4, 60, 'Fahami. Sokong. Sayangi.', 104, 230, K, U, 13, 16), (47.4, 60, 'Terima kasih kerana menonton Dunia Adam', 48, 1540, P, U, 7, 60), (47.4, 60, 'Video ini bukan pengganti nasihat doktor.', 44, 1620, P, H, 6, 60)]
def muzik(g):
    b, s, put, boop, pluck, pad, piano = (g[k] for k in ('bahagian', 'sayu', 'put', 'boop', 'pluck', 'pad', 'piano')); C, G, A, F, E = (g[k] for k in 'CGAFE')
    s(0, 5.0, [A, F], 2.5, .11); s(5.0, 9.2, [C, G], 2.1, .14, .07)
    b(9.2, 20.4, [C, G, A, F], .40, .13, [0, 2, 1, 3, 2, 3, 1, 2], .05); s(20.4, 25.8, [F, C, G], 1.8, .14, .07)
    b(25.8, 37.4, [F, G, C, A], .46, .13, [0, 1, 2, 3, 2, 3, 1, 2], .06); s(37.4, 48.2, [F, C, G, A, F, G], 1.8, .15, .08); put(48.2, pad(C, 1.8), 0, .1)
    for q, n in enumerate((60, 67, 72, 76)): put(48.2+q*.1, piano(n, 1.8), 0, .13)
    for i in range(5): put(.7+i*.45, boop(420, 260, .14), .3*(-1)**i, .08); put(5.25+i*.12, pluck(76+i*3, .9), .3*(-1)**i, .10)      # pangkah, bintang
    put(9.7, boop(400, 900), 0, .11); put(11.2, boop(160, 900, 1.6), 0, .10)                                                          # topi, kapal terbang
    put(16.45, boop(300, 110, .2), 0, .14); put(17.7, boop(300, 800, .2), 0, .10)                                                    # jatuh, bangun
    for q in range(5): put(18.8+q*.09, pluck((72, 76, 79, 84, 88)[q], 1), .2, .11)
    put(22.0, pluck(84, 1), .2, .08); put(32.0, boop(200, 1000, 1.4), 0, .08)
    for q in range(4): put(34.0+q*.3, pluck(84+q*3, .8), .3*(-1)**q, .05)
