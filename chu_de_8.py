# ==============================
#   BÀI TOÁN BA LÔ 0-1 - NHÁNH CẬN  
# ==============================

# Lớp Đồ Vật
class DoVat:
    def __init__(self, giatri, trongluong):
        self.giatri = giatri
        self.trongluong = trongluong
        self.tile = giatri / trongluong  # tỉ lệ giá trị / trọng lượng

# Lớp Nút trong cây tìm kiếm
class Nut:
    def __init__(self, muc, loi_nhuan, tong_trong_luong):
        self.muc = muc                   # cấp hiện tại (vật thứ mấy)
        self.loi_nhuan = loi_nhuan       # tổng giá trị hiện tại
        self.tong_trong_luong = tong_trong_luong  # tổng trọng lượng hiện tại
        self.cantren = 0                 # cận trên ước lượng tối đa có thể đạt được

# Hàm tính cận trên (bound)
def tinh_can_tren(nut, so_vat, suc_chua, ds_vat):
    # Nếu vượt quá sức chứa thì cận trên = 0 (không thể thêm gì được nữa)
    if nut.tong_trong_luong >= suc_chua:
        return 0

    can = nut.loi_nhuan
    j = nut.muc + 1
    tong = nut.tong_trong_luong

    # Thêm các vật còn lại nếu vẫn còn chỗ
    while j < so_vat and tong + ds_vat[j].trongluong <= suc_chua:
        tong += ds_vat[j].trongluong
        can += ds_vat[j].giatri
        j += 1

    # Nếu còn chỗ nhưng vật tiếp theo quá nặng → lấy một phần giá trị của vật đó
    if j < so_vat:
        can += (suc_chua - tong) * ds_vat[j].tile

    return can

# Thuật toán nhánh cận
def balo_nhanh_can(ds_giatri, ds_trongluong, suc_chua):
    n = len(ds_giatri)
    ds_vat = [DoVat(ds_giatri[i], ds_trongluong[i]) for i in range(n)]

    # Sắp xếp theo tỉ lệ giá trị/trọng lượng giảm dần
    ds_vat.sort(key=lambda x: x.tile, reverse=True)

    from queue import Queue
    hangdoi = Queue()

    # Nút gốc (chưa chọn vật nào)
    nut_goc = Nut(-1, 0, 0)
    hangdoi.put(nut_goc)

    loi_nhuan_toi_uu = 0

    # Duyệt cây
    while not hangdoi.empty():
        nut = hangdoi.get()

        # Nếu đã duyệt hết các vật thì bỏ qua
        if nut.muc == n - 1:
            continue

        # Tạo nút con
        nut_con = Nut(nut.muc + 1, nut.loi_nhuan, nut.tong_trong_luong)

        # --- Nhánh 1: CHỌN vật này ---
        nut_con.tong_trong_luong = nut.tong_trong_luong + ds_vat[nut_con.muc].trongluong
        nut_con.loi_nhuan = nut.loi_nhuan + ds_vat[nut_con.muc].giatri

        # Nếu không vượt quá sức chứa và có lợi nhuận cao hơn → cập nhật
        if nut_con.tong_trong_luong <= suc_chua and nut_con.loi_nhuan > loi_nhuan_toi_uu:
            loi_nhuan_toi_uu = nut_con.loi_nhuan

        # Tính cận trên và xét xem có nên tiếp tục nhánh này hay không
        nut_con.cantren = tinh_can_tren(nut_con, n, suc_chua, ds_vat)
        if nut_con.cantren > loi_nhuan_toi_uu:
            hangdoi.put(Nut(nut_con.muc, nut_con.loi_nhuan, nut_con.tong_trong_luong))

        # --- Nhánh 2: KHÔNG CHỌN vật này ---
        nut_bo = Nut(nut.muc + 1, nut.loi_nhuan, nut.tong_trong_luong)
        nut_bo.cantren = tinh_can_tren(nut_bo, n, suc_chua, ds_vat)
        if nut_bo.cantren > loi_nhuan_toi_uu:
            hangdoi.put(nut_bo)

    return loi_nhuan_toi_uu


# ==============================
#   CHẠY THỬ
# ==============================
if __name__ == "__main__":
    ds_giatri = [60, 100, 120]      # Giá trị từng vật
    ds_trongluong = [10, 20, 30]    # Trọng lượng từng vật
    suc_chua = 50                   # Sức chứa của ba lô

    ket_qua = balo_nhanh_can(ds_giatri, ds_trongluong, suc_chua)
    print(f"Giá trị tối đa có thể mang theo: {ket_qua}")
