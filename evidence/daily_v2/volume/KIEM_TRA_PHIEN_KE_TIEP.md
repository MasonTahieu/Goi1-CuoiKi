# Kiểm chứng phương pháp daily-v2

Rổ VN30; 53 phiên từ 2026-10-19 đến 2026-12-31; 51 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 51 | +0,020 | 0,220 | 51 | +0,127 |
| momentum | 51 | +0,025 | 0,219 | 51 | +0,110 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 53 | 0,559 | 0,000 | 50 | 1,509 | 1,792 |
| balanced | ablation | liquidity | 53 | 0,537 | 0,111 | 51 | 1,623 | 1,642 |
| balanced | ablation | momentum | 53 | 0,535 | 0,222 | 52 | 1,604 | 1,736 |
| balanced | missing | one_missing_member | 1557 | 0,926 | 0,444 | 436 | 0,218 | 0,245 |
| balanced | single_factor | foreign | 53 | 0,382 | 0,111 | 52 | 2,472 | 2,302 |
| balanced | single_factor | liquidity | 53 | 0,304 | 0,000 | 53 | 2,925 | 2,755 |
| balanced | single_factor | momentum | 53 | 0,410 | 0,111 | 53 | 2,283 | 2,170 |
| balanced | weights | foreign+0.1 | 53 | 0,895 | 0,571 | 20 | 0,396 | 0,245 |
| balanced | weights | foreign-0.1 | 53 | 0,883 | 0,429 | 22 | 0,434 | 0,283 |
| balanced | weights | liquidity+0.1 | 53 | 0,869 | 0,429 | 23 | 0,491 | 0,321 |
| balanced | weights | liquidity-0.1 | 53 | 0,818 | 0,571 | 32 | 0,623 | 0,491 |
| balanced | weights | momentum | 53 | 0,779 | 0,375 | 36 | 0,679 | 0,755 |
| balanced | weights | momentum+0.1 | 53 | 0,907 | 0,667 | 19 | 0,358 | 0,208 |
| balanced | weights | momentum-0.1 | 53 | 0,841 | 0,333 | 27 | 0,585 | 0,415 |
| momentum | ablation | foreign | 53 | 0,624 | 0,250 | 49 | 1,340 | 1,264 |
| momentum | ablation | liquidity | 53 | 0,640 | 0,222 | 47 | 1,283 | 1,189 |
| momentum | ablation | momentum | 53 | 0,419 | 0,000 | 53 | 2,245 | 2,302 |
| momentum | missing | one_missing_member | 1557 | 0,924 | 0,571 | 457 | 0,263 | 0,210 |
| momentum | single_factor | foreign | 53 | 0,362 | 0,100 | 53 | 2,604 | 2,358 |
| momentum | single_factor | liquidity | 53 | 0,267 | 0,000 | 53 | 3,189 | 2,943 |
| momentum | single_factor | momentum | 53 | 0,512 | 0,250 | 52 | 1,849 | 1,660 |
| momentum | weights | balanced | 53 | 0,779 | 0,375 | 36 | 0,755 | 0,679 |
| momentum | weights | foreign+0.1 | 53 | 0,876 | 0,571 | 23 | 0,509 | 0,264 |
| momentum | weights | foreign-0.1 | 53 | 0,832 | 0,429 | 30 | 0,642 | 0,415 |
| momentum | weights | liquidity+0.1 | 53 | 0,866 | 0,429 | 24 | 0,547 | 0,302 |
| momentum | weights | liquidity-0.1 | 53 | 0,819 | 0,429 | 30 | 0,679 | 0,472 |
| momentum | weights | momentum+0.1 | 53 | 0,903 | 0,571 | 20 | 0,415 | 0,189 |
| momentum | weights | momentum-0.1 | 53 | 0,914 | 0,625 | 20 | 0,358 | 0,170 |

## Diễn giải

- balanced: Mô tả 51 cặp phiên: IC trung bình +0,020. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 51 cặp phiên: IC trung bình +0,025. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 7/1560 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, SAB 2026-12-08, SHB 2026-12-09, VNM 2026-10-22, VNM 2026-11-27). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
