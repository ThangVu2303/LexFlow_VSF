# LexFlow · So sánh hai lượt hybrid ngày 25/12/2026

**Lần 2 đạt 27/30 (90%), tăng 4 ca, tương đương 13,3 điểm phần trăm.** Cả 23 ca đạt lần đầu đều tiếp tục đạt. Ba ca còn sai đều thuộc C1 của repo-02. Trong 7 ca cần kích hoạt C1, hệ thống chỉ kích hoạt đúng 4 ca. Điểm tổng 90% vì vậy chưa phản ánh đầy đủ khả năng phát hiện luồng chuyển dữ liệu.

Đối chiếu [kết quả lần 1](run-1.csv), [lần 2](run-2.csv) và [nhật ký lần 1](../traces/run-1.jsonl), [lần 2](../traces/run-2.jsonl). Hai lượt có cùng 30 mã ca, đầu vào, nhãn kỳ vọng và tiêu chí đạt. Chấm lại bằng `eval/grade.py --dry` cho cùng kết quả với cột điểm đã lưu. Không có ca báo lỗi thực thi. Bộ 8 ca bổ sung nằm ngoài phép so sánh.

## 1. Kết quả

| Phép đo | Lần 1 | Lần 2 |
|---|---:|---:|
| Đạt toàn ca | 23/30 (76,7%) | 27/30 (90%) |
| Mẫu trích từ repo thực | 6/12 | 9/12 |
| Mẫu tự viết | 17/18 | 18/18 |
| Thường | 11/17 | 15/17 |
| Khó | 10/11 | 10/11 |
| Loại từ chối | 2/2 | 2/2 |
| Đúng trạng thái C1 | 25/29 | 26/29 |
| Đúng trạng thái C2 | 28/29 | 29/29 |
| Đúng trạng thái C3 | 28/29 | 29/29 |
| Đúng cả ba trạng thái | 24/29 | 26/29 |
| Kích hoạt C1 đúng trong các ca cần kích hoạt | 3/7 | 4/7 |
| Trích dẫn căn cứ đúng | 17/21 (81,0%) | 18/21 (85,7%) |
| Báo động giả trong nhóm âm theo bộ chấm | 1/9 | 0/9 |
| Phân loại viết tắt | 7/7 | 7/7 |
| Chỉ số từ chối đúng theo bộ chấm | 14/14 | 14/14 |

Một ca chỉ yêu cầu từ chối nên có 29 ca đo trạng thái. Đạt toàn ca còn đòi hỏi đúng tập nhóm nhạy cảm và căn cứ. Chỉ số từ chối đúng tính cả những ca cần chuyển người xem xét theo [định nghĩa phép đo](metric_spec.yaml). Hai chỉ số có dưới 10 mẫu chỉ mang tính mô tả.

So với mục tiêu đặt trước, lần 2 đạt mốc tổng 90% và giữ 7/7 viết tắt. Còn thiếu 1 ca thực để đạt 10/12, 2 ca kích hoạt C1 để đạt 6/7 và 3 ca trích dẫn để đạt 21/21. Các mục tiêu này có ca trùng nhau.

## 2. Hai lần chạy hoạt động thế nào?

Cả hai đều dùng `openai/gpt-6-luna` để phân loại cột và `openai/gpt-6.1-terra` để xác minh dữ liệu gửi đi. Bộ quy tắc dùng kết quả này để chọn trạng thái và mã căn cứ. Bộ chấm so sánh kết quả cuối với nhãn cố định.

| Bước | Lần 1 | Lần 2 |
|---|---|---|
| [Quét mã](../codebase/scanner.py) | Xem vùng quanh lời gọi, lần ngược tối đa hai bước gán và tìm nơi gọi hàm bọc trực tiếp ở tệp khác. | Lần tối đa bốn bước gán và ba tầng hàm bọc. Nối URL khai báo riêng với lệnh gửi. |
| [Ghép ngữ cảnh](../codebase/tools.py) | Xét từng điểm gửi dựa trên đoạn mã cục bộ. Thiếu đích có thể khiến bước xác minh bị bỏ qua. | Với mẫu JSON ngắn, có thể thêm tối đa 12 dòng liên quan. Khi chỉ có mô tả nhà cung cấp và cấu trúc tin nhắn phù hợp, đánh dấu đích suy ra để kiểm tra. |
| [Phân loại](../codebase/classify.py) | Hướng dẫn chung về nhóm dữ liệu, tên viết tắt và cột chữ tự do. | Bổ sung ví dụ phân biệt số giấy tờ với ảnh thẻ, quan hệ hành chính với đời tư, sự kiện nghiệp vụ với hành vi mạng. |
| [Xác minh](../codebase/verify.py) | Đọc đoạn mã quanh đích và danh sách cột cá nhân. | Dùng thêm mô tả và các đoạn liên quan. Trích dẫn phải khớp mã, mô tả không được dùng làm trích dẫn. |
| [Kiểm tra đồng ý](../codebase/rules.py) | Một bảng đủ ba trường có thể được tính cho toàn repo. | Với luồng nhận diện được, kiểm tra thêm chủ thể, mục đích và vị trí ghi đồng ý. Hàm dùng chung hoặc biến đổi tên vẫn có thể gây sai lệch. |

## 3. Bốn ca chuyển từ trượt sang đạt

