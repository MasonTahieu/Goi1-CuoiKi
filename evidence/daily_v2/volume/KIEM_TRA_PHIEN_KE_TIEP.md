# Kiểm chứng phương pháp daily-v2

Rổ VN30; 30 phiên từ 2026-10-19 đến 2026-11-30; 28 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 28 | +0,007 | 0,223 | 28 | −0,085 |
| momentum | 28 | +0,010 | 0,224 | 28 | +0,032 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 30 | 0,548 | 0,000 | 29 | 1,567 | 1,867 |
| balanced | ablation | liquidity | 30 | 0,541 | 0,111 | 29 | 1,600 | 1,633 |
| balanced | ablation | momentum | 30 | 0,537 | 0,250 | 29 | 1,600 | 1,733 |
| balanced | missing | one_missing_member | 885 | 0,928 | 0,444 | 230 | 0,211 | 0,242 |
| balanced | single_factor | foreign | 30 | 0,380 | 0,111 | 29 | 2,500 | 2,333 |
| balanced | single_factor | liquidity | 30 | 0,278 | 0,000 | 30 | 3,100 | 2,933 |
| balanced | single_factor | momentum | 30 | 0,411 | 0,111 | 30 | 2,267 | 2,200 |
| balanced | weights | foreign+0.1 | 30 | 0,913 | 0,667 | 10 | 0,333 | 0,200 |
| balanced | weights | foreign-0.1 | 30 | 0,871 | 0,429 | 13 | 0,467 | 0,333 |
| balanced | weights | liquidity+0.1 | 30 | 0,877 | 0,429 | 12 | 0,467 | 0,300 |
| balanced | weights | liquidity-0.1 | 30 | 0,831 | 0,667 | 17 | 0,567 | 0,467 |
| balanced | weights | momentum | 30 | 0,743 | 0,375 | 23 | 0,800 | 0,867 |
| balanced | weights | momentum+0.1 | 30 | 0,902 | 0,667 | 11 | 0,367 | 0,233 |
| balanced | weights | momentum-0.1 | 30 | 0,828 | 0,333 | 16 | 0,633 | 0,467 |
| momentum | ablation | foreign | 30 | 0,630 | 0,250 | 28 | 1,267 | 1,267 |
| momentum | ablation | liquidity | 30 | 0,658 | 0,222 | 26 | 1,233 | 1,100 |
| momentum | ablation | momentum | 30 | 0,405 | 0,000 | 30 | 2,300 | 2,367 |
| momentum | missing | one_missing_member | 885 | 0,921 | 0,571 | 285 | 0,258 | 0,228 |
| momentum | single_factor | foreign | 30 | 0,363 | 0,100 | 30 | 2,600 | 2,367 |
| momentum | single_factor | liquidity | 30 | 0,249 | 0,000 | 30 | 3,300 | 3,067 |
| momentum | single_factor | momentum | 30 | 0,530 | 0,250 | 30 | 1,733 | 1,600 |
| momentum | weights | balanced | 30 | 0,743 | 0,375 | 23 | 0,867 | 0,800 |
| momentum | weights | foreign+0.1 | 30 | 0,886 | 0,571 | 13 | 0,467 | 0,233 |
| momentum | weights | foreign-0.1 | 30 | 0,850 | 0,429 | 16 | 0,567 | 0,367 |
| momentum | weights | liquidity+0.1 | 30 | 0,863 | 0,571 | 15 | 0,533 | 0,300 |
| momentum | weights | liquidity-0.1 | 30 | 0,805 | 0,429 | 19 | 0,700 | 0,533 |
| momentum | weights | momentum+0.1 | 30 | 0,886 | 0,571 | 13 | 0,467 | 0,233 |
| momentum | weights | momentum-0.1 | 30 | 0,894 | 0,667 | 14 | 0,400 | 0,233 |

## Diễn giải

- balanced: Mô tả 28 cặp phiên: IC trung bình +0,007. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 28 cặp phiên: IC trung bình +0,010. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 3/870 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
