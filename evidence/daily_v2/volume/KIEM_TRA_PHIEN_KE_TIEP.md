# Kiểm chứng phương pháp daily-v2

Rổ VN30; 34 phiên từ 2026-10-19 đến 2026-12-04; 32 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 32 | −0,001 | 0,217 | 32 | −0,063 |
| momentum | 32 | +0,005 | 0,219 | 32 | +0,038 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 34 | 0,561 | 0,000 | 33 | 1,500 | 1,794 |
| balanced | ablation | liquidity | 34 | 0,560 | 0,111 | 32 | 1,529 | 1,559 |
| balanced | ablation | momentum | 34 | 0,543 | 0,250 | 33 | 1,588 | 1,676 |
| balanced | missing | one_missing_member | 1002 | 0,928 | 0,444 | 264 | 0,214 | 0,238 |
| balanced | single_factor | foreign | 34 | 0,386 | 0,111 | 33 | 2,471 | 2,294 |
| balanced | single_factor | liquidity | 34 | 0,280 | 0,000 | 34 | 3,088 | 2,912 |
| balanced | single_factor | momentum | 34 | 0,424 | 0,111 | 34 | 2,206 | 2,118 |
| balanced | weights | foreign+0.1 | 34 | 0,918 | 0,667 | 11 | 0,324 | 0,176 |
| balanced | weights | foreign-0.1 | 34 | 0,872 | 0,429 | 15 | 0,471 | 0,324 |
| balanced | weights | liquidity+0.1 | 34 | 0,877 | 0,429 | 14 | 0,471 | 0,294 |
| balanced | weights | liquidity-0.1 | 34 | 0,836 | 0,667 | 19 | 0,559 | 0,441 |
| balanced | weights | momentum | 34 | 0,757 | 0,375 | 25 | 0,735 | 0,853 |
| balanced | weights | momentum+0.1 | 34 | 0,908 | 0,667 | 12 | 0,353 | 0,206 |
| balanced | weights | momentum-0.1 | 34 | 0,833 | 0,333 | 18 | 0,618 | 0,441 |
| momentum | ablation | foreign | 34 | 0,624 | 0,250 | 32 | 1,353 | 1,265 |
| momentum | ablation | liquidity | 34 | 0,668 | 0,222 | 29 | 1,235 | 1,059 |
| momentum | ablation | momentum | 34 | 0,416 | 0,000 | 34 | 2,294 | 2,265 |
| momentum | missing | one_missing_member | 1002 | 0,920 | 0,571 | 319 | 0,284 | 0,220 |
| momentum | single_factor | foreign | 34 | 0,366 | 0,100 | 34 | 2,618 | 2,324 |
| momentum | single_factor | liquidity | 34 | 0,252 | 0,000 | 34 | 3,324 | 3,029 |
| momentum | single_factor | momentum | 34 | 0,528 | 0,250 | 34 | 1,794 | 1,588 |
| momentum | weights | balanced | 34 | 0,757 | 0,375 | 25 | 0,853 | 0,735 |
| momentum | weights | foreign+0.1 | 34 | 0,888 | 0,571 | 14 | 0,500 | 0,206 |
| momentum | weights | foreign-0.1 | 34 | 0,832 | 0,429 | 19 | 0,676 | 0,412 |
| momentum | weights | liquidity+0.1 | 34 | 0,859 | 0,571 | 17 | 0,588 | 0,294 |
| momentum | weights | liquidity-0.1 | 34 | 0,817 | 0,429 | 20 | 0,706 | 0,471 |
| momentum | weights | momentum+0.1 | 34 | 0,878 | 0,571 | 15 | 0,529 | 0,235 |
| momentum | weights | momentum-0.1 | 34 | 0,896 | 0,625 | 15 | 0,441 | 0,206 |

## Diễn giải

- balanced: Mô tả 32 cặp phiên: IC trung bình −0,001. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 32 cặp phiên: IC trung bình +0,005. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 3/990 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
