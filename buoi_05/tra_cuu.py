# quan_pm25.py - số đo PM2.5 theo quận, tìm quận ô nhiễm nhất
def trung_binh(ds):
    """Trả về trung bình cộng của list số ds."""
    return sum(ds) / len(ds)


def tom_tat(ds, nguong=50):
    """Trả về dict gồm trung bình, cao nhất, số ngày vượt nguong của list ds."""
    so_ngay_vuot = 0
    for x in ds:
        if x > nguong:
            so_ngay_vuot += 1
    return {
        "trung_binh": trung_binh(ds),
        "cao_nhat": max(ds),
        "so_ngay_vuot": so_ngay_vuot,
    }


du_lieu = {
    "Hoàn Kiếm": [38.5, 61.2, 45.0, 72.8, 55.1, 29.4, 48.6],
    "Cầu Giấy": [42.0, 66.5, 50.2, 80.1, 58.3, 33.0, 52.4],
    "Long Biên": [35.2, 48.9, 40.1, 60.7, 47.5, 25.8, 41.3],
    "Tây Hồ": [30.4, 52.8, 39.6, 65.0, 49.9, 22.1, 40.2],
}

quan_xau_nhat = ""
tb_xau_nhat = 0
for quan, ds in du_lieu.items():
    tt = tom_tat(ds)
    print(f"{quan}: TB {tt['trung_binh']:.1f}, cao nhất {tt['cao_nhat']}, vượt chuẩn {tt['so_ngay_vuot']} ngày")
    if tt["trung_binh"] > tb_xau_nhat:
        tb_xau_nhat = tt["trung_binh"]
        quan_xau_nhat = quan

ten_tra_cuu = input("Nhập tên quận cần tra cứu: ")
quan_tra_cuu = du_lieu.get(ten_tra_cuu)
if not quan_tra_cuu:
    print(f"Không tìm thấy dữ liệu cho quận {ten_tra_cuu}.")
else:
    tt = tom_tat(quan_tra_cuu)
    print(f"{ten_tra_cuu}: TB {tt['trung_binh']:.1f}, cao nhất {tt['cao_nhat']}, vượt chuẩn {tt['so_ngay_vuot']} ngày")
