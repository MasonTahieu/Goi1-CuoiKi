# Kiểm chứng phương pháp daily-v2

Rổ VN30; 33 phiên từ 2026-10-19 đến 2026-12-03; 31 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 31 | +0,007 | 0,217 | 31 | −0,055 |
| momentum | 31 | +0,012 | 0,219 | 31 | +0,047 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 33 | 0,565 | 0,000 | 32 | 1,485 | 1,788 |
| balanced | ablation | liquidity | 33 | 0,557 | 0,111 | 31 | 1,545 | 1,576 |
| balanced | ablation | momentum | 33 | 0,539 | 0,250 | 32 | 1,606 | 1,697 |
| balanced | missing | one_missing_member | 973 | 0,927 | 0,444 | 259 | 0,215 | 0,238 |
| balanced | single_factor | foreign | 33 | 0,377 | 0,111 | 32 | 2,515 | 2,333 |
| balanced | single_factor | liquidity | 33 | 0,275 | 0,000 | 33 | 3,121 | 2,939 |
| balanced | single_factor | momentum | 33 | 0,424 | 0,111 | 33 | 2,212 | 2,121 |
| balanced | weights | foreign+0.1 | 33 | 0,916 | 0,667 | 11 | 0,333 | 0,182 |
| balanced | weights | foreign-0.1 | 33 | 0,868 | 0,429 | 15 | 0,485 | 0,333 |
| balanced | weights | liquidity+0.1 | 33 | 0,873 | 0,429 | 14 | 0,485 | 0,303 |
| balanced | weights | liquidity-0.1 | 33 | 0,841 | 0,667 | 18 | 0,545 | 0,424 |
| balanced | weights | momentum | 33 | 0,761 | 0,375 | 24 | 0,758 | 0,788 |
| balanced | weights | momentum+0.1 | 33 | 0,905 | 0,667 | 12 | 0,364 | 0,212 |
| balanced | weights | momentum-0.1 | 33 | 0,828 | 0,333 | 18 | 0,636 | 0,455 |
| momentum | ablation | foreign | 33 | 0,634 | 0,250 | 31 | 1,242 | 1,242 |
| momentum | ablation | liquidity | 33 | 0,674 | 0,222 | 28 | 1,152 | 1,061 |
| momentum | ablation | momentum | 33 | 0,415 | 0,000 | 33 | 2,242 | 2,303 |
| momentum | missing | one_missing_member | 973 | 0,923 | 0,571 | 300 | 0,250 | 0,226 |
| momentum | single_factor | foreign | 33 | 0,358 | 0,100 | 33 | 2,606 | 2,394 |
| momentum | single_factor | liquidity | 33 | 0,251 | 0,000 | 33 | 3,273 | 3,061 |
| momentum | single_factor | momentum | 33 | 0,535 | 0,250 | 33 | 1,697 | 1,576 |
| momentum | weights | balanced | 33 | 0,761 | 0,375 | 24 | 0,788 | 0,758 |
| momentum | weights | foreign+0.1 | 33 | 0,896 | 0,571 | 13 | 0,424 | 0,212 |
| momentum | weights | foreign-0.1 | 33 | 0,843 | 0,429 | 18 | 0,576 | 0,394 |
| momentum | weights | liquidity+0.1 | 33 | 0,866 | 0,571 | 16 | 0,515 | 0,303 |
| momentum | weights | liquidity-0.1 | 33 | 0,823 | 0,429 | 19 | 0,636 | 0,485 |
| momentum | weights | momentum+0.1 | 33 | 0,886 | 0,571 | 14 | 0,455 | 0,242 |
| momentum | weights | momentum-0.1 | 33 | 0,904 | 0,667 | 14 | 0,364 | 0,212 |

## Diễn giải

- balanced: Mô tả 31 cặp phiên: IC trung bình +0,007. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 31 cặp phiên: IC trung bình +0,012. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 3/960 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
