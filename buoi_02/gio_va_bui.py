pm25 = float(input("Nhập nồng độ PM2.5 (µg/m³):  "))
wind_speed = float(input("Nhập tốc độ gió (m/s):  "))

if pm25 > 35.4 and wind_speed < 2:
    print("Bụi khó tan, nên đeo khẩu trang")
elif pm25 > 35.4 and wind_speed >= 2:
    print("Bụi cao nhưng gió giúp tan bớt")
else:
    print("Không khí ổn")