# LexFlow · Báo cáo benchmark lần 4 ngày 28/12/2026

**Lần 4 đạt 24/30 (80%), bằng lần 3 và thấp hơn lần 2 ba ca.** Không còn lỗi thực thi. Ca lỗi dịch vụ lần trước đã đạt, nhưng một ca từng đạt bị gán thừa nhóm tài chính. Năm ca sai trạng thái C1 vẫn giữ nguyên. Cả sáu ca trượt đều thuộc repo-02.

Đã chấm lại [run-4.csv](run-4.csv) bằng `grade.py --dry`, kiểm tra bằng `run.py score` và so với [lần 1](run-1.csv), [lần 2](run-2.csv), [lần 3](run-3.csv). Bốn lượt có cùng ID, đầu vào, đáp án và tiêu chí chấm. Nhật ký [lần 3](../traces/run-3.jsonl) và [lần 4](../traces/run-4.jsonl) ghi nhận cùng hai model `openai/gpt-6-luna` và `openai/gpt-6.1-terra`. Lượt chính thức mang mã `run-4@20261228-103817`.

## 1. Kết quả

| Phép đo | Lần 1 | Lần 2 | Lần 3 | Lần 4 |
|---|---:|---:|---:|---:|
| Đạt toàn ca | 23/30 | 27/30 | 24/30 | 24/30 |
| Tỷ lệ đạt | 76,7% | 90% | 80% | 80% |
| Corpus trích từ repo | 6/12 | 9/12 | 6/12 | 6/12 |
| Ca tự viết | 17/18 | 18/18 | 18/18 | 18/18 |
| Đúng trạng thái C1 | 25/29 | 26/29 | 23/28 | 24/29 |
| Đúng trạng thái C2 | 28/29 | 29/29 | 28/28 | 29/29 |
| Đúng trạng thái C3 | 28/29 | 29/29 | 28/28 | 29/29 |
| Kích hoạt đúng C1 trong 7 ca cần kích hoạt | 3/7 | 4/7 | 3/7 | 3/7 |
| Căn cứ đúng theo bộ chấm | 17/21 | 18/21 | 17/21 | 17/21 |
| Lỗi chạy | 0 | 0 | 1 | 0 |

Một ca chỉ kiểm tra từ chối. Lần 3 còn thiếu một đầu ra vì HTTP 429. Khi chỉ so 29 ca có kết quả ở cả hai lượt, lần 3 đạt 24/29 và lần 4 đạt 23/29. Số trạng thái C1 đúng tăng thêm một do khôi phục ca lỗi. Không ca sai C1 nào được sửa đúng.

Lần 4 đạt 14/17 câu thường, 8/11 câu khó và 2/2 câu từ chối. Các chỉ số khác gồm viết tắt 7/7, báo động giả 0/9 và từ chối đúng 14/14. Hai chỉ số dưới 10 mẫu chỉ mang tính mô tả. Bộ chấm đòi hỏi cả trạng thái, nhóm và tập căn cứ cùng đúng.

**C1 có precision 3/3, recall 3/7 và F1 bằng 0,60.** Bốn ca cần kích hoạt được chuyển xem xét. Trong sáu ca mang trạng thái `CAN_LUAT_SU`, chỉ `c1-chat-001` thực sự được chuyển vì vấn đề pháp lý. Năm ca còn lại có `review_type=technical`. Một ca trong số đó có nhãn không kích hoạt.

## 2. Cơ chế đã thay đổi đến đâu?

Lần 2 dựa vào Regex, mã quanh điểm gửi và một chuỗi trích dẫn. Lần 3 bổ sung ánh xạ tham số, kiểm tra nhiều đoạn và cờ thiếu bằng chứng. Lần 4 thêm Tree-sitter, phân tích phạm vi biến và liên kết hàm, giữ các đoạn hợp lệ khi chuỗi chưa hoàn chỉnh, phân loại lý do cần người xem và cho phép xác minh bổ sung khi tìm được mã mới.

