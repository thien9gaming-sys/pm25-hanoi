thang11 = [45.2, 58.7, 66.1, 39.8, 41.0, 77.3, 82.5, 60.4, 35.0, 48.9]
ngay_sach_nhat = thang11[0]
ngay = 0
tong = 0
for i in range(0, len(thang11)):
    if thang11[i] < ngay_sach_nhat:
        ngay_sach_nhat = thang11[i]
        ngay = i + 1
    tong += thang11[i]
trung_binh = tong / len(thang11)
print(f"Ngày sạch nhất trong tháng 11 là ngày {ngay} với nồng độ PM2.5 là {ngay_sach_nhat:.1f} µg/m³")
print(f"Nồng độ PM2.5 trung bình trong tháng 11 là {trung_binh:.1f} µg/m³")
    