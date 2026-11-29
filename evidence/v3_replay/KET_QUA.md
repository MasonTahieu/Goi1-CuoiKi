# Chấm điểm trong phiên trên nhật ký WebSocket thật, tái lập được

**Buổi thu:** chiều 09/11/2026, 13:34:05–15:05:02 (UTC+7), SSI FastConnect V3, 30 mã VN30.
**Dữ liệu thật**, không phải dữ liệu giả lập.

## Vấn đề và cách giải quyết

Nhật ký gốc của buổi thu nặng 1,2 GB (432.293 sự kiện), nên không đưa được lên kho mã. Thật ra mỗi gói tin bị ghi ba lần: gói gốc (`ssiRaw`), bản giải mã (`ssiDecoded`) và trạng thái đã ghép theo mã (`ssiMerged`). Chỉ gói gốc là thông tin; hai bản sau đều tính lại được.

Tệp [`stream-2026-11-09-chieu.jsonl.gz`](stream-2026-11-09-chieu.jsonl.gz) (3,2 MB) giữ đúng phần nhận được, theo thứ tự ghi:

- 144.055 gói gốc `ssiRaw`, đã được bộ thu lọc chỉ còn các trường bộ giải mã đọc;
- 7 sự kiện `universe` (danh sách mã của từng kết nối);
- 21 sự kiện vòng đời kết nối (connecting, connected, disconnected, stopped).

Lệnh `rebuild-v3` cho các gói này đi qua đúng bộ giải mã và bộ ghép `PatchState` mà bộ thu dùng khi chạy thật, rồi ghi bằng cùng `EventStore`. Vì giữ nguyên mã lần thu, mỗi sự kiện dựng lại có cùng dấu SHA-256 với sự kiện gốc.

## Kết quả đối chiếu với nhật ký gốc

| Kênh | Gốc | Dựng lại | Chỉ có ở gốc | Chỉ có ở bản dựng lại |
|---|---:|---:|---:|---:|
| `ssiRaw` | 144.055 | 144.055 | 0 | 0 |
| `ssiDecoded` | 144.105 | 144.105 | 0 | 0 |
| `ssiMerged` | 136.472 | 136.472 | 0 | 0 |
| `connection` | 7.654 | 7.654 | 0 | 0 |
| `universe` | 7 | 7 | 0 | 0 |

**Trùng khớp hoàn toàn**: 432.293/432.293 sự kiện. Chi tiết và SHA-256 của tệp lưu trữ nằm trong [`manifest.json`](manifest.json).

## Tái lập trên máy người chấm

Các lệnh dưới đây không cần khóa SSI và không gọi mạng. Bước dựng lại mất khoảng 1 phút.

```bash
python -X utf8 -m src.cli rebuild-v3 --archive evidence/v3_replay/stream-2026-11-09-chieu.jsonl.gz --db runtime/replay-20261109.sqlite
python -X utf8 -m src.cli score-v3 --db runtime/replay-20261109.sqlite --as-of 2026-11-09T14:15:00+07:00
```

Để xem trên dashboard, chạy máy chủ với `SSI_DATABASE=runtime/replay-20261109.sqlite`, `APP_MODE=replay` và `SSI_SEMANTICS_VERIFIED=true`, rồi chọn nguồn **Kho SSI cục bộ**.

## Điểm 4 yếu tố tại các mốc

Phương pháp `intraday-v1` gồm động lượng từ giá mở cửa, thanh khoản (giá trị khớp, độ sâu ba mức, chênh lệch giá mua–bán), dòng tiền ngoại tương đối và mất cân bằng sổ lệnh ba mức. Trọng số 25/25/25/25. Bảng đầy đủ 30 mã của từng mốc nằm trong các tệp `xep_hang_*.csv`.

| Mốc | Xếp hạng | Top 5 (điểm tổng) |
|---|---:|---|
| 13:45 | 30/30 | GVR 74,1 · MBB 71,6 · BID 71,1 · VPB 64,7 · MWG 61,5 |
| 14:00 | 30/30 | MBB 72,7 · GVR 71,0 · BID 64,1 · VPB 64,1 · TCB 63,8 |
| 14:15 | 30/30 | MWG 71,7 · GVR 69,5 · MBB 67,8 · VPB 66,7 · VHM 62,9 |
| 14:29 | 30/30 | VPB 86,5 · ACB 78,4 · BID 70,4 · MBB 68,7 · VIB 67,0 |
| 14:40 | **0/30** | Không xếp hạng: phiên ATC (`SESSION_NOT_LO`) và đã hết dữ liệu khớp liên tục (`MISSING_FIELDS`) |

Mốc 14:40 cho thấy quy tắc chất lượng vẫn hoạt động trên dữ liệu thật: ngoài phiên khớp lệnh liên tục, sản phẩm từ chối xếp hạng và nêu lý do thay vì đưa ra điểm gây hiểu nhầm.

## Độ ổn định thứ hạng (mốc cách nhau 5 phút)

Chi tiết trong [`evaluation.json`](evaluation.json). Trong phiên LO, từ 13:39 đến 14:29, có 11 mốc và cả 11 mốc đều đủ 30/30 mã dùng được.

- Spearman giữa hai mốc liền nhau: 0,68–0,88. Số mã top 5 giữ lại giữa hai mốc: 2/5 đến 5/5.
- Spearman giữa trọng số cân bằng và trọng số ưu tiên động lượng (40/20/20/20): 0,93–0,97.
- Spearman giữa khối ngoại tính theo giá trị và theo khối lượng: 1,00. Trong một phiên, hai cách tính gần như cùng thứ tự vì giá của từng mã ít thay đổi.
- Khoảng cập nhật trong phiên LO: QUOTE trung vị 1 giây (p99 12 giây), TRADE trung vị 2 giây (p99 27 giây), khối ngoại (ROOM) đều 60 giây. Các số này là căn cứ cho ngưỡng dữ liệu cũ 120 giây cho giá và 100 giây cho khối ngoại.

## Giới hạn

- Đây là **một nửa phiên** của một ngày. Kết quả mô tả hành vi của mô hình trên dữ liệu thật, không chứng minh khả năng dự báo.
- Điểm trong phiên được bật cho buổi thu này vì ngày 09/11 đã qua năm điều kiện kiểm tra ở [V3_KET_NOI.md mục 4](../../docs/V3_KET_NOI.md). Các điều kiện gồm: đơn vị, giá trị khớp và khối ngoại khớp REST lúc đóng cửa ([đối chiếu](../v3_smoke/20261109-dong-cua/KET_QUA.md)), và các cờ phiên đã quan sát được.
- Các buổi thu từ 10/11 đến 27/11 chạy trên GitHub Actions và chỉ lưu bản tóm tắt ([`v3_sessions/stream`](../v3_sessions/stream/)). Từ nay workflow lưu thêm tệp lưu trữ dạng này làm artifact để tái lập.
- Khối ngoại của SSI gồm cả giao dịch thỏa thuận ([kết quả](../v3_history/KHOI_NGOAI_THOA_THUAN.md)).
