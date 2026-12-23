# Kiểm chứng phương pháp daily-v2

Rổ VN30; 47 phiên từ 2026-10-19 đến 2026-12-23; 45 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 45 | +0,019 | 0,215 | 45 | +0,142 |
| momentum | 45 | +0,029 | 0,213 | 45 | +0,176 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 47 | 0,569 | 0,000 | 44 | 1,489 | 1,702 |
| balanced | ablation | liquidity | 47 | 0,542 | 0,111 | 45 | 1,617 | 1,596 |
| balanced | ablation | momentum | 47 | 0,537 | 0,250 | 46 | 1,596 | 1,702 |
| balanced | missing | one_missing_member | 1382 | 0,925 | 0,444 | 384 | 0,221 | 0,244 |
| balanced | single_factor | foreign | 47 | 0,399 | 0,111 | 46 | 2,383 | 2,213 |
| balanced | single_factor | liquidity | 47 | 0,299 | 0,000 | 47 | 2,957 | 2,787 |
| balanced | single_factor | momentum | 47 | 0,415 | 0,111 | 47 | 2,255 | 2,149 |
| balanced | weights | foreign+0.1 | 47 | 0,898 | 0,667 | 18 | 0,383 | 0,234 |
| balanced | weights | foreign-0.1 | 47 | 0,879 | 0,429 | 20 | 0,447 | 0,298 |
| balanced | weights | liquidity+0.1 | 47 | 0,863 | 0,429 | 21 | 0,511 | 0,340 |
| balanced | weights | liquidity-0.1 | 47 | 0,825 | 0,667 | 28 | 0,596 | 0,468 |
| balanced | weights | momentum | 47 | 0,774 | 0,375 | 33 | 0,681 | 0,787 |
| balanced | weights | momentum+0.1 | 47 | 0,912 | 0,667 | 16 | 0,340 | 0,191 |
| balanced | weights | momentum-0.1 | 47 | 0,831 | 0,333 | 25 | 0,617 | 0,447 |
| momentum | ablation | foreign | 47 | 0,635 | 0,250 | 44 | 1,298 | 1,213 |
| momentum | ablation | liquidity | 47 | 0,640 | 0,222 | 42 | 1,298 | 1,191 |
| momentum | ablation | momentum | 47 | 0,421 | 0,000 | 47 | 2,255 | 2,255 |
| momentum | missing | one_missing_member | 1382 | 0,923 | 0,571 | 417 | 0,274 | 0,205 |
| momentum | single_factor | foreign | 47 | 0,376 | 0,100 | 47 | 2,553 | 2,277 |
| momentum | single_factor | liquidity | 47 | 0,267 | 0,000 | 47 | 3,213 | 2,936 |
| momentum | single_factor | momentum | 47 | 0,520 | 0,250 | 46 | 1,830 | 1,617 |
| momentum | weights | balanced | 47 | 0,774 | 0,375 | 33 | 0,787 | 0,681 |
| momentum | weights | foreign+0.1 | 47 | 0,874 | 0,571 | 21 | 0,532 | 0,255 |
| momentum | weights | foreign-0.1 | 47 | 0,839 | 0,429 | 26 | 0,638 | 0,383 |
| momentum | weights | liquidity+0.1 | 47 | 0,863 | 0,429 | 22 | 0,574 | 0,298 |
| momentum | weights | liquidity-0.1 | 47 | 0,824 | 0,429 | 26 | 0,681 | 0,447 |
| momentum | weights | momentum+0.1 | 47 | 0,901 | 0,571 | 18 | 0,447 | 0,170 |
| momentum | weights | momentum-0.1 | 47 | 0,903 | 0,625 | 20 | 0,404 | 0,191 |

## Diễn giải

- balanced: Mô tả 45 cặp phiên: IC trung bình +0,019. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 45 cặp phiên: IC trung bình +0,029. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 5/1380 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22, VNM 2026-11-27). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
