# LexFlow · Báo cáo tuân thủ

mrkee157/Bookminton · 2026-12-30

Đánh giá sơ bộ dựa trên mã đã quét và thông tin bạn cung cấp. LexFlow chưa kiểm chứng hồ sơ thực tế. Kết quả không thay thế ý kiến pháp lý.
1 tệp chưa phân tích được đầy đủ. Hãy kiểm tra phạm vi trước khi kết luận.
Phân tích cú pháp tổng quát chỉ nhận diện một số mẫu gửi dữ liệu. Kiểm tra thêm các hàm tự viết, ORM và cấu hình khi chạy.
Repo có 7 lời gọi ra ngoài, giới hạn 5 yêu cầu kiểm chứng AI.

## C1 · Chuyển dữ liệu ra nước ngoài

**Chưa rõ nơi xử lý**

Mã nguồn chưa chứng minh việc chuyển trên thực tế.

### Việc cần làm
Đối chiếu nhật ký gửi và hợp đồng dịch vụ để xác định dữ liệu, bên nhận và quốc gia xử lý.

Căn cứ đối chiếu · Điều 20 Luật 91/2025/QH15 · Điều 17–18 Nghị định 356/2025/NĐ-CP

### Thông tin do người dùng cung cấp
- Đơn vị đã gửi dữ liệu cá nhân thật ra nước ngoài hoặc dùng nền tảng ở nước ngoài để xử lý dữ liệu thu thập tại Việt Nam chưa? — Chưa rõ

### Bằng chứng trong mã nguồn
- lib/notify/email.ts:35 · resend.emails.send · profiles.email
- lib/notify/email.ts:35 · resend.emails.send · (email) địa chỉ người nhận

## C2 · Xin và lưu sự đồng ý

**Cần làm rõ căn cứ xử lý**

Chưa xác định căn cứ phù hợp với từng mục đích.

### Việc cần làm
Liệt kê mục đích, kiểm tra thỏa thuận và trường hợp tại Điều 19. Nếu cần đồng ý, xin và lưu trước khi xử lý.

Căn cứ đối chiếu · Điều 9, 19 Luật 91/2025/QH15 · Điều 6 Nghị định 356/2025/NĐ-CP

### Thông tin do người dùng cung cấp
- Đơn vị xử lý dữ liệu cá nhân trong luồng này theo cách nào? — Chưa rõ

### Bằng chứng trong mã nguồn
- components/auth/auth-form.tsx:64 · Thông báo điều khoản
- components/auth/auth-form.tsx:26 · Đăng nhập hoặc đăng ký
- supabase/migrations/20260101000600_triggers.sql:4 · Tạo hồ sơ sau đăng ký
- supabase/migrations/20260101000500_functions.sql:11 · Ghi dữ liệu cá nhân vào hồ sơ

## C3 · Điều kiện miễn trừ

**Chưa đủ thông tin về miễn trừ**

Cần đối chiếu loại hình, hoạt động, số người và nhóm dữ liệu thực tế.

### Việc cần làm
Kiểm tra hồ sơ đơn vị, số người đã xử lý dữ liệu và các trường nhạy cảm chưa phân loại.

Căn cứ đối chiếu · Điều 38 Luật 91/2025/QH15 · Điều 41 Nghị định 356/2025/NĐ-CP

### Thông tin do người dùng cung cấp
- Đơn vị có cung cấp dịch vụ xử lý dữ liệu cá nhân cho bên khác không? — Chưa rõ
- Loại hình — Chưa rõ
- Số người lũy kế — Chưa rõ

### Bằng chứng trong mã nguồn
Nhóm dữ liệu · tai_chinh
- supabase/migrations/20260101000300_tables.sql:23
- supabase/migrations/20260101000300_tables.sql:24
- supabase/migrations/20260101000300_tables.sql:25
- supabase/migrations/20260101000300_tables.sql:67
- supabase/migrations/20260101000300_tables.sql:68
- supabase/migrations/20260101000300_tables.sql:78