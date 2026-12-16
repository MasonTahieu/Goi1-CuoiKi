# Kiểm chứng phương pháp daily-v2

Rổ VN30; 42 phiên từ 2026-10-19 đến 2026-12-16; 40 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 40 | +0,010 | 0,215 | 40 | +0,054 |
| momentum | 40 | +0,014 | 0,210 | 40 | +0,094 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 42 | 0,577 | 0,000 | 39 | 1,476 | 1,667 |
| balanced | ablation | liquidity | 42 | 0,541 | 0,100 | 40 | 1,643 | 1,619 |
| balanced | ablation | momentum | 42 | 0,550 | 0,250 | 41 | 1,571 | 1,595 |
| balanced | missing | one_missing_member | 1235 | 0,925 | 0,444 | 353 | 0,228 | 0,241 |
| balanced | single_factor | foreign | 42 | 0,400 | 0,111 | 41 | 2,405 | 2,214 |
| balanced | single_factor | liquidity | 42 | 0,302 | 0,000 | 42 | 2,952 | 2,762 |
| balanced | single_factor | momentum | 42 | 0,414 | 0,111 | 42 | 2,262 | 2,143 |
| balanced | weights | foreign+0.1 | 42 | 0,902 | 0,667 | 16 | 0,381 | 0,214 |
| balanced | weights | foreign-0.1 | 42 | 0,880 | 0,429 | 18 | 0,452 | 0,286 |
| balanced | weights | liquidity+0.1 | 42 | 0,868 | 0,429 | 19 | 0,500 | 0,310 |
| balanced | weights | liquidity-0.1 | 42 | 0,844 | 0,667 | 23 | 0,548 | 0,405 |
| balanced | weights | momentum | 42 | 0,775 | 0,375 | 30 | 0,714 | 0,738 |
| balanced | weights | momentum+0.1 | 42 | 0,910 | 0,667 | 15 | 0,357 | 0,190 |
| balanced | weights | momentum-0.1 | 42 | 0,849 | 0,333 | 21 | 0,571 | 0,381 |
| momentum | ablation | foreign | 42 | 0,646 | 0,250 | 39 | 1,190 | 1,190 |
| momentum | ablation | liquidity | 42 | 0,646 | 0,222 | 37 | 1,238 | 1,190 |
| momentum | ablation | momentum | 42 | 0,434 | 0,000 | 42 | 2,167 | 2,167 |
| momentum | missing | one_missing_member | 1235 | 0,920 | 0,500 | 394 | 0,248 | 0,249 |
| momentum | single_factor | foreign | 42 | 0,372 | 0,100 | 42 | 2,548 | 2,333 |
| momentum | single_factor | liquidity | 42 | 0,272 | 0,000 | 42 | 3,143 | 2,929 |
| momentum | single_factor | momentum | 42 | 0,520 | 0,250 | 42 | 1,762 | 1,619 |
| momentum | weights | balanced | 42 | 0,775 | 0,375 | 30 | 0,738 | 0,714 |
| momentum | weights | foreign+0.1 | 42 | 0,880 | 0,571 | 18 | 0,476 | 0,262 |
| momentum | weights | foreign-0.1 | 42 | 0,832 | 0,429 | 24 | 0,619 | 0,429 |
| momentum | weights | liquidity+0.1 | 42 | 0,865 | 0,429 | 20 | 0,524 | 0,310 |
| momentum | weights | liquidity-0.1 | 42 | 0,812 | 0,429 | 24 | 0,690 | 0,500 |
| momentum | weights | momentum+0.1 | 42 | 0,895 | 0,571 | 17 | 0,429 | 0,214 |
| momentum | weights | momentum-0.1 | 42 | 0,909 | 0,667 | 17 | 0,357 | 0,190 |

## Diễn giải

- balanced: Mô tả 40 cặp phiên: IC trung bình +0,010. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 40 cặp phiên: IC trung bình +0,014. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 4/1230 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
