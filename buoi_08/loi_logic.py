def trung_binh_vuot(ds, nguong=50):
    tong = 0
    dem = 0
    for x in ds:
        if x > nguong:
            tong += x
            dem += 1
    if dem == 0: return None
    return tong / dem


tuan = [38.5, 61.2, 45.0, 72.8, 55.1, 29.4, 48.6]
print(f"{trung_binh_vuot(tuan):.1f}")
print(trung_binh_vuot(tuan, nguong=100))