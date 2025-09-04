print("MATERI 9 - PYTHON 3 FUNCTION")
print("=============================")
#fungsi biasa dengan 'def' jika lebih dari 1 baris
def hello_world(name):
    print("hallo", name)
    print("apa kabar?")

hello_world("Ali")
hello_world("Azka")
hello_world("Haris")
print("-------->LAMBDA<--------")
#FUNGSI ANONIM DENGAN 'LAMBDA' JIKA 1 BARIS SAJA
greating = lambda name: print(f"hello, {name} selamat datang")
greating("azmi")
greating("zaky")
greating("karim")

nilai_string = "1000"
nilai_integer = int(nilai_string)
kalikan_dua_salah











#map() untuk mentransformarsi data
#nilai_mentah = map(lambda nilai: round(nilai), nilai_mentah)
#nilai_dibulatkan = map(lambda nilai: nilai * 100, nilai_mentah)
#ist_nilai_kali_seratus = list(nilai_kali_seratus)
#print(f"nilai mentahan: {nilai_mentah}")
#print(f"nilai x 100: {list_nilai_kali_seratus}")

#filter() menyaring data
transaksi = [5000, 18000, 13000, 10000, 125000]
transaksi_besar = filter(lambda angka: angka >= 25000,  transaksi)
print("data transaksi:", transaksi)
print("transaksi diatas 25rb:", list_transaksi_besar)
