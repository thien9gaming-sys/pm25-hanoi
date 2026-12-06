
from pathlib import Path

thu_muc = Path(__file__).parent   # folder chứa file .py này
file_doc = thu_muc / "pm25_mau.csv"

with open(file_doc, encoding="utf-8") as f:
    dem = 0
    for dong in f:
        dem += 1
        
        if 2 <= dem <=4:
            ngay, quan, pm25 = dong.strip().split(",")
            print(f"{ngay} | {quan} | {pm25}")
print(f"{dem} dòng (1 header + 14 dữ liệu)")

