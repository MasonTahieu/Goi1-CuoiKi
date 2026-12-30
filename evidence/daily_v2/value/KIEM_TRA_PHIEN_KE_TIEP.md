# Kiểm chứng phương pháp daily-v2

Rổ VN30; 52 phiên từ 2026-10-19 đến 2026-12-30; 50 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 50 | +0,013 | 0,216 | 50 | +0,102 |
| momentum | 50 | +0,020 | 0,218 | 50 | +0,110 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 52 | 0,566 | 0,000 | 49 | 1,500 | 1,750 |
| balanced | ablation | liquidity | 52 | 0,537 | 0,100 | 50 | 1,635 | 1,673 |
| balanced | ablation | momentum | 52 | 0,536 | 0,222 | 51 | 1,635 | 1,712 |
| balanced | missing | one_missing_member | 1528 | 0,924 | 0,444 | 449 | 0,233 | 0,237 |
| balanced | single_factor | foreign | 52 | 0,389 | 0,111 | 51 | 2,462 | 2,250 |
| balanced | single_factor | liquidity | 52 | 0,302 | 0,000 | 52 | 2,962 | 2,750 |
| balanced | single_factor | momentum | 52 | 0,410 | 0,111 | 52 | 2,308 | 2,154 |
| balanced | weights | foreign+0.1 | 52 | 0,893 | 0,571 | 21 | 0,423 | 0,231 |
| balanced | weights | foreign-0.1 | 52 | 0,875 | 0,429 | 24 | 0,481 | 0,288 |
| balanced | weights | liquidity+0.1 | 52 | 0,860 | 0,429 | 25 | 0,538 | 0,327 |
| balanced | weights | liquidity-0.1 | 52 | 0,827 | 0,571 | 31 | 0,615 | 0,442 |
| balanced | weights | momentum | 52 | 0,776 | 0,375 | 37 | 0,731 | 0,712 |
| balanced | weights | momentum+0.1 | 52 | 0,898 | 0,667 | 21 | 0,404 | 0,212 |
| balanced | weights | momentum-0.1 | 52 | 0,844 | 0,333 | 27 | 0,596 | 0,385 |
| momentum | ablation | foreign | 52 | 0,630 | 0,250 | 48 | 1,269 | 1,250 |
| momentum | ablation | liquidity | 52 | 0,639 | 0,222 | 46 | 1,250 | 1,212 |
| momentum | ablation | momentum | 52 | 0,417 | 0,000 | 52 | 2,231 | 2,327 |
| momentum | missing | one_missing_member | 1528 | 0,922 | 0,500 | 464 | 0,241 | 0,238 |
| momentum | single_factor | foreign | 52 | 0,368 | 0,100 | 52 | 2,538 | 2,346 |
| momentum | single_factor | liquidity | 52 | 0,266 | 0,000 | 52 | 3,154 | 2,962 |
| momentum | single_factor | momentum | 52 | 0,519 | 0,250 | 51 | 1,769 | 1,635 |
| momentum | weights | balanced | 52 | 0,776 | 0,375 | 37 | 0,712 | 0,731 |
| momentum | weights | foreign+0.1 | 52 | 0,868 | 0,571 | 24 | 0,500 | 0,308 |
| momentum | weights | foreign-0.1 | 52 | 0,835 | 0,429 | 29 | 0,596 | 0,423 |
| momentum | weights | liquidity+0.1 | 52 | 0,864 | 0,429 | 24 | 0,519 | 0,327 |
| momentum | weights | liquidity-0.1 | 52 | 0,820 | 0,429 | 29 | 0,654 | 0,481 |
| momentum | weights | momentum+0.1 | 52 | 0,902 | 0,571 | 20 | 0,385 | 0,212 |
| momentum | weights | momentum-0.1 | 52 | 0,920 | 0,667 | 19 | 0,308 | 0,173 |

## Diễn giải

- balanced: Mô tả 50 cặp phiên: IC trung bình +0,013. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 50 cặp phiên: IC trung bình +0,020. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 7/1530 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, SAB 2026-12-08, SHB 2026-12-09, VNM 2026-10-22, VNM 2026-11-27). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
