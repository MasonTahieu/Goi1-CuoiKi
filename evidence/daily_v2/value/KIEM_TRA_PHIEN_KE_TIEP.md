# Kiểm chứng phương pháp daily-v2

Rổ VN30; 41 phiên từ 2026-10-19 đến 2026-12-15; 39 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 39 | +0,018 | 0,212 | 39 | +0,062 |
| momentum | 39 | +0,021 | 0,209 | 39 | +0,109 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 41 | 0,567 | 0,000 | 39 | 1,512 | 1,707 |
| balanced | ablation | liquidity | 41 | 0,544 | 0,100 | 39 | 1,634 | 1,610 |
| balanced | ablation | momentum | 41 | 0,547 | 0,250 | 40 | 1,585 | 1,610 |
| balanced | missing | one_missing_member | 1206 | 0,924 | 0,444 | 348 | 0,230 | 0,243 |
| balanced | single_factor | foreign | 41 | 0,399 | 0,111 | 40 | 2,415 | 2,220 |
| balanced | single_factor | liquidity | 41 | 0,303 | 0,000 | 41 | 2,951 | 2,756 |
| balanced | single_factor | momentum | 41 | 0,414 | 0,111 | 41 | 2,268 | 2,146 |
| balanced | weights | foreign+0.1 | 41 | 0,900 | 0,667 | 16 | 0,390 | 0,220 |
| balanced | weights | foreign-0.1 | 41 | 0,877 | 0,429 | 18 | 0,463 | 0,293 |
| balanced | weights | liquidity+0.1 | 41 | 0,865 | 0,429 | 19 | 0,512 | 0,317 |
| balanced | weights | liquidity-0.1 | 41 | 0,840 | 0,667 | 23 | 0,561 | 0,415 |
| balanced | weights | momentum | 41 | 0,769 | 0,375 | 30 | 0,732 | 0,756 |
| balanced | weights | momentum+0.1 | 41 | 0,908 | 0,667 | 15 | 0,366 | 0,195 |
| balanced | weights | momentum-0.1 | 41 | 0,846 | 0,333 | 21 | 0,585 | 0,390 |
| momentum | ablation | foreign | 41 | 0,638 | 0,250 | 39 | 1,220 | 1,220 |
| momentum | ablation | liquidity | 41 | 0,648 | 0,222 | 36 | 1,244 | 1,171 |
| momentum | ablation | momentum | 41 | 0,428 | 0,000 | 41 | 2,195 | 2,195 |
| momentum | missing | one_missing_member | 1206 | 0,919 | 0,500 | 389 | 0,250 | 0,251 |
| momentum | single_factor | foreign | 41 | 0,370 | 0,100 | 41 | 2,561 | 2,341 |
| momentum | single_factor | liquidity | 41 | 0,272 | 0,000 | 41 | 3,146 | 2,927 |
| momentum | single_factor | momentum | 41 | 0,522 | 0,250 | 41 | 1,756 | 1,610 |
| momentum | weights | balanced | 41 | 0,769 | 0,375 | 30 | 0,756 | 0,732 |
| momentum | weights | foreign+0.1 | 41 | 0,877 | 0,571 | 18 | 0,488 | 0,268 |
| momentum | weights | foreign-0.1 | 41 | 0,828 | 0,429 | 24 | 0,634 | 0,439 |
| momentum | weights | liquidity+0.1 | 41 | 0,862 | 0,429 | 20 | 0,537 | 0,317 |
| momentum | weights | liquidity-0.1 | 41 | 0,816 | 0,429 | 23 | 0,683 | 0,488 |
| momentum | weights | momentum+0.1 | 41 | 0,892 | 0,571 | 17 | 0,439 | 0,220 |
| momentum | weights | momentum-0.1 | 41 | 0,907 | 0,667 | 17 | 0,366 | 0,195 |

## Diễn giải

- balanced: Mô tả 39 cặp phiên: IC trung bình +0,018. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 39 cặp phiên: IC trung bình +0,021. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 4/1200 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
