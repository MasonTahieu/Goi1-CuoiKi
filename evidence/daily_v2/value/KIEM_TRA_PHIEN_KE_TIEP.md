# Kiểm chứng phương pháp daily-v2

Rổ VN30; 53 phiên từ 2026-10-19 đến 2026-12-31; 51 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 51 | +0,020 | 0,220 | 51 | +0,120 |
| momentum | 51 | +0,025 | 0,219 | 51 | +0,116 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 53 | 0,560 | 0,000 | 50 | 1,528 | 1,774 |
| balanced | ablation | liquidity | 53 | 0,538 | 0,100 | 51 | 1,623 | 1,679 |
| balanced | ablation | momentum | 53 | 0,538 | 0,222 | 52 | 1,623 | 1,698 |
| balanced | missing | one_missing_member | 1557 | 0,925 | 0,444 | 454 | 0,232 | 0,236 |
| balanced | single_factor | foreign | 53 | 0,384 | 0,111 | 52 | 2,491 | 2,283 |
| balanced | single_factor | liquidity | 53 | 0,304 | 0,000 | 53 | 2,943 | 2,736 |
| balanced | single_factor | momentum | 53 | 0,407 | 0,111 | 53 | 2,321 | 2,170 |
| balanced | weights | foreign+0.1 | 53 | 0,895 | 0,571 | 21 | 0,415 | 0,226 |
| balanced | weights | foreign-0.1 | 53 | 0,877 | 0,429 | 24 | 0,472 | 0,283 |
| balanced | weights | liquidity+0.1 | 53 | 0,863 | 0,429 | 25 | 0,528 | 0,321 |
| balanced | weights | liquidity-0.1 | 53 | 0,824 | 0,571 | 32 | 0,623 | 0,453 |
| balanced | weights | momentum | 53 | 0,780 | 0,375 | 37 | 0,717 | 0,698 |
| balanced | weights | momentum+0.1 | 53 | 0,900 | 0,667 | 21 | 0,396 | 0,208 |
| balanced | weights | momentum-0.1 | 53 | 0,847 | 0,333 | 27 | 0,585 | 0,377 |
| momentum | ablation | foreign | 53 | 0,627 | 0,250 | 49 | 1,283 | 1,264 |
| momentum | ablation | liquidity | 53 | 0,640 | 0,222 | 47 | 1,245 | 1,208 |
| momentum | ablation | momentum | 53 | 0,422 | 0,000 | 53 | 2,208 | 2,302 |
| momentum | missing | one_missing_member | 1557 | 0,923 | 0,500 | 469 | 0,240 | 0,239 |
| momentum | single_factor | foreign | 53 | 0,363 | 0,100 | 53 | 2,566 | 2,377 |
| momentum | single_factor | liquidity | 53 | 0,269 | 0,000 | 53 | 3,132 | 2,943 |
| momentum | single_factor | momentum | 53 | 0,514 | 0,250 | 52 | 1,792 | 1,660 |
| momentum | weights | balanced | 53 | 0,780 | 0,375 | 37 | 0,698 | 0,717 |
| momentum | weights | foreign+0.1 | 53 | 0,864 | 0,571 | 25 | 0,509 | 0,321 |
| momentum | weights | foreign-0.1 | 53 | 0,832 | 0,429 | 30 | 0,604 | 0,434 |
| momentum | weights | liquidity+0.1 | 53 | 0,867 | 0,429 | 24 | 0,509 | 0,321 |
| momentum | weights | liquidity-0.1 | 53 | 0,817 | 0,429 | 30 | 0,660 | 0,491 |
| momentum | weights | momentum+0.1 | 53 | 0,904 | 0,571 | 20 | 0,377 | 0,208 |
| momentum | weights | momentum-0.1 | 53 | 0,921 | 0,667 | 19 | 0,302 | 0,170 |

## Diễn giải

- balanced: Mô tả 51 cặp phiên: IC trung bình +0,020. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 51 cặp phiên: IC trung bình +0,025. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 7/1560 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, SAB 2026-12-08, SHB 2026-12-09, VNM 2026-10-22, VNM 2026-11-27). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
