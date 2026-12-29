# LexFlow V10 — Kết quả 100 tình huống ngày 29/12/2026

**Hybrid đạt 94/100, tăng từ 82/100 ở V9.** Có 16 ca chuyển từ trượt sang đạt, 4 ca chuyển từ đạt sang trượt và 2 ca cùng trượt. Rule giữ nguyên 69/100, không đổi danh sách ca đạt. V10 Hybrid đạt 3/4 mục tiêu. M2 còn thiếu 3 ca.

Đã chấm lại bốn CSV bằng [grade.py](grade.py) ở chế độ chỉ đọc. Mỗi lượt đủ 100 ID duy nhất, cùng nhãn và tag với [bộ 100 ca](benchmark-100.jsonl), không có dòng lỗi. Kết quả khớp từng cột `pass` và cả hai báo cáo JSON V10. Trace Hybrid ghi nhận 100 ca thành công, không có lần chạy lại ca lỗi và đủ thông tin chi phí cho 129 lượt gọi.

## Bốn tiêu chí đã chốt

| Tiêu chí | Mục tiêu | Rule V10 | Hybrid V9 | Hybrid V10 | Đánh giá V10 Hybrid |
|---|---:|---:|---:|---:|---|
| M1 · Phân loại viết tắt | ≥85% | 5/15 | 15/15 | 15/15 (100%) | Đạt |
| M2 · Trích dẫn đúng và đủ | 100% | 37/57 | 45/57 | 54/57 (94,74%) | Chưa đạt |
| M3 · Báo động giả | ≤10% | 0/28 | 0/28 | 0/28 (0%) | Đạt |
| M4 · Từ chối hoặc yêu cầu xác nhận đúng | ≥90% | 10/15 | 15/15 | 15/15 (100%) | Đạt |

Mẫu số các tiêu chí có giao nhau. Điểm toàn ca còn đòi hỏi cả ba trạng thái, nhóm nhạy cảm và tập căn cứ đều khớp. M3 chỉ đếm kích hoạt sai. M4 chấm trạng thái chuyển người xem. Vì vậy 0 báo động giả vẫn có thể đi kèm yêu cầu xác minh thừa, và đúng trạng thái M4 vẫn có thể thiếu căn cứ.

## Kết quả theo nhóm

| Nhóm | Hybrid V9 | Rule V10 | Hybrid V10 | Chênh lệch Hybrid |
|---|---:|---:|---:|---:|
| Nhiều tệp | 3/15 | 12/15 | 12/15 | +9 |
| Văn bản | 4/10 | 5/10 | 9/10 | +5 |
| Biến đổi | 10/10 | 9/10 | 9/10 | −1 |
| Đa nghĩa | 15/15 | 8/15 | 14/15 | −1 |
| Viết tắt | 15/15 | 5/15 | 15/15 | 0 |
| Đối chứng âm | 10/10 | 5/10 | 10/10 | 0 |
| Thiếu dữ kiện | 10/10 | 10/10 | 10/10 | 0 |
| Đồng ý | 15/15 | 15/15 | 15/15 | 0 |

Trên V10, 66 ca đạt ở cả Rule và Hybrid, 28 ca chỉ Hybrid đạt, 3 ca chỉ Rule đạt và 3 ca cùng trượt. So với V9 Hybrid, độ khớp trạng thái C1 tăng từ 83 lên 96/100, C2 giữ 100/100 và C3 giảm từ 100 xuống 99/100. Riêng 25 ca có nhãn C1 kích hoạt, số ca nhận diện đúng tăng từ 13 lên 22.

## Vì sao M2 tăng 15,79 điểm phần trăm

Trong 57 ca thuộc M2, 44 ca tiếp tục đạt, 10 ca được khắc phục, 2 ca tiếp tục trượt và 1 ca mới trượt. Cả 10 ca phục hồi đều có `method=static` và `contact_proof=true` ở bước xác minh C1. Hệ thống đã lần được trường liên hệ đi vào nội dung gửi và dùng kết quả phân tích tĩnh. Bước phân loại cột của Hybrid vẫn gọi model.

- Năm ca nhiều tệp có mã `new-021`, `new-025`, `new-057`, `new-078`, `new-084`.
- Năm ca ghép văn bản tự nhập với trường liên hệ có mã `new-035`, `new-063`, `new-079`, `new-080`, `new-088`.
- Sáu ca khác chuyển sang đạt ngoài M2 gồm `new-003`, `new-004`, `new-012`, `new-034`, `new-061`, `new-073`.