| Đường xử lý của lần 4 | Số ca | Kết quả quan sát |
|---|---:|---|
| AST tìm được điểm gửi | 4 | Đều là ca tự viết và đã đạt ở lần 3. Hai ca `c1-ro-001`, `c1-ro-008` được xác minh tĩnh. Hai ca còn lại vẫn gọi AI. |
| Regex dự phòng tìm được điểm gửi | 5 | `dt-r02-001/002/005/006/008`. Chỉ 006 đúng trạng thái C1, nhưng trượt toàn ca vì nhóm dữ liệu. |
| Đích suy ra từ mô tả | 1 | `dt-r02-004` có cấu trúc tin nhắn nhưng thiếu lời gọi nhà cung cấp. |
| Không có điểm gửi được đưa đi xác minh | 19 | Các ca còn lại trong 29 ca có trạng thái. |

Không có lượt xác minh bổ sung trong nhật ký. Phân tích tĩnh tiết kiệm hai lần gọi xác minh, nhưng chưa dựng được đường truyền hoàn chỉnh cho năm ca sai C1. Số AST nêu trên đếm ca có điểm gửi do AST phát hiện, không phải số tệp được parser đọc.

Theo [đối chứng thuần quy tắc](../docs/benchmark-methodology.md), bộ kết hợp đạt 16/16 trên mẫu có mã đầy đủ so với Regex 11/16. Trên bộ gốc cả hai đạt 17/30. Đây là hai tập khác nhau. Chưa có cơ sở suy rộng mức tăng trên mẫu tổng hợp sang repo mới.

## 3. Phân tích bảy ca cần chú ý

| Ca repo-02 | Lần 3 → lần 4 | Bằng chứng và nguyên nhân |
|---|---|---|
| 007 · đồng bộ quảng cáo | Lỗi → đạt | HTTP 429 ở bước phân loại lần 3. Lần 4 hoàn thành. Trace không cho biết có phải nhờ retry hay dịch vụ ổn định hơn. |
| 006 · bóc tách đơn từ chat | Đạt → trượt | C1 xác minh được ba đoạn. Cả ba trạng thái đều đúng. Cột `don_tu_chat.khach_tra` bị xếp thêm vào `tai_chinh` với độ tin cậy 0,78. Nhãn chuẩn không có nhóm này. |
| 001 · ghi âm | Trượt → trượt | Hai đoạn mã đã được giữ lại với trạng thái PARTIAL. Model xác nhận nguồn hệ thống, đồng thời đánh dấu chưa đủ bằng chứng. Cờ này khiến kết luận chuyển xem xét. |
| 002 · thư chào mừng | Trượt → trượt | Có Resend nhưng thiếu trường người nhận và nơi truyền đối số. Không có trích dẫn xác minh. |
| 004 · trợ lý nhân viên | Trượt → trượt | Lần 3 model không xác nhận. Lần 4 nhận ra `users.full_name` và giữ bốn đoạn mã, nhưng đích Anthropic vẫn chỉ có trong mô tả. |
| 005 · Search Console | Trượt → trượt | Nhãn không kích hoạt. Mẫu có `JSON.stringify(body)` nhưng không có phần tạo `body`. Không đủ mã để phân biệt tham số gửi đi với dữ liệu thống kê nhận về. |
| 008 · danh sách nhân viên | Trượt → trượt | Lần 2 từng có ba trích dẫn. Lần 3 và 4 model đều trả danh sách rỗng. Mẫu thiếu đoạn nối tham số `system` với thân yêu cầu trong hàm bọc. |

### Kiểm tra riêng ca ghi âm

Tôi phát lại hai phản hồi đã lưu qua cùng [bộ xác minh V4](../codebase/verify.py), không gọi API. Hai phản hồi giống nhau ở mọi trường trừ `thieu_bang_chung`. Với giá trị false của lần 3, V4 trả nguồn hệ thống và đánh dấu suy luận ngữ cảnh. Với true của lần 4, V4 giữ hai trích dẫn nhưng trả nguồn chưa rõ. Đây là nguyên nhân trực tiếp ở bước xử lý phản hồi. Chưa xác định được vì sao model đổi cờ giữa hai lượt.

