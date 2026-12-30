# Kiểm chứng phương pháp daily-v2

Rổ VN30; 52 phiên từ 2026-10-19 đến 2026-12-30; 50 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 50 | +0,013 | 0,216 | 50 | +0,110 |
| momentum | 50 | +0,020 | 0,218 | 50 | +0,103 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 52 | 0,565 | 0,000 | 49 | 1,481 | 1,769 |
| balanced | ablation | liquidity | 52 | 0,537 | 0,111 | 50 | 1,635 | 1,635 |
| balanced | ablation | momentum | 52 | 0,533 | 0,222 | 51 | 1,615 | 1,750 |
| balanced | missing | one_missing_member | 1528 | 0,925 | 0,444 | 431 | 0,219 | 0,246 |
| balanced | single_factor | foreign | 52 | 0,388 | 0,111 | 51 | 2,442 | 2,269 |
| balanced | single_factor | liquidity | 52 | 0,301 | 0,000 | 52 | 2,942 | 2,769 |
| balanced | single_factor | momentum | 52 | 0,413 | 0,111 | 52 | 2,269 | 2,154 |
| balanced | weights | foreign+0.1 | 52 | 0,893 | 0,571 | 20 | 0,404 | 0,250 |
| balanced | weights | foreign-0.1 | 52 | 0,881 | 0,429 | 22 | 0,442 | 0,288 |
| balanced | weights | liquidity+0.1 | 52 | 0,866 | 0,429 | 23 | 0,500 | 0,327 |
| balanced | weights | liquidity-0.1 | 52 | 0,821 | 0,571 | 31 | 0,615 | 0,481 |
| balanced | weights | momentum | 52 | 0,775 | 0,375 | 36 | 0,692 | 0,769 |
| balanced | weights | momentum+0.1 | 52 | 0,905 | 0,667 | 19 | 0,365 | 0,212 |
| balanced | weights | momentum-0.1 | 52 | 0,838 | 0,333 | 27 | 0,596 | 0,423 |
| momentum | ablation | foreign | 52 | 0,628 | 0,250 | 48 | 1,327 | 1,250 |
| momentum | ablation | liquidity | 52 | 0,640 | 0,222 | 46 | 1,288 | 1,192 |
| momentum | ablation | momentum | 52 | 0,414 | 0,000 | 52 | 2,269 | 2,327 |
| momentum | missing | one_missing_member | 1528 | 0,924 | 0,571 | 452 | 0,265 | 0,209 |
| momentum | single_factor | foreign | 52 | 0,367 | 0,100 | 52 | 2,577 | 2,327 |
| momentum | single_factor | liquidity | 52 | 0,264 | 0,000 | 52 | 3,212 | 2,962 |
| momentum | single_factor | momentum | 52 | 0,517 | 0,250 | 51 | 1,827 | 1,635 |
| momentum | weights | balanced | 52 | 0,775 | 0,375 | 36 | 0,769 | 0,692 |
| momentum | weights | foreign+0.1 | 52 | 0,880 | 0,571 | 22 | 0,500 | 0,250 |
| momentum | weights | foreign-0.1 | 52 | 0,835 | 0,429 | 29 | 0,635 | 0,404 |
| momentum | weights | liquidity+0.1 | 52 | 0,863 | 0,429 | 24 | 0,558 | 0,308 |
| momentum | weights | liquidity-0.1 | 52 | 0,822 | 0,429 | 29 | 0,673 | 0,462 |
| momentum | weights | momentum+0.1 | 52 | 0,901 | 0,571 | 20 | 0,423 | 0,192 |
| momentum | weights | momentum-0.1 | 52 | 0,913 | 0,625 | 20 | 0,365 | 0,173 |

## Diễn giải

- balanced: Mô tả 50 cặp phiên: IC trung bình +0,013. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 50 cặp phiên: IC trung bình +0,020. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 7/1530 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, SAB 2026-12-08, SHB 2026-12-09, VNM 2026-10-22, VNM 2026-11-27). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
