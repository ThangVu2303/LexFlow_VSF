# LexFlow · Đối chiếu benchmark lần 2 và lần 3

**Lần 3 đạt 24/30 (80%), giảm 10 điểm phần trăm.** Trong 27 ca đạt lần 2, hai ca chuyển sang cần luật sư xem xét và một ca không có kết quả do lỗi OpenRouter. Ba ca trượt cũ vẫn trượt. Toàn bộ sáu ca chưa đạt đều thuộc repo-02.

Tôi chấm lại [lần 2](run-2.csv) và [lần 3](run-3.csv) bằng `grade.py --dry`, đối chiếu [nhật ký lần 2](../traces/run-2.jsonl) và [nhật ký lần 3](../traces/run-3.jsonl). Hai lượt ngày 25/12/2026 có cùng 30 đầu vào, nhãn, loại câu và tiêu chí chấm. Cả hai dùng `openai/gpt-6-luna` để phân loại và `openai/gpt-6.1-terra` để xác minh. Đây là bộ phát triển, chưa phải kết quả holdout.

## 1. Điểm và phạm vi so sánh

| Phép đo | Lần 2 | Lần 3 |
|---|---:|---:|
| Đạt toàn ca, tính cả lỗi chạy | 27/30 | 24/30 |
| Cùng 29 ca có đầu ra ở cả hai lượt | 26/29 (89,7%) | 24/29 (82,8%) |
| Corpus từ repo thực | 9/12 | 6/12 |
| Ca tự viết | 18/18 | 18/18 |
| Thường / khó / từ chối | 15/17 · 10/11 · 2/2 | 13/17 · 9/11 · 2/2 |
| Trạng thái C1 trên ca có kết luận | 26/29 | 23/28 |
| Trạng thái C2 trên ca có kết luận | 29/29 | 28/28 |
| Trạng thái C3 trên ca có kết luận | 29/29 | 28/28 |
| Kích hoạt đúng C1 trong 7 ca cần kích hoạt | 4/7 | 3/7 |
| Số ca C1 chuyển luật sư | 3 | 6 |
| Căn cứ đúng theo bộ chấm | 18/21 | 17/21 |
| Phân loại viết tắt | 7/7 | 7/7 |
| Báo động giả theo bộ chấm | 0/9 | 0/8 |
| Chỉ số từ chối đúng | 14/14 | 13/14 |

Một câu chỉ kiểm tra từ chối. Lần 3 còn thiếu một câu do lỗi chạy, nên chỉ có 28 ca đánh giá được C1–C3. Mẫu số báo động giả giảm vì bộ chấm loại ca không có đầu ra. Ca lỗi này cũng khiến chỉ số từ chối đúng mất một điểm. Cả hai câu thuộc loại từ chối vẫn đạt.

Trong 6 ca C1 chuyển luật sư ở lần 3, nhãn chuẩn chỉ yêu cầu chuyển 1 ca. Bốn ca cần kích hoạt và một ca cần kết luận không kích hoạt. Vì vậy, 0/8 báo động giả vẫn có thể đi kèm nhiều lượt chuyển người xem xét không cần thiết theo nhãn.

## 2. Cơ chế thay đổi

