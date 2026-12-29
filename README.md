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

Giao diện trong `web/` được phục vụ cùng API Python. Để chạy cục bộ bằng PowerShell, dùng lệnh sau.

```powershell
$env:LEXFLOW_MODE = "rule"
python -m pip install -r requirements.txt
python codebase/server.py
```

Mở <http://127.0.0.1:8000/> và chọn **Đặt sân cầu lông** để đi từ quét mã đến bản nháp DPIA. Có thể đổi cổng bằng `LEXFLOW_PORT` và kiểm tra API tại <http://127.0.0.1:8000/api/health>. Giao diện dùng chế độ bộ quy tắc khi mới mở. Chế độ AI dùng cấu hình model của backend và hiển thị rõ khi đang dùng model mô phỏng.

Giao diện nhận **tệp ZIP tối đa 500 MB**. Có thể đặt `LEXFLOW_MAX_ZIP_MB` từ 1 đến 500 trong `.env` và khởi động lại server. Khi tải trực tiếp, server ghi từng phần vào tệp tạm và tự xóa khi xử lý xong. Cần đủ chỗ trống cho tệp ZIP trên ổ đĩa tạm. API vẫn hỗ trợ `zip_base64`, nhưng với tệp lớn nên dùng `application/zip` để tiết kiệm RAM. Tải qua URL GitHub có giới hạn riêng 20 MB.

Kích thước toàn dự án sau giải nén có thể vượt 500 MB. Mỗi ZIP được có tối đa 200.000 mục và 1.024 MB mã nguồn được đọc sau khi lọc. Tệp lớn hơn `AST_MAX_FILE_SIZE_KB` (mặc định 500 KB) được bỏ qua. Nên bỏ `node_modules`, `.git` và các thư mục build trước khi nén. Dung lượng RAM cần cho bước phân tích phụ thuộc vào lượng mã nguồn thực tế.

## Giao diện và duyệt kết luận

Mở từng thẻ C1, C2 hoặc C3 để xem căn cứ và bằng chứng. Với phát hiện cần duyệt, bạn có thể xác nhận hoặc bác bỏ. Tại cổng duyệt, đánh dấu các phát hiện đã đọc, nhập tên, chọn vai trò và xác nhận trách nhiệm để tạo bản nháp. Khi cập nhật thông tin đơn vị, bạn cần duyệt lại kết luận mới.

Quyết định duyệt, tên và vai trò chỉ tồn tại trong thẻ trình duyệt hiện tại. Bản nháp tải về sử dụng kết luận của bộ quy tắc, kể cả khi người duyệt bác bỏ phát hiện.

Mã nguồn giao diện Preact nằm trong `frontend/`. Máy chủ Python phục vụ bản đã biên dịch trong `web/`. Sau khi sửa JSX, chạy hai lệnh sau từ thư mục gốc.

```powershell
npm ci --prefix frontend
npm run build --prefix frontend
```

## Benchmark lõi

Chạy `python run.py check` để kiểm tra bộ câu hỏi và `python run.py benchmark` để đo C1–C3 bằng bộ quy tắc cục bộ. Xem [hướng dẫn cấu hình và tự chạy benchmark](eval/README.md).

## Lưu ý

LexFlow được định hướng là công cụ hỗ trợ rà soát mã nguồn. Kết quả cần được người có chuyên môn kiểm tra trước khi sử dụng để đưa ra quyết định pháp lý.

## Phân tích mã nguồn đa ngôn ngữ

LexFlow giữ bộ truy vết chuyên biệt cho JS/TS và bổ sung Tree-sitter tổng quát cho nhiều ngôn ngữ, gồm C#, Python, Java, PHP và Go. Sau khi tải ZIP, xem **Phạm vi quét** để kiểm tra ngôn ngữ, framework, số tệp đã đọc và các giới hạn. Trong chi tiết C1, mở **Truy vết luồng dữ liệu** để xem từng bước có bằng chứng.

Chạy `python -m pip install -r requirements.txt` với Python 3.11 trước khi khởi động server. `LEXFLOW_ANALYZER` chọn cách phân tích tĩnh. `LEXFLOW_MODE` quyết định có dùng model hay không. Bộ 100 ca JS/TS vẫn dùng để kiểm tra hồi quy. Cần đánh giá riêng trên mã nguồn đa ngôn ngữ trước khi kết luận về độ chính xác.

- [Phạm vi truy vết, kiểm thử đa ngôn ngữ và giới hạn](docs/multilingual-v11.md)

- [Kiến trúc và giới hạn](docs/architecture-v4.md)
- [Đối chứng và benchmark lần 4](docs/benchmark-methodology.md)
