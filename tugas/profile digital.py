print("===== PROFIL DIGITAL======")
nama = input("nama:")
umur = int(input("umur:"))
kelas = int(input("kelas:"))
cita2 = input("cita cita:")
hobi = input("hobi:")
waktu_belajar = input("lebih enak belajar malem ato pagi")

print("=====TYPE DIGITAL=====")
print("1.wibu")
print("2.gamer")
print("3.k-popers")
print("4.anak nongki")
print("5.anak konten")

tipe = int(input("apa type u?"))
if tipe == 1:
    print("siapa nama waifu u?")
elif tipe == 2:
    print("apa game favo u?")    
elif tipe == 3:
    print("siapa bias u?")    
elif tipe == 4:
    print("plaform favo u apa? youtube?tiktok?")
elif tipe == 5:
    print("nongkrong paling seru dimana?")
else:
    print("pilihan tidak vailid, silahkan isi angka 1-5")

print("\n===== PROFIL DIGITAL KAMU =====")
print(f"nama: {nama}")
print(f"umur: {umur} tahun")
print(f"kelas: {kelas}")
print(f"hobi: {hobi}")
print(f"belajar paling enak malem ato pagi: {waktu_belajar}")
print(f"tahun lahir: {tahun_lahir}")

print("\n===== TIPE DIGITAL=====")
print(f"tipe: {tipe}")
print(f"{'waifu' if gaya == 1 else 'game favo' if gaya  == 2 else 'artis' if gaya == 3 else 'tempat favorit' if gaya == 4 else 'tempat nongkrong'}: {tambahan}")
print(f"pendapat: {pendapat}")

print("====CHEK BERCANDA====")
print(f"teman sebelah bau? {teman_bau}")
print(f"{reaksi}")

print("===================")