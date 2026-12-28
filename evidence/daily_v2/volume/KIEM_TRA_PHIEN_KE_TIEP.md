# Kiểm chứng phương pháp daily-v2

Rổ VN30; 50 phiên từ 2026-10-19 đến 2026-12-28; 48 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 48 | +0,014 | 0,218 | 48 | +0,128 |
| momentum | 48 | +0,023 | 0,222 | 48 | +0,129 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 50 | 0,567 | 0,000 | 47 | 1,480 | 1,740 |
| balanced | ablation | liquidity | 50 | 0,539 | 0,111 | 48 | 1,620 | 1,620 |
| balanced | ablation | momentum | 50 | 0,526 | 0,222 | 49 | 1,640 | 1,780 |
| balanced | missing | one_missing_member | 1470 | 0,926 | 0,444 | 404 | 0,218 | 0,243 |
| balanced | single_factor | foreign | 50 | 0,394 | 0,111 | 49 | 2,400 | 2,240 |
| balanced | single_factor | liquidity | 50 | 0,293 | 0,000 | 50 | 2,980 | 2,820 |
| balanced | single_factor | momentum | 50 | 0,417 | 0,111 | 50 | 2,240 | 2,140 |
| balanced | weights | foreign+0.1 | 50 | 0,898 | 0,667 | 19 | 0,380 | 0,240 |
| balanced | weights | foreign-0.1 | 50 | 0,886 | 0,429 | 20 | 0,420 | 0,280 |
| balanced | weights | liquidity+0.1 | 50 | 0,864 | 0,429 | 22 | 0,500 | 0,340 |
| balanced | weights | liquidity-0.1 | 50 | 0,829 | 0,667 | 29 | 0,580 | 0,460 |
| balanced | weights | momentum | 50 | 0,781 | 0,375 | 34 | 0,660 | 0,760 |
| balanced | weights | momentum+0.1 | 50 | 0,911 | 0,667 | 17 | 0,340 | 0,200 |
| balanced | weights | momentum-0.1 | 50 | 0,835 | 0,333 | 26 | 0,600 | 0,440 |
| momentum | ablation | foreign | 50 | 0,635 | 0,250 | 46 | 1,300 | 1,220 |
| momentum | ablation | liquidity | 50 | 0,632 | 0,222 | 45 | 1,320 | 1,220 |
| momentum | ablation | momentum | 50 | 0,414 | 0,000 | 50 | 2,280 | 2,320 |
| momentum | missing | one_missing_member | 1470 | 0,923 | 0,571 | 441 | 0,269 | 0,210 |
| momentum | single_factor | foreign | 50 | 0,372 | 0,100 | 50 | 2,560 | 2,300 |
| momentum | single_factor | liquidity | 50 | 0,261 | 0,000 | 50 | 3,240 | 2,980 |
| momentum | single_factor | momentum | 50 | 0,516 | 0,250 | 49 | 1,840 | 1,640 |
| momentum | weights | balanced | 50 | 0,781 | 0,375 | 34 | 0,760 | 0,660 |
| momentum | weights | foreign+0.1 | 50 | 0,875 | 0,571 | 22 | 0,520 | 0,260 |
| momentum | weights | foreign-0.1 | 50 | 0,836 | 0,429 | 28 | 0,640 | 0,400 |
| momentum | weights | liquidity+0.1 | 50 | 0,864 | 0,429 | 23 | 0,560 | 0,300 |
| momentum | weights | liquidity-0.1 | 50 | 0,815 | 0,429 | 29 | 0,700 | 0,480 |
| momentum | weights | momentum+0.1 | 50 | 0,897 | 0,571 | 20 | 0,440 | 0,200 |
| momentum | weights | momentum-0.1 | 50 | 0,909 | 0,625 | 20 | 0,380 | 0,180 |

## Diễn giải

- balanced: Mô tả 48 cặp phiên: IC trung bình +0,014. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 48 cặp phiên: IC trung bình +0,023. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 6/1470 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, SAB 2026-12-08, VNM 2026-10-22, VNM 2026-11-27). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
