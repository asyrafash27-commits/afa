"""Masa suara, sari kata, tajuk dan muzik Episod 6 (saat)"""
MULA = [1.2, 5.3, 9.2, 12.7, 18.1, 20.7, 26.1, 30.7, 37.8, 43.9]; PERLAHAN = (2, 9)
SK = [(1.5, 4.8, 'Pukul sebelas malam. Adam baru tidur.'), (5.9, 7.5, 'Ibu duduk seorang diri.'), (7.6, 9.2, 'Air matanya jatuh.'), (9.6, 10.55, 'Ibu penat.'), (10.6, 12.5, 'Ibu rasa, ibu gagal.'),
 (13.0, 14.0, 'Ayah datang.'), (14.05, 15.5, 'Dia tak cakap apa-apa.'), (15.55, 17.8, 'Dia cuma peluk ibu.'), (18.4, 20.8, 'Ibu ayah pun, perlukan sokongan.'),
 (21.3, 23.2, 'Satu, ambil giliran.'), (23.3, 26.1, 'Ibu ayah pun, perlu berehat.'), (26.8, 30.3, 'Dua, masuk kumpulan sokongan ibu bapa.'), (31.0, 32.35, 'Tiga, minta tolong.'), (32.4, 36.4, 'Pada keluarga, cikgu, atau kaunselor.'),
 (38.1, 41.2, 'Pagi itu, Adam hulurkan sekeping kad.'), (44.2, 45.95, 'Anda tidak gagal.'), (46.0, 50, 'Anda cuma penat.')]
U, K, P, H = '#5A2A6B', '#FFC02E', '#FFFFFF', '#2A1B3D'
TAJUK = [(0, 5.2, 'DUNIA ADAM  •  EPISOD 6', 50, 80, P, U, 7, 40), (21.2, 26.2, '1. Ambil giliran', 80, 120, K, H, 11, 40), (26.6, 30.4, '2. Kumpulan sokongan', 80, 120, K, H, 11, 40), (30.8, 37.4, '3. Minta tolong', 80, 120, K, H, 11, 40),
 (33.0, 37.4, 'Talian HEAL 15555', 74, 1590, P, '#1F7F86', 11, 40), (47.4, 60, 'Episod 7: Kelebihan Adam', 108, 230, K, U, 13, 16), (47.4, 60, 'Video ini bukan pengganti nasihat doktor.', 44, 1610, P, H, 6, 60)]
def muzik(g):
    b, s, put, boop, pluck, pad, piano = (g[k] for k in ('bahagian', 'sayu', 'put', 'boop', 'pluck', 'pad', 'piano')); C, G, A, F, E = (g[k] for k in 'CGAFE')
    s(0, 5.4, [C, F], 2.7, .10); s(5.4, 12.6, [A, F, E], 2.4, .13); s(12.6, 18.0, [F, C, G], 1.8, .14, .07)
    b(18.0, 37.6, [C, G, A, F], .49, .12, [0, 2, 1, 3, 2, 3, 1, 2], .05); s(37.6, 48.2, [F, C, G, A, F, G], 1.767, .15, .08); put(48.2, pad(C, 1.8), 0, .1)
    for q, n in enumerate((60, 67, 72, 76)): put(48.2+q*.1, piano(n, 1.8), 0, .13)
    for x in range(5): put(.4+x, boop(1500, 1300, .03), .3*(-1)**x, .07)
    for x in (9.1, 9.7, 10.4, 11.1): put(x, boop(500, 330, .16), .1, .06)      # bateri lemah
    for x in (21.05, 26.45, 30.65): put(x, boop(400, 900), 0, .13); put(x+.08, pluck(84, .8), .2, .06)
    for q in range(4): put(22.0+q*1.1, pluck(72+q*4, .8), .3, .09)
    for x in (32.6, 33.4, 34.1): put(x, boop(400, 900), 0, .11); put(x+.08, pluck(84, .8), .2, .06)
