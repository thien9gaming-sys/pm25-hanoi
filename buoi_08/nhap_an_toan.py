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

def xet_pm25(chuoi):
    try:
        pm25 = float(chuoi)
    except(ValueError,TypeError):
        print("Không phải số, nhập lại")
        return None
    if pm25 < 0:
        print("PM25 không thể âm")
        return None
    return pm25

def hoi_pm25():

    while True:
        chuoi = input("Nhap pm2.5: ")
        pm25 = xet_pm25(chuoi)
        if pm25 is not None:
            return pm25 

print(muc_aqi(hoi_pm25()))