import csv
from pathlib import Path

thu_muc = Path(__file__).parent   # folder chứa file .py này
file_vao = thu_muc / "pm25_mau.csv"
file_ra = thu_muc / "tom_tat.csv"
lich_su = thu_muc / "lich_su.txt"

du_lieu = {}
with open(file_vao, encoding="utf-8") as f:
    doc = csv.DictReader(f)
    for dong in doc:
        quan = dong["quan"]
        pm25 = float(dong["pm25"])
        if quan not in du_lieu:
            du_lieu[quan] = []
        du_lieu[quan].append(pm25)

print(f"Đã đọc {len(du_lieu)} quận")

with open(file_ra, "w", encoding="utf-8", newline="") as f:
    ghi = csv.writer(f)
    ghi.writerow(["quan", "so_ngay", "trung_binh", "cao_nhat"])
    for quan, ds in du_lieu.items():
        tb = sum(ds)/len(ds)
        ghi.writerow([quan, len(ds), round(tb, 1), max(ds)])
        print(f"{quan}: {len(ds)} ngày, TB {tb:.1f}, cao nhất {max(ds)}")

with open(lich_su, "a", encoding="utf-8") as f:
    f.write(f"Da doc {len(du_lieu)} quan\n")

print(f"Đã ghi {file_ra}")