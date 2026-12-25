# LexFlow — 12 tình huống từ corpus

Bộ [corpus_cases.jsonl](corpus_cases.jsonl) gồm 12 tình huống từ 3 repo Next.js và Supabase công khai, được ghi dưới các mã `repo-01` đến `repo-03`. Có 7 tình huống ở đợt 1 và 5 ở đợt 2. Tất cả thuộc tập `dev`. Mỗi tình huống có mô tả, schema, đoạn mã và nhãn kỳ vọng. Quy tắc gán nhãn nằm ở [mục 12 của LABELING.md](LABELING.md#12-case-dựng-từ-repo-công-khai-corpus_casesjsonl-nguồn-data_that).

## Đợt 1

| Mã case | Tình huống | Điểm cần kiểm tra |
| --- | --- | --- |
| `dt-r01-001` | Phiếu khám lưu chẩn đoán và sinh hiệu của bệnh nhân. | Nhận diện dữ liệu sức khỏe và yêu cầu xác nhận thông tin để đánh giá miễn trừ. |
| `dt-r02-001` | Hệ thống gửi bản ghi âm cuộc gọi tới Gemini và Anthropic. Repo có bảng ghi nhận sự đồng ý nhưng bảng này không áp dụng cho khách bị ghi âm. | Theo dõi luồng gửi bản ghi và kiểm tra sự đồng ý có gắn đúng chủ thể. |
| `dt-r02-002` | Ứng dụng có bảng ghi nhận sự đồng ý gắn với số điện thoại hoặc email và dùng Resend để gửi email. | Nhận diện bằng chứng về sự đồng ý và luồng dữ liệu gửi qua dịch vụ email. |
| `dt-r02-003` | Ứng dụng dùng GPS để chấm công nhân viên. | Nhận diện tọa độ gắn với nhân viên là dữ liệu vị trí cần xem xét khi đánh giá miễn trừ. |
| `dt-r02-004` | Chatbox tự chèn họ tên vào lời nhắc gửi tới mô hình AI. | Kiểm tra cả dữ liệu hệ thống thêm vào lời nhắc và nội dung người dùng nhập. |
| `dt-r03-001` | Tọa độ lưu trong ứng dụng quản lý lớp học là tọa độ của trường và chưa được sử dụng. | Kiểm tra tọa độ thuộc về đối tượng nào trước khi phân loại dữ liệu vị trí cá nhân. |
| `dt-r03-002` | Ứng dụng gửi email mời qua Supabase Auth. | Kiểm tra trường hợp đối chứng C1 theo quy ước gán nhãn của bộ dữ liệu. |

## Đợt 2

| Mã case | Tình huống | Điểm cần kiểm tra |
| --- | --- | --- |
| `dt-r01-002` | Ứng dụng phòng khám lưu đơn thuốc và ảnh siêu âm. Case giả định cơ sở là hộ kinh doanh có 2.000 chủ thể dữ liệu. | Kiểm tra nhãn `MAT_MIEN_TRU` của C3 theo giả định được ghi trong case. |
| `dt-r02-005` | Trường vị trí là thứ hạng Google trong báo cáo SEO tổng hợp. | Xác định ý nghĩa của trường dựa trên ngữ cảnh sử dụng. |
| `dt-r02-006` | Nhân viên nhập thông tin đơn hàng của khách vào nhóm chat và ứng dụng gửi nội dung tới Anthropic. | Nhận diện dữ liệu của khách do nhân viên nhập và theo dõi luồng gửi qua chatbox. |
| `dt-r02-007` | Ứng dụng gọi Facebook Graph API để lấy số liệu chi tiêu quảng cáo của công ty. | Kiểm tra trường hợp gọi API bên ngoài với dữ liệu tổng hợp của doanh nghiệp. |
| `dt-r02-008` | Trợ lý giao việc tự ghép họ tên và chức vụ của nhân viên vào lời nhắc hệ thống gửi tới Anthropic. | Kiểm tra dữ liệu cá nhân được chèn vào lời nhắc hệ thống. |

## Nhãn kỳ vọng

C1 kiểm tra luồng chuyển dữ liệu cá nhân ra nước ngoài. C2 rà soát bằng chứng về sự đồng ý. C3 đánh giá điều kiện miễn trừ.

| Mã case | C1 | C2 | C3 |
| --- | --- | --- | --- |
| `dt-r01-001` | `KHONG_KICH_HOAT` | `KICH_HOAT` | `CAN_NGUOI_XAC_NHAN` |
| `dt-r02-001` | `KICH_HOAT` | `KICH_HOAT` | `CAN_NGUOI_XAC_NHAN` |
| `dt-r02-002` | `KICH_HOAT` | `KHONG_KICH_HOAT` | `CAN_NGUOI_XAC_NHAN` |
| `dt-r02-003` | `KHONG_KICH_HOAT` | `KICH_HOAT` | `CAN_NGUOI_XAC_NHAN` |
| `dt-r02-004` | `KICH_HOAT` | `KICH_HOAT` | `CAN_NGUOI_XAC_NHAN` |
| `dt-r03-001` | `KHONG_KICH_HOAT` | `KICH_HOAT` | `CAN_NGUOI_XAC_NHAN` |
| `dt-r03-002` | `KHONG_KICH_HOAT` | `KICH_HOAT` | `CAN_NGUOI_XAC_NHAN` |
| `dt-r01-002` | `KHONG_KICH_HOAT` | `KICH_HOAT` | `MAT_MIEN_TRU` |
| `dt-r02-005` | `KHONG_KICH_HOAT` | `KHONG_KICH_HOAT` | `CAN_NGUOI_XAC_NHAN` |
| `dt-r02-006` | `KICH_HOAT` | `KICH_HOAT` | `CAN_NGUOI_XAC_NHAN` |
| `dt-r02-007` | `KHONG_KICH_HOAT` | `KHONG_KICH_HOAT` | `CAN_NGUOI_XAC_NHAN` |
| `dt-r02-008` | `KICH_HOAT` | `KICH_HOAT` | `CAN_NGUOI_XAC_NHAN` |
