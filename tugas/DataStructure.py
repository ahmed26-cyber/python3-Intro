#tantang 3
kitab_pelajaran = ['kitab tajwid', 'kitab fiqih', 'kitab tauhid']

print("Nama-Nama Buku Pelajaran: ")
for nama_kitab  in kitab_pelajaran:
    print(f"- {nama_kitab}")

print("\n")

#tantang 4

print("Biodata Santriwati")
biodata = {
    'nama': 'fatimah',
    'kelas': 'X-A',
    'hafalan_juz': 5
    }

for key, isi in  biodata.items():
    print(f"{key} -> {isi}")