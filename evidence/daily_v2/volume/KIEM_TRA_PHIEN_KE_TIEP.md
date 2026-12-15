# Kiểm chứng phương pháp daily-v2

Rổ VN30; 40 phiên từ 2026-10-19 đến 2026-12-14; 38 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 38 | +0,011 | 0,208 | 38 | +0,049 |
| momentum | 38 | +0,014 | 0,208 | 38 | +0,095 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 40 | 0,567 | 0,000 | 38 | 1,500 | 1,725 |
| balanced | ablation | liquidity | 40 | 0,541 | 0,111 | 38 | 1,625 | 1,625 |
| balanced | ablation | momentum | 40 | 0,545 | 0,250 | 39 | 1,575 | 1,650 |
| balanced | missing | one_missing_member | 1176 | 0,925 | 0,444 | 329 | 0,220 | 0,247 |
| balanced | single_factor | foreign | 40 | 0,395 | 0,111 | 39 | 2,425 | 2,250 |
| balanced | single_factor | liquidity | 40 | 0,307 | 0,000 | 40 | 2,925 | 2,750 |
| balanced | single_factor | momentum | 40 | 0,415 | 0,111 | 40 | 2,250 | 2,150 |
| balanced | weights | foreign+0.1 | 40 | 0,893 | 0,667 | 16 | 0,400 | 0,250 |
| balanced | weights | foreign-0.1 | 40 | 0,879 | 0,429 | 17 | 0,450 | 0,300 |
| balanced | weights | liquidity+0.1 | 40 | 0,883 | 0,429 | 16 | 0,450 | 0,275 |
| balanced | weights | liquidity-0.1 | 40 | 0,823 | 0,667 | 24 | 0,600 | 0,475 |
| balanced | weights | momentum | 40 | 0,758 | 0,375 | 30 | 0,725 | 0,850 |
| balanced | weights | momentum+0.1 | 40 | 0,910 | 0,667 | 14 | 0,350 | 0,200 |
| balanced | weights | momentum-0.1 | 40 | 0,838 | 0,333 | 21 | 0,600 | 0,425 |
| momentum | ablation | foreign | 40 | 0,630 | 0,250 | 38 | 1,325 | 1,225 |
| momentum | ablation | liquidity | 40 | 0,648 | 0,222 | 35 | 1,300 | 1,150 |
| momentum | ablation | momentum | 40 | 0,420 | 0,000 | 40 | 2,275 | 2,225 |
| momentum | missing | one_missing_member | 1176 | 0,920 | 0,571 | 372 | 0,283 | 0,215 |
| momentum | single_factor | foreign | 40 | 0,368 | 0,100 | 40 | 2,625 | 2,325 |
| momentum | single_factor | liquidity | 40 | 0,269 | 0,000 | 40 | 3,225 | 2,925 |
| momentum | single_factor | momentum | 40 | 0,522 | 0,250 | 40 | 1,825 | 1,600 |
| momentum | weights | balanced | 40 | 0,758 | 0,375 | 30 | 0,850 | 0,725 |
| momentum | weights | foreign+0.1 | 40 | 0,882 | 0,571 | 17 | 0,525 | 0,225 |
| momentum | weights | foreign-0.1 | 40 | 0,824 | 0,429 | 24 | 0,700 | 0,425 |
| momentum | weights | liquidity+0.1 | 40 | 0,857 | 0,429 | 20 | 0,600 | 0,300 |
| momentum | weights | liquidity-0.1 | 40 | 0,814 | 0,429 | 23 | 0,725 | 0,475 |
| momentum | weights | momentum+0.1 | 40 | 0,888 | 0,571 | 17 | 0,500 | 0,200 |
| momentum | weights | momentum-0.1 | 40 | 0,895 | 0,625 | 18 | 0,450 | 0,200 |

## Diễn giải

- balanced: Mô tả 38 cặp phiên: IC trung bình +0,011. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 38 cặp phiên: IC trung bình +0,014. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 4/1170 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
