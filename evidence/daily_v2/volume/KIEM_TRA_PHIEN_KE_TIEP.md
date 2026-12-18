# Kiểm chứng phương pháp daily-v2

Rổ VN30; 44 phiên từ 2026-10-19 đến 2026-12-18; 42 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 42 | +0,006 | 0,216 | 42 | +0,058 |
| momentum | 42 | +0,014 | 0,210 | 42 | +0,083 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 44 | 0,571 | 0,000 | 41 | 1,477 | 1,705 |
| balanced | ablation | liquidity | 44 | 0,541 | 0,111 | 42 | 1,614 | 1,614 |
| balanced | ablation | momentum | 44 | 0,542 | 0,250 | 43 | 1,568 | 1,682 |
| balanced | missing | one_missing_member | 1294 | 0,926 | 0,444 | 349 | 0,216 | 0,245 |
| balanced | single_factor | foreign | 44 | 0,398 | 0,111 | 43 | 2,386 | 2,227 |
| balanced | single_factor | liquidity | 44 | 0,302 | 0,000 | 44 | 2,932 | 2,773 |
| balanced | single_factor | momentum | 44 | 0,417 | 0,111 | 44 | 2,227 | 2,136 |
| balanced | weights | foreign+0.1 | 44 | 0,903 | 0,667 | 16 | 0,364 | 0,227 |
| balanced | weights | foreign-0.1 | 44 | 0,874 | 0,429 | 19 | 0,455 | 0,318 |
| balanced | weights | liquidity+0.1 | 44 | 0,871 | 0,429 | 19 | 0,477 | 0,318 |
| balanced | weights | liquidity-0.1 | 44 | 0,824 | 0,667 | 26 | 0,591 | 0,477 |
| balanced | weights | momentum | 44 | 0,765 | 0,375 | 32 | 0,705 | 0,818 |
| balanced | weights | momentum+0.1 | 44 | 0,910 | 0,667 | 15 | 0,341 | 0,205 |
| balanced | weights | momentum-0.1 | 44 | 0,845 | 0,333 | 22 | 0,568 | 0,409 |
| momentum | ablation | foreign | 44 | 0,639 | 0,250 | 41 | 1,273 | 1,205 |
| momentum | ablation | liquidity | 44 | 0,642 | 0,222 | 39 | 1,295 | 1,182 |
| momentum | ablation | momentum | 44 | 0,422 | 0,000 | 44 | 2,250 | 2,250 |
| momentum | missing | one_missing_member | 1294 | 0,923 | 0,571 | 392 | 0,273 | 0,211 |
| momentum | single_factor | foreign | 44 | 0,369 | 0,100 | 44 | 2,591 | 2,318 |
| momentum | single_factor | liquidity | 44 | 0,268 | 0,000 | 44 | 3,205 | 2,932 |
| momentum | single_factor | momentum | 44 | 0,526 | 0,250 | 43 | 1,795 | 1,591 |
| momentum | weights | balanced | 44 | 0,765 | 0,375 | 32 | 0,818 | 0,705 |
| momentum | weights | foreign+0.1 | 44 | 0,877 | 0,571 | 19 | 0,523 | 0,250 |
| momentum | weights | foreign-0.1 | 44 | 0,832 | 0,429 | 25 | 0,659 | 0,409 |
| momentum | weights | liquidity+0.1 | 44 | 0,857 | 0,429 | 21 | 0,591 | 0,318 |
| momentum | weights | liquidity-0.1 | 44 | 0,824 | 0,429 | 24 | 0,682 | 0,455 |
| momentum | weights | momentum+0.1 | 44 | 0,898 | 0,571 | 17 | 0,455 | 0,182 |
| momentum | weights | momentum-0.1 | 44 | 0,901 | 0,625 | 19 | 0,409 | 0,205 |

## Diễn giải

- balanced: Mô tả 42 cặp phiên: IC trung bình +0,006. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 42 cặp phiên: IC trung bình +0,014. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 5/1290 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22, VNM 2026-11-27). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
