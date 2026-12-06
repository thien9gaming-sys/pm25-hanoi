import csv
from pathlib import Path

thu_muc = Path(__file__).parent 
file_vao = thu_muc / "pm25_hong.csv"

def doc_pm25(chuoi):
    try:
        gia_tri = float(chuoi)
    except(ValueError, TypeError):
        return None
    if gia_tri < 0: return None
    return gia_tri

du_lieu = {}
so_dong = 1
bo_qua = 0
with  open(file_vao, encoding="utf-8") as f:
    doc = csv.DictReader(f)
    for dong in doc:
        so_dong += 1
        
        pm25 = doc_pm25(dong["pm25"])
        if pm25 is None: 
            print(f"Bỏ dòng {so_dong},pm25: '{dong['pm25']}'")
            bo_qua += 1
            continue

        quan = dong["quan"]
        if quan not in du_lieu:
            du_lieu[quan] = []
        du_lieu[quan].append(pm25)

print(f"Đã bỏ {bo_qua} dòng hỏng")
for quan, ds in du_lieu.items():
    print(f"{quan}: {len(ds)} số đo hợp lệ, TB: {sum(ds)/len(ds):.1f}")