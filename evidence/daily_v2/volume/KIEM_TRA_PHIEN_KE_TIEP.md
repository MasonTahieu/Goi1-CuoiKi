# Kiểm chứng phương pháp daily-v2

Rổ VN30; 37 phiên từ 2026-10-19 đến 2026-12-09; 35 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 35 | −0,000 | 0,209 | 35 | −0,010 |
| momentum | 35 | +0,006 | 0,212 | 35 | +0,028 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 37 | 0,568 | 0,000 | 35 | 1,486 | 1,757 |
| balanced | ablation | liquidity | 37 | 0,551 | 0,111 | 35 | 1,568 | 1,595 |
| balanced | ablation | momentum | 37 | 0,540 | 0,250 | 36 | 1,595 | 1,676 |
| balanced | missing | one_missing_member | 1089 | 0,926 | 0,444 | 297 | 0,211 | 0,250 |
| balanced | single_factor | foreign | 37 | 0,382 | 0,111 | 36 | 2,486 | 2,324 |
| balanced | single_factor | liquidity | 37 | 0,287 | 0,000 | 37 | 3,027 | 2,865 |
| balanced | single_factor | momentum | 37 | 0,415 | 0,111 | 37 | 2,243 | 2,162 |
| balanced | weights | foreign+0.1 | 37 | 0,898 | 0,667 | 14 | 0,378 | 0,243 |
| balanced | weights | foreign-0.1 | 37 | 0,873 | 0,429 | 16 | 0,459 | 0,324 |
| balanced | weights | liquidity+0.1 | 37 | 0,878 | 0,429 | 15 | 0,459 | 0,297 |
| balanced | weights | liquidity-0.1 | 37 | 0,822 | 0,667 | 22 | 0,595 | 0,486 |
| balanced | weights | momentum | 37 | 0,752 | 0,375 | 28 | 0,730 | 0,892 |
| balanced | weights | momentum+0.1 | 37 | 0,907 | 0,667 | 13 | 0,351 | 0,216 |
| balanced | weights | momentum-0.1 | 37 | 0,838 | 0,333 | 19 | 0,595 | 0,432 |
| momentum | ablation | foreign | 37 | 0,627 | 0,250 | 35 | 1,351 | 1,243 |
| momentum | ablation | liquidity | 37 | 0,649 | 0,222 | 32 | 1,324 | 1,135 |
| momentum | ablation | momentum | 37 | 0,414 | 0,000 | 37 | 2,324 | 2,243 |
| momentum | missing | one_missing_member | 1089 | 0,919 | 0,571 | 357 | 0,292 | 0,219 |
| momentum | single_factor | foreign | 37 | 0,356 | 0,100 | 37 | 2,703 | 2,378 |
| momentum | single_factor | liquidity | 37 | 0,255 | 0,000 | 37 | 3,324 | 3,000 |
| momentum | single_factor | momentum | 37 | 0,523 | 0,250 | 37 | 1,838 | 1,595 |
| momentum | weights | balanced | 37 | 0,752 | 0,375 | 28 | 0,892 | 0,730 |
| momentum | weights | foreign+0.1 | 37 | 0,872 | 0,571 | 17 | 0,568 | 0,243 |
| momentum | weights | foreign-0.1 | 37 | 0,827 | 0,429 | 22 | 0,703 | 0,405 |
| momentum | weights | liquidity+0.1 | 37 | 0,846 | 0,429 | 20 | 0,649 | 0,324 |
| momentum | weights | liquidity-0.1 | 37 | 0,808 | 0,429 | 22 | 0,757 | 0,486 |
| momentum | weights | momentum+0.1 | 37 | 0,879 | 0,571 | 17 | 0,541 | 0,216 |
| momentum | weights | momentum-0.1 | 37 | 0,886 | 0,625 | 18 | 0,486 | 0,216 |

## Diễn giải

- balanced: Mô tả 35 cặp phiên: IC trung bình −0,000. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 35 cặp phiên: IC trung bình +0,006. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 4/1080 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
