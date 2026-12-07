# Kiểm chứng phương pháp daily-v2

Rổ VN30; 35 phiên từ 2026-10-19 đến 2026-12-07; 33 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 33 | −0,001 | 0,214 | 33 | −0,044 |
| momentum | 33 | +0,005 | 0,215 | 33 | +0,059 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 35 | 0,562 | 0,000 | 34 | 1,514 | 1,771 |
| balanced | ablation | liquidity | 35 | 0,556 | 0,100 | 33 | 1,571 | 1,571 |
| balanced | ablation | momentum | 35 | 0,539 | 0,250 | 34 | 1,629 | 1,657 |
| balanced | missing | one_missing_member | 1031 | 0,927 | 0,444 | 283 | 0,225 | 0,232 |
| balanced | single_factor | foreign | 35 | 0,385 | 0,111 | 34 | 2,486 | 2,286 |
| balanced | single_factor | liquidity | 35 | 0,281 | 0,000 | 35 | 3,086 | 2,886 |
| balanced | single_factor | momentum | 35 | 0,418 | 0,111 | 35 | 2,257 | 2,143 |
| balanced | weights | foreign+0.1 | 35 | 0,916 | 0,667 | 12 | 0,343 | 0,171 |
| balanced | weights | foreign-0.1 | 35 | 0,871 | 0,429 | 16 | 0,486 | 0,314 |
| balanced | weights | liquidity+0.1 | 35 | 0,866 | 0,429 | 16 | 0,514 | 0,314 |
| balanced | weights | liquidity-0.1 | 35 | 0,846 | 0,667 | 19 | 0,543 | 0,400 |
| balanced | weights | momentum | 35 | 0,765 | 0,375 | 26 | 0,743 | 0,771 |
| balanced | weights | momentum+0.1 | 35 | 0,906 | 0,667 | 13 | 0,371 | 0,200 |
| balanced | weights | momentum-0.1 | 35 | 0,843 | 0,333 | 18 | 0,600 | 0,400 |
| momentum | ablation | foreign | 35 | 0,630 | 0,250 | 33 | 1,257 | 1,257 |
| momentum | ablation | liquidity | 35 | 0,664 | 0,222 | 30 | 1,200 | 1,086 |
| momentum | ablation | momentum | 35 | 0,417 | 0,000 | 35 | 2,257 | 2,257 |
| momentum | missing | one_missing_member | 1031 | 0,917 | 0,500 | 347 | 0,256 | 0,263 |
| momentum | single_factor | foreign | 35 | 0,363 | 0,100 | 35 | 2,600 | 2,371 |
| momentum | single_factor | liquidity | 35 | 0,259 | 0,000 | 35 | 3,229 | 3,000 |
| momentum | single_factor | momentum | 35 | 0,528 | 0,250 | 35 | 1,743 | 1,600 |
| momentum | weights | balanced | 35 | 0,765 | 0,375 | 26 | 0,771 | 0,743 |
| momentum | weights | foreign+0.1 | 35 | 0,871 | 0,571 | 16 | 0,514 | 0,286 |
| momentum | weights | foreign-0.1 | 35 | 0,831 | 0,429 | 20 | 0,629 | 0,429 |
| momentum | weights | liquidity+0.1 | 35 | 0,859 | 0,571 | 18 | 0,543 | 0,314 |
| momentum | weights | liquidity-0.1 | 35 | 0,806 | 0,429 | 21 | 0,714 | 0,514 |
| momentum | weights | momentum+0.1 | 35 | 0,878 | 0,571 | 16 | 0,486 | 0,257 |
| momentum | weights | momentum-0.1 | 35 | 0,905 | 0,667 | 15 | 0,371 | 0,200 |

## Diễn giải

- balanced: Mô tả 33 cặp phiên: IC trung bình −0,001. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 33 cặp phiên: IC trung bình +0,005. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 4/1020 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
