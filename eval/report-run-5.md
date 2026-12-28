# LexFlow · Báo cáo lần 5 ngày 28/12/2026

**Đạt 6/12, bằng lần 4 trên cùng 12 ID.** Ca chép lời cuộc gọi được sửa đúng nhưng ca chi phí quảng cáo chuyển từ đạt sang trượt. C1 của ca xử lý đơn chat cũng đi lùi. Không có lỗi thực thi được ghi nhận.

Đã chấm lại [CSV lần 5](run-5.csv) và 12 dòng dt- của [lần 4](run-4.csv) bằng grade.is_pass, đối chiếu [tổng hợp](run-5.repository.json) và [trace](../traces/run-5.jsonl). Tổng tiền các sự kiện model khớp báo cáo. Không gọi lại API.

## Chỉ số trên cùng tập

| Chỉ số | Lần 4 | Lần 5 |
|---|---:|---:|
| Đạt toàn ca | 6/12 | 6/12 |
| Đúng trạng thái C1 | 7/12 | 6/12 |
| Kích hoạt đúng trong 5 ca cần kích hoạt | 1/5 | 1/5 |
| Không kích hoạt đúng trong 7 ca âm | 6/7 | 5/7 |
| C1 cần xem xét kỹ thuật | 5 | 6 |
| Đúng trạng thái C2 | 12/12 | 12/12 |
| Đúng trạng thái C3 | 12/12 | 12/12 |
| Gọi phân loại / xác minh | 12 / 6 | 12 / 43 |
| Token vào / ra | 24.489 / 13.420 | 96.306 / 20.093 |
| Tổng token | 37.909 | 116.399 |
| Tổng thời gian xử lý ca | 128,064 giây | 365,250 giây |
| Chi phí USD ghi trong trace | Chưa có số tương ứng | 0,149205850 |

C1 có 1 lần kích hoạt đúng, 0 kích hoạt sai, 4 ca dương chưa được kích hoạt. Nếu tính chuyển xem xét là chưa phát hiện, precision là 1/1, recall 20%, F1 33,3%. Hai ca âm bị chuyển xem xét không phải hai cảnh báo kích hoạt sai. C3 có 11/12 nhãn cần người xác nhận, chỉ một ca có giả định mất miễn trừ. Điểm tuyệt đối trên tập này chưa đủ chứng minh khả năng xử lý các nhánh C3 khác.

Hai lượt dùng cùng tên model gpt-6-luna và gpt-6.1-terra qua OpenRouter. Lần 4 dùng trích đoạn, lần 5 dùng toàn văn tệp có bằng chứng và các import phân giải được, vẫn giữ mô tả, schema và giả định đã gán. Đây là so sánh lịch sử, chưa cô lập biến động của model. Thời gian cộng từ latency_s không bao gồm chờ giữa ca và chuẩn bị ZIP.

## Từng ca và kiểm tra ngoại tuyến

Cột cuối ghi số điểm gửi trong tệp gốc của ca trên tổng số điểm được đưa vào bước xác minh sau giới hạn 5. Dựng lại bằng [repository.py](repository.py) và [tools.py](../codebase/tools.py) với ZIP repo-02 khớp SHA-256, số tệp từng ca khớp trace. Một điểm trong tệp import vẫn có thể thuộc luồng chính.

| ID | Luồng | Lần 4 | Lần 5 | Tệp | Điểm gửi tìm thấy | Trong tệp gốc / được xét |
|---|---|---|---|---:|---:|---:|
| dt-r01-001 | Khám bệnh | Đạt | Đạt | 9 | — | — |
| dt-r01-002 | Kê đơn | Đạt | Đạt | 8 | — | — |
| dt-r02-001 | Chép lời | Trượt | Đạt | 11 | 9 | 2/5 |
| dt-r02-002 | Email đăng ký | Trượt | Trượt | 20 | 1 | 1/1 |
| dt-r02-003 | GPS | Đạt | Đạt | 56 | 0 | — |
| dt-r02-004 | Trợ lý AI | Trượt | Trượt | 56 | 1 | 1/1 |
| dt-r02-005 | SEO | Trượt | Trượt | 8 | 6 | 1/5 |
| dt-r02-006 | Đơn từ chat | Trượt | Trượt | 28 | 7 | 1/5 |
| dt-r02-007 | Quảng cáo | Đạt | Trượt | 93 | 15 | 0/5 |
| dt-r02-008 | Giao việc | Trượt | Trượt | 57 | 8 | 1/5 |
| dt-r03-001 | Điểm danh | Đạt | Đạt | 9 | — | — |
| dt-r03-002 | Mời phụ huynh | Đạt | Đạt | 1 | — | — |