| Ca | Lần 1 | Lần 2 và nguyên nhân phù hợp với bằng chứng |
|---|---|---|
| `dt-r01-001` | Thừa nhóm định danh điện tử cho số CCCD. | Chỉ còn nhóm sức khỏe đúng nhãn. Hướng dẫn mới phân biệt số giấy tờ với ảnh thẻ. Ba trạng thái vốn đã đúng. |
| `dt-r03-002` | Thừa nhóm đời tư cho quan hệ phụ huynh. | Không còn nhóm thừa. Ví dụ mới phân biệt liên kết giám hộ với dữ liệu đời tư. Ba trạng thái giữ nguyên. |
| `c2-du-003` | Cột hành động trong nhật ký đồng ý bị gán thành hành vi mạng, làm C3 mất miễn trừ. | Nhóm thừa và căn cứ đi kèm biến mất. C3 chuyển về `CON_MIEN_TRU`. Đây là ca làm báo động giả giảm từ 1/9 xuống 0/9. |
| `dt-r02-001` | C1 và C2 đều không kích hoạt. Model chưa xác nhận nội dung `b64`. Bảng đồng ý đủ trường được chấp nhận. | Model xác nhận nguồn hệ thống và trích đúng `inline_data` gửi Gemini khi có ngữ cảnh ghi âm. C2 phát hiện thiếu bằng chứng đồng ý khớp luồng ghi âm. Cả hai chuyển sang `KICH_HOAT`, kéo theo đúng căn cứ. |

Ba trong bốn ca tăng điểm liên quan đến phân nhóm. Một ca cải thiện đồng thời C1 và C2. Chỉ hai ca thay đổi trạng thái từ sai sang đúng. Các ví dụ trong hướng dẫn mới được xây dựng sau khi xem lỗi lần 1, vì vậy cần đo trên bộ chưa dùng để chỉnh prompt trước khi suy rộng.

## 4. Ba ca vẫn trượt

### Ưu tiên 1 · `dt-r02-008` — Model đã tìm thấy luồng nhưng bộ kiểm tra loại bằng chứng

Lần 1 chỉ thấy khai báo URL ở dòng 49. Lần 2 tìm tới `fetch(API_URL, ...)` ở dòng 140 và cung cấp thêm mã tạo prompt. Model xác nhận `users.full_name`, `users.position` do hệ thống gửi. Nhật ký lại ghi nhận trích dẫn không khớp nên kết luận cuối chuyển từ `KHONG_KICH_HOAT` sang `CAN_LUAT_SU`.

Kiểm tra lại bằng hàm `_quote_ok` cho thấy từng phần trích dẫn khớp các dòng 27, 38, 41 của `lib/tro-ly/giao-viec.ts`. Cả chuỗi ghép không khớp một đoạn đơn lẻ. Bước dự phòng chỉ tìm cột trong đoạn tại điểm gửi.

**Đề xuất** dùng danh sách trích dẫn có tệp, dòng và nội dung. Kiểm tra từng đoạn nguyên văn rồi xác minh quan hệ giữa các biến và đối số. Thêm ca âm ghép các dòng có thật nhưng thuộc hai luồng khác nhau.

### Ưu tiên 2 · `dt-r02-004` — Có thêm lượt xác minh nhưng thiếu đoạn gửi prompt

Lần 1 không có điểm gửi nên không gọi model xác minh. Lần 2 tìm thấy `messages` ở dòng 56 và suy ra Anthropic từ mô tả. Model trả về `xac_nhan=false`. Mẫu cho thấy tên nhân viên vào mẫu văn bản, nhưng thiếu phần nối văn bản này vào yêu cầu gửi nhà cung cấp. C1 vẫn là `KHONG_KICH_HOAT`.

**Đề xuất** lấy thêm đoạn dựng `system` và lời gọi API trong một phiên bản mẫu riêng. Khi thiếu mã quyết định, hiển thị rõ mức độ thiếu bằng chứng.

### Ưu tiên 3 · `dt-r02-002` — Chưa truy được người nhận thư

Cả hai lượt đều thấy Resend và model đều trả về `xac_nhan=false`. Mẫu dừng ở dòng mở đầu `fetch`, thiếu trường `to`. Quy tắc email chuyển sang `CAN_LUAT_SU` vì chưa phân biệt được địa chỉ khách hàng với địa chỉ quản trị cố định.

**Đề xuất** bổ sung nơi gọi hàm gửi thư và đoạn dựng người nhận trong bộ mở rộng. Kiểm tra cặp thư chào mừng và thư nội bộ. Giữ nguyên bộ 30 ca khi so sánh các lần chạy.

Cả ba lỗi trích dẫn căn cứ còn lại xuất hiện đúng ở ba ca này. Hai ca chuyển luật sư nhận mã D20.6, còn ca không kích hoạt thiếu mã chuyển dữ liệu. Cần sửa bước xác định luồng trước khi cân nhắc đổi bảng căn cứ.

## 5. Tài nguyên sử dụng

| Chỉ số trong CSV và nhật ký | Lần 1 | Lần 2 |
|---|---:|---:|
| Lượt phân loại | 29 | 29 |
| Lượt xác minh | 9 | 10 |
| Token đầu vào | 42.123 | 50.679 |
| Token đầu ra | 22.913 | 21.750 |
| Tổng token | 65.036 | 72.429 |
| Tổng thời gian cộng theo từng ca | 152,75 giây | 205,52 giây |

Tổng token tăng 11,4%. Lượt xác minh mới thuộc `dt-r02-004`. Tổng thời gian theo ca tăng 34,5%, có thể chịu ảnh hưởng của mạng và nhà cung cấp. Hai lượt chưa đủ để quy toàn bộ chênh lệch thời gian cho mã mới hoặc tách chính xác tác động từng thay đổi. Không suy ra chi phí tiền từ số token.
