# PHÂN TÍCH DOANH THU VÀ NGÂN SÁCH 2026 - CÔNG TY MINH AN (dữ liệu giả lập)
# Trả lời 3 câu hỏi của CFO: Bán được bao nhiêu? Lãi ở đâu? Có đạt ngân sách không?

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ===== 1. ĐỌC DỮ LIỆU =====
gd = pd.read_excel("minh_an_2026.xlsx", sheet_name="giao_dich")
ns = pd.read_excel("minh_an_2026.xlsx", sheet_name="ngan_sach")

print("Số dòng, số cột:", gd.shape)
print("Số ô thiếu:")
print(gd.isna().sum())
print("Số dòng trùng:", gd.duplicated().sum())

# ===== 2. LÀM SẠCH =====
gd = gd.drop_duplicates()
gd["kenh"] = gd["kenh"].fillna("Chưa xác định")
print("Sau khi làm sạch:", gd.shape)

# ===== 3. TÍNH DOANH THU, GIÁ VỐN, LÃI GỘP =====
gd["doanh_thu"] = gd["so_luong"] * gd["don_gia"] * (1 - gd["chiet_khau"])
gd["gia_von"] = gd["so_luong"] * gd["gia_von_don_vi"]
gd["ln_gop"] = gd["doanh_thu"] - gd["gia_von"]

# ===== 4. KẾT QUẢ CẢ NĂM =====
tong_dt = gd["doanh_thu"].sum()
tong_gv = gd["gia_von"].sum()
tong_ln = gd["ln_gop"].sum()
bien_lai_gop = tong_ln / tong_dt

print("\n===== KẾT QUẢ CẢ NĂM =====")
print(f"Tổng doanh thu: {tong_dt/1_000_000:,.1f} triệu VNĐ")
print(f"Tổng giá vốn: {tong_gv/1_000_000:,.1f} triệu VNĐ")
print(f"Tổng lãi gộp: {tong_ln/1_000_000:,.1f} triệu VNĐ")
print(f"Biên lãi gộp: {bien_lai_gop:.1%}")

# ===== 5. DOANH THU THEO THÁNG =====
gd["ngay"] = pd.to_datetime(gd["ngay"])
gd["thang"] = gd["ngay"].dt.to_period("M")

dt_thang = gd.groupby("thang")["doanh_thu"].sum() / 1_000_000
print("\n===== DOANH THU THEO THÁNG (triệu VNĐ) =====")
print(dt_thang.round(1))
print(f"Cao nhất: {dt_thang.idxmax()} ({dt_thang.max():.1f})")
print(f"Thấp nhất: {dt_thang.idxmin()} ({dt_thang.min():.1f})")

# ===== 6. LÃI THEO NHÓM HÀNG =====
nhom = gd.groupby("nhom_hang")[["doanh_thu", "ln_gop"]].sum() / 1_000_000
nhom["bien"] = nhom["ln_gop"] / nhom["doanh_thu"] * 100
print("\n===== LÃI THEO NHÓM HÀNG (triệu VNĐ, %) =====")
print(nhom.sort_values("bien", ascending=False).round(1))

# ===== 7. TOP 3 SẢN PHẨM LÃI NHIỀU NHẤT =====
ln_san_pham = gd.groupby("san_pham")["ln_gop"].sum() / 1_000_000
print("\n===== TOP 3 SẢN PHẨM THEO LÃI GỘP (triệu VNĐ) =====")
print(ln_san_pham.sort_values(ascending=False).head(3).round(1))

# ===== 8. TỶ TRỌNG DOANH THU THEO KÊNH =====
kenh = gd.groupby("kenh")["doanh_thu"].sum()
ty_trong = kenh / kenh.sum() * 100
print("\n===== TỶ TRỌNG THEO KÊNH (%) =====")
print(ty_trong.sort_values(ascending=False).round(1))

# ===== 9. SO SÁNH THỰC TẾ VỚI NGÂN SÁCH =====
# Đổi tháng sang chữ để khớp kiểu dữ liệu với bảng ngân sách
gd["thang"] = gd["thang"].astype(str)

tt = gd.groupby(["thang", "vung"])["doanh_thu"].sum() / 1_000_000
tt = tt.reset_index()
bva = pd.merge(tt, ns, on=["thang", "vung"], how="left")

