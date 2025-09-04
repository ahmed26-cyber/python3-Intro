print("MATERI 7B - PYTHON DATA STRUCTURE")
print("==================================")
#set -> { } -> tidak berurutan, berubah, tidak duplikat
game_azka = {"valorant", "dark soul"}
game_evan = {"genshin", "MLBB"}
print("azka games", game_azka)
print("evan games", game_evan)

# .add()-> menambahkan item baru

game_azka.add("elden ring")
game_azka.add("valorant") # tidak akan bertambah

# .remove() -> menghapus item

game_evan.remove("MLBB")

#len() menghitung jumlah item

print("azka ada", len(game_azka), "games", game_azka)
print("evan ada", len(game_evan), "games", game_evan)

# .union()-> menggabung 2 set

game_berdua = game_azka.union(game_evan)
total_game = len(game_berdua)
print("semua game ada ", total_game, "games:", game_berdua)

#intersection () -> mencari item yg kembar
#diferencel ()-> mencari item yg beda

game_kembar = game_azka.intersection(game_evan)
game_beda = game_azka.difference(game_evan)
total_game_kembar = len(game_kembar)
total_game_beda = len(game_beda)
print("game yg kembar", total_game_kembar, "games:", game_kembar)
print("game yg beda", total_game_beda, "games:", game_beda)

koleksi_anime = {
    "re_zero": "subaru",
    "onePice": "usop",
    "waifu": {
        "re_zero": "rem-chan",
        "demon_slayer": "nezuko",
    }
}
print("koleksi anime:", koleksi_anime)
print("MC One pice:", koleksi_anime["onePice"])

#menambah ato mengubah data dict
koleksi_anime["naruto"] = "boruto"
koleksi_anime["onePice"] = "zoro"
koleksi_anime["waifu"]["re_zero"] = "rem kanan"
print("koleksi anime sekarang", koleksi_anime)
