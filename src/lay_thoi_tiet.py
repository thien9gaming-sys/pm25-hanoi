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

print(lay_du_lieu()["daily"]["time"])