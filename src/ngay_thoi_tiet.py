""" class NgayThoiTiet: dữ liệu thời tiết của một ngày """


class NgayThoiTiet:
    """Thời tiết một ngày: ngày, nhiệt cao/thấp (°C), lượng mưa (mm), gió (m/s)."""

    def __init__(self, ngay, nhiet_cao, nhiet_thap, mua, gio):
        """Lưu ngày (chuỗi YYYY-MM-DD), nhiệt cao, nhiệt thấp, lượng mưa, tốc độ gió."""
        self.ngay = ngay
        self.nhiet_cao = nhiet_cao
        self.nhiet_thap = nhiet_thap
        self.mua = mua
        self.gio = gio

    def bien_do_nhiet(self):
        """Trả về biên độ nhiệt (nhiệt cao - nhiệt thấp), làm tròn 1 chữ số."""
        return round(self.nhiet_cao - self.nhiet_thap ,1)

    def co_mua(self):
        """Trả về True nếu lượng mưa > 0, ngược lại False."""
        if self.mua > 0: return True
        return False

    def dong_csv(self):
        """Trả về một dòng CSV (list): ngày, nhiệt cao, nhiệt thấp, mưa, gió, biên độ nhiệt."""
        return [self.ngay, self.nhiet_cao, self.nhiet_thap, self.mua, self.gio, self.bien_do_nhiet()]

if __name__ == "__main__" :
    test = NgayThoiTiet("2026-11-20", 27.1, 19.8, 0.0, 3.4)
    print(f"{test.ngay} {test.bien_do_nhiet()} {test.co_mua()} {test.dong_csv()}")