Ba ca trượt M2 cùng trả C1 `CAN_LUAT_SU` với lý do kỹ thuật thay cho `KICH_HOAT`, thiếu hai mã kỳ vọng `Luat91 D20.1` và `Luat91 D20.2`. Trace có đủ các bước nguồn, liên kết đối số, biến đổi, payload và lời gọi đích, nhưng vẫn ghi nhận tham số chưa phân giải. Trong 54 ca M2 có cả ba trạng thái đúng, tập căn cứ khớp 54/54. Đây là phân tích nguyên nhân, điểm M2 chính thức vẫn là 54/57.

## Sáu ca chưa đạt

| Ca | V9 | Thuộc M2 | Kết quả và hướng kiểm tra |
|---|---|---|---|
| `new-053` | Trượt | Có | C1 chưa xác nhận `row.email` qua `pack`, đổi tên thành `id` và sao chép bằng `{...obj}`. Kiểm tra khi nào phép sao chép bảo toàn giá trị và khi nào trường bị ghi đè. |
| `new-076` | Trượt | Có | C1 chưa xác định `item.name` thuộc người nhận. Đầu vào có bảng Recipient nhưng thiếu đoạn truy vấn tạo `rows`. Cần thẩm định giả định của nhãn. |
| `new-093` | Đạt | Có | C1 chưa xác định nguồn `item.first_name` qua `map` và `join`. Thiếu liên kết trực tiếp giữa `rows` và bảng customer. |
| `new-009` | Đạt | Không | C1 yêu cầu xác minh thay vì không kích hoạt. Mã gửi `period` và `rows.length`, mô tả là báo cáo tổng hợp. Trace ghi `payload_unknown`. |
| `new-089` | Đạt | Không | C3 chưa phân loại được `letterhead.template` nên yêu cầu xác nhận thay vì kết luận còn miễn trừ theo nhãn. |
| `new-092` | Đạt | Không | C1 vẫn trả `CAN_LUAT_SU`, chuyển từ lý do pháp lý sang kỹ thuật. Đạt M4 nhưng thiếu `Luat91 D20.6` khi chấm toàn ca. |

## Tài nguyên và chi phí

| Chỉ số theo các ca đã lưu | Hybrid V9 | Hybrid V10 | Thay đổi |
|---|---:|---:|---:|
| Lượt gọi model | 140 | 129 | −7,86% |
| Token đầu vào | 175.720 | 169.845 | −5.875 |
| Token đầu ra | 72.092 | 69.470 | −2.622 |
| Tổng token | 247.812 | 239.315 | −3,43% |
| Thời gian xử lý cộng dồn | 733,036 giây | 646,267 giây | −11,84% |
| Chi phí API | Không lưu | 0,120241375 USD | Chưa thể so sánh |

V10 ghi nhận 100 lượt GPT-6 Luna với chi phí 0,048813125 USD và 29 lượt GPT-6.1 Terra với chi phí 0,07142825 USD. Trong 50 quyết định xác minh, 21 được xử lý tĩnh và 29 dùng model. Không có lượt xác minh lần hai. Thời gian xử lý không gồm thời gian nghỉ giữa các ca. V9 chỉ ghi các ca lưu thành công, thiếu thông tin về các lần gọi trước khi chạy tiếp.

## Ưu tiên tiếp theo

1. Kiểm thử đối chứng phép sao chép đối tượng ở `new-053`, bao gồm trường hợp ghi đè hoặc loại bỏ dữ liệu trước khi gửi.
2. Thẩm định nguồn của `rows` trong `new-076` và `new-093`. Dùng ca kiểm thử bổ sung có nguồn rõ ràng và ca đối chứng tên sản phẩm. Giữ nguyên bộ đã chấm để so sánh.
3. Kiểm tra độ ổn định của bốn ca từng đạt ở V9 trước khi quy nguyên nhân cho một thay đổi cụ thể. Một lượt chạy chưa tách được ảnh hưởng của mã mới và biến thiên phản hồi model.

Đây là bộ tình huống giả lập từ năm lược đồ, có chung cấu trúc và đã dùng để cải tiến V10. Kết quả chỉ phản ánh bộ này. Xem [phạm vi và giới hạn](BENCHMARK-100.md).

## Tệp đối chiếu

- [Báo cáo V9](report-v9-100.md), [CSV V9 Rule](results-100/20261229-102134-182894-rule.csv), [CSV V9 Hybrid](results-100/20261229-102151-501665-hybrid.csv)
- [CSV V10 Rule](results-100/20261229-120945-888149-rule.csv), [JSON V10 Rule](results-100/20261229-120945-888149-rule.json)
- [CSV V10 Hybrid](results-100/20261229-121003-759010-hybrid.csv), [JSON V10 Hybrid](results-100/20261229-121003-759010-hybrid.json), [trace Hybrid](results-100/20261229-121003-759010-hybrid.jsonl)
