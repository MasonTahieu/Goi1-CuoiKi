# Kiểm chứng phương pháp daily-v2

Rổ VN30; 36 phiên từ 2026-10-19 đến 2026-12-08; 34 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 34 | +0,003 | 0,212 | 34 | −0,009 |
| momentum | 34 | +0,009 | 0,214 | 34 | +0,076 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 36 | 0,556 | 0,000 | 35 | 1,528 | 1,806 |
| balanced | ablation | liquidity | 36 | 0,560 | 0,111 | 34 | 1,528 | 1,556 |
| balanced | ablation | momentum | 36 | 0,543 | 0,250 | 35 | 1,583 | 1,667 |
| balanced | missing | one_missing_member | 1060 | 0,927 | 0,444 | 284 | 0,211 | 0,244 |
| balanced | single_factor | foreign | 36 | 0,390 | 0,111 | 35 | 2,444 | 2,278 |
| balanced | single_factor | liquidity | 36 | 0,283 | 0,000 | 36 | 3,056 | 2,889 |
| balanced | single_factor | momentum | 36 | 0,415 | 0,111 | 36 | 2,250 | 2,167 |
| balanced | weights | foreign+0.1 | 36 | 0,904 | 0,667 | 13 | 0,361 | 0,222 |
| balanced | weights | foreign-0.1 | 36 | 0,870 | 0,429 | 16 | 0,472 | 0,333 |
| balanced | weights | liquidity+0.1 | 36 | 0,874 | 0,429 | 15 | 0,472 | 0,306 |
| balanced | weights | liquidity-0.1 | 36 | 0,827 | 0,667 | 21 | 0,583 | 0,472 |
| balanced | weights | momentum | 36 | 0,750 | 0,375 | 27 | 0,750 | 0,889 |
| balanced | weights | momentum+0.1 | 36 | 0,904 | 0,667 | 13 | 0,361 | 0,222 |
| balanced | weights | momentum-0.1 | 36 | 0,843 | 0,333 | 18 | 0,583 | 0,417 |
| momentum | ablation | foreign | 36 | 0,621 | 0,250 | 34 | 1,361 | 1,278 |
| momentum | ablation | liquidity | 36 | 0,657 | 0,222 | 31 | 1,278 | 1,111 |
| momentum | ablation | momentum | 36 | 0,415 | 0,000 | 36 | 2,306 | 2,250 |
| momentum | missing | one_missing_member | 1060 | 0,918 | 0,571 | 347 | 0,291 | 0,225 |
| momentum | single_factor | foreign | 36 | 0,363 | 0,100 | 36 | 2,639 | 2,333 |
| momentum | single_factor | liquidity | 36 | 0,252 | 0,000 | 36 | 3,333 | 3,028 |
| momentum | single_factor | momentum | 36 | 0,521 | 0,250 | 36 | 1,833 | 1,611 |
| momentum | weights | balanced | 36 | 0,750 | 0,375 | 27 | 0,889 | 0,750 |
| momentum | weights | foreign+0.1 | 36 | 0,873 | 0,571 | 16 | 0,556 | 0,250 |
| momentum | weights | foreign-0.1 | 36 | 0,827 | 0,429 | 21 | 0,694 | 0,417 |
| momentum | weights | liquidity+0.1 | 36 | 0,846 | 0,429 | 19 | 0,639 | 0,333 |
| momentum | weights | liquidity-0.1 | 36 | 0,815 | 0,429 | 21 | 0,722 | 0,472 |
| momentum | weights | momentum+0.1 | 36 | 0,880 | 0,571 | 16 | 0,528 | 0,222 |
| momentum | weights | momentum-0.1 | 36 | 0,888 | 0,625 | 17 | 0,472 | 0,222 |

## Diễn giải

- balanced: Mô tả 34 cặp phiên: IC trung bình +0,003. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 34 cặp phiên: IC trung bình +0,009. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 4/1050 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