| Bước | Lần 2 | Lần 3 |
|---|---|---|
| [Quét mã](../codebase/scanner.py#L305) | Lần theo biến, hàm bọc và URL. Thêm đoạn mã rời khi đầu vào ngắn. | Ghép tham số với đối số theo vị trí. Đối chiếu yêu cầu frontend có đường dẫn trực tiếp với route Next.js và trường được sử dụng. |
| [Kiểm chứng](../codebase/verify.py#L181) | Model trả một đoạn trích. Nếu không khớp, mã có thể tìm cột cá nhân trong đoạn quanh điểm gửi. | Model trả tối đa 8 đoạn và cờ thiếu bằng chứng. Kiểm tra từng đoạn và liên kết giữa các nguồn. Trích dẫn bị loại có thể dẫn tới chuyển người xem xét. |
| [Email](../codebase/tools.py#L79) | Chủ yếu tìm trường `to` trong đoạn gần lệnh gửi. | Lần qua bí danh và đối số hàm. Phân biệt người nhận cố định, động và chưa xác định. |
| [Kết luận C1](../codebase/rules.py#L139) | Khi model trả phủ định và không có quy tắc đặc biệt, thường trả không kích hoạt. | Thiếu bằng chứng, đích chỉ có trong mô tả hoặc trích dẫn không xác minh được có thể dẫn tới `CAN_LUAT_SU` kèm lý do. |

Khi dựng lại năm ca sai C1 bằng mã hiện tại, không ca nào có liên kết hàm bọc, ánh xạ tham số hoặc liên kết route tự động. Mẫu mã rời giới hạn khả năng đánh giá các tính năng mới. Hai lượt đơn lẻ chưa đủ tách riêng ảnh hưởng của thay đổi prompt và biến động model.

## 3. Ba ca mất điểm

### dt-r02-001 · Ghi âm cuộc gọi

Cả hai lượt model đều xác nhận hệ thống gửi dữ liệu. Lần 2 trích riêng đoạn chứa `inline_data` và được chấp nhận. Lần 3 trích thêm lệnh gọi hàm chép lời. Tôi đưa từng đoạn lần 3 qua `_validate_quotes`. Hai đoạn khớp riêng tại `app/api/cron/cham-cuoc-goi/route.ts:55` và `lib/cuoc-goi-chep.ts:23`, nhưng ghép lại trả danh sách rỗng. Không tìm thấy liên kết hàm hoặc route, và lời gọi hàm chép lời không khớp quy tắc tên nhà cung cấp. C1 chuyển từ kích hoạt sang cần xem xét. C2 vẫn đúng.

### dt-r02-005 · Google Search Console

Mẫu chỉ có lệnh gọi API và `body: JSON.stringify(body)`, thiếu đoạn tạo biến `body`. Lần 2 model trả phủ định, phù hợp nhãn. Lần 3 model trả phủ định kèm `thieu_bang_chung=true`, khiến hệ thống chuyển luật sư. Cần kiểm tra phần tạo yêu cầu để phân biệt bộ lọc thống kê gửi đi với dữ liệu truy vấn nhận về.

### dt-r02-007 · Lỗi dịch vụ

OpenRouter trả HTTP 429 sau ba lần thử ở bước phân loại. Thông báo cho biết dịch vụ không xác minh kịp hạn mức khả dụng. Không có cơ sở kết luận tài khoản hết tiền. Ca này không có kết luận để đánh giá. Nếu chỉ khôi phục được ca này và ca đó đạt, tổng điểm sẽ là 25/30 (83,3%).

## 4. Ba ca chưa cải thiện

| Ca | Điều quan sát được | Phần còn thiếu |
|---|---|---|
| `dt-r02-002` | Cả hai lượt đều chuyển luật sư. Nhận ra Resend nhưng không xác định người nhận. | Đoạn dựng `to` và đối số truyền từ form tới hàm gửi thư. |
| `dt-r02-004` | Từ không kích hoạt sang chuyển luật sư. Nhà cung cấp chỉ xuất hiện trong mô tả. | Liên kết cụ thể từ dữ liệu nhân viên tới system prompt và lệnh gọi API. |
| `dt-r02-008` | Lần 2 model xác nhận nhưng bộ kiểm tra loại chuỗi trích dẫn. Bộ kiểm tra mới chấp nhận phản hồi cũ tại dòng 27, 38, 41. Lần 3 model trả danh sách rỗng và cờ thiếu bằng chứng. | Định nghĩa hàm bọc và đoạn đưa tham số `system` vào yêu cầu. Không có trích dẫn mới để kiểm tra. |

## 5. Phương án theo thứ tự ưu tiên

1. **Tách lỗi dịch vụ khỏi lỗi phân tích.** Trong [ai.py](../codebase/ai.py#L95), xử lý thời gian chờ do nhà cung cấp trả về nếu có, tăng dần thời gian chờ và thêm độ lệch ngẫu nhiên có giới hạn. Trong [run_eval.py](run_eval.py#L483), thêm khả năng chạy lại riêng ca lỗi, lưu kết quả bổ sung và giữ nguyên lượt gốc. Có thể dùng `python run.py eval --wait 4` để giãn cách lượt kế tiếp. Cách này không bảo đảm tránh mọi lỗi 429.
2. **Tách kiểm tra nguyên văn khỏi kiểm tra liên kết.** Giữ các đoạn đã khớp và mã lý do khi chưa nối được nguồn với đích. Dùng định nghĩa hàm, import, đối số và vị trí ghi payload để nối. Kiểm thử cả hai đoạn thật nhưng thuộc hai luồng khác nhau. Không tự xác nhận chỉ vì cùng tên biến.
3. **Bổ sung mã đúng chỗ.** Tạo bộ mở rộng riêng cho năm ca thiếu bằng chứng. Lấy thêm đoạn tạo payload SEO, người nhận email, hàm chép lời và system prompt. Giữ bộ 30 ca cố định để đo khả năng xử lý mã rời. Khi thiếu mã, yêu cầu cụ thể phần cần bổ sung trước khi chuyển câu hỏi pháp lý.
4. **Đo riêng từng thay đổi.** Phát lại cùng phản hồi qua hai bộ kiểm tra để đo phần xử lý sau model. Sau đó chạy cùng ngữ cảnh với hai phiên bản prompt trên các ca đã đổi, lặp lại nếu ngân sách cho phép. Báo cáo đồng thời số lần kích hoạt đúng trên 7, số lần chuyển luật sư ngoài dự kiến, ca lỗi dịch vụ và độ chính xác toàn bộ. Giữ holdout cho lần chốt mã.

## 6. Tài nguyên ghi nhận

| Chỉ số | Lần 2 | Lần 3 |
|---|---:|---:|
| Lượt gọi model theo CSV, gồm lượt lỗi | 39 | 39 |
| Token đầu vào | 50.679 | 50.006 |
| Token đầu ra | 21.750 | 23.720 |
| Tổng token ghi nhận | 72.429 | 73.726 |
| Tổng thời gian cộng theo ca | 205,52 giây | 233,61 giây |

Tổng thời gian tăng 28,09 giây (13,7%). Ca lỗi ghi nhận 11,187 giây và 0 token. Các số trên không đủ để tách thời gian xử lý cục bộ khỏi mạng, thời gian chờ thử lại và thời gian phản hồi của nhà cung cấp.
