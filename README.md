# Bộ lọc cổ phiếu VN30 đa yếu tố

Dashboard đồ án cuối kỳ môn Gói phần mềm 1, sử dụng **SSI FastConnect API V3**. Dự án xếp hạng tương đối các cổ phiếu trong rổ VN30, cho phép xem yếu tố nào đóng góp vào điểm của từng mã và giải thích vì sao một mã chưa đủ dữ liệu để xếp hạng.

**Người dùng mục tiêu:** nhà đầu tư cá nhân và môi giới cần thu hẹp danh sách theo dõi trong VN30 trước khi nghiên cứu sâu. **Đây là công cụ phân tích học thuật, không phải khuyến nghị đầu tư.**

**Nguồn dữ liệu:** đề cập nhật cho phép dùng SSI FastConnect API. Dự án có bộ nối NEO API ([`src/neo_api/`](src/neo_api/)): đăng nhập lấy được token, nhưng yêu cầu dữ liệu thị trường trả `HTTP 401 NEOINP000401` vì tài khoản chưa được cấp quyền ([bằng chứng](evidence/P1_XAC_MINH_THUC_TE.md), [phạm vi NEO](docs/NEO_API_KHA_NANG_VA_PHAM_VI.md)). Vì vậy SSI FastConnect là nguồn dữ liệu đang chạy.

