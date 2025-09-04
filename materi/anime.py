print("------open & ekstrak CSV")
anime_file_path = rC:\Users\HP\Desktop\python\koreksi_module\anime.csv
data_anime = [] # list kosong
with open(anime_file_path,  "r") as file anime:
    # baca dngn fungsi reader() dari module csv
    baca_file_anime = csv. reader(file_anime)
    # ekstrak tiap barisdengan for loop ke list


print('>>proses baca & ekstrak selesai')
print(f"data anime dari csv: {data_anime}")
# ubah data per baris index
for item in data_anime:
    if item[1] == "wildan":
        print("item wildan ditemukan, ubah datanya")
        item[2] = "Demon slayer"
        item[3] = 9.5
    else:
        print("skip item, bukan data wildan")
    # hapus data per baris

print("----------UPDATE CSV-----------")
# mode 'w' (write) -> ubah seluruh baris csv
with open(anime_file_path, 'w', newLine='') as file_anime:
    # gunakan writer() dari module csv
    write_anime = csv.writer(file_anime)
    # fungsi writrow() tdk sama dgn writerows()
    #writerow() -> 1 baris
    #writerows() -> seluruh baris
    write_anime.writerows(data_anime)
    print(✅anime terbaru berahasil di ubah)