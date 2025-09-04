def hitung_uang(uang_list):
    return list(map(lambda uang:uang + 5000, uang_list))

    return uang_tambahan

def filter_boros(uang_list):
    uang_boros = list(filter(lambda uang_gede: uang_gede >= 50000, uang_list))

    return uang_boros