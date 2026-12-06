# Dữ liệu mẫu PM2.5 Hà Nội 2025 (dùng cho Chặng 2)

> **Đây là dữ liệu MẪU do máy tạo ra (mô phỏng), không phải số đo thật.**
> Hình dạng giống thật (mùa đông bẩn, mùa hè sạch, gió mạnh thì bụi ít, tối bẩn hơn chiều), nhưng từng con số là giả.
> **Không** đưa con số nào từ đây vào báo cáo hay bài thi KHKT. Chặng 3 sẽ dùng dữ liệu thật.

Tạo bằng NumPy, `np.random.default_rng(2025)`, để mọi người chạy ra cùng một kết quả như trong bài học và đáp án.

## `pm25_2025_ngay.csv` · 365 dòng, mỗi dòng một ngày

| Cột | Ý nghĩa | Đơn vị | Khoảng giá trị |
|---|---|---|---|
| `ngay` | Ngày, dạng `YYYY-MM-DD` | | 2025-01-01 → 2025-12-31 |
| `pm25` | PM2.5 trung bình ngày (= trung bình 24 cột giờ của file dưới) | µg/m³ | 6,1 → 212,0 |
| `gio` | Tốc độ gió trung bình ngày | m/s | 0,4 → 7,5 |
| `nhiet_do` | Nhiệt độ trung bình ngày | °C | 14,0 → 35,2 |
| `do_am` | Độ ẩm trung bình ngày | % | 58 → 98 |
| `mua` | Lượng mưa trong ngày (0 = không mưa) | mm | 0 → 33,9 |

Đọc bằng NumPy (notebook trong `luyen-tap/buoi_XX/`, nên phải lên 2 cấp `../../`):

```python
pm = np.loadtxt("../../data/mau/pm25_2025_ngay.csv", delimiter=",", skiprows=1, usecols=1)
```

Cột số: `ngay` 0, `pm25` 1, `gio` 2, `nhiet_do` 3, `do_am` 4, `mua` 5. Cột `ngay` đọc bằng `dtype=str`.

## `pm25_2025_gio.csv` · 365 dòng × 25 cột

Cột `ngay`, rồi `h00` … `h23`: PM2.5 trung bình từng giờ (µg/m³). Đọc thành bảng `(365, 24)`:

```python
A = np.loadtxt("../../data/mau/pm25_2025_gio.csv", delimiter=",", skiprows=1, usecols=range(1, 25))
```

## Vài con số để tự kiểm tra

| | |
|---|---|
| Trung bình / trung vị PM2.5 | 50,1 / 43,1 µg/m³ |
| Độ lệch chuẩn (chia n / chia n − 1) | 32,6946 / 32,7394 |
| Ngày > 50 (QCVN) / ngày > 15 (WHO) | 144 / 343 |
| r(gió, PM2.5) | −0,4771 |

Ngưỡng dùng trong bài: QCVN 05:2023/BTNMT trung bình 24 giờ 50 µg/m³; khuyến nghị WHO 2021 trung bình 24 giờ 15 µg/m³.

## File nhỏ của Chặng 1

- `pm25_mau.csv`: vài ngày PM2.5 theo quận (chép từ Buổi 7).
- `pm25_hong.csv`: file cố ý có dòng hỏng, để tập đọc an toàn (chép từ Buổi 8). `src/bao_cao.py` đọc file này.
