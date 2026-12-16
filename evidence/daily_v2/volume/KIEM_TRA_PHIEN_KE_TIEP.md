# Kiểm chứng phương pháp daily-v2

Rổ VN30; 41 phiên từ 2026-10-19 đến 2026-12-15; 39 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 39 | +0,019 | 0,212 | 39 | +0,066 |
| momentum | 39 | +0,020 | 0,209 | 39 | +0,100 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 41 | 0,569 | 0,000 | 39 | 1,488 | 1,707 |
| balanced | ablation | liquidity | 41 | 0,544 | 0,111 | 39 | 1,610 | 1,610 |
| balanced | ablation | momentum | 41 | 0,548 | 0,250 | 40 | 1,561 | 1,634 |
| balanced | missing | one_missing_member | 1206 | 0,925 | 0,444 | 334 | 0,219 | 0,247 |
| balanced | single_factor | foreign | 41 | 0,396 | 0,111 | 40 | 2,415 | 2,244 |
| balanced | single_factor | liquidity | 41 | 0,306 | 0,000 | 41 | 2,927 | 2,756 |
| balanced | single_factor | momentum | 41 | 0,415 | 0,111 | 41 | 2,244 | 2,146 |
| balanced | weights | foreign+0.1 | 41 | 0,895 | 0,667 | 16 | 0,390 | 0,244 |
| balanced | weights | foreign-0.1 | 41 | 0,882 | 0,429 | 17 | 0,439 | 0,293 |
| balanced | weights | liquidity+0.1 | 41 | 0,877 | 0,429 | 17 | 0,463 | 0,293 |
| balanced | weights | liquidity-0.1 | 41 | 0,828 | 0,667 | 24 | 0,585 | 0,463 |
| balanced | weights | momentum | 41 | 0,764 | 0,375 | 30 | 0,707 | 0,829 |
| balanced | weights | momentum+0.1 | 41 | 0,912 | 0,667 | 14 | 0,341 | 0,195 |
| balanced | weights | momentum-0.1 | 41 | 0,841 | 0,333 | 21 | 0,585 | 0,415 |
| momentum | ablation | foreign | 41 | 0,635 | 0,250 | 39 | 1,293 | 1,220 |
| momentum | ablation | liquidity | 41 | 0,649 | 0,222 | 36 | 1,293 | 1,146 |
| momentum | ablation | momentum | 41 | 0,426 | 0,000 | 41 | 2,244 | 2,195 |
| momentum | missing | one_missing_member | 1206 | 0,921 | 0,571 | 377 | 0,280 | 0,214 |
| momentum | single_factor | foreign | 41 | 0,369 | 0,100 | 41 | 2,610 | 2,317 |
| momentum | single_factor | liquidity | 41 | 0,269 | 0,000 | 41 | 3,220 | 2,927 |
| momentum | single_factor | momentum | 41 | 0,519 | 0,250 | 41 | 1,829 | 1,610 |
| momentum | weights | balanced | 41 | 0,764 | 0,375 | 30 | 0,829 | 0,707 |
| momentum | weights | foreign+0.1 | 41 | 0,885 | 0,571 | 17 | 0,512 | 0,220 |
| momentum | weights | foreign-0.1 | 41 | 0,828 | 0,429 | 24 | 0,683 | 0,415 |
| momentum | weights | liquidity+0.1 | 41 | 0,861 | 0,429 | 20 | 0,585 | 0,293 |
| momentum | weights | liquidity-0.1 | 41 | 0,819 | 0,429 | 23 | 0,707 | 0,463 |
| momentum | weights | momentum+0.1 | 41 | 0,891 | 0,571 | 17 | 0,488 | 0,195 |
| momentum | weights | momentum-0.1 | 41 | 0,897 | 0,625 | 18 | 0,439 | 0,195 |

## Diễn giải

- balanced: Mô tả 39 cặp phiên: IC trung bình +0,019. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 39 cặp phiên: IC trung bình +0,020. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 4/1200 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
