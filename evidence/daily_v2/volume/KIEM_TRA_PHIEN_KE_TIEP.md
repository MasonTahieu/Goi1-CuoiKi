# Kiểm chứng phương pháp daily-v2

Rổ VN30; 38 phiên từ 2026-10-19 đến 2026-12-10; 36 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 36 | +0,006 | 0,209 | 36 | −0,013 |
| momentum | 36 | +0,010 | 0,210 | 36 | +0,025 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 38 | 0,570 | 0,000 | 36 | 1,474 | 1,737 |
| balanced | ablation | liquidity | 38 | 0,548 | 0,111 | 36 | 1,579 | 1,605 |
| balanced | ablation | momentum | 38 | 0,543 | 0,250 | 37 | 1,579 | 1,658 |
| balanced | missing | one_missing_member | 1118 | 0,926 | 0,444 | 306 | 0,211 | 0,251 |
| balanced | single_factor | foreign | 38 | 0,384 | 0,111 | 37 | 2,474 | 2,316 |
| balanced | single_factor | liquidity | 38 | 0,297 | 0,000 | 38 | 2,974 | 2,816 |
| balanced | single_factor | momentum | 38 | 0,415 | 0,111 | 38 | 2,237 | 2,158 |
| balanced | weights | foreign+0.1 | 38 | 0,892 | 0,667 | 15 | 0,395 | 0,263 |
| balanced | weights | foreign-0.1 | 38 | 0,877 | 0,429 | 16 | 0,447 | 0,316 |
| balanced | weights | liquidity+0.1 | 38 | 0,881 | 0,429 | 15 | 0,447 | 0,289 |
| balanced | weights | liquidity-0.1 | 38 | 0,818 | 0,667 | 23 | 0,605 | 0,500 |
| balanced | weights | momentum | 38 | 0,759 | 0,375 | 28 | 0,711 | 0,868 |
| balanced | weights | momentum+0.1 | 38 | 0,909 | 0,667 | 13 | 0,342 | 0,211 |
| balanced | weights | momentum-0.1 | 38 | 0,833 | 0,333 | 20 | 0,605 | 0,447 |
| momentum | ablation | foreign | 38 | 0,628 | 0,250 | 36 | 1,342 | 1,237 |
| momentum | ablation | liquidity | 38 | 0,650 | 0,222 | 33 | 1,316 | 1,132 |
| momentum | ablation | momentum | 38 | 0,420 | 0,000 | 38 | 2,289 | 2,211 |
| momentum | missing | one_missing_member | 1118 | 0,919 | 0,571 | 362 | 0,289 | 0,217 |
| momentum | single_factor | foreign | 38 | 0,358 | 0,100 | 38 | 2,684 | 2,368 |
| momentum | single_factor | liquidity | 38 | 0,266 | 0,000 | 38 | 3,263 | 2,947 |
| momentum | single_factor | momentum | 38 | 0,520 | 0,250 | 38 | 1,842 | 1,605 |
| momentum | weights | balanced | 38 | 0,759 | 0,375 | 28 | 0,868 | 0,711 |
| momentum | weights | foreign+0.1 | 38 | 0,875 | 0,571 | 17 | 0,553 | 0,237 |
| momentum | weights | foreign-0.1 | 38 | 0,823 | 0,429 | 23 | 0,711 | 0,421 |
| momentum | weights | liquidity+0.1 | 38 | 0,850 | 0,429 | 20 | 0,632 | 0,316 |
| momentum | weights | liquidity-0.1 | 38 | 0,813 | 0,429 | 22 | 0,737 | 0,474 |
| momentum | weights | momentum+0.1 | 38 | 0,882 | 0,571 | 17 | 0,526 | 0,211 |
| momentum | weights | momentum-0.1 | 38 | 0,889 | 0,625 | 18 | 0,474 | 0,211 |

## Diễn giải

- balanced: Mô tả 36 cặp phiên: IC trung bình +0,006. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 36 cặp phiên: IC trung bình +0,010. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 4/1110 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
