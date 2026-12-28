# LexFlow · So sánh lần 6 và lần 7

**Hai lượt cùng đạt 10/12 (83,33%).** Có 9 ca cùng đạt, 006 mới đạt, 005 mới trượt và 007 tiếp tục trượt. Ba mã rút gọn đều thuộc repo-02. Lần 7 xác nhận được cả 5 ca cần kích hoạt C1. Đổi lại, số ca âm chưa kết luận tăng từ 1 lên 2 và chi phí tăng 11,7%.

Đã chấm lại [CSV lần 6](run-6.csv) và [CSV lần 7](run-7.csv), đối chiếu [trace lần 6](../traces/run-6.jsonl), [trace lần 7](../traces/run-7.jsonl) và [tổng hợp](run-7.repository.json). Không có lỗi thực thi hay chênh lệch đầu ra, token giữa CSV và trace. Cùng 12 ID, ba SHA-256, số tệp từng ca, hai tên model và ngân sách 5 luồng cần model mỗi ca. Không gọi lại API.

## Điểm và chi phí

| Chỉ số | V6 | V7 |
|---|---:|---:|
| Đạt toàn ca | 10/12 | 10/12 |
| C1 đúng trạng thái | 10/12 | 10/12 |
| Kích hoạt đúng trên ca dương | 4/5 | 5/5 |
| Không kích hoạt đúng trên ca âm | 6/7 | 5/7 |
| Kích hoạt sai trên ca âm | 0 | 0 |
| C2 và C3, từng nhóm | 12/12 | 12/12 |
| Ca thường / ca khó | 8/9 và 2/3 | 8/9 và 2/3 |
| Gọi phân loại / xác minh | 12 / 23 | 12 / 26 |
| Token vào / ra | 50.575 / 17.746 | 55.883 / 18.459 |
| Tổng token | 68.321 | 74.342 |
| Thời gian cộng từ latency_s | 247,287 s | 259,005 s |
| USD theo API | 0,08184760 | 0,09141985 |

Theo [metric gốc](metric_spec.yaml), trích dẫn đúng tăng từ 9/10 lên 10/10. Ba metric còn lại giữ nguyên, gồm phân loại viết tắt 1/1, báo động giả 0/4, từ chối đúng 11/11. Đạt 4/4 ngưỡng **trên tập 12 ca**. Hai ca trượt không có nghĩa vụ kích hoạt trong nhãn nên không vào mẫu số trích dẫn. Trạng thái chờ xem xét không tính là kích hoạt giả. Metric từ chối của hai ca này kiểm C3, trong khi lỗi nằm ở C1. Cần giữ điểm toàn ca bên cạnh bốn metric.

## Giải thích thay đổi

Đã dựng lại phân tích tĩnh trên ZIP repo-02, đối chiếu mã điểm gửi, cờ AST và số mảnh bằng chứng với trace ở ba ca dưới đây. Giải thích về lựa chọn đường gọi dựa trên mã và dữ liệu chẩn đoán. Trace ẩn danh không lưu đầy đủ phản hồi model nên không thể xác định mọi nguyên nhân bên trong model.

| Ca | V6 → V7 | Lượt gọi | USD |
|---|---|---:|---:|
| 005 · SEO | Đạt → Trượt | 6 → 8 | 0,01084 → 0,01619 |
| 006 · Đơn từ chat | Trượt → Đạt | 9 → 11 | 0,02301 → 0,04193 |
| 007 · Quảng cáo | Trượt → Trượt | 7 → 7 | 0,01632 → 0,01436 |

**006.** V6 dừng ở bằng chứng một phần. V7 nối được hai cột from_name và noi_dung từ SELECT qua vòng lặp, map, join đến messages gửi Anthropic. Đích chính đứng đầu với điểm 114, database_link=true, method=static. C1 chuyển từ CAN_LUAT_SU sang KICH_HOAT, khôi phục hai căn cứ Luat91 D20.1 và D20.2. Năm nhánh khác vẫn được model kiểm cả lượt đầu và lượt bổ sung, đều thiếu bằng chứng. Riêng ca này chiếm 45,9% tổng phí V7.

**005.** Hai đường Search Console được xét đều trả NO_PERSONAL_DATA. Hai đường đến cùng vị trí OAuth dòng 84 được xếp thứ 2 và 4. Phân tích tĩnh truy ra client_email trong thông tin xác thực tài khoản dịch vụ. Bộ dò tên trường coi đây là tín hiệu cá nhân và cộng điểm ưu tiên. Cả hai đường vẫn thiếu bằng chứng sau lượt bổ sung, được gắn cờ transformation. V6 không đưa vị trí này vào năm lượt xét. Trong V7, [quy tắc tổng hợp](../codebase/rules.py) chuyển cả ca sang CAN_LUAT_SU với review_type=technical. Chưa có kết luận rằng ứng dụng gửi email cá nhân.

**007.** Bốn đường Graph API vẫn trả NO_PERSONAL_DATA. Đường gửi thông báo Telegram thứ năm vẫn chưa được xác minh sau lượt bổ sung. Phép thay ký tự để hiển thị HTML và giới hạn truy vết là các tín hiệu cần kiểm tra. V7 đã báo riêng nhánh thông báo nhưng vẫn giữ quy tắc toàn ca. [Phạm vi nhãn](SCOPE-V7.md) mô tả thống kê quảng cáo hẹp hơn phạm vi mã đã đọc.

## Việc nên làm tiếp

1. Phân biệt tài khoản dịch vụ và hồ sơ người dùng theo nguồn gốc trường, mục đích yêu cầu và bên nhận. Kiểm tra cả đối chứng dùng email người thật, tránh bỏ qua mọi yêu cầu OAuth.
2. Theo dõi nguồn người nhận và nội dung thông báo riêng. Xử lý phép escape HTML như phép giữ nguyên nguồn gốc dữ liệu, tránh mặc định coi đó là khử định danh.
3. Đánh giá điều kiện gọi lượt bổ sung. Cả hai lần đều có 18 luồng gửi model, nhưng lượt bổ sung tăng từ 5 lên 8. Cả 8 lượt bổ sung V7 vẫn chưa giải quyết được bằng chứng. Không có sự kiện tái sử dụng bộ nhớ đệm. Nên chỉ gọi lại khi có bằng chứng mới liên quan trực tiếp.
4. Giữ nguyên nhãn để so lịch sử. Bộ 12 ca đã dùng để phát triển, chưa đủ chứng minh khả năng tổng quát trên repository mới.
