# Kiểm chứng phương pháp daily-v2

Rổ VN30; 45 phiên từ 2026-10-19 đến 2026-12-21; 43 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 43 | +0,009 | 0,215 | 43 | +0,067 |
| momentum | 43 | +0,018 | 0,209 | 43 | +0,114 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 45 | 0,569 | 0,000 | 42 | 1,511 | 1,689 |
| balanced | ablation | liquidity | 45 | 0,542 | 0,100 | 43 | 1,644 | 1,600 |
| balanced | ablation | momentum | 45 | 0,543 | 0,250 | 44 | 1,600 | 1,644 |
| balanced | missing | one_missing_member | 1323 | 0,925 | 0,444 | 376 | 0,231 | 0,236 |
| balanced | single_factor | foreign | 45 | 0,400 | 0,111 | 44 | 2,400 | 2,200 |
| balanced | single_factor | liquidity | 45 | 0,301 | 0,000 | 45 | 2,956 | 2,756 |
| balanced | single_factor | momentum | 45 | 0,419 | 0,111 | 45 | 2,244 | 2,111 |
| balanced | weights | foreign+0.1 | 45 | 0,905 | 0,667 | 17 | 0,378 | 0,200 |
| balanced | weights | foreign-0.1 | 45 | 0,870 | 0,429 | 21 | 0,489 | 0,311 |
| balanced | weights | liquidity+0.1 | 45 | 0,859 | 0,429 | 22 | 0,533 | 0,333 |
| balanced | weights | liquidity-0.1 | 45 | 0,835 | 0,667 | 26 | 0,578 | 0,422 |
| balanced | weights | momentum | 45 | 0,771 | 0,375 | 33 | 0,733 | 0,733 |
| balanced | weights | momentum+0.1 | 45 | 0,905 | 0,667 | 17 | 0,378 | 0,200 |
| balanced | weights | momentum-0.1 | 45 | 0,848 | 0,333 | 23 | 0,578 | 0,378 |
| momentum | ablation | foreign | 45 | 0,642 | 0,250 | 42 | 1,200 | 1,200 |
| momentum | ablation | liquidity | 45 | 0,642 | 0,222 | 40 | 1,244 | 1,200 |
| momentum | ablation | momentum | 45 | 0,424 | 0,000 | 45 | 2,200 | 2,244 |
| momentum | missing | one_missing_member | 1323 | 0,921 | 0,500 | 409 | 0,243 | 0,244 |
| momentum | single_factor | foreign | 45 | 0,371 | 0,100 | 45 | 2,533 | 2,333 |
| momentum | single_factor | liquidity | 45 | 0,270 | 0,000 | 45 | 3,133 | 2,933 |
| momentum | single_factor | momentum | 45 | 0,532 | 0,250 | 44 | 1,711 | 1,578 |
| momentum | weights | balanced | 45 | 0,771 | 0,375 | 33 | 0,733 | 0,733 |
| momentum | weights | foreign+0.1 | 45 | 0,874 | 0,571 | 20 | 0,489 | 0,289 |
| momentum | weights | foreign-0.1 | 45 | 0,835 | 0,429 | 25 | 0,600 | 0,422 |
| momentum | weights | liquidity+0.1 | 45 | 0,861 | 0,429 | 21 | 0,533 | 0,333 |
| momentum | weights | liquidity-0.1 | 45 | 0,825 | 0,429 | 24 | 0,644 | 0,467 |
| momentum | weights | momentum+0.1 | 45 | 0,902 | 0,571 | 17 | 0,400 | 0,200 |
| momentum | weights | momentum-0.1 | 45 | 0,911 | 0,667 | 18 | 0,333 | 0,200 |

## Diễn giải

- balanced: Mô tả 43 cặp phiên: IC trung bình +0,009. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 43 cặp phiên: IC trung bình +0,018. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 5/1320 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22, VNM 2026-11-27). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