### So với mục tiêu V4

Đã đạt mục tiêu không lỗi thực thi và đúng trạng thái C2, C3. Còn thiếu 4 ca để đạt 28/30, 4 ca thực để đạt 10/12, 3 ca kích hoạt đúng C1 để đạt 6/7 và 4 ca căn cứ để đạt 21/21. Các khoảng thiếu có phần trùng nhau.

## 4. Tài nguyên và thời gian

| Chỉ số | Lần 2 | Lần 3 | Lần 4 |
|---|---:|---:|---:|
| Lượt gọi model ghi trong CSV | 39 | 39 | 37 |
| Token vào | 50.679 | 50.006 | 49.927 |
| Token ra | 21.750 | 23.720 | 24.420 |
| Tổng token | 72.429 | 73.726 | 74.347 |
| Tổng thời gian cộng theo ca | 205,52 giây | 233,61 giây | 268,30 giây |

Lần 4 có 29 lượt phân loại và 8 lượt xác minh. Tổng token tăng 0,84% so với lần 3. Riêng `c3-vt-006` tăng từ 3,29 lên 40,44 giây, trong đó 40,43 giây nằm ở lời gọi model. Bỏ ca này, thời gian của các ca còn lại giảm từ 230,32 xuống 227,86 giây. Không nên quy mức tăng thời gian cho AST. Tổng theo ca không gồm khoảng nghỉ giữa các câu.

## 5. Ưu tiên cải thiện

1. **Kiểm chứng lợi ích của mã đầy đủ trước khi chỉnh thêm prompt.** Tạo năm cặp đầu vào rút gọn và đầy đủ cho 001, 002, 004, 005, 008 từ cùng phiên bản repo nếu còn nguồn. Gắn vị trí dòng cho từng mắt xích. Giữ nguyên bộ 30 ca. So sánh số đường truyền dựng được, số ca cần bổ sung mã và recall C1 theo từng phiên bản.
2. **Tách mức chắc chắn về dữ liệu khỏi mức chắc chắn về đường truyền.** Trong [verify.py](../codebase/verify.py) và [rules.py](../codebase/rules.py), lưu riêng bằng chứng về nội dung, đích và kết nối. Khi model trả vừa có chuyển vừa thiếu bằng chứng, yêu cầu chỉ ra mắt xích thiếu. Chỉ xác minh lại khi có thêm dữ kiện. Không bỏ cờ thiếu bằng chứng để tăng điểm.
3. **Sửa khả năng tìm ngữ cảnh.** Trong [context.py](../codebase/analysis/context.py), mở rộng tìm kiếm qua chỉ mục import và nơi gọi, kể cả tệp chưa có trong các đoạn ban đầu. Ghi lý do không mở rộng và số dòng mới thu được. Với đầu vào chỉ có đoạn trích, trả yêu cầu cụ thể như cần định nghĩa `body` hoặc lời gọi gửi `system`.
4. **Đối chiếu nhóm tài chính.** Kiểm tra định nghĩa và người gán nhãn cho `khach_tra`. Thêm cặp đối chứng số tiền trên đơn hàng và thông tin tài khoản thanh toán. Không gán ngoại lệ theo tên cột hoặc tăng ngưỡng cho mọi nhóm dựa trên một lỗi.
5. **Đo độ ổn định trước lượt toàn bộ kế tiếp.** Phát lại phản hồi cũ để kiểm thử mã xử lý, sau đó nếu có ngân sách, lặp ba lần trên các ca có biến động với cùng model và đầu vào. Theo dõi mức đồng thuận, recall C1, tỷ lệ chuyển kỹ thuật, số token và độ trễ. Dành holdout cho lần đánh giá cuối.
