pm25_tuan = []
pm25 = float(input("Nhập giá trị PM2.5: "))
ngay = 0
while pm25 != -1:
    pm25_tuan.append(pm25)
    pm25 = float(input("Nhập giá trị PM2.5: "))
    ngay += 1
print("Trung bình PM2.5 trong tuần là: ", sum(pm25_tuan)/ngay)
print("Số ngày đo: ", ngay)