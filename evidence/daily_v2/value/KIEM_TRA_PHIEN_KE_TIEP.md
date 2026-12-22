# Kiểm chứng phương pháp daily-v2

Rổ VN30; 46 phiên từ 2026-10-19 đến 2026-12-22; 44 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 44 | +0,013 | 0,213 | 44 | +0,086 |
| momentum | 44 | +0,022 | 0,208 | 44 | +0,137 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 46 | 0,571 | 0,000 | 43 | 1,500 | 1,674 |
| balanced | ablation | liquidity | 46 | 0,539 | 0,100 | 44 | 1,652 | 1,609 |
| balanced | ablation | momentum | 46 | 0,545 | 0,250 | 45 | 1,587 | 1,630 |
| balanced | missing | one_missing_member | 1352 | 0,926 | 0,444 | 381 | 0,229 | 0,234 |
| balanced | single_factor | foreign | 46 | 0,401 | 0,111 | 45 | 2,391 | 2,196 |
| balanced | single_factor | liquidity | 46 | 0,304 | 0,000 | 46 | 2,935 | 2,739 |
| balanced | single_factor | momentum | 46 | 0,416 | 0,111 | 46 | 2,261 | 2,130 |
| balanced | weights | foreign+0.1 | 46 | 0,900 | 0,667 | 18 | 0,391 | 0,217 |
| balanced | weights | foreign-0.1 | 46 | 0,873 | 0,429 | 21 | 0,478 | 0,304 |
| balanced | weights | liquidity+0.1 | 46 | 0,862 | 0,429 | 22 | 0,522 | 0,326 |
| balanced | weights | liquidity-0.1 | 46 | 0,832 | 0,667 | 27 | 0,587 | 0,435 |
| balanced | weights | momentum | 46 | 0,776 | 0,375 | 33 | 0,717 | 0,717 |
| balanced | weights | momentum+0.1 | 46 | 0,907 | 0,667 | 17 | 0,370 | 0,196 |
| balanced | weights | momentum-0.1 | 46 | 0,844 | 0,333 | 24 | 0,587 | 0,391 |
| momentum | ablation | foreign | 46 | 0,643 | 0,250 | 43 | 1,196 | 1,196 |
| momentum | ablation | liquidity | 46 | 0,641 | 0,222 | 41 | 1,239 | 1,217 |
| momentum | ablation | momentum | 46 | 0,429 | 0,000 | 46 | 2,174 | 2,217 |
| momentum | missing | one_missing_member | 1352 | 0,922 | 0,500 | 414 | 0,241 | 0,243 |
| momentum | single_factor | foreign | 46 | 0,373 | 0,100 | 46 | 2,522 | 2,326 |
| momentum | single_factor | liquidity | 46 | 0,274 | 0,000 | 46 | 3,109 | 2,913 |
| momentum | single_factor | momentum | 46 | 0,526 | 0,250 | 45 | 1,739 | 1,609 |
| momentum | weights | balanced | 46 | 0,776 | 0,375 | 33 | 0,717 | 0,717 |
| momentum | weights | foreign+0.1 | 46 | 0,869 | 0,571 | 21 | 0,500 | 0,304 |
| momentum | weights | foreign-0.1 | 46 | 0,839 | 0,429 | 25 | 0,587 | 0,413 |
| momentum | weights | liquidity+0.1 | 46 | 0,864 | 0,429 | 21 | 0,522 | 0,326 |
| momentum | weights | liquidity-0.1 | 46 | 0,821 | 0,429 | 25 | 0,652 | 0,478 |
| momentum | weights | momentum+0.1 | 46 | 0,904 | 0,571 | 17 | 0,391 | 0,196 |
| momentum | weights | momentum-0.1 | 46 | 0,913 | 0,667 | 18 | 0,326 | 0,196 |

## Diễn giải

- balanced: Mô tả 44 cặp phiên: IC trung bình +0,013. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 44 cặp phiên: IC trung bình +0,022. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 5/1350 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22, VNM 2026-11-27). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
