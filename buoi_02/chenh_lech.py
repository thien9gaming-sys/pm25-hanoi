hom_qua = float(input("Nhập giá trị PM2.5 hôm qua: "))
hom_nay = float(input("Nhập giá trị PM2.5 hôm nay: "))
chenh_lech = abs(hom_nay - hom_qua)
if chenh_lech > 0:
    print(f"PM2.5 hôm nay cao hơn hôm qua: {chenh_lech:.1f}")
    print("Tăng")
elif chenh_lech < 0:
    print(f"PM2.5 hôm nay thấp hơn hôm qua: {chenh_lech:.1f}")
    print("Giảm")
else:
    print("PM2.5 hôm nay bằng hôm qua")
    print("Không thay đổi")