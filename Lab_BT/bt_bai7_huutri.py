import datetime
import math
import random

def mo_phong_ke_hoach_huu_tri():
    print("=== TRÌNH MÔ PHỎNG KẾ HOẠCH HƯU TRÍ ===\n")

    while True:
        try:
            von_ban_dau = float(input("Nhập số vốn ban đầu (Ví dụ: 500 triệu): "))
            so_nam = int(input("Nhập số năm dự kiến nghỉ hưu (Ví dụ: 20 năm): "))
            if von_ban_dau <= 0 or so_nam <= 0:
                print("Vui lòng nhập số vốn và số năm lớn hơn 0!\n")
                continue
            break
        except ValueError:
            print("Dữ liệu nhập không hợp lệ, vui lòng nhập số!\n")

    ngay_lap_ke_hoach = datetime.datetime.now()

    try:
        ngay_dao_han = ngay_lap_ke_hoach.replace(year=ngay_lap_ke_hoach.year + so_nam)
    except ValueError:
        ngay_dao_han = ngay_lap_ke_hoach.replace(year=ngay_lap_ke_hoach.year + so_nam, day=28)

    so_kich_ban = 10
    ket_qua_kich_ban = []

    for _ in range(so_kich_ban):
        tai_san = von_ban_dau
        for _ in range(so_nam):
            loi_suat = random.uniform(-0.02, 0.12)
            tai_san = tai_san * (1 + loi_suat)
        ket_qua_kich_ban.append(tai_san)

    tai_san_thap_nhat = math.floor(min(ket_qua_kich_ban))
    tai_san_cao_nhat = math.ceil(max(ket_qua_kich_ban))

    print("\n" + "=" * 52)
    print("           BIÊN LAI BÁO CÁO KẾ HOẠCH HƯU TRÍ")
    print("=" * 52)
    print(f"Ngày lập kế hoạch (Timestamp): {ngay_lap_ke_hoach.strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"Ngày đáo hạn hưu trí       : {ngay_dao_han.strftime('%d/%m/%Y')}")
    print(f"Vốn ban đầu                 : {von_ban_dau:,.0f} VNĐ")
    print(f"Thời gian đầu tư            : {so_nam} năm")
    print("-" * 52)
    print("Chi tiết 10 kịch bản mô phỏng:")
    for i, ts in enumerate(ket_qua_kich_ban, start=1):
        print(f"  - Kịch bản {i:02d}: {ts:,.0f} VNĐ")
    print("-" * 52)
    print(f"Tài sản THẤP NHẤT trong 10 kịch bản: {tai_san_thap_nhat:,.0f} VNĐ")
    print(f"Tài sản CAO NHẤT trong 10 kịch bản : {tai_san_cao_nhat:,.0f} VNĐ")
    print("=" * 52)

if __name__ == "__main__":
    mo_phong_ke_hoach_huu_tri()
