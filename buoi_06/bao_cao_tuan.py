# Báo cáo không khí một tuần cho 5 quận Hà Nội: mỗi quận một dòng, quận và ngày tệ nhất / tốt nhất.


def trung_binh(ds):
    """Trả về trung bình cộng các số trong list ds."""
    return sum(ds) / len(ds)


def cao_nhat(ds):
    """Trả về số lớn nhất trong list ds."""
    return max(ds)


def muc_aqi(pm25):
    """Trả về mức chất lượng không khí (chuỗi) ứng với nồng độ PM2.5."""
    if pm25 <= 9.0:
        return "Tốt"
    elif pm25 <= 35.4:
        return "Trung bình"
    elif pm25 <= 55.4:
        return "Kém"
    elif pm25 <= 125.4:
        return "Xấu"
    elif pm25 <= 225.4:
        return "Rất xấu"
    else:
        return "Nguy hại"


def dem_vuot(ds, nguong=50):
    """Đếm số ngày trong ds có PM2.5 lớn hơn nguong (mặc định 50)."""
    so_ngay_vuot = 0
    for pm25 in ds:
        if pm25 > nguong:
            so_ngay_vuot += 1
    return so_ngay_vuot


def tom_tat(ds):
    """Trả về dict tóm tắt một tuần: trung bình, mức AQI, cao nhất, số ngày vượt chuẩn."""
    tb = trung_binh(ds)
    return {
        "trung_binh": tb,
        "muc": muc_aqi(tb),
        "cao_nhat": cao_nhat(ds),
        "so_ngay_vuot": dem_vuot(ds),
    }


ngay = ["Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7", "Chủ nhật"]
du_lieu = {
    "Hoàn Kiếm": [38.5, 61.2, 45.0, 72.8, 55.1, 29.4, 48.6],
    "Cầu Giấy": [42.0, 66.5, 50.2, 80.1, 58.3, 33.0, 52.4],
    "Long Biên": [35.2, 48.9, 40.1, 60.7, 47.5, 25.8, 41.3],
    "Tây Hồ": [30.4, 52.8, 39.6, 65.0, 49.9, 22.1, 40.2],
    "Hà Đông": [47.3, 70.2, 55.8, 88.4, 63.1, 36.7, 57.9],
}

# Bước 3 + 4: mỗi quận một dòng, đồng thời tìm quận tệ nhất / tốt nhất.
# Khởi tạo bằng quận đầu tiên (mẫu Buổi 3 mục 2.5), không đoán số 0 hay 1000.
ten_quan_dau = list(du_lieu.keys())[0]
ten_quan_te_nhat = ten_quan_dau
ten_quan_tot_nhat = ten_quan_dau
tb_te_nhat = trung_binh(du_lieu[ten_quan_dau])
tb_tot_nhat = tb_te_nhat

for quan, ds in du_lieu.items():
    tt = tom_tat(ds)
    print(f"{quan}: TB {tt['trung_binh']:.1f} ({tt['muc']}), "
          f"cao nhất {tt['cao_nhat']}, "
          f"vượt chuẩn {tt['so_ngay_vuot']}/{len(ds)} ngày")
    if tt["trung_binh"] > tb_te_nhat:
        tb_te_nhat = tt["trung_binh"]
        ten_quan_te_nhat = quan
    if tt["trung_binh"] < tb_tot_nhat:
        tb_tot_nhat = tt["trung_binh"]
        ten_quan_tot_nhat = quan

print(f"Quận tệ nhất: {ten_quan_te_nhat} (TB {tb_te_nhat:.1f})")
print(f"Quận tốt nhất: {ten_quan_tot_nhat} (TB {tb_tot_nhat:.1f})")

# Bước 5: trung bình 5 quận theo từng ngày, rồi tìm ngày tệ nhất / tốt nhất.
tb_ngay = []
for i in range(len(ngay)):
    trong_ngay = []
    for ds in du_lieu.values():
        trong_ngay.append(ds[i])
    tb_ngay.append(trung_binh(trong_ngay))

tb_ngay_te_nhat = max(tb_ngay)
tb_ngay_tot_nhat = min(tb_ngay)
ten_ngay_te_nhat = ngay[tb_ngay.index(tb_ngay_te_nhat)]
ten_ngay_tot_nhat = ngay[tb_ngay.index(tb_ngay_tot_nhat)]

print(f"Ngày tệ nhất: {ten_ngay_te_nhat} (TB {tb_ngay_te_nhat:.1f})")
print(f"Ngày tốt nhất: {ten_ngay_tot_nhat} (TB {tb_ngay_tot_nhat:.1f})")
