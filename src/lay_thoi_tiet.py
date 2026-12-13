import csv
import requests
from ngay_thoi_tiet import NgayThoiTiet
from pm25_tienich import trung_binh
from pathlib import Path

thu_muc = Path(__file__).parent 
URL = "https://api.open-meteo.com/v1/forecast"
FILE_RA = thu_muc.parent / "data/thoi_tiet_7ngay.csv"
SO_NGAY = 7

tham_so = {
    "latitude": 21.03,
    "longitude": 105.85,
    "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max",
    "wind_speed_unit": "ms",
    "timezone": "Asia/Ho_Chi_Minh",
    "past_days": SO_NGAY,
    "forecast_days": 1,
}

def lay_du_lieu():
    try:
        phan_hoi = requests.get(URL, params=tham_so, timeout=10)
        phan_hoi.raise_for_status()
    except requests.exceptions.RequestException as loi:
        print("khong lay duoc du lieu: ", loi)
        return None
    else:
        return phan_hoi.json()


def tao_danh_sach(du_lieu):
    danh_sach = []
    if du_lieu is None: return None
    daily = du_lieu['daily']
    for i in range(SO_NGAY):
        time = daily['time'][i]
        nhiet_do_cao = daily['temperature_2m_max'][i]
        nhiet_do_thap = daily['temperature_2m_min'][i]
        mua = daily['precipitation_sum'][i]
        gio = daily['wind_speed_10m_max'][i]
        if None in (nhiet_do_cao, nhiet_do_thap, mua, gio):
            print(f"Bỏ ngày thiếu số liệu: {time}")
            continue
        ngay = NgayThoiTiet(time, nhiet_do_cao, nhiet_do_thap, mua, gio)
        danh_sach.append(ngay)
    return danh_sach

def ghi_csv(danh_sach, duong_dan):
    with open(duong_dan, "w", encoding="utf-8", newline="") as f:
        ghi = csv.writer(f)
        ghi.writerow(['ngay', 'nhiet_cao_c', 'nhiet_thap_c', 'mua_mm', 'gio_max_ms', 'bien_do_c'])
        for dong in danh_sach:
            ghi.writerow(dong.dong_csv())

if __name__ == "__main__":
    du_lieu = lay_du_lieu()
    if du_lieu is not None:
        danh_sach = tao_danh_sach(du_lieu)
        ghi_csv(danh_sach, FILE_RA)
        so_ngay_mua = 0
        nhiet_cao = []
        for ngay in danh_sach:
            if ngay.co_mua(): so_ngay_mua += 1
            nhiet_cao.append(ngay.nhiet_cao)
        print(f"Đã ghi {len(danh_sach)} ngày vào {FILE_RA}")
        print(f"Số ngày có mưa: {so_ngay_mua}")
        print(f"Nhiệt độ cao trung bình: {trung_binh(nhiet_cao)}")
