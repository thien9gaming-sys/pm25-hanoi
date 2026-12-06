""" báo cáo kêts quả tổng hợp dữ liệu PM2.5 lấy từ file pm25_hong.csv """

import csv
from pathlib import Path

from pm25_tienich import doc_pm25, tom_tat, NGUONG_VN


thu_muc = Path(__file__).parent 
file_vao = thu_muc.parent / "data/mau/pm25_hong.csv"

du_lieu = {}
with open(file_vao, encoding="utf-8") as f:
    doc = csv.DictReader(f)
    for dong in doc:
        pm25 = doc_pm25(dong["pm25"])
        if pm25 is None: continue
        quan = dong["quan"]
        if quan not in du_lieu:
            du_lieu[quan] = []
        du_lieu[quan].append(pm25)

for quan, ds in du_lieu.items():
    tt = tom_tat(ds)
    print(f"{quan}: TB {tt["trung_binh"]} ({tt["muc"]}), vượt {NGUONG_VN}: {tt["so_ngay_vuot"]} ngày")
