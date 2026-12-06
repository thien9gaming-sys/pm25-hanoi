# Dự báo PM2.5 Hà Nội

Dự án nghiên cứu của <tên bạn>, học sinh lớp 9: dự đoán nồng độ bụi mịn PM2.5 ở Hà Nội từ dữ liệu thời tiết.

## Hiện có gì

- `buoi_01/` … `buoi_14/` — bài tập Python theo từng buổi (Chặng 1)
- `src/pm25_tienich.py` — các hàm dùng chung (trung bình, mức AQI, đọc số an toàn)
- `src/bao_cao.py` — đọc file CSV và in tóm tắt theo quận

## Cách chạy

```
py -V:3.14 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src/bao_cao.py
```

## Tác giả

<Nguyễn Lân Thiện> — bắt đầu tháng 11/2026.