## Vì sao điểm đứng yên

- Sáu ca trượt đều trả CAN_LUAT_SU với review_type=technical và lệch căn cứ C1 theo nhãn. [rules.py](../codebase/rules.py#L155) dùng chung trạng thái và mã D20.6 cho nhánh thiếu bằng chứng kỹ thuật. Cần đo riêng lý do thiếu bằng chứng và trạng thái cuối.
- Ca 001 có hai điểm gửi thuộc tệp gốc trong năm vị trí đầu. Ngữ cảnh mới có thể giúp nối âm thanh đến API. Trace chỉ giữ kết luận nên chưa chứng minh điểm gửi nào quyết định ca đạt.
- Ca 007 không nhận diện được lời gọi Graph API trong tệp chính kể cả khi chỉ phân tích tệp này. Cả 15 điểm phát hiện thuộc các tệp import. Năm điểm đầu đều ngoài tệp chính. Cần kiểm tra cách ghép URL từ hằng và chuỗi nội suy, cùng khả năng liên quan của mỗi hàm được import. Tăng giới hạn lên 15 vẫn không đưa được điểm gửi bị bỏ sót vào danh sách.
- Ca 006 đã hết lỗi thừa nhóm tài chính, nhưng C1 từ đúng chuyển sang thiếu bằng chứng. Điểm gửi đầu tiên ở đúng tệp có cờ dynamic_key, limit và parameter. Ca 008 có thêm unknown_function. Cần thử theo luồng từ mảng tin nhắn hoặc danh sách nhân viên qua hàm trung gian tới messages và system.
- Ca 002 và 004 chỉ có một điểm gửi mỗi ca. Giới hạn 5 không giải thích được hai lỗi này. Cần kiểm tra truyền đối số email qua hàm gửi và liên kết tên người dùng từ giao diện sang request rồi vào prompt.
- Ca 005 có 6 điểm gửi, 4 trong 5 điểm được xét thuộc tệp import. Cần chứng minh dữ liệu thực gửi là chỉ số tổng hợp và tách phần nhận kết quả khỏi payload gửi đi.
- [repo_run.record](repo_run.py) loại prompt và bằng chứng chi tiết. Các cờ AST được tái dựng cho biết nơi cần kiểm tra, chưa đủ kết luận model trả sai ở bước nào. 43 lượt xác minh vượt 27 điểm được xét vì [verify.py](../codebase/verify.py#L319) cho phép xác minh bổ sung. Bốn ca 005–008 chiếm 0,1088662 USD, khoảng 73% chi phí, đều trượt.

## Kế hoạch thử lần 6

1. **P0 · Quan sát được từng bước.** Trong repo_run.py và tools.py lưu mã điểm gửi ẩn danh, thứ tự xét, lý do chọn hoặc bỏ, cờ AST, trạng thái bằng chứng, lượt xác minh bổ sung và lý do chuyển xem xét. Không lưu prompt hoặc mã nguồn trong trace công khai.
2. **P0 · Giới hạn theo hàm thực sự được gọi.** Trong repository.py và codebase/analysis dựng đồ thị lời gọi từ hàm vào. Ưu tiên điểm gửi nối được với luồng đang xét trước khi áp dụng MAX_STEPS. Kiểm thử riêng URL ghép Graph API. Không dùng nhãn hoặc số dòng đáp án để ép chọn điểm gửi.
3. **P1 · Truy vết từng trường.** Trong analysis và verify.py kiểm tra đối số qua nhiều hàm, ánh xạ request, map/join, system prompt và địa chỉ nhận. Với ca âm cần chứng minh payload không có dữ liệu cá nhân. Giữ trạng thái chưa đủ bằng chứng nếu đường truyền còn hở.
4. **P1 · Đo riêng từng thay đổi.** Chạy kiểm thử ngoại tuyến trước, sau đó so cùng 12 ca với model và ngân sách cố định. Đo điểm toàn ca, recall C1, tỷ lệ chuyển xem xét, số điểm gửi đúng luồng và chi phí. Kiểm tra lại 30 câu cũ và holdout độc lập trước khi kết luận khả năng tổng quát.

Mục tiêu đề xuất cho lượt thử kế tiếp là ≥8/12 toàn ca, phát hiện ≥3/5 ca C1 dương, không kích hoạt sai ca âm, giữ C2 và C3, không vượt 116.399 token. Đây là tiêu chí thử nghiệm, chưa phải dự báo.
