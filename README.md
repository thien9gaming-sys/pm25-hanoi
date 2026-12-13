# Dự báo PM2.5 Hà Nội

Dự án nghiên cứu của Nguyễn Lân Thiện: dự đoán nồng độ bụi mịn PM2.5 ở Hà Nội từ dữ liệu thời tiết.

## Hiện có gì

- `data/mau/` — dữ liệu mẫu (mô phỏng, không phải số đo thật)
- `src/pm25_tienich.py` — các hàm dùng chung (trung bình, mức AQI, đọc số an toàn)
- `src/bao_cao.py` — đọc file CSV và in tóm tắt theo quận
- `src/lay_thoi_tiet.py` — lấy dữ liệu thời tiết 7 ngày từ Open-Meteo và ghi ra `data/thoi_tiet_7ngay.csv`

## Cách chạy

```
py -V:3.14 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src/bao_cao.py
python src/lay_thoi_tiet.py
```

## Tác giả

<Nguyễn Lân Thiện> — bắt đầu tháng 11/2026.