**[Mở bản demo web](https://cuoiki.vercel.app/)** · [Tài liệu SSI FastConnect](https://developers.ssi.com.vn/) · [Phương pháp chấm điểm](report/CO_SO_PHUONG_PHAP.md)

## Tính năng

- **Xếp hạng** theo phiên, trọng số và cách tính khối ngoại. Có bộ lọc Top 5, mã tăng hạng và mã chưa xếp hạng, cùng chi tiết điểm từng yếu tố và xuất CSV.
- **Biểu đồ** giá và khối lượng theo mã. Khung ngày hỗ trợ khoảng xem 1, 5 và 10 năm tùy lịch sử SSI cung cấp. Khung 5 phút có thể tải thêm nến cũ trong phạm vi một năm gần nhất. Cuộn chuột hoặc chụm hai ngón để thu phóng, kéo ngang để đổi đoạn đang xem.
- **Lịch sử hạng và kiểm chứng** giúp theo dõi biến động thứ hạng qua các phiên và xem kết quả khi đổi trọng số, bỏ một yếu tố hoặc thiếu dữ liệu.
- **Chất lượng dữ liệu** cho biết mốc phân tích và lý do từng mã chưa có hạng. Bản cục bộ có dữ liệu minh họa và chế độ phát lại nhật ký SSI.

## Cài đặt và chạy trên Windows

Cần **CPython 3.13 x64** và PowerShell. Nếu dùng Git, tải mã nguồn bằng hai lệnh bên dưới. Nếu đã có thư mục dự án hoặc gói nộp, mở PowerShell tại thư mục chứa `RUN_APP.ps1`.

```powershell
git clone https://github.com/MasonTahieu/Goi1-CuoiKi.git
Set-Location Goi1-CuoiKi
```

Cài thư viện rồi mở dashboard. Các script dùng môi trường Python tại `~/.venv` theo mặc định. Script cài đặt dùng thư mục `offline_wheels/` khi gói có kèm thư mục này. Bản tải từ GitHub cần kết nối mạng ở bước cài thư viện.

```powershell
.\CAI_THU_VIEN.ps1
.\RUN_APP.ps1
```

Mở [dashboard cục bộ](http://127.0.0.1:8501/). Chọn một nguồn **Minh họa** để thử giao diện mà không cần khóa SSI. Để xem bảng xếp hạng bằng dữ liệu SSI đi kèm kho mã, chạy hai lệnh dưới đây trong một cửa sổ PowerShell tại thư mục dự án.

```powershell
$env:SSI_DAILY_DATABASE = 'webdata/ssi_daily.sqlite'
.\RUN_APP.ps1
```

## Cài đặt và chạy trên macOS hoặc Linux

Cần Python 3.13 trở lên. Bộ kiểm thử chạy đạt trên CPython 3.15 (macOS); các phiên bản trước đã chạy đạt trên CPython 3.13 (Windows). Mở Terminal tại thư mục dự án.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements/local.txt
SSI_DAILY_DATABASE=webdata/ssi_daily.sqlite .venv/bin/python -X utf8 -m src.web.server --port 8501
```

Mở [dashboard cục bộ](http://127.0.0.1:8501/). Chạy kiểm thử bằng `.venv/bin/python -X utf8 -m pytest -q`.

## Sử dụng dashboard

1. Chọn **Cuối ngày · SSI thật** và mốc phiên cần xem.
2. Mở **Xếp hạng**, chọn trọng số và đơn vị dòng tiền ngoại theo giá trị hoặc khối lượng. Bấm một mã để xem điểm thành phần và lý do xếp hạng.
3. Mở **Biểu đồ** để xem nến và khối lượng của mã đó. Với khung 5 phút, dùng **Tải nến cũ hơn** để mở rộng khoảng xem. Nhấp đúp biểu đồ để đặt lại mức thu phóng.
4. Mở **Lịch sử hạng** để so sánh các phiên hoặc **Kiểm chứng** để xem kết quả của đúng cấu hình đang chọn.

### Kết nối SSI trên máy cá nhân

Biểu đồ nến lấy dữ liệu từ SSI FastConnect theo mã và khoảng xem, rồi giữ nến trong bộ nhớ trình duyệt để vẽ và thu phóng. Bảng xếp hạng cuối ngày đọc được từ kho SQLite đã có, kể cả khi ngoại tuyến.

Nếu chưa có `.env`, sao chép [`.env.example`](.env.example) thành `.env`. Đặt `DATA_PROVIDER=ssi`, `SSI_API_PROFILE=fastconnect_v3` và điền `SSI_API_KEY`, `SSI_API_SECRET` do SSI cấp. Giữ `.env` trên máy cá nhân.

```powershell
.\scripts\SSI_V3.ps1 -Lenh kiemtra
.\scripts\SSI_V3.ps1 -Lenh lichsu -SoPhien 15
```

Lệnh đầu kiểm tra cấu hình mà không gọi SSI. Lệnh sau lấy dữ liệu tổng hợp cuối ngày và mặc định lưu ở `runtime/ssi_daily.sqlite`. Biến môi trường `SSI_DAILY_DATABASE` cho phép chọn kho khác. [Hướng dẫn kết nối FastConnect V3](docs/V3_KET_NOI.md)

## Phương pháp và phạm vi

| Phương pháp | Dữ liệu và yếu tố | Cách sử dụng |
| --- | --- | --- |
| **Cuối ngày** (`daily-v2`) | REST `securitiesSummary`. Động lượng từ giá mở cửa đến giá đóng cửa, thanh khoản theo giá trị khớp và cân bằng mua–bán khối ngoại `(mua − bán) / (mua + bán)`. | Bảng xếp hạng trên bản web, với trọng số cân bằng hoặc ưu tiên động lượng. |
| **Trong phiên** (`intraday-v1`) | Nhật ký SSI WebSocket. Động lượng, thanh khoản, dòng tiền ngoại và mất cân bằng cung–cầu từ sổ lệnh. | Chấm cục bộ bằng phát lại nhật ký: dữ liệu giả lập và nửa phiên thật 09/11/2026 ([kết quả](evidence/v3_replay/KET_QUA.md)). Mã ngoài phiên LO, dữ liệu cũ hoặc thiếu không được xếp hạng. |

Điểm mỗi yếu tố là phân vị trong tập mã đủ điều kiện tại cùng mốc. Điểm tổng là tổng có trọng số của các điểm thành phần. Mỗi nhóm cần ít nhất 10 mã hợp lệ. Mã thiếu yếu tố bắt buộc đứng ở trạng thái **Chưa xếp hạng**. Điểm hỗ trợ sàng lọc danh sách theo dõi. Kết quả kiểm chứng phiên kế tiếp mang tính mô tả và chưa xác lập khả năng dự báo. [Đặc tả và giới hạn phương pháp](report/CO_SO_PHUONG_PHAP.md)

## Cấu trúc thư mục

| Vị trí | Nội dung |
| --- | --- |
| [`src/ssi_api/`](src/ssi_api/) | Kết nối FastConnect, thu thập REST và WebSocket, giải mã, phát lại và truy vấn nến. |
| [`src/data/`](src/data/) | Kho SQLite, chuẩn hóa dữ liệu, kiểm tra chất lượng và dữ liệu minh họa. |
| [`src/ranking/`](src/ranking/) và [`src/analytics/`](src/analytics/) | Tính điểm, xếp hạng và kiểm chứng phương pháp qua nhiều phiên. |
| [`src/web/`](src/web/) và [`api/`](api/) | Máy chủ Python, giao diện HTML/CSS/JavaScript và điểm vào Vercel. |
| [`scripts/`](scripts/) và [`requirements/`](requirements/) | Lệnh kiểm thử, công cụ vận hành và danh sách thư viện cho máy cá nhân. |
| [`webdata/`](webdata/) | Kho SSI cuối ngày và kết quả kiểm chứng tính sẵn cho bản web. |
| [`tests/`](tests/) và [`evidence/`](evidence/) | Kiểm thử tự động, dữ liệu tái lập và bằng chứng thực nghiệm. |
| [`docs/`](docs/) và [`report/`](report/) | Hướng dẫn kỹ thuật, cơ sở phương pháp và kịch bản trình diễn. |

## Cấu trúc dữ liệu

Mọi dấu thời gian được lưu và hiển thị theo giờ Việt Nam (`Asia/Ho_Chi_Minh`, UTC+7).

**Kho cuối ngày** `webdata/ssi_daily.sqlite`, bảng `daily_summary`. Mỗi dòng là một mã trong một phiên. Hiện có 29 phiên VN30 từ 19/10/2026 đến 27/11/2026, mỗi phiên 30 mã thành phần cùng một dòng của chính chỉ số VN30.

| Cột | Ý nghĩa |
| --- | --- |
| `source`, `symbol`, `index_group`, `trading_date` | Khóa chính: nguồn (`ssi`), mã, rổ (`VN30`) và ngày giao dịch. Ghi lại cùng khóa thì cập nhật, không nhân đôi dòng. |
| `fetched_at` | Thời điểm thu thập (UTC+7). |
| `payload` | JSON đã chuẩn hóa từ REST `securitiesSummary`, gồm các trường dưới đây. |

| Trường trong `payload` | Đơn vị | Dùng cho |
| --- | --- | --- |
| `openPrice`, `closePrice`, `highPrice`, `lowPrice`, `averagePrice` | đồng | Động lượng mở cửa → đóng cửa, biểu đồ |
| `totalTradingValue`, `totalTradingVolume` | đồng, cổ phiếu | Thanh khoản khớp lệnh |
| `foreignBuyValue`, `foreignSellValue`, `foreignBuyVolume`, `foreignSellVolume` | đồng, cổ phiếu | Cân bằng mua–bán khối ngoại |
| `foreignRoom`, `foreignRemain` | cổ phiếu | Hiển thị room ngoại |
| `ptTotalTradedValue`, `ptTotalTradedVolume` | đồng, cổ phiếu | Đối chiếu giao dịch thỏa thuận |
| `priceChange`, `priceChangePercent` | đồng, % | Lợi suất đối chiếu trong kiểm chứng |
| `present_fields`, `invalid_fields` | danh sách | Trường SSI có trả về và trường bị loại vì sai kiểu, âm hoặc không hữu hạn |

**Nhật ký trong phiên** (`runtime/ssi.sqlite`, chỉ có trên máy thu), bảng `events`: `id`, `source`, `run` (lần thu), `received_at` (giờ nhận tại máy), `channel` (QUOTE, TRADE, ROOM, MARKET_FLAG), `payload` (JSON gốc đã giải mã) và `fingerprint` (duy nhất, dùng để loại gói trùng). Kho mã chỉ lưu bản tóm tắt từng buổi trong [`evidence/v3_sessions/stream/`](evidence/v3_sessions/stream/) vì nhật ký thô khoảng 4 GB mỗi phiên.

**Kết quả kiểm chứng** `webdata/validation.json`: kết quả tính sẵn cho 4 cấu hình (2 bộ trọng số × 2 cách tính khối ngoại), kèm SHA-256 của dữ liệu và mã để không dùng nhầm kết quả cũ.

## Giới hạn đã biết

- **Nguồn:** dữ liệu lấy từ SSI FastConnect. Bộ nối NEO API chưa dùng được vì tài khoản chưa có quyền dữ liệu thị trường.
- **Mẫu nhỏ:** 29 phiên, 27 cặp phiên liền nhau để kiểm chứng. IC phiên kế tiếp xấp xỉ 0 và chỉ mang tính mô tả. Điểm không phải xác suất tăng giá.
- **Thiếu phiên 24/11/2026:** kho không có phiên này. Kiểm chứng không nối qua khoảng trống chưa xác nhận.
- **Thanh khoản đo quy mô:** điểm thanh khoản dùng giá trị khớp tuyệt đối nên ưu tiên mã vốn hóa lớn (thứ tự giữa hai ngày có Spearman trung bình 0,88). Dashboard hiển thị thêm thanh khoản tương đối so với 10 phiên trước của chính mã, nhưng chỉ số này chưa đưa vào điểm. [Phân tích](evidence/daily_v2/THANH_KHOAN_TUONG_DOI.md)
- **Khối ngoại gồm thỏa thuận:** số khối ngoại của SSI gồm cả giao dịch thỏa thuận, trong khi giá trị khớp thì không.
- **Giá chưa điều chỉnh quyền:** chưa xử lý ngày giao dịch không hưởng quyền trong lợi suất đối chiếu.
- **Mô hình trong phiên** (4 yếu tố, có mất cân bằng sổ lệnh) mới chấm trên một nửa phiên thật (chiều 09/11/2026), chạy cục bộ bằng phát lại. Bản web công khai chỉ có chế độ cuối ngày. Các buổi thu 10/11–27/11 chỉ có bản tóm tắt, không có nhật ký để chấm lại.
- **Không giao dịch:** sản phẩm chỉ đọc dữ liệu thị trường, không đặt lệnh và không đọc dữ liệu tài khoản.

## Kiểm thử và tái lập

Sau khi cài thư viện, chạy kiểm tra cấu hình dự án và bộ kiểm thử cục bộ. Lệnh này không cần khóa SSI.

```powershell
.\scripts\CHECK_PROJECT.ps1
```

Để tái lập kiểm chứng theo giá trị khối ngoại từ bộ dữ liệu cố định, kích hoạt môi trường Python rồi chạy hai lệnh sau.

```powershell
& "$HOME\.venv\Scripts\Activate.ps1"
python -m src.cli validate-daily --input-json evidence/daily_v2/value/input_daily.json --foreign value --output runtime/reproduce_daily_v2
```

Để tái lập **chấm điểm trong phiên trên nhật ký WebSocket thật** (chiều 09/11/2026), dựng lại nhật ký từ tệp lưu trữ 3,2 MB rồi chấm tại một mốc. Không cần khóa SSI. Nhật ký dựng lại trùng khớp từng sự kiện với bản gốc 1,2 GB. [Kết quả và hướng dẫn](evidence/v3_replay/KET_QUA.md)

```powershell
python -X utf8 -m src.cli rebuild-v3 --archive evidence/v3_replay/stream-2026-11-09-chieu.jsonl.gz --db runtime/replay-20261109.sqlite
python -X utf8 -m src.cli score-v3 --db runtime/replay-20261109.sqlite --as-of 2026-11-09T14:15:00+07:00
```

Xem [bằng chứng theo giá trị](evidence/daily_v2/value/KIEM_TRA_PHIEN_KE_TIEP.md), [bằng chứng theo khối lượng](evidence/daily_v2/volume/KIEM_TRA_PHIEN_KE_TIEP.md) và [hướng dẫn kiểm thử toàn tuyến](docs/TASK_6_KIEM_THU_TOAN_TUYEN.md).

## Triển khai và cập nhật dữ liệu

Vercel phục vụ bản web và đọc kho `webdata/ssi_daily.sqlite` cùng kết quả kiểm chứng từ kho mã. Biểu đồ nến cần `SSI_API_KEY` và `SSI_API_SECRET` riêng trong cấu hình Vercel. GitHub Actions dùng cùng tên biến trong **GitHub Secrets** để thu thập dữ liệu.

- **SSI daily summaries** đặt lịch lúc **15:20, 15:50 và 16:20** giờ Việt Nam từ thứ Hai đến thứ Sáu. Workflow lấy lại 15 phiên gần nhất và cập nhật kho dữ liệu cùng kết quả kiểm chứng. Có thể chạy tay bằng **Run workflow**. [Workflow dữ liệu cuối ngày](.github/workflows/ssi-daily.yml)
- **SSI stream capture** thường được khởi động bằng **Run workflow**. Để trống số giây để thu theo khung **08:55–11:35** hoặc **12:55–15:05** giờ Việt Nam. Bản tóm tắt thu thập được lưu trong kho mã. [Workflow thu trong phiên](.github/workflows/ssi-stream.yml) · [Bản tóm tắt](evidence/v3_sessions/stream/)

Xem [hướng dẫn triển khai và vận hành](docs/TRIEN_KHAI_VERCEL.md). Trao đổi về lỗi hoặc đề xuất tại [GitHub Issues](https://github.com/MasonTahieu/Goi1-CuoiKi/issues).
