print("materi 8 - function dasar")
priint("========================")
#struktur fungsi dasar parameter
def hallo_dunia():
    print("hello world")
    print("halo dunia")
 
#cara akses function, sertakan nama dan () -nya
hallo_dunia()

#fungsi dengan prameter (variable di fungsi)
def sapa_sapa_gan(nama):
    print("hallo", nama, "selamat gweh di HSI")
def rumus_luas_segitiga(alas * tinggi):
    print("atas", alas)
    print("tinggi", tinggi)
    rumusan = 1/2 * (alas * tinggi)
    print("hasil", rumusan)

    sapa_sapa_gan("Ujang")
    sapa_sapa_gan("Asep")
    #klo manual begini
    print("halo ujang gweh di HSI")
    print("hallo asep selamat kerja di HSI")
    rumus_luas_segi_tiga(10, 30)
    rumus_luas_segi_tiga(50, 100)
    