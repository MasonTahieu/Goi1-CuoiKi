# Kịch bản video demo (khoảng 6–8 phút)

Video cần cho thấy đủ luồng **nguồn API → thu thập → lưu trữ → logic tài chính → giao diện**, có ít nhất một tình huống lỗi, và giải thích bằng lời của chính bạn. Quay màn hình bằng QuickTime (macOS: File > New Screen Recording) hoặc OBS, xuất MP4 và đặt tên `MSSV_HoTen_Demo.mp4`.

**Không để lộ khóa trên màn hình.** Không mở `.env`, trang Secrets của GitHub hoặc trang Environment Variables của Vercel khi đang quay.

## Chuẩn bị trước khi quay

Chuẩn bị hai cửa sổ trình duyệt và một cửa sổ Terminal (hoặc PowerShell) tại thư mục dự án:

1. Mở bản web công khai https://cuoiki.vercel.app. Lần mở đầu sau một lúc không dùng có thể mất 10–15 giây.
2. Dựng sẵn nhật ký thật ngày 09/11 (mất khoảng 1 phút):

   ```bash
   python -X utf8 -m src.cli rebuild-v3 --archive evidence/v3_replay/stream-2026-11-09-chieu.jsonl.gz --db runtime/replay-20261109.sqlite
   ```

3. Mở dashboard phát lại tại cổng 8502. Trên Windows, đặt các biến bằng `$env:...` trước khi chạy lệnh.

   ```bash
   DATA_PROVIDER=ssi SSI_API_PROFILE=fastconnect_v3 APP_MODE=replay SSI_SEMANTICS_VERIFIED=true SSI_DATABASE=runtime/replay-20261109.sqlite python -X utf8 -m src.web.server --port 8502
   ```

   Mỗi lần đổi mốc trên dashboard này mất khoảng 20–30 giây, vì phải phát lại nhật ký từ đầu. Nên mở sẵn hai mốc 14:15 và 14:40 ở hai tab.

## Các cảnh

| # | Thời lượng | Thao tác | Lời trình bày gợi ý |
|---|---|---|---|
| 1 | 0:30 | Trang web, phần đầu trang | Đây là bộ lọc VN30 dành cho nhà đầu tư cá nhân và môi giới. Vấn đề: theo dõi nhiều mã cùng lúc mà không biết vì sao một mã nổi bật. Sản phẩm xếp hạng tương đối và giải thích từng điểm. Đây là công cụ học thuật, không phải khuyến nghị. |
| 2 | 0:40 | Chỉ vào nhãn *SSI thật*, ngày dữ liệu và bốn chỉ số tổng hợp | Dữ liệu lấy từ SSI FastConnect, do NEO API trả 401 vì tài khoản chưa có quyền dữ liệu (đề cập nhật cho phép dùng SSI bổ sung). GitHub Actions lấy dữ liệu mỗi chiều. Đây là ngày dữ liệu gần nhất. |
| 3 | 1:00 | Bảng hạng → bấm VJC → mở *Dữ liệu và cách tính từng yếu tố* | Ba yếu tố: động lượng mở–đóng cửa, giá trị khớp, cân bằng mua–bán khối ngoại. Mỗi yếu tố đổi thành phân vị trong rổ, rồi cộng theo trọng số đặt trước. Tính tay VJC ngày 27/11: phân vị 78,6 / 35,7 / 39,3 → tổng 51,2, hạng 15. Thanh khoản tương đối 0,78× trung bình 10 phiên chỉ hiển thị kèm, không tính vào điểm. |
| 4 | 0:40 | Đổi trọng số sang 50/25/25, lọc Top 5, rồi *Chưa xếp hạng* → GVR | Đổi trọng số thì Top 5 đổi ở 23/29 phiên. GVR thiếu khối ngoại vì SSI trả trống, nên không được chấm. Sản phẩm không tự gán 0 và không chia lại trọng số. |
| 5 | 0:30 | Tab *Biểu đồ* và *Lịch sử hạng* | Nến lấy trực tiếp từ SSI. Bản đồ nhiệt cho thấy hạng thay đổi qua các phiên. |
| 6 | 0:50 | Tab *Kiểm chứng* | Độ nhạy: bỏ một yếu tố thì danh sách đổi nhiều. So với lợi suất phiên sau: IC trung bình +0,004 trên 27 cặp phiên, tức không có khả năng dự báo. Vì vậy điểm chỉ dùng để sàng lọc. |
| 7 | 0:40 | Terminal: chạy lệnh `score-v3` cho mốc 14:15 | Phần trong phiên dùng WebSocket thật. Nhật ký 1,2 GB được nén còn 3,2 MB. Lệnh `rebuild-v3` dựng lại khớp từng sự kiện, nên thầy cô tái lập được mà không cần khóa SSI. |
| 8 | 0:50 | Dashboard phát lại, mốc 14:15 | Bốn yếu tố, thêm mất cân bằng sổ lệnh ba mức. Đủ 30/30 mã. Có mũi tên so với mốc 14:14. |
| 9 | 0:40 | Mốc 14:40 (phiên ATC) | Tình huống lỗi có kiểm soát: ngoài phiên khớp lệnh liên tục, sản phẩm từ chối xếp hạng và nêu lý do, thay vì đưa ra điểm gây hiểu nhầm. Tương tự với dữ liệu cũ quá 120 giây hoặc mất kết nối. |
| 10 | 0:30 | Terminal: `python -X utf8 -m pytest -q` (hoặc chiếu kết quả có sẵn) | 384 kiểm thử tự động đạt, gồm lỗi REST 401/429/503, mất kết nối và gói trùng. Hạn chế: mẫu 29 phiên, thanh khoản thiên về mã lớn, khối ngoại gồm thỏa thuận. |

## Câu hỏi bảo vệ thường gặp

- **Vì sao dùng phân vị thay cho z-score?** Ba biến khác đơn vị và có đuôi dày. Phân vị đưa chúng về cùng thang 0–100 và hạn chế ảnh hưởng của giá trị cực đoan. Đổi lại, phân vị mất thông tin về khoảng cách giữa các mã.
- **Vì sao cần tối thiểu 10 mã?** Với 9 mã, mỗi bậc phân vị là 12,5 điểm, nên thứ hạng không còn ý nghĩa.
- **Ngưỡng 120 giây và 100 giây lấy từ đâu?** Từ nhịp cập nhật đo trên nhật ký thật: quote p99 12 giây, trade p99 27 giây, khối ngoại đều 60 giây cộng độ trễ đến khoảng 30 giây.
- **Làm sao biết bản dựng lại đúng?** Mỗi sự kiện có dấu SHA-256 tính từ nguồn, lần thu, thời điểm, kênh và nội dung. Cả 432.293 dấu của bản dựng lại trùng với bản gốc.
- **Có nhìn trước dữ liệu tương lai không?** Không. Điểm và nhóm Top/Bottom được chốt ở ngày t trước khi ghép lợi suất phiên t+1, và trọng số không được chọn lại theo kết quả.
- **Vì sao chưa đưa thanh khoản tương đối vào điểm?** Mới có 19 ngày đủ dữ liệu. Đưa vào lúc này là chọn yếu tố theo chính dữ liệu dùng để kiểm chứng.
