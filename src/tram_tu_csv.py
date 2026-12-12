import csv
from tram import Tram
from pathlib import Path

thu_muc = Path(__file__).parent 
file_vao = thu_muc.parent / "data/mau/pm25_mau.csv"

cac_tram = {}

with open(file_vao, encoding="utf-8") as f:
    doc = csv.DictReader(f)
    for dong in doc:
        quan = dong["quan"]
        if quan not in cac_tram:
            cac_tram[quan] = Tram(f"Trạm {quan}", quan)
        cac_tram[quan].them_so_do(float(dong["pm25"]))

for quan, ds in cac_tram.items():
    print(cac_tram[quan].tom_tat())