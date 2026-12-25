# LexFlow · Phân tích benchmark ngày 25/12/2026

**Hybrid đạt 23/30 (76,7%), tăng 6 ca so với chạy thuần quy tắc.** Điểm yếu lớn nhất là phát hiện luồng dữ liệu cá nhân gửi ra ngoài. Trong 7 ca mà nhãn yêu cầu kích hoạt C1, hệ thống chỉ kích hoạt đúng 3 ca. Ba ca bị bỏ sót và một ca được chuyển sang `CAN_LUAT_SU`.

## Điểm tăng đến từ đâu?

| Phép đo | Thuần quy tắc | Hybrid |
|---|---:|---:|
| Đạt toàn bộ tiêu chí | 17/30 | 23/30 |
| Mẫu từ repo thực | 5/12 | 6/12 |
| Mẫu tự viết | 12/18 | 17/18 |
| Đúng trạng thái C1 | 24/29 | 25/29 |
| Đúng trạng thái C2 | 26/29 | 28/29 |
| Đúng trạng thái C3 | 23/29 | 28/29 |
| Đúng đồng thời ba trạng thái | 17/29 | 24/29 |

Một ca chỉ kiểm tra từ chối, nên mẫu số khi đo trạng thái là 29. Để đạt cả ca, hệ thống còn phải khớp nhóm dữ liệu và tập căn cứ. Hybrid sửa được 9 ca, làm trượt 3 ca từng đạt và vẫn trượt 4 ca. Năm trong sáu ca tăng ròng đến từ bộ tự viết. Mẫu thực còn nhỏ và bốn lỗi C1 cùng thuộc repo-02, nên chưa thể suy rộng tỷ lệ này cho repo mới.

Theo bộ chấm, phân loại viết tắt đạt 7/7, trích dẫn đúng 17/21, báo động giả 1/9 và chỉ số từ chối đúng 14/14. Hai chỉ số có dưới 10 mẫu chưa đủ để kết luận theo ngưỡng. Cả bốn lỗi trong chỉ số trích dẫn đều đi kèm sai trạng thái C1. Ca `c2-du-003` cũng thừa căn cứ khi chấm toàn ca nhưng nằm ngoài 21 mẫu của chỉ số này.

## Bảy ca trượt và nguyên nhân

