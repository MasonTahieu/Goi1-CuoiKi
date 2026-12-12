# Kiểm chứng phương pháp daily-v2

Rổ VN30; 39 phiên từ 2026-10-19 đến 2026-12-11; 37 cặp liền phiên được xét, 1 khoảng trống bị bỏ.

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
| balanced | 37 | +0,013 | 0,211 | 37 | +0,020 |
| momentum | 37 | +0,016 | 0,210 | 37 | +0,055 |

## Độ nhạy danh sách theo dõi

Jaccard = số mã giao / số mã hợp (0–1). Bỏ yếu tố và đổi trọng số giữ nguyên tập mã hợp lệ.
Che một đầu vào bắt buộc cho từng mã rồi chấm lại nhóm còn lại; đây là tình huống thử, không phải lỗi dữ liệu thực tế. Kết quả chi tiết có cả so sánh Top trên các mã chung để tách ảnh hưởng loại mã và đổi phân vị.

| Cấu hình | Loại | Biến thể | Số tình huống | Jaccard TB | Jaccard nhỏ nhất | Số tình huống đổi Top | Mã ra TB | Mã vào TB |
|---|---|---|---:|---:|---:|---:|---:|---:|
| balanced | ablation | foreign | 39 | 0,570 | 0,000 | 37 | 1,487 | 1,718 |
| balanced | ablation | liquidity | 39 | 0,544 | 0,111 | 37 | 1,615 | 1,615 |
| balanced | ablation | momentum | 39 | 0,548 | 0,250 | 38 | 1,564 | 1,641 |
| balanced | missing | one_missing_member | 1147 | 0,925 | 0,444 | 324 | 0,221 | 0,245 |
| balanced | single_factor | foreign | 39 | 0,388 | 0,111 | 38 | 2,462 | 2,282 |
| balanced | single_factor | liquidity | 39 | 0,304 | 0,000 | 39 | 2,949 | 2,769 |
| balanced | single_factor | momentum | 39 | 0,414 | 0,111 | 39 | 2,256 | 2,154 |
| balanced | weights | foreign+0.1 | 39 | 0,890 | 0,667 | 16 | 0,410 | 0,256 |
| balanced | weights | foreign-0.1 | 39 | 0,875 | 0,429 | 17 | 0,462 | 0,308 |
| balanced | weights | liquidity+0.1 | 39 | 0,880 | 0,429 | 16 | 0,462 | 0,282 |
| balanced | weights | liquidity-0.1 | 39 | 0,819 | 0,667 | 24 | 0,615 | 0,487 |
| balanced | weights | momentum | 39 | 0,761 | 0,375 | 29 | 0,718 | 0,846 |
| balanced | weights | momentum+0.1 | 39 | 0,907 | 0,667 | 14 | 0,359 | 0,205 |
| balanced | weights | momentum-0.1 | 39 | 0,833 | 0,333 | 21 | 0,615 | 0,436 |
| momentum | ablation | foreign | 39 | 0,629 | 0,250 | 37 | 1,333 | 1,231 |
| momentum | ablation | liquidity | 39 | 0,650 | 0,222 | 34 | 1,308 | 1,128 |
| momentum | ablation | momentum | 39 | 0,424 | 0,000 | 39 | 2,256 | 2,205 |
| momentum | missing | one_missing_member | 1147 | 0,920 | 0,571 | 367 | 0,286 | 0,216 |
| momentum | single_factor | foreign | 39 | 0,366 | 0,100 | 39 | 2,641 | 2,333 |
| momentum | single_factor | liquidity | 39 | 0,270 | 0,000 | 39 | 3,231 | 2,923 |
| momentum | single_factor | momentum | 39 | 0,518 | 0,250 | 39 | 1,846 | 1,615 |
| momentum | weights | balanced | 39 | 0,761 | 0,375 | 29 | 0,846 | 0,718 |
| momentum | weights | foreign+0.1 | 39 | 0,879 | 0,571 | 17 | 0,538 | 0,231 |
| momentum | weights | foreign-0.1 | 39 | 0,819 | 0,429 | 24 | 0,718 | 0,436 |
| momentum | weights | liquidity+0.1 | 39 | 0,854 | 0,429 | 20 | 0,615 | 0,308 |
| momentum | weights | liquidity-0.1 | 39 | 0,818 | 0,429 | 22 | 0,718 | 0,462 |
| momentum | weights | momentum+0.1 | 39 | 0,885 | 0,571 | 17 | 0,513 | 0,205 |
| momentum | weights | momentum-0.1 | 39 | 0,892 | 0,625 | 18 | 0,462 | 0,205 |

## Diễn giải

- balanced: Mô tả 37 cặp phiên: IC trung bình +0,013. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- momentum: Mô tả 37 cặp phiên: IC trung bình +0,016. Kết quả chưa xác lập khả năng dự báo hay hiệu quả đầu tư. Điểm giúp ưu tiên danh sách theo dõi; độ ổn định của danh sách không chứng minh lợi nhuận.
- **Điều chỉnh quyền:** `refPrice` trống ở mọi dòng. Có 4/1140 dòng `priceChangePercent` lệch quá 0,3 điểm % so với đóng cửa/đóng cửa (BID 2026-11-16, FPT 2026-11-06, GVR 2026-10-21, VNM 2026-10-22). Cần đối chiếu với lịch giao dịch không hưởng quyền.

Thay đổi công thức là phiên bản phương pháp mới; các kết quả daily-v1 không được dùng để chứng minh daily-v2.
Dữ liệu, cấu hình, danh sách Top/Bottom, các ca thiếu và toàn bộ phép so sánh nằm trong evaluation.json.
