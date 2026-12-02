# Kiểm chứng phương pháp daily-v2

Rổ VN30; 31 phiên từ 2026-10-19 đến 2026-12-01; 29 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 29 | +0,002 | 0,220 | 29 | −0,099 |
| momentum | 29 | +0,004 | 0,222 | 29 | −0,001 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 31 | 0,554 | 0,000 | 30 | 1,548 | 1,839 |
| balanced | ablation | liquidity | 31 | 0,542 | 0,111 | 30 | 1,613 | 1,613 |
| balanced | ablation | momentum | 31 | 0,538 | 0,250 | 30 | 1,613 | 1,710 |
| balanced | missing | one_missing_member | 914 | 0,928 | 0,444 | 242 | 0,218 | 0,234 |
| balanced | single_factor | foreign | 31 | 0,380 | 0,111 | 30 | 2,516 | 2,323 |
| balanced | single_factor | liquidity | 31 | 0,281 | 0,000 | 31 | 3,097 | 2,903 |
| balanced | single_factor | momentum | 31 | 0,416 | 0,111 | 31 | 2,258 | 2,161 |
| balanced | weights | foreign+0.1 | 31 | 0,910 | 0,667 | 11 | 0,355 | 0,194 |
| balanced | weights | foreign-0.1 | 31 | 0,870 | 0,429 | 14 | 0,484 | 0,323 |
| balanced | weights | liquidity+0.1 | 31 | 0,876 | 0,429 | 13 | 0,484 | 0,290 |
| balanced | weights | liquidity-0.1 | 31 | 0,831 | 0,667 | 18 | 0,581 | 0,452 |
| balanced | weights | momentum | 31 | 0,746 | 0,375 | 24 | 0,806 | 0,839 |
| balanced | weights | momentum+0.1 | 31 | 0,899 | 0,667 | 12 | 0,387 | 0,226 |
| balanced | weights | momentum-0.1 | 31 | 0,828 | 0,333 | 17 | 0,645 | 0,452 |
| momentum | ablation | foreign | 31 | 0,631 | 0,250 | 29 | 1,258 | 1,258 |
| momentum | ablation | liquidity | 31 | 0,664 | 0,222 | 27 | 1,194 | 1,097 |
| momentum | ablation | momentum | 31 | 0,406 | 0,000 | 31 | 2,290 | 2,355 |
| momentum | missing | one_missing_member | 914 | 0,921 | 0,571 | 290 | 0,255 | 0,230 |
| momentum | single_factor | foreign | 31 | 0,359 | 0,100 | 31 | 2,613 | 2,387 |
| momentum | single_factor | liquidity | 31 | 0,255 | 0,000 | 31 | 3,258 | 3,032 |
| momentum | single_factor | momentum | 31 | 0,534 | 0,250 | 31 | 1,710 | 1,581 |
| momentum | weights | balanced | 31 | 0,746 | 0,375 | 24 | 0,839 | 0,806 |
| momentum | weights | foreign+0.1 | 31 | 0,889 | 0,571 | 13 | 0,452 | 0,226 |
| momentum | weights | foreign-0.1 | 31 | 0,855 | 0,429 | 16 | 0,548 | 0,355 |
| momentum | weights | liquidity+0.1 | 31 | 0,868 | 0,571 | 15 | 0,516 | 0,290 |
| momentum | weights | liquidity-0.1 | 31 | 0,811 | 0,429 | 19 | 0,677 | 0,516 |
| momentum | weights | momentum+0.1 | 31 | 0,889 | 0,571 | 13 | 0,452 | 0,226 |
| momentum | weights | momentum-0.1 | 31 | 0,898 | 0,667 | 14 | 0,387 | 0,226 |

## Diễn giải

- balanced: Mô tả 29 cặp phiên: IC trung bình +0,002. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 29 cặp phiên: IC trung bình +0,004. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 3/900 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
