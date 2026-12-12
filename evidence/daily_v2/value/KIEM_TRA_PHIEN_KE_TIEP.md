# Kiểm chứng phương pháp daily-v2

Rổ VN30; 39 phiên từ 2026-10-19 đến 2026-12-11; 37 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 37 | +0,012 | 0,211 | 37 | +0,017 |
| momentum | 37 | +0,017 | 0,210 | 37 | +0,065 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 39 | 0,568 | 0,000 | 37 | 1,513 | 1,718 |
| balanced | ablation | liquidity | 39 | 0,543 | 0,100 | 37 | 1,641 | 1,615 |
| balanced | ablation | momentum | 39 | 0,547 | 0,250 | 38 | 1,590 | 1,615 |
| balanced | missing | one_missing_member | 1147 | 0,924 | 0,444 | 338 | 0,233 | 0,241 |
| balanced | single_factor | foreign | 39 | 0,391 | 0,111 | 38 | 2,462 | 2,256 |
| balanced | single_factor | liquidity | 39 | 0,301 | 0,000 | 39 | 2,974 | 2,769 |
| balanced | single_factor | momentum | 39 | 0,413 | 0,111 | 39 | 2,282 | 2,154 |
| balanced | weights | foreign+0.1 | 39 | 0,894 | 0,667 | 16 | 0,410 | 0,231 |
| balanced | weights | foreign-0.1 | 39 | 0,871 | 0,429 | 18 | 0,487 | 0,308 |
| balanced | weights | liquidity+0.1 | 39 | 0,867 | 0,429 | 18 | 0,513 | 0,308 |
| balanced | weights | liquidity-0.1 | 39 | 0,832 | 0,667 | 23 | 0,590 | 0,436 |
| balanced | weights | momentum | 39 | 0,766 | 0,375 | 29 | 0,744 | 0,769 |
| balanced | weights | momentum+0.1 | 39 | 0,903 | 0,667 | 15 | 0,385 | 0,205 |
| balanced | weights | momentum-0.1 | 39 | 0,838 | 0,333 | 21 | 0,615 | 0,410 |
| momentum | ablation | foreign | 39 | 0,632 | 0,250 | 37 | 1,256 | 1,231 |
| momentum | ablation | liquidity | 39 | 0,650 | 0,222 | 34 | 1,256 | 1,154 |
| momentum | ablation | momentum | 39 | 0,426 | 0,000 | 39 | 2,205 | 2,205 |
| momentum | missing | one_missing_member | 1147 | 0,918 | 0,500 | 379 | 0,254 | 0,255 |
| momentum | single_factor | foreign | 39 | 0,367 | 0,100 | 39 | 2,590 | 2,359 |
| momentum | single_factor | liquidity | 39 | 0,273 | 0,000 | 39 | 3,154 | 2,923 |
| momentum | single_factor | momentum | 39 | 0,521 | 0,250 | 39 | 1,769 | 1,615 |
| momentum | weights | balanced | 39 | 0,766 | 0,375 | 29 | 0,769 | 0,744 |
| momentum | weights | foreign+0.1 | 39 | 0,871 | 0,571 | 18 | 0,513 | 0,282 |
| momentum | weights | foreign-0.1 | 39 | 0,819 | 0,429 | 24 | 0,667 | 0,462 |
| momentum | weights | liquidity+0.1 | 39 | 0,855 | 0,429 | 20 | 0,564 | 0,333 |
| momentum | weights | liquidity-0.1 | 39 | 0,815 | 0,429 | 22 | 0,692 | 0,487 |
| momentum | weights | momentum+0.1 | 39 | 0,886 | 0,571 | 17 | 0,462 | 0,231 |
| momentum | weights | momentum-0.1 | 39 | 0,902 | 0,667 | 17 | 0,385 | 0,205 |

## Diễn giải

- balanced: Mô tả 37 cặp phiên: IC trung bình +0,012. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 37 cặp phiên: IC trung bình +0,017. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 4/1140 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
