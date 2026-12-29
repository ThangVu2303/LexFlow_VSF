# LexFlow · Phân tích repository đa ngôn ngữ

## Kiểm tra trên giao diện

1. Khởi động `python -X utf8 codebase/server.py` rồi mở [LexFlow](http://127.0.0.1:8000/).
2. Tải một tệp ZIP, chọn **Bộ quy tắc** để chạy cục bộ. Trong **Phạm vi quét**, xem số tệp được đọc, dấu hiệu framework và các tệp cần đối chiếu.
3. Chọn **Phân tích** và mở C1. Khi có đủ các bước, phần **Truy vết luồng dữ liệu** cho biết tệp, dòng và đoạn mã tương ứng.
4. Với Hybrid, kiểm tra kỹ bản xem trước trước khi gửi. API bên ngoài có thể tính phí. Đoạn mã chưa hỗ trợ được chọn theo mẫu, không gửi nguyên repository. Tên biến, mã nghiệp vụ và một số chuỗi có thể chứa thông tin riêng tư dù đã có bộ lọc. Dùng Rule với dữ liệu không được phép chia sẻ.

## Cách đọc kết quả

| Mức xử lý | Phạm vi |
|---|---|
| AST chuyên biệt | JS, JSX, TS, TSX và một số biến thể module. Giữ bộ phân tích V10 cho lời gọi, biến, hàm và payload. |
| AST tổng quát | Cây cú pháp được đọc thành công. Chỉ một số dạng lời gọi, biểu thức, tham số và phép gán được chuẩn hóa. Mức này không bảo đảm mọi SDK, framework hoặc luồng đều được hiểu. |
| Cấu hình, lược đồ | JSON, YAML, XML, tệp dự án và SQL giúp nhận diện công nghệ hoặc cấu trúc. Địa chỉ trong cấu hình không tự tạo bằng chứng gửi đi. |
| Dò mẫu, lỗi cú pháp, chưa có bộ phân tích | Cần đối chiếu thủ công. Với một số tệp, hệ thống gợi ý vị trí có dấu hiệu gửi dữ liệu. |
| Vượt giới hạn | Kiểm tra số lượng tệp, kích thước, định dạng và ngân sách phân tích. Tệp bị bỏ qua không thể chứng minh ứng dụng an toàn. |

**Phạm vi đo được.** Tệp ZIP và thư mục cục bộ dùng chung bộ lọc. Bản dựng, thư viện, tệp nhị phân và một số tệp riêng tư bị loại. Giới hạn cho mỗi tệp là `AST_MAX_FILE_SIZE_KB` (mặc định 500 KB). Mã nguồn đi qua Tree-sitter tổng quát có ngân sách riêng `GENERIC_AST_MAX_MB` (mặc định 32 MB, tối đa 256 MB) để giới hạn RAM. Bộ quét báo rõ tệp vượt ngân sách. Tệp UTF-8 và UTF-16 có BOM được hỗ trợ. Tên framework là gợi ý dựa trên tệp và khai báo trong mã.

## Luồng có thể kiểm tra

- **ASP.NET Core** · Xét các lời gọi như `PostAsync`, `PostAsJsonAsync` và một số mẫu `SendAsync` với `HttpRequestMessage`. Với Entity Framework, đối chiếu `DbSet<T>` và thuộc tính vô hướng của lớp khớp duy nhất. Chưa phân giải toàn bộ cấu hình qua dependency injection, địa chỉ ghép động, reflection hoặc phương thức overload.
- **Nối qua HTTP** · Ghép phương thức, đường dẫn tương đối và khóa dữ liệu rõ ràng. Hỗ trợ một số mẫu fetch/axios, Python và C# tới ASP.NET Core, FastAPI/Flask hoặc Spring. Khi có nhiều handler hoặc nhiều lời gọi trùng tuyến, hệ thống không tự ghép. Liên kết tĩnh không chứng minh hành vi thực tế lúc chạy.
- **Ngôn ngữ đặc thù** · Nếu thiếu grammar, bộ chỉ mục chỉ chọn các đoạn có dấu hiệu gửi đi. Hybrid đề xuất vị trí nguồn, đích và biến từ chính đoạn được xem trước. Bộ kiểm tra đối chiếu số dòng, tên biến và vị trí gửi. Đề xuất vẫn cần người kiểm tra, không tự kích hoạt C1. Giới hạn hiện tại là hai đoạn gợi ý mỗi tệp và mười hai đoạn mỗi repo, dùng chung ngân sách xác minh của LexFlow.
- **C2** · Phân biệt bằng chứng đồng ý, căn cứ được khai báo và dữ liệu mà ứng dụng xử lý. Khi quét repository, nếu chỉ thấy dữ liệu cá nhân, cần xác nhận thêm về căn cứ và nơi lưu bằng chứng. Trường người tạo bản ghi, phiên bản cấu hình hoặc nội dung duyệt chấm công không được dùng thay cho sự đồng ý. Phân tích mục đích, chủ thể và rút lại hiện dựa trên các mẫu khai báo tường minh, chưa kiểm chứng được hồ sơ ngoài hệ thống. Với đoạn mã rời, quy tắc đánh giá theo lược đồ được cung cấp vẫn được giữ.
- **C3** · Dùng cột nhận diện được từ SQL hoặc Entity Framework. Cần xác nhận thông tin doanh nghiệp và quy mô xử lý.

## Truy vết trên biểu diễn chung

`analysis/ir/relations.py` lưu phép ghi theo đối tượng, phạm vi hàm, kiểu và liên kết giữa giao diện với lớp thực thi. `data_flow.reaching_writes` chỉ lấy các phép ghi trước điểm sử dụng. Ghi đè trực tiếp thay giá trị cũ, còn ghi có điều kiện giữ cờ cần kiểm tra. JS/TS dùng lại cây cú pháp chuyên biệt và chỉ bổ sung bằng chứng trùng vị trí gọi hoặc đích cấu hình chưa được nhận diện.

- **HTTP và SMTP** · Phân biệt đối tượng yêu cầu, lệnh gửi mạng, hàm nội bộ và kết nối SMTP. Theo dõi một số cách đóng gói JSON, Base64, luồng byte và multipart. Số đoạn mã là số vị trí bằng chứng, không phải số lần truyền dữ liệu.
- **Địa chỉ** · Đọc khóa được tham chiếu trong JSON, YAML đơn giản, properties hoặc mẫu môi trường. Không đọc biến môi trường đang chạy của ứng dụng được quét. Giá trị cấu hình có thể thay đổi sau triển khai. Hai cấu hình mâu thuẫn, đích động hay proxy cần đối chiếu riêng.
- **Loại trừ suy luận quá mức** · Một tệp có grammar vẫn có thể dùng SDK chưa nhận diện được. Nếu gặp nhiều lời gọi, nhiều lớp cùng thực thi, biến đổi chưa biết hoặc vượt giới hạn truy vết, hãy kiểm tra từng nhánh. Gợi ý AI về biến trung gian phải khớp các dòng đã xem trước và vẫn cần người rà soát.
- **Phạm vi kiểm thử** · Các ca gán thuộc tính và đối chứng dùng JavaScript, TypeScript, C#, Java, Python, Go, PHP, Ruby, Rust, Kotlin và Lua. Các ca khác kiểm tra riêng interface, callback, cấu hình, phạm vi đồng ý và bằng chứng AI giả lập. Đây là kiểm thử hành vi trên mẫu tổng hợp, chưa đo chất lượng trên mọi framework.

## Kiểm thử ngoại tuyến

```powershell
python -m pytest -q eval/tests/test_multilingual.py eval/tests/test_shared_flow.py
python -m pytest -q
python -X utf8 eval/benchmark_100.py --mode rule
```

Các ca tổng hợp có kiểm tra cả luồng đúng, URL trong chú thích, khóa không liên quan, route không khớp, bằng chứng AI không hợp lệ và tệp bị bỏ qua. Đánh giá V10 Hybrid 94/100 chỉ áp dụng cho bộ 100 ca đã đo ở V10. Không dùng số đó để suy ra độ chính xác trên repository chưa từng được kiểm thử.

## C2 khi quét luồng đăng ký

LexFlow có thể trả về **Cần rà soát** nếu tìm thấy thao tác đăng ký hoặc đăng nhập kèm thông báo điều khoản trong JSX, liên kết được thao tác xác thực với trigger tạo hồ sơ và chưa thấy bước ghi nhận sự đồng ý phù hợp. Phân tích này hỗ trợ một số mẫu React và Supabase Auth có migration SQL. Ứng dụng hiển thị vị trí trong mã, hướng xử lý và căn cứ cần đối chiếu. Cảnh báo kỹ thuật không gán mức phạt.

Khi thiếu mã liên quan hoặc có dấu hiệu quản lý đồng ý ở nơi khác, cần kiểm tra thêm. API tách danh sách `can_cu_tham_chieu` dùng để hướng dẫn rà soát khỏi `can_cu` dùng để đánh giá kết luận. Cách chấm M2 giữ nguyên. Kiểm thử bằng `python -m pytest -q eval/tests/test_consent_review.py`.
