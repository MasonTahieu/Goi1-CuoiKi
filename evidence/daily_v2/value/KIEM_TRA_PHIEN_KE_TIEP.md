# Kiểm chứng phương pháp daily-v2

Rổ VN30; 51 phiên từ 2026-10-19 đến 2026-12-29; 49 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

Khối ngoại theo **value**, cân bằng (mua − bán)/(mua + bán).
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
| balanced | 49 | +0,017 | 0,217 | 49 | +0,110 |
| momentum | 49 | +0,023 | 0,219 | 49 | +0,120 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 51 | 0,568 | 0,000 | 48 | 1,490 | 1,725 |
| balanced | ablation | liquidity | 51 | 0,538 | 0,100 | 49 | 1,627 | 1,667 |
| balanced | ablation | momentum | 51 | 0,535 | 0,222 | 50 | 1,627 | 1,725 |
| balanced | missing | one_missing_member | 1499 | 0,925 | 0,444 | 433 | 0,231 | 0,237 |
| balanced | single_factor | foreign | 51 | 0,392 | 0,111 | 50 | 2,431 | 2,235 |
| balanced | single_factor | liquidity | 51 | 0,297 | 0,000 | 51 | 2,980 | 2,784 |
| balanced | single_factor | momentum | 51 | 0,414 | 0,111 | 51 | 2,275 | 2,137 |
| balanced | weights | foreign+0.1 | 51 | 0,900 | 0,667 | 20 | 0,392 | 0,216 |
| balanced | weights | foreign-0.1 | 51 | 0,875 | 0,429 | 23 | 0,471 | 0,294 |
| balanced | weights | liquidity+0.1 | 51 | 0,860 | 0,429 | 24 | 0,529 | 0,333 |
| balanced | weights | liquidity-0.1 | 51 | 0,832 | 0,667 | 30 | 0,588 | 0,431 |
| balanced | weights | momentum | 51 | 0,780 | 0,375 | 36 | 0,706 | 0,706 |
| balanced | weights | momentum+0.1 | 51 | 0,900 | 0,667 | 20 | 0,392 | 0,216 |
| balanced | weights | momentum-0.1 | 51 | 0,845 | 0,333 | 26 | 0,588 | 0,392 |
| momentum | ablation | foreign | 51 | 0,638 | 0,250 | 47 | 1,235 | 1,216 |
| momentum | ablation | liquidity | 51 | 0,639 | 0,222 | 45 | 1,255 | 1,216 |
| momentum | ablation | momentum | 51 | 0,420 | 0,000 | 51 | 2,216 | 2,314 |
| momentum | missing | one_missing_member | 1499 | 0,922 | 0,500 | 458 | 0,242 | 0,239 |
| momentum | single_factor | foreign | 51 | 0,370 | 0,100 | 51 | 2,529 | 2,333 |
| momentum | single_factor | liquidity | 51 | 0,266 | 0,000 | 51 | 3,157 | 2,961 |
| momentum | single_factor | momentum | 51 | 0,521 | 0,250 | 50 | 1,765 | 1,627 |
| momentum | weights | balanced | 51 | 0,780 | 0,375 | 36 | 0,706 | 0,706 |
| momentum | weights | foreign+0.1 | 51 | 0,866 | 0,571 | 24 | 0,510 | 0,314 |
| momentum | weights | foreign-0.1 | 51 | 0,838 | 0,429 | 28 | 0,588 | 0,412 |
| momentum | weights | liquidity+0.1 | 51 | 0,868 | 0,429 | 23 | 0,510 | 0,314 |
| momentum | weights | liquidity-0.1 | 51 | 0,816 | 0,429 | 29 | 0,667 | 0,490 |
| momentum | weights | momentum+0.1 | 51 | 0,900 | 0,571 | 20 | 0,392 | 0,216 |
| momentum | weights | momentum-0.1 | 51 | 0,918 | 0,667 | 19 | 0,314 | 0,176 |

## Diễn giải

- balanced: Mô tả 49 cặp phiên: IC trung bình +0,017. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 49 cặp phiên: IC trung bình +0,023. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 7/1500 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, SAB 2026-12-08, SHB 2026-12-09, VNM 2026-10-22, VNM 2026-11-27). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
