# LexFlow · Benchmark repository lần 6

**10/12 ca đạt (83,33%), tăng 4 ca và 33,33 điểm phần trăm so với lần 5.** Không ca nào từ đạt chuyển sang trượt. Cả hai ca còn trượt đều có C1 chuyển xem xét vì thiếu bằng chứng kỹ thuật. Không có lỗi thực thi trong CSV.

Đã chấm lại [CSV lần 6](run-6.csv) và [CSV lần 5](run-5.csv) bằng grade.is_pass, kiểm tra [tổng hợp](run-6.repository.json), đối chiếu token và chi phí với [trace](../traces/run-6.jsonl). Hai lượt trùng 12 ID, hash ba ZIP, số tệp từng ca và tên hai model OpenRouter. Lần 4 dùng trích đoạn, nên chỉ lấy 12 ID tương ứng làm mốc phụ. Không gọi lại model.

## Kết quả

| Chỉ số | Lần 4 | Lần 5 | Lần 6 |
|---|---:|---:|---:|
| Đạt toàn ca | 6/12 | 6/12 | 10/12 |
| C1 đúng trạng thái | 7/12 | 6/12 | 10/12 |
| Kích hoạt đúng trong 5 ca dương | 1/5 | 1/5 | 4/5 |
| Không kích hoạt đúng trong 7 ca âm | 6/7 | 5/7 | 6/7 |
| Cần xem xét kỹ thuật | 5 | 6 | 2 |
| C2 đúng trạng thái | 12/12 | 12/12 | 12/12 |
| C3 đúng trạng thái | 12/12 | 12/12 | 12/12 |
| Gọi phân loại / xác minh | 12 / 6 | 12 / 43 | 12 / 23 |
| Token vào / ra | 24.489 / 13.420 | 96.306 / 20.093 | 50.575 / 17.746 |
| Tổng token | 37.909 | 116.399 | 68.321 |
| Thời gian xử lý cộng dồn | 128,064 s | 365,250 s | 247,287 s |
| Chi phí USD theo API | — | 0,14920585 | 0,08184760 |

So với lần 5, token giảm 41,3%, chi phí giảm 45,1% và thời gian xử lý giảm 32,3%. Thời gian không gồm chuẩn bị ZIP và chờ giữa ca. Số lượt gọi phân loại giữ nguyên, số lượt xác minh giảm 20. V6 đạt cả sáu mục tiêu đã đặt trong [báo cáo lần 5](report-run-5.md).

C1 có 4 kích hoạt đúng, 0 kích hoạt sai, 1 ca dương còn chờ xác minh và 1 ca âm còn chờ xác minh. Tính chờ xác minh là chưa phát hiện, precision đạt 4/4, recall 4/5 và F1 đạt 88,89%. Ca âm chưa kết luận vẫn trượt điểm trạng thái. C3 có 11 nhãn cần người xác nhận và một nhãn mất miễn trừ.

## Đối chiếu từng ca

| ID | Chức năng | Lần 5 | Lần 6 | Lượt gọi model lần 6 |
|---|---|---|---|---:|
| dt-r01-001 | Khám bệnh | Đạt | Đạt | 1 |
| dt-r01-002 | Kê đơn | Đạt | Đạt | 1 |
| dt-r02-001 | Chép lời cuộc gọi | Đạt | Đạt | 4 |
| dt-r02-002 | Email đăng ký | Trượt | Đạt | 1 |
| dt-r02-003 | Chấm công GPS | Đạt | Đạt | 1 |
| dt-r02-004 | Trợ lý AI | Trượt | Đạt | 1 |
| dt-r02-005 | Thống kê SEO | Trượt | Đạt | 6 |
| dt-r02-006 | Đơn hàng từ chat | Trượt | Trượt | 9 |
| dt-r02-007 | Chi phí quảng cáo | Trượt | Trượt | 7 |
| dt-r02-008 | Giao việc qua AI | Trượt | Đạt | 2 |
| dt-r03-001 | Điểm danh | Đạt | Đạt | 1 |
| dt-r03-002 | Mời phụ huynh | Đạt | Đạt | 1 |

Repo-02 tăng từ 2/8 lên 6/8. Repo-01 và repo-03 đều giữ 2/2. Nhóm thường đạt 8/9 và nhóm khó đạt 2/3.

## Bằng chứng giải thích kết quả

Tôi dựng lại phân tích tĩnh repo-02 trên ZIP cùng hash, ghép sink_id theo từng ca và kiểm tra cờ AST cùng số đoạn bằng chứng khớp trace cho các đường được xét. Tên dịch vụ dưới đây đến từ bước đối chiếu đó. Trace ẩn danh không lưu câu trả lời chi tiết của model.

- **002 và 004** được xác minh tĩnh. 002 nối địa chỉ email qua các hàm gửi thư. 004 nối full_name ở giao diện với trường name trong thân request rồi vào prompt. Mỗi ca còn một lượt phân loại, không cần gọi model xác minh.
- **005** có 5 đường được kiểm, cả 5 trả NO_PERSONAL_DATA, phù hợp nhãn thống kê SEO. Có 9 đường khác vượt ngân sách. Điểm đạt chỉ phản ánh phạm vi đã xét.
- **008** có 7 điểm bị loại vì đồ thị không tìm thấy đường gọi. Luồng còn lại mang full_name và position qua danh sách nhân viên đến system prompt, được model xác minh ngay lượt đầu. Tổng lượt gọi giảm từ 11 xuống 2.
- **001** giữ điểm nhờ một luồng được xác minh, dù một luồng khác chỉ có bằng chứng một phần. Quy tắc C1 ưu tiên luồng đã xác nhận hệ thống gửi dữ liệu.
- **006** cần KICH_HOAT. API đích xếp thứ nhất, bộ phân tích đã tìm được from_name và noi_dung. Trace ghi PARTIAL, cờ dynamic_key, không có đoạn mở rộng ở đường chính. Cả 5 đường được kiểm đều thiếu bằng chứng, trong đó 3 đường có xác minh bổ sung. Chưa đủ căn cứ để quy lỗi riêng cho dynamic_key. Nên bổ sung bằng chứng liên kết bản ghi tin nhắn, phép ghép chuỗi và trường messages trong cùng lời gọi, rồi thử đối chứng với tin nhắn nghiệp vụ không chứa thông tin khách.
- **007** cần KHONG_KICH_HOAT. Bốn lời gọi Graph API đều trả NO_PERSONAL_DATA. Đường thứ năm gửi thông báo Telegram vẫn INSUFFICIENT sau lượt bổ sung. Đây là nhánh có đường gọi thật. Khi không có luồng dương đã xác minh, [rules.py](../codebase/rules.py) chuyển cả ca sang xem xét kỹ thuật. Nên tách kết quả theo đích, kiểm tra nội dung thông báo và đối chiếu phạm vi nhãn trước khi thay đổi cách gộp.

Hai ca trượt chiếm 16/35 lượt gọi và 0,039322975 USD, tương đương 48,0% chi phí. Ưu tiên kiểm tra hai đường truyền này trước khi tăng ngân sách hoặc đổi model.

## Giới hạn

Trace ghi 38 sự kiện không tìm thấy đường gọi và 12 đường vượt ngân sách. Đây là số sự kiện cộng qua các ca, có thể trùng đích. Bộ 12 ca đã dùng trong quá trình cải tiến, có sẵn tệp đầu vào, mô tả và schema. Cần đo tập độc lập để đánh giá khả năng tổng quát. Nhiều thay đổi cùng triển khai trong V6 nên chưa đo được đóng góp riêng của từng thay đổi.