bva["chenh_lech"] = bva["doanh_thu"] - bva["ngan_sach_dt_trieu"]
bva["pct_dat"] = bva["doanh_thu"] / bva["ngan_sach_dt_trieu"] * 100
print("\n===== 5 THÁNG - VÙNG HỤT NGÂN SÁCH NHIỀU NHẤT =====")
print(bva.sort_values("chenh_lech").head(5).round(1))

# Cộng tiền trước rồi mới chia ra %, không lấy trung bình của %
vung = bva.groupby("vung")[["doanh_thu", "ngan_sach_dt_trieu"]].sum()
vung["pct_dat"] = vung["doanh_thu"] / vung["ngan_sach_dt_trieu"] * 100
print("\n===== % ĐẠT NGÂN SÁCH THEO VÙNG =====")
print(vung.round(1))

pct_cty = vung["doanh_thu"].sum() / vung["ngan_sach_dt_trieu"].sum() * 100
print(f"Cả công ty đạt: {pct_cty:.1f}%")

# ===== 10. BIỂU ĐỒ =====
# 10A. % đạt ngân sách theo vùng
plt.figure()
plt.bar(vung.index, vung["pct_dat"])
plt.axhline(100, color="red", linestyle="--")
plt.title("% đạt ngân sách 2026 theo vùng")
plt.xlabel("Vùng")
plt.ylabel("% đạt ngân sách")
plt.savefig("pct_theo_vung.png")
plt.show()

# 10B. Thực tế và ngân sách theo tháng
plt.figure()
theo_thang = bva.groupby("thang")[["doanh_thu", "ngan_sach_dt_trieu"]].sum()
plt.plot(theo_thang.index, theo_thang["doanh_thu"], marker="o", label="Thực tế")
plt.plot(theo_thang.index, theo_thang["ngan_sach_dt_trieu"], marker="o", linestyle="--", label="Ngân sách")
plt.title("Doanh thu thực tế và ngân sách theo tháng (triệu đồng)")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("thuc_te_vs_ngan_sach.png")
plt.show()

# 10C. Biên lãi gộp theo nhóm hàng
plt.figure()
plt.bar(nhom.index, nhom["bien"])
plt.title("Biên lãi gộp theo nhóm hàng (%)")
plt.xlabel("Nhóm hàng")
plt.ylabel("Biên lãi gộp (%)")
plt.savefig("bien_nhom_hang.png")
plt.show()

# 10D. Giá trị đơn hàng theo kênh, tìm đơn lớn bất thường
plt.figure()
gd["dt_trieu"] = gd["doanh_thu"] / 1_000_000
sns.boxplot(data=gd, x="kenh", y="dt_trieu")
plt.title("Giá trị đơn hàng theo kênh (triệu đồng)")
plt.xlabel("Kênh")
plt.ylabel("Giá trị đơn (triệu đồng)")
plt.show()

print("\n===== 5 ĐƠN HÀNG LỚN NHẤT =====")
print(gd.sort_values("dt_trieu", ascending=False).head(5)[["ma_don", "kenh", "san_pham", "so_luong", "dt_trieu"]])

# ===== 11. KẾT LUẬN =====
# 1. Doanh thu: cả năm gần 7 tỷ, cao nhất tháng 2 (797 triệu, dịp Tết), thấp nhất tháng 3 (392 triệu).
#    Đề xuất: chuẩn bị hàng nhiều hơn trước Tết.
# 2. Lợi nhuận: lãi gộp 1.983 triệu, biên 28,3%. Gia dụng biên cao nhất (29,5%), Đồ uống thấp nhất (26,5%).
#    Đề xuất: ưu tiên Gia dụng, xem lại giá vốn và chiết khấu của Đồ uống.
# 3. Ngân sách: đạt 98,5%, thiếu khoảng 110 triệu. Hụt nhiều nhất là Miền Nam tháng 12 (30,8 triệu).
#    Đề xuất: xem lại kế hoạch bán hàng cuối năm.
# 4. Các đơn lớn nhất đều là máy xay sinh tố, 15 cái/đơn, là đơn thật nên giữ lại.