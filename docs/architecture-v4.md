# Kiến trúc phân tích LexFlow V4

## Đầu vào và phân tích cục bộ

CLI và dịch vụ web dùng chung tools._context. Khi đọc thư mục hoặc ZIP, hệ thống bỏ qua thư mục build và tệp vượt giới hạn kích thước. Việc quét không thực thi JavaScript của repo.

- [parser.py](../codebase/analysis/parser.py) dùng Tree-sitter cho JS, JSX, MJS, CJS, TS và TSX. Vị trí trả về gồm dòng và cột theo byte UTF-8, bắt đầu từ 1.
- [symbols.py](../codebase/analysis/symbols.py) lập bảng khai báo theo phạm vi, tra import tương đối và alias @/ ở gốc hoặc src, nối hàm với nơi gọi và giá trị trả về.
- [data_flow.py](../codebase/analysis/data_flow.py) lần ngược từ lệnh gửi qua đối số, tham số, biến, thuộc tính, mẫu chuỗi, map, join, JSON và truy vấn. Kết quả gồm các bước liên quan, trường dữ liệu và cờ bất định. Các bước có thể thuộc nhiều nhánh, không mô tả thứ tự thực thi ở runtime.
- [context.py](../codebase/analysis/context.py) dùng Regex dự phòng cho tệp thiếu cú pháp hoặc không được parser xử lý. Khi đủ mã, mô-đun đối chiếu thêm bí danh chủ thể trên bản ghi đồng ý trước đó trong cùng phạm vi, với cùng mục đích và thuộc tính.
- [verify.py](../codebase/verify.py) đối chiếu trích dẫn và lưu vị trí khớp, kể cả khi chưa nối được toàn bộ chuỗi. Lần xác minh bổ sung chỉ dùng khi có đoạn định nghĩa mới và kết quả ban đầu thiếu bằng chứng. Bộ lọc secret là cơ chế theo mẫu, cần kiểm tra nội dung xem trước khi dùng dữ liệu riêng.

## Trạng thái bằng chứng và hiển thị

| Trạng thái | Cách đọc |
|---|---|
| VERIFIED | Bộ xác minh chấp nhận đường đi hoặc kết quả có trích dẫn |
| PARTIAL | Giữ được một phần bằng chứng, cần đối chiếu thêm |
| INSUFFICIENT | Thiếu mã hoặc chưa xác định được nguồn |
| INVALID | Trích dẫn bị loại |
| NO_PERSONAL_DATA | Không phát hiện dữ liệu cá nhân trong phần được kiểm tra |

C1 giữ hợp đồng cũ. Khi trả CAN_LUAT_SU, review_type bằng technical yêu cầu bổ sung mã hoặc ngữ cảnh, legal yêu cầu đánh giá nguồn và nghĩa vụ. Đối với nội dung đa phương tiện, nếu model xác nhận nguồn hệ thống, đoạn gửi có trường dữ liệu và MIME, một lời gọi cùng biến có loại tệp và mô tả giải thích nội dung, C1 có thể kích hoạt với cờ suy_luan_ngu_canh và PARTIAL. Đây là suy luận cần kiểm tra thủ công. Không coi cờ này là đường truyền đã xác minh đầy đủ. C3 giữ nguyên cách tính.

## Giới hạn

Hệ thống chưa phân giải toàn bộ đối tượng động, alias tùy biến, re-export, callback, framework và đường dẫn tạo lúc chạy. Phép biến đổi như băm, che hoặc tổng hợp cần xem xét riêng. Việc khớp tên thuộc tính không chứng minh danh tính chủ thể. Nhánh khác nhau có thể bị gộp. Đoạn trích bị cắt có thể thiếu hẳn khai báo hoặc nơi gọi. Bộ phân tích AST thuần có thể bỏ sót các đoạn này. Chế độ kết hợp vẫn giới hạn kiểm chứng AI ở năm điểm gửi đầu tiên mỗi lần quét.

Điều chỉnh giới hạn trong [.env.example](../.env.example). Mặc định phân tích tới 8 bước liên kết biến và hàm, giới hạn 50 bước bằng chứng mỗi lát cắt và 12 đoạn bổ sung mỗi đợt. Mỗi lượt xác minh ban đầu có thể thử lại một lần nếu JSON lỗi. Lần mở rộng chỉ gọi một lần, độc lập với retry HTTP.
