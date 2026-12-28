"""Masa suara, sari kata, tajuk dan muzik Episod 5 (saat)"""
MULA = [.8, 5.2, 10.9, 14.2, 20.3, 25.2, 30.3, 37.7, 40.7]; PERLAHAN = (8,)
SK = [(1.4, 5.1, 'Pukul tujuh pagi. Rumah Adam, kelam-kabut!'), (5.6, 6.7, 'Stoking hilang.'), (6.75, 7.95, 'Beg entah ke mana.'), (8.05, 10.3, 'Ibu pun, hilang sabar.'),
 (11.1, 14.3, 'Malam itu, ibu dan ayah cuba cara baru.'), (15.0, 17.1, 'Satu, jadual bergambar.'), (17.2, 20.2, 'Adam nampak apa yang perlu dibuat.'),
 (20.8, 23.2, 'Dua, satu arahan, satu masa.'), (23.25, 25.2, 'Pendek, dan jelas.'), (25.8, 29.4, 'Tiga, puji setiap usaha. Walaupun kecil!'),
 (30.6, 32.3, 'Ada anak perlukan terapi.'), (32.35, 33.8, 'Ada juga yang perlukan ubat.'), (33.85, 36.6, 'Bincang dengan doktor.'), (38.0, 40.6, 'Esoknya, Adam bersiap sendiri.'),
 (41.4, 43.8, 'Walaupun masih jauh lagi perlu belajar,'), (43.9, 46.9, 'tapi ibu berbangga.')]
U, K, P, H = '#5A2A6B', '#FFC02E', '#FFFFFF', '#2A1B3D'
TAJUK = [(0, 5.0, 'DUNIA ADAM  •  EPISOD 5', 50, 80, P, U, 7, 40), (14.8, 20.2, '1. Jadual bergambar', 80, 130, K, H, 11, 40), (20.6, 25.2, '2. Satu arahan, satu masa', 76, 110, K, H, 11, 40), (25.6, 30.0, '3. Puji setiap usaha', 80, 130, K, H, 11, 40),
 (30.4, 37.2, 'Terapi atau ubat? Tanya doktor.', 62, 130, P, '#1F7F86', 10, 40), (47.2, 60, 'Episod 6: Ibu Ayah Pun Penat', 108, 230, K, U, 13, 16), (47.2, 60, 'Video ini bukan pengganti nasihat doktor.', 44, 1610, P, H, 6, 60)]
def muzik(g):
    b, s, put, boop, pluck, pad, piano = (g[k] for k in ('bahagian', 'sayu', 'put', 'boop', 'pluck', 'pad', 'piano')); C, G, A, F, E = (g[k] for k in 'CGAFE')
    b(0, 5.2, [C, G, A, G], .325, .15, [0, 3, 1, 3, 2, 3, 4, 3]); b(5.2, 10.6, [A, E, F], .45, .12, [0, 1, 0, 2, 0, 1, 0, 2]); s(10.6, 14.6, [F, C], 2.0, .11)
    b(14.6, 30.2, [C, G, A, F], .4875, .13, [0, 2, 1, 3, 2, 3, 1, 2], .05); b(30.2, 37.4, [F, C, G], .6, .11, [0, None, 1, 2, None, 1, 3, None], .06)
    b(37.4, 41.2, [C, F], .475, .12, [0, 2, 1, 2, 3, 2, 1, 2], .06); s(41.2, 48.2, [F, G, A, C], 1.75, .15, .08); put(48.2, pad(C, 1.8), 0, .1)
    for q, n in enumerate((60, 67, 72, 76)): put(48.2+q*.1, piano(n, 1.8), 0, .13)
    for x in range(20): put(.1+x*.07, pluck(96 if x % 2 else 100, .12), 0, .10*(1-x/26))        # jam loceng
    for x in range(8): put(1.6+x*.45, boop(300, 700, .12), .4*(-1)**x, .08)
    for x in (14.7, 20.5, 25.5, 30.3): put(x, boop(400, 900), 0, .13); put(x+.08, pluck(84, .8), .2, .06)
    for q in range(5): put(15.9+q*.75, pluck(79+q*2, .7), .2, .09)
    for q in range(6): put(26.2+q*.6, pluck((84, 88, 91)[q % 3], .7), .3*(-1)**q, .07)
