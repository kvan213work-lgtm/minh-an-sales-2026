# Phân tích Doanh thu & Ngân sách 2026 – Công ty Minh An

Dự án phân tích dữ liệu bán hàng của một công ty phân phối (dữ liệu giả lập) bằng **Python (pandas, matplotlib, seaborn)**, trả lời 3 câu hỏi của Giám đốc Tài chính:
**Bán được bao nhiêu? Lãi ở đâu? Có đạt ngân sách không?**

## Dữ liệu
- `minh_an_2026.xlsx` – 1.171 giao dịch năm 2026 (3 miền, 3 kênh, 8 sản phẩm) + ngân sách doanh thu theo tháng × miền.

## Các file
- `Minh_An.py` – code phân tích
- `minh_an_2026.xlsx` – dữ liệu (giả lập)
- `*.png` – biểu đồ

## Các bước
1. Làm sạch dữ liệu: loại 6 dòng trùng, xử lý 4 ô thiếu kênh bán
2. Tính doanh thu, giá vốn, lợi nhuận gộp
3. Phân tích theo tháng, miền, nhóm hàng, sản phẩm, kênh
4. So sánh thực tế với ngân sách (Budget vs Actual)
5. Trực quan hóa và đưa ra đề xuất

## Kết quả chính
- Doanh thu 7,0 tỷ đồng, đạt **98,5%** ngân sách; biên lợi nhuận gộp **28,3%**.
- Doanh thu theo mùa vụ: đỉnh tháng 2 (Tết) và tháng 12, đáy tháng 3.
- Gia dụng đóng góp 53% doanh thu với biên cao nhất (29,5%); Đồ uống biên thấp nhất (26,5%).

![Thực tế vs Ngân sách](thuc_te_vs_ngan_sach.png)
![Biên LN theo nhóm hàng](bien_nhom_hang.png)
![% đạt ngân sách theo miền](pct_theo_vung.png)

## Đề xuất
- Lập ngân sách và kế hoạch tồn kho theo mùa vụ.
- Rà soát chính sách chiết khấu nhóm Đồ uống ở kênh Siêu thị.

## Công cụ
Python 3, pandas, matplotlib, seaborn, VS Code
