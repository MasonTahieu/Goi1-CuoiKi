# Kiểm chứng phương pháp daily-v2

Rổ VN30; 48 phiên từ 2026-10-19 đến 2026-12-24; 46 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 46 | +0,024 | 0,215 | 46 | +0,172 |
| momentum | 46 | +0,037 | 0,216 | 46 | +0,219 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 48 | 0,563 | 0,000 | 45 | 1,542 | 1,729 |
| balanced | ablation | liquidity | 48 | 0,534 | 0,100 | 46 | 1,688 | 1,625 |
| balanced | ablation | momentum | 48 | 0,534 | 0,222 | 47 | 1,646 | 1,708 |
| balanced | missing | one_missing_member | 1411 | 0,924 | 0,444 | 412 | 0,235 | 0,236 |
| balanced | single_factor | foreign | 48 | 0,397 | 0,111 | 47 | 2,417 | 2,208 |
| balanced | single_factor | liquidity | 48 | 0,299 | 0,000 | 48 | 2,979 | 2,771 |
| balanced | single_factor | momentum | 48 | 0,412 | 0,111 | 48 | 2,292 | 2,146 |
| balanced | weights | foreign+0.1 | 48 | 0,893 | 0,667 | 20 | 0,417 | 0,229 |
| balanced | weights | foreign-0.1 | 48 | 0,875 | 0,429 | 22 | 0,479 | 0,292 |
| balanced | weights | liquidity+0.1 | 48 | 0,852 | 0,429 | 24 | 0,562 | 0,354 |
| balanced | weights | liquidity-0.1 | 48 | 0,828 | 0,667 | 29 | 0,604 | 0,438 |
| balanced | weights | momentum | 48 | 0,773 | 0,375 | 35 | 0,729 | 0,729 |
| balanced | weights | momentum+0.1 | 48 | 0,900 | 0,667 | 19 | 0,396 | 0,208 |
| balanced | weights | momentum-0.1 | 48 | 0,835 | 0,333 | 26 | 0,625 | 0,417 |
| momentum | ablation | foreign | 48 | 0,629 | 0,250 | 45 | 1,271 | 1,250 |
| momentum | ablation | liquidity | 48 | 0,635 | 0,222 | 43 | 1,271 | 1,229 |
| momentum | ablation | momentum | 48 | 0,418 | 0,000 | 48 | 2,250 | 2,312 |
| momentum | missing | one_missing_member | 1411 | 0,922 | 0,500 | 434 | 0,245 | 0,236 |
| momentum | single_factor | foreign | 48 | 0,374 | 0,100 | 48 | 2,521 | 2,312 |
| momentum | single_factor | liquidity | 48 | 0,267 | 0,000 | 48 | 3,167 | 2,958 |
| momentum | single_factor | momentum | 48 | 0,521 | 0,250 | 47 | 1,771 | 1,625 |
| momentum | weights | balanced | 48 | 0,773 | 0,375 | 35 | 0,729 | 0,729 |
| momentum | weights | foreign+0.1 | 48 | 0,871 | 0,571 | 22 | 0,500 | 0,292 |
| momentum | weights | foreign-0.1 | 48 | 0,835 | 0,429 | 27 | 0,604 | 0,417 |
| momentum | weights | liquidity+0.1 | 48 | 0,860 | 0,429 | 23 | 0,542 | 0,333 |
| momentum | weights | liquidity-0.1 | 48 | 0,818 | 0,429 | 27 | 0,667 | 0,479 |
| momentum | weights | momentum+0.1 | 48 | 0,901 | 0,571 | 19 | 0,396 | 0,208 |
| momentum | weights | momentum-0.1 | 48 | 0,913 | 0,667 | 19 | 0,333 | 0,188 |

## Diễn giải

- balanced: Mô tả 46 cặp phiên: IC trung bình +0,024. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 46 cặp phiên: IC trung bình +0,037. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 5/1410 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22, VNM 2026-11-27). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
