import csv
from pathlib import Path

thu_muc = Path(__file__).parent   # folder chứa file .py này
file_doc = thu_muc / "pm25_mau.csv"
file_ra = thu_muc / "vuot_chuan.csv"

with open(file_doc, encoding="utf-8") as f:
    doc = csv.DictReader(f)
    vuot_khong = 0
    with open(file_ra, "w", encoding="utf-8", newline="") as u:
        ghi = csv.writer(u)
        ghi.writerow(["ngay", "quan", "pm25"])
        for dong in doc:
            quan = dong["quan"]
            ngay = dong["ngay"]
            pm25 = float(dong["pm25"])
            if pm25 > 50:
                ghi.writerow([ngay, quan, pm25])
                vuot_khong += 1

print(vuot_khong)