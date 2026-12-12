''' module chưa class tạo Trạm '''
from pm25_tienich import NGUONG_VN, muc_aqi

class Tram:
    """Một trạm đo PM2.5: tên, quận và danh sách số đo của trạm."""
    def __init__(self, ten, quan):
        """Tạo trạm mới với tên, quận và list số đo rỗng."""
        self.ten = ten
        self.quan = quan
        self.so_do = []

    def them_so_do(self, pm25):
        """Thêm một số đo PM2.5; số âm thì bỏ và trả False, còn lại trả True."""
        if pm25 < 0:
            return False
        else:
            self.so_do.append(pm25)
            return True

    def trung_binh(self):
        """Trả về trung bình các số đo; chưa có số đo thì trả None."""
        if len(self.so_do) == 0:
            return None
        return sum(self.so_do)/len(self.so_do)

    def so_ngay_vuot(self, nguong=NGUONG_VN):
        """Đếm số đo lớn hơn nguong (mặc định 50)."""
        ngay_vuot = 0
        for i in range(len(self.so_do)):
            if self.so_do[i] > nguong:
                ngay_vuot += 1

        return ngay_vuot

    def cao_nhat(self):
        """Trả về số đo lớn nhất; chưa có số đo thì trả None."""
        if len(self.so_do) == 0: return None
        return max(self.so_do)

    def muc(self):
        """Trả về mức AQI theo trung bình các số đo; chưa có số đo thì trả None."""
        if self.trung_binh is None: return None
        return muc_aqi(self.trung_binh)

    def tom_tat(self):
        """Trả về chuỗi tóm tắt trạm: số số đo, TB và số ngày vượt 50."""
        tb = self.trung_binh()
        ngay_vuot = self.so_ngay_vuot()
        muc_pm25 = self.muc()
        if tb is None:
            return f'{self.ten} ({self.quan}): chưa có số đo'
        return f"{self.ten} ({self.quan}): {len(self.so_do)} số đo, TB {tb:.1f} ({muc_aqi}), vượt 50: {ngay_vuot}"

if __name__ == "__main__":
    tram_a = Tram("Trạm A", "Hoàn Kiếm")
    tram_b = Tram("Trạm B", "Cầu Giấy")
    tram_c = Tram("Trạm C", "Long Biên")
    du_lieu = {
        "Hoan Kiem": [38.5, 61.2, 45.0, 72.8, 55.1, 29.4, 48.6],
        "Cau Giay": [42.0, 66.5, -999, 80.1]
    }
    for i in du_lieu["Hoan Kiem"]:
        if tram_a.them_so_do(i):
            continue
        print(f'{tram_a.ten}: bỏ số đo {i}')
    for i in du_lieu["Cau Giay"]:
        if tram_b.them_so_do(i):
            continue
        print(f'{tram_b.ten}: bỏ số đo {i}')
    print(tram_a.tom_tat())
    print(tram_b.tom_tat())
    print(tram_c.tom_tat())
    print(f'{tram_a.cao_nhat()} {tram_b.cao_nhat()} {tram_c.cao_nhat()}')
      
    


