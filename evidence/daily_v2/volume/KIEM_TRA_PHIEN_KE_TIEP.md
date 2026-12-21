# Kiểm chứng phương pháp daily-v2

Rổ VN30; 45 phiên từ 2026-10-19 đến 2026-12-21; 43 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

Khối ngoại theo **volume**, cân bằng (mua − bán)/(mua + bán).
Dữ liệu được phân tích hồi cứu theo danh sách thành viên lúc thu thập; chưa phải kiểm thử đầu tư theo thông tin sẵn có trong quá khứ.
Nguồn và mã SHA-256 của dữ liệu đầu vào: manifest.json. Dữ liệu giữ cả thời gian thu thập khi có.

## Quy tắc đánh giá

- Top 5 gồm mọi mã đồng điểm tại ranh giới thứ 5; Bottom 5 tương tự. Không dùng thứ tự chữ cái để phá hòa.
- Chốt danh sách từ ngày t trước khi ghép lợi suất ngày sau. Thiếu lợi suất của thành viên: không tính chênh lệch Top–Bottom, không thay mã.
- Nếu hai nhóm giao nhau do đồng điểm: không tính chênh lệch. IC dùng các mã đủ lợi suất, báo số mã và mã bị thiếu trong tệp chi tiết.
- IC từng yếu tố và điểm tổng hợp dùng cùng tập mã. Không tính t, ngưỡng ý nghĩa hay số phiên đủ để phát hiện hiệu ứng.
- Chỉ nối hai ngày liền phiên theo lịch cung cấp, hoặc liền ngày làm việc khi chưa có lịch sở giao dịch; khoảng nghỉ chưa xác nhận bị bỏ.

## Lợi suất mở cửa–đóng cửa phiên kế tiếp

Chỉ là phép mô tả bổ sung; chưa mô phỏng khớp lệnh, chu kỳ thanh toán, chi phí hay khả năng giao dịch thực tế.

| Cấu hình | Cặp có IC | IC trung bình | Độ lệch chuẩn IC | Cặp có chênh lệch | Top–Bottom (điểm %) |
|---|---:|---:|---:|---:|---:|
| balanced | 43 | +0,010 | 0,215 | 43 | +0,070 |
| momentum | 43 | +0,017 | 0,209 | 43 | +0,106 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 45 | 0,568 | 0,000 | 42 | 1,489 | 1,711 |
| balanced | ablation | liquidity | 45 | 0,544 | 0,111 | 43 | 1,600 | 1,600 |
| balanced | ablation | momentum | 45 | 0,540 | 0,250 | 44 | 1,578 | 1,689 |
| balanced | missing | one_missing_member | 1323 | 0,926 | 0,444 | 358 | 0,215 | 0,246 |
| balanced | single_factor | foreign | 45 | 0,399 | 0,111 | 44 | 2,378 | 2,222 |
| balanced | single_factor | liquidity | 45 | 0,301 | 0,000 | 45 | 2,933 | 2,778 |
| balanced | single_factor | momentum | 45 | 0,423 | 0,111 | 45 | 2,200 | 2,111 |
| balanced | weights | foreign+0.1 | 45 | 0,905 | 0,667 | 16 | 0,356 | 0,222 |
| balanced | weights | foreign-0.1 | 45 | 0,877 | 0,429 | 19 | 0,444 | 0,311 |
| balanced | weights | liquidity+0.1 | 45 | 0,866 | 0,429 | 20 | 0,489 | 0,333 |
| balanced | weights | liquidity-0.1 | 45 | 0,828 | 0,667 | 26 | 0,578 | 0,467 |
| balanced | weights | momentum | 45 | 0,770 | 0,375 | 32 | 0,689 | 0,800 |
| balanced | weights | momentum+0.1 | 45 | 0,912 | 0,667 | 15 | 0,333 | 0,200 |
| balanced | weights | momentum-0.1 | 45 | 0,841 | 0,333 | 23 | 0,578 | 0,422 |
| momentum | ablation | foreign | 45 | 0,640 | 0,250 | 42 | 1,267 | 1,200 |
| momentum | ablation | liquidity | 45 | 0,643 | 0,222 | 40 | 1,289 | 1,178 |
| momentum | ablation | momentum | 45 | 0,422 | 0,000 | 45 | 2,244 | 2,244 |
| momentum | missing | one_missing_member | 1323 | 0,923 | 0,571 | 397 | 0,271 | 0,210 |
| momentum | single_factor | foreign | 45 | 0,370 | 0,100 | 45 | 2,578 | 2,311 |
| momentum | single_factor | liquidity | 45 | 0,267 | 0,000 | 45 | 3,200 | 2,933 |
| momentum | single_factor | momentum | 45 | 0,529 | 0,250 | 44 | 1,778 | 1,578 |
| momentum | weights | balanced | 45 | 0,770 | 0,375 | 32 | 0,800 | 0,689 |
| momentum | weights | foreign+0.1 | 45 | 0,880 | 0,571 | 19 | 0,511 | 0,244 |
| momentum | weights | foreign-0.1 | 45 | 0,836 | 0,429 | 25 | 0,644 | 0,400 |
| momentum | weights | liquidity+0.1 | 45 | 0,860 | 0,429 | 21 | 0,578 | 0,311 |
| momentum | weights | liquidity-0.1 | 45 | 0,828 | 0,429 | 24 | 0,667 | 0,444 |
| momentum | weights | momentum+0.1 | 45 | 0,901 | 0,571 | 17 | 0,444 | 0,178 |
| momentum | weights | momentum-0.1 | 45 | 0,903 | 0,625 | 19 | 0,400 | 0,200 |

## Diễn giải

- balanced: Mô tả 43 cặp phiên: IC trung bình +0,010. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 43 cặp phiên: IC trung bình +0,017. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 5/1320 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22, VNM 2026-11-27). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
