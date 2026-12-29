# Kiểm chứng phương pháp daily-v2

Rổ VN30; 51 phiên từ 2026-10-19 đến 2026-12-29; 49 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 49 | +0,017 | 0,216 | 49 | +0,118 |
| momentum | 49 | +0,023 | 0,220 | 49 | +0,113 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 51 | 0,567 | 0,000 | 48 | 1,471 | 1,745 |
| balanced | ablation | liquidity | 51 | 0,537 | 0,111 | 49 | 1,627 | 1,627 |
| balanced | ablation | momentum | 51 | 0,532 | 0,222 | 50 | 1,608 | 1,765 |
| balanced | missing | one_missing_member | 1499 | 0,925 | 0,444 | 415 | 0,217 | 0,246 |
| balanced | single_factor | foreign | 51 | 0,391 | 0,111 | 50 | 2,412 | 2,255 |
| balanced | single_factor | liquidity | 51 | 0,296 | 0,000 | 51 | 2,961 | 2,804 |
| balanced | single_factor | momentum | 51 | 0,417 | 0,111 | 51 | 2,235 | 2,137 |
| balanced | weights | foreign+0.1 | 51 | 0,900 | 0,667 | 19 | 0,373 | 0,235 |
| balanced | weights | foreign-0.1 | 51 | 0,882 | 0,429 | 21 | 0,431 | 0,294 |
| balanced | weights | liquidity+0.1 | 51 | 0,867 | 0,429 | 22 | 0,490 | 0,333 |
| balanced | weights | liquidity-0.1 | 51 | 0,825 | 0,667 | 30 | 0,588 | 0,471 |
| balanced | weights | momentum | 51 | 0,779 | 0,375 | 35 | 0,667 | 0,765 |
| balanced | weights | momentum+0.1 | 51 | 0,906 | 0,667 | 18 | 0,353 | 0,216 |
| balanced | weights | momentum-0.1 | 51 | 0,838 | 0,333 | 26 | 0,588 | 0,431 |
| momentum | ablation | foreign | 51 | 0,635 | 0,250 | 47 | 1,294 | 1,216 |
| momentum | ablation | liquidity | 51 | 0,639 | 0,222 | 45 | 1,294 | 1,196 |
| momentum | ablation | momentum | 51 | 0,417 | 0,000 | 51 | 2,255 | 2,314 |
| momentum | missing | one_missing_member | 1499 | 0,923 | 0,571 | 446 | 0,267 | 0,209 |
| momentum | single_factor | foreign | 51 | 0,370 | 0,100 | 51 | 2,569 | 2,314 |
| momentum | single_factor | liquidity | 51 | 0,264 | 0,000 | 51 | 3,216 | 2,961 |
| momentum | single_factor | momentum | 51 | 0,519 | 0,250 | 50 | 1,824 | 1,627 |
| momentum | weights | balanced | 51 | 0,779 | 0,375 | 35 | 0,765 | 0,667 |
| momentum | weights | foreign+0.1 | 51 | 0,878 | 0,571 | 22 | 0,510 | 0,255 |
| momentum | weights | foreign-0.1 | 51 | 0,839 | 0,429 | 28 | 0,627 | 0,392 |
| momentum | weights | liquidity+0.1 | 51 | 0,867 | 0,429 | 23 | 0,549 | 0,294 |
| momentum | weights | liquidity-0.1 | 51 | 0,819 | 0,429 | 29 | 0,686 | 0,471 |
| momentum | weights | momentum+0.1 | 51 | 0,899 | 0,571 | 20 | 0,431 | 0,196 |
| momentum | weights | momentum-0.1 | 51 | 0,911 | 0,625 | 20 | 0,373 | 0,176 |

## Diễn giải

- balanced: Mô tả 49 cặp phiên: IC trung bình +0,017. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 49 cặp phiên: IC trung bình +0,023. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 7/1500 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, SAB 2026-12-08, SHB 2026-12-09, VNM 2026-10-22, VNM 2026-11-27). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
