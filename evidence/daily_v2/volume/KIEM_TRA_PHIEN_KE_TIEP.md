# Kiểm chứng phương pháp daily-v2

Rổ VN30; 43 phiên từ 2026-10-19 đến 2026-12-17; 41 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 41 | +0,013 | 0,213 | 41 | +0,081 |
| momentum | 41 | +0,019 | 0,210 | 41 | +0,105 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 43 | 0,576 | 0,000 | 40 | 1,465 | 1,674 |
| balanced | ablation | liquidity | 43 | 0,538 | 0,111 | 41 | 1,628 | 1,628 |
| balanced | ablation | momentum | 43 | 0,546 | 0,250 | 42 | 1,558 | 1,651 |
| balanced | missing | one_missing_member | 1265 | 0,926 | 0,444 | 344 | 0,217 | 0,247 |
| balanced | single_factor | foreign | 43 | 0,398 | 0,111 | 42 | 2,395 | 2,233 |
| balanced | single_factor | liquidity | 43 | 0,303 | 0,000 | 43 | 2,930 | 2,767 |
| balanced | single_factor | momentum | 43 | 0,411 | 0,111 | 43 | 2,256 | 2,163 |
| balanced | weights | foreign+0.1 | 43 | 0,900 | 0,667 | 16 | 0,372 | 0,233 |
| balanced | weights | foreign-0.1 | 43 | 0,879 | 0,429 | 18 | 0,442 | 0,302 |
| balanced | weights | liquidity+0.1 | 43 | 0,875 | 0,429 | 18 | 0,465 | 0,302 |
| balanced | weights | liquidity-0.1 | 43 | 0,828 | 0,667 | 25 | 0,581 | 0,465 |
| balanced | weights | momentum | 43 | 0,767 | 0,375 | 31 | 0,698 | 0,814 |
| balanced | weights | momentum+0.1 | 43 | 0,916 | 0,667 | 14 | 0,326 | 0,186 |
| balanced | weights | momentum-0.1 | 43 | 0,841 | 0,333 | 22 | 0,581 | 0,419 |
| momentum | ablation | foreign | 43 | 0,638 | 0,250 | 40 | 1,279 | 1,209 |
| momentum | ablation | liquidity | 43 | 0,642 | 0,222 | 38 | 1,302 | 1,186 |
| momentum | ablation | momentum | 43 | 0,427 | 0,000 | 43 | 2,233 | 2,209 |
| momentum | missing | one_missing_member | 1265 | 0,922 | 0,571 | 387 | 0,275 | 0,212 |
| momentum | single_factor | foreign | 43 | 0,372 | 0,100 | 43 | 2,581 | 2,302 |
| momentum | single_factor | liquidity | 43 | 0,268 | 0,000 | 43 | 3,209 | 2,930 |
| momentum | single_factor | momentum | 43 | 0,515 | 0,250 | 43 | 1,837 | 1,628 |
| momentum | weights | balanced | 43 | 0,767 | 0,375 | 31 | 0,814 | 0,698 |
| momentum | weights | foreign+0.1 | 43 | 0,882 | 0,571 | 18 | 0,512 | 0,233 |
| momentum | weights | foreign-0.1 | 43 | 0,828 | 0,429 | 25 | 0,674 | 0,419 |
| momentum | weights | liquidity+0.1 | 43 | 0,854 | 0,429 | 21 | 0,605 | 0,326 |
| momentum | weights | liquidity-0.1 | 43 | 0,820 | 0,429 | 24 | 0,698 | 0,465 |
| momentum | weights | momentum+0.1 | 43 | 0,896 | 0,571 | 17 | 0,465 | 0,186 |
| momentum | weights | momentum-0.1 | 43 | 0,898 | 0,625 | 19 | 0,419 | 0,209 |

## Diễn giải

- balanced: Mô tả 41 cặp phiên: IC trung bình +0,013. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 41 cặp phiên: IC trung bình +0,019. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 5/1260 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22, VNM 2026-11-27). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