| Ca | Bằng chứng quan sát được | Hướng xử lý |
|---|---|---|
| `dt-r02-001` | Bộ quét thấy Gemini và `inline_data.data: b64`. Bước xác minh trả về không có trường cá nhân. C2 chấp nhận bảng đồng ý đủ ba trường dù bảng này dành cho form lead, theo [quy tắc gán nhãn](../data/cases/LABELING.md#L92). | Nối biến âm thanh với nguồn ghi âm. Kiểm tra đồng ý theo đúng khách hàng và mục đích ghi âm. Phải sửa cả C1 và C2 để ca này đạt. |
| `dt-r02-002` | Thấy Resend nhưng mẫu chỉ có dòng mở đầu `fetch`, thiếu trường người nhận. Nhánh email trả về nguồn chưa rõ, dẫn tới `CAN_LUAT_SU`. | Bổ sung đoạn dựng thư và đối số gọi hàm trong mẫu kiểm tra mở rộng. Phân biệt email người dùng với địa chỉ nội bộ cố định. |
| `dt-r02-004` | Mẫu có `user.full_name`, tên trong prompt và `messages`, thiếu đích gọi Claude. Bộ quét trả về danh sách rỗng nên bước xác minh không có gì để xét. | Lấy thêm đoạn gọi API hoặc SDK và nối với route. Không suy ra nhà cung cấp chỉ từ từ khóa `messages`. |
| `dt-r02-008` | Mẫu có chuỗi `full_name → roster → system → callClaude`. Bộ quét thấy URL Anthropic nhưng bước xác minh không nhận ra trường cá nhân. | Đưa cả nơi tạo prompt và nơi gọi hàm vào bằng chứng xác minh, kèm tệp và dòng. |
| `dt-r01-001` | Đúng ba trạng thái nhưng gán thêm `dinh_danh_dien_tu` cho `customers.cccd` với độ tin cậy 0,99. Nhãn chỉ yêu cầu `suc_khoe`. | Đối chiếu định nghĩa nhóm với người gán nhãn, làm rõ cách phân biệt số giấy tờ và thông tin định danh điện tử. |
| `dt-r03-002` | Đúng ba trạng thái nhưng gán thêm `doi_tu_rieng_tu` cho `parent_links.relationship` với độ tin cậy 0,93. | Kiểm tra ý nghĩa quan hệ trong bảng liên kết và tiêu chí gán nhãn trước khi kết luận từ tên cột. |
| `c2-du-003` | Gán `audit_logs.action` vào `hanh_vi_mang` với độ tin cậy 0,82. C3 đổi từ `CON_MIEN_TRU` sang `MAT_MIEN_TRU` và thừa `ND356 D4l`. | Phân biệt nhật ký nghiệp vụ với theo dõi hành vi qua nội dung sự kiện và mục đích lưu. |

Ba dòng cuối là toàn bộ các ca từng đạt ở chế độ thuần quy tắc. Độ tin cậy do mô hình trả về vẫn cao ở cả ba ca. Chỉ nâng ngưỡng có thể làm mất các dự đoán đúng mà vẫn giữ lỗi 0,99.

## Thứ tự sửa đề xuất

1. **C1 và chất lượng đầu vào.** Tại [scanner.py](../codebase/scanner.py#L299), thu thập nơi định nghĩa URL, nơi gọi hàm, đối số và đoạn dựng payload qua nhiều tệp. Tại [tools.py](../codebase/tools.py#L62) và [verify.py](../codebase/verify.py#L122), chuyển chuỗi bằng chứng đã lọc bí mật cho bước xác minh. Ghi riêng ba tình huống không tìm thấy đích, thiếu bằng chứng và xác nhận không có dữ liệu cá nhân. Giữ kiểm tra trích dẫn mã nguồn. Với mẫu thiếu mã, đánh giá riêng phiên bản bổ sung ngữ cảnh để giữ khả năng so sánh với bộ gốc.
2. **C2 theo luồng.** [find_consent](../codebase/scanner.py#L382) đang tổng hợp ở cấp repo. [evaluate_c2](../codebase/rules.py#L154) dùng cờ `du_3_truong`. Trả về từng nơi ghi đồng ý cùng khóa chủ thể, mục đích và route. Kiểm thử cặp form đăng ký và ghi âm trong cùng repo, bảo đảm bản ghi của form chỉ áp dụng cho đúng luồng.
3. **Phân nhóm trước khi tính C3.** Bổ sung định nghĩa, ví dụ đối chứng và ngữ cảnh bảng tại [classify.py](../codebase/classify.py#L128). Kiểm tra nhãn chuẩn của ba ca trên trước khi đổi [evaluate_c3](../codebase/rules.py#L74). Tránh ngoại lệ theo ID hoặc chặn cứng tên cột.

## Đo lại

Giữ nguyên [benchmark.csv](benchmark.csv), [core-rule.csv](core-rule.csv), [run-1.csv](run-1.csv) và [nhật ký](../traces/run-1.jsonl). Chấm lại kết quả hiện có bằng `python eval/grade.py eval/run-1.csv --dry`. Báo cáo này đối chiếu nhãn của dự án, không thẩm định độc lập tính đúng đắn pháp lý của nhãn.

Ở lượt mới, giữ cấu hình mô hình cố định và đo riêng từng thay đổi. Theo dõi số C1 kích hoạt đúng trên 7 ca, số kích hoạt nhầm trên 21 ca âm C1, số ca thực đạt trên 12 và số ca đang đạt bị trượt lại. Thêm mẫu đối chứng từ repo chưa dùng khi sửa, gồm prompt không có dữ liệu cá nhân, email cố định và hai luồng dùng chung bảng đồng ý. Chỉ đánh giá lợi ích của đổi mô hình sau khi đã kiểm soát lượng bằng chứng đầu vào.
