""" chứa mọi tiện ích dùng cho dự án PM2.5 """

NGUONG_VN = 50

def trung_binh(ds):
    """trả về trung bình của ds(list)"""
    if len(ds) == 0: return None
    return sum(ds)/len(ds)

def muc_aqi(pm25):
    """Trả về mức chất lượng không khí (chuỗi) ứng với nồng độ PM2.5."""
    if pm25 < 0:
        return "Không hợp lệ"
    elif pm25 <= 9.0:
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

def dem_vuot(ds, nguong=NGUONG_VN):
    """Đếm số ngày vượt ngưỡng""" 
    so_ngay_vuot = 0
    for i in ds:
        if i > nguong:
            so_ngay_vuot += 1
    return so_ngay_vuot

def doc_pm25(chuoi):
    """ đọc PM2.5 an toàn,lỗi -> None"""
    try:
        gia_tri = float(chuoi)
    except(ValueError, TypeError):
        return None
    if gia_tri < 0: return None
    return gia_tri

def tom_tat(ds, nguong=NGUONG_VN):
    """ Tóm tắt dữ liệu của ds trả về trung bình,mức,cao nhất và số ngày vượt ở dạng dict"""
    if ds == []: return
    return{
        "trung_binh" : round(trung_binh(ds), 1),
        "muc" : muc_aqi(trung_binh(ds)),
        "cao_nhat": max(ds),
        "so_ngay_vuot": dem_vuot(ds, nguong)
    }

if __name__ == "__main__":
    tuan = [38.5, 61.2, 45.0, 72.8, 55.1, 29.4, 48.6]
    print("Tự kiểm tra pm25_tienich:")
    print(round(trung_binh(tuan), 1), muc_aqi(62), dem_vuot(tuan), doc_pm25("N/A"), trung_binh([]))
    print(tom_tat(tuan))

 
