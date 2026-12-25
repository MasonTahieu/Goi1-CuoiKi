# Kiểm chứng phương pháp daily-v2

Rổ VN30; 49 phiên từ 2026-10-19 đến 2026-12-25; 47 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 47 | +0,021 | 0,214 | 47 | +0,154 |
| momentum | 47 | +0,030 | 0,219 | 47 | +0,202 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 49 | 0,568 | 0,000 | 46 | 1,510 | 1,714 |
| balanced | ablation | liquidity | 49 | 0,537 | 0,100 | 47 | 1,673 | 1,612 |
| balanced | ablation | momentum | 49 | 0,535 | 0,222 | 48 | 1,633 | 1,714 |
| balanced | missing | one_missing_member | 1440 | 0,925 | 0,444 | 417 | 0,234 | 0,235 |
| balanced | single_factor | foreign | 49 | 0,398 | 0,111 | 48 | 2,408 | 2,204 |
| balanced | single_factor | liquidity | 49 | 0,298 | 0,000 | 49 | 2,980 | 2,776 |
| balanced | single_factor | momentum | 49 | 0,417 | 0,111 | 49 | 2,265 | 2,122 |
| balanced | weights | foreign+0.1 | 49 | 0,896 | 0,667 | 20 | 0,408 | 0,224 |
| balanced | weights | foreign-0.1 | 49 | 0,877 | 0,429 | 22 | 0,469 | 0,286 |
| balanced | weights | liquidity+0.1 | 49 | 0,855 | 0,429 | 24 | 0,551 | 0,347 |
| balanced | weights | liquidity-0.1 | 49 | 0,832 | 0,667 | 29 | 0,592 | 0,429 |
| balanced | weights | momentum | 49 | 0,777 | 0,375 | 35 | 0,714 | 0,714 |
| balanced | weights | momentum+0.1 | 49 | 0,902 | 0,667 | 19 | 0,388 | 0,204 |
| balanced | weights | momentum-0.1 | 49 | 0,838 | 0,333 | 26 | 0,612 | 0,408 |
| momentum | ablation | foreign | 49 | 0,637 | 0,250 | 45 | 1,245 | 1,224 |
| momentum | ablation | liquidity | 49 | 0,636 | 0,222 | 44 | 1,265 | 1,224 |
| momentum | ablation | momentum | 49 | 0,421 | 0,000 | 49 | 2,224 | 2,306 |
| momentum | missing | one_missing_member | 1440 | 0,923 | 0,500 | 439 | 0,244 | 0,235 |
| momentum | single_factor | foreign | 49 | 0,375 | 0,100 | 49 | 2,510 | 2,306 |
| momentum | single_factor | liquidity | 49 | 0,266 | 0,000 | 49 | 3,163 | 2,959 |
| momentum | single_factor | momentum | 49 | 0,524 | 0,250 | 48 | 1,755 | 1,612 |
| momentum | weights | balanced | 49 | 0,777 | 0,375 | 35 | 0,714 | 0,714 |
| momentum | weights | foreign+0.1 | 49 | 0,867 | 0,571 | 23 | 0,510 | 0,306 |
| momentum | weights | foreign-0.1 | 49 | 0,839 | 0,429 | 27 | 0,592 | 0,408 |
| momentum | weights | liquidity+0.1 | 49 | 0,862 | 0,429 | 23 | 0,531 | 0,327 |
| momentum | weights | liquidity-0.1 | 49 | 0,815 | 0,429 | 28 | 0,673 | 0,490 |
| momentum | weights | momentum+0.1 | 49 | 0,903 | 0,571 | 19 | 0,388 | 0,204 |
| momentum | weights | momentum-0.1 | 49 | 0,915 | 0,667 | 19 | 0,327 | 0,184 |

## Diễn giải

- balanced: Mô tả 47 cặp phiên: IC trung bình +0,021. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 47 cặp phiên: IC trung bình +0,030. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 5/1440 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22, VNM 2026-11-27). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
