# Thanh khoản tuyệt đối đo quy mô; thanh khoản tương đối bổ sung góc nhìn khác

**Dữ liệu:** 29 phiên VN30 thật (19/10–27/11/2026) trong `webdata/ssi_daily.sqlite`. Chi tiết từng ngày nằm trong [`thanh_khoan_tuong_doi.json`](thanh_khoan_tuong_doi.json).

```bash
python -X utf8 -m src.cli liquidity-report --daily-db webdata/ssi_daily.sqlite --output evidence/daily_v2/thanh_khoan_tuong_doi.json
```

## Câu hỏi

Yếu tố thanh khoản của `daily-v2` xếp hạng giá trị khớp tính bằng đồng. Nếu thứ tự này gần như giống nhau mỗi ngày, yếu tố đang đo quy mô doanh nghiệp, chứ không đo sự thay đổi thanh khoản.

## Kết quả

| Chỉ số | Giá trị |
|---|---|
| Spearman giữa giá trị khớp hôm nay và hôm trước (28 cặp ngày) | trung bình **0,88**, thấp nhất 0,77, cao nhất 0,96 |
| Spearman giữa giá trị khớp tuyệt đối và thanh khoản tương đối (19 ngày đủ dữ liệu) | trung bình **0,31**, thấp nhất 0,08, cao nhất 0,69 |

- Thứ tự giá trị khớp gần như lặp lại mỗi ngày. Vì vậy điểm thanh khoản hiện tại chủ yếu phản ánh quy mô và độ phổ biến của mã.
- Thanh khoản tương đối tương quan yếu với giá trị tuyệt đối, nên mang thông tin khác: hôm nay mã có được giao dịch nhiều hơn bình thường không.

## Cách dùng trong sản phẩm

Thanh khoản tương đối = giá trị khớp hôm nay / trung bình giá trị khớp của **10 phiên có dữ liệu liền trước** của chính mã đó. Mã nào thiếu bất kỳ phiên nào trong cửa sổ thì không tính. Do đó 10 phiên đầu của kho chưa có chỉ số này.

Chỉ số được hiển thị trong phần chi tiết mã, mục Thanh khoản, ví dụ "gấp 2,24× trung bình 10 phiên trước". Chỉ số **không đưa vào điểm tổng `daily-v2`**, vì mẫu 19 ngày chưa đủ để kiểm chứng một yếu tố mới. Bảng hạng, cache kiểm chứng và bằng chứng `daily-v2` giữ nguyên.

Phiên 24/11/2026 không có trong kho. Cửa sổ 10 phiên của các ngày sau đó nối qua khoảng trống này.
