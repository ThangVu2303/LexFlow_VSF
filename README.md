# LexFlow — Rà soát luồng dữ liệu cá nhân từ mã nguồn

LexFlow là dự án xây dựng công cụ đọc mã nguồn ứng dụng web để xác định **dữ liệu cá nhân được thu thập ở đâu, đi qua thành phần nào và có được gửi tới dịch vụ bên ngoài hay không**. Kết quả hướng tới việc hỗ trợ rà soát nghĩa vụ bảo vệ dữ liệu cá nhân tại Việt Nam, kèm căn cứ điều khoản và vị trí bằng chứng theo dạng `tệp:dòng`.

Dự án hướng tới lập trình viên tự do, agency và startup cần rà soát ứng dụng trước khi bàn giao hoặc phát hành.

## Demo dự kiến

Ví dụ tham chiếu là một ứng dụng đặt sân cầu lông có tính năng tìm sân gần nhất. Ứng dụng lưu vị trí người dùng và có ô đồng ý được tích sẵn.

1. Chọn kho mã và nhập thông tin doanh nghiệp.
2. Quét mã nguồn, sau đó xem trước nội dung có thể được gửi cho mô hình AI.
3. Xem phát hiện kèm bằng chứng trong mã và căn cứ tương ứng.
4. Người phụ trách rà soát kết quả và tạo bản nháp hồ sơ đánh giá tác động (DPIA).

## Tính năng dự kiến

- **Quét tĩnh mã nguồn** để tìm cột dữ liệu trong schema SQL, lời gọi API bên ngoài và biểu mẫu xin đồng ý.
- **Xem trước dữ liệu gửi cho AI** với thông tin bí mật đã được che. AI hỗ trợ phân loại dữ liệu và kiểm chứng đường đi của dữ liệu.
- **Đối chiếu bằng bộ quy tắc** dựa trên bảng căn cứ pháp lý. Phạm vi tham chiếu gồm Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15, Nghị định 356/2025 và Nghị định 330/2025.
- **Báo cáo theo ba nhóm** gồm chuyển dữ liệu cá nhân ra nước ngoài (C1), thu thập và lưu sự đồng ý (C2), và điều kiện miễn trừ cho doanh nghiệp nhỏ hoặc siêu nhỏ (C3).
- **Tạo bản nháp DPIA** sau bước rà soát của người phụ trách.

## Kiến trúc dự kiến

```text
Kho mã ứng dụng
  → Quét tĩnh schema và mã nguồn
  → Xem trước dữ liệu gửi cho AI
  → Phân loại dữ liệu và kiểm chứng đường đi
  → Đối chiếu bằng bộ quy tắc
  → Báo cáo và bản nháp DPIA
```

## Cấu trúc thư mục đề xuất

| Đường dẫn | Nội dung dự kiến |
| --- | --- |
| `codebase/` | Bộ quét, phân loại dữ liệu, kiểm chứng luồng, bộ quy tắc và báo cáo |
| `data/legal/` | Bảng căn cứ pháp lý cho bộ quy tắc |
| `data/demo_repos/` | Kho mã mẫu dùng để minh họa các tình huống rà soát |
| `data/cases/` | Tình huống đã gán nhãn để đánh giá kết quả |
| `web/` | Giao diện rà soát |
| `docs/` | Hướng dẫn, tài liệu kỹ thuật và kịch bản demo |
| `eval/` | Bộ câu thử, tiêu chí và kết quả đánh giá |
| `tests/` | Kiểm thử tự động |

## Chạy thử và đánh giá

Kho mã hiện có backend Python trong `codebase/`. Để khởi động API cục bộ bằng PowerShell, chạy:

```powershell
$env:LEXFLOW_MODE = "rule"
python codebase/server.py
```

Kiểm tra trạng thái tại <http://127.0.0.1:8000/api/health>. Có thể đổi cổng bằng `LEXFLOW_PORT`. Demo đầy đủ cần bổ sung giao diện, kho mã mẫu và dữ liệu pháp lý. Dự án chưa có số liệu benchmark.

## Lưu ý

LexFlow được định hướng là công cụ hỗ trợ rà soát mã nguồn. Kết quả cần được người có chuyên môn kiểm tra trước khi sử dụng để đưa ra quyết định pháp lý.
