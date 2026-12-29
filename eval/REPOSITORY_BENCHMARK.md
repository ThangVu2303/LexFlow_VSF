# Benchmark mã nguồn của 12 ca corpus

Xem [bộ 100 tình huống mới](BENCHMARK-100.md) để chấm bốn metric ban đầu.

Đã đối chiếu 12 đầu vào và nhãn với [benchmark gốc](benchmark.csv). [Chỉ mục](benchmark-repository.csv) lưu mã ca, mã repo, số dòng cần đối chiếu, đường dẫn đã ẩn danh và đáp án. Đây là dữ liệu phát triển đã dùng trước đây, không phải holdout.

## Chạy Hybrid qua OpenRouter

Dùng Python 3.11 từ thư mục chứa run.py. Giữ MODEL_PROVIDER=openrouter, API_KEY và hai model đã cấu hình trong .env. Lệnh chính thức gọi API có phí.

```powershell
$env:LEXFLOW_MODE = "hybrid"
python run.py eval --repository --wait 4
```

Trình chạy kiểm tra chỉ mục, SHA-256 của cả ba ZIP và đủ 47 dòng trước khi gọi model. Có thể dùng `python run.py eval --repository --fake` để chỉ kiểm đầu vào. Tùy chọn `--try 1` gọi model thật cho một ca và ghi đè run-try, không đánh số. Khoảng chờ 4 giây áp dụng giữa các ca.

Mỗi ca dùng các tệp liên quan như phần offline bên dưới, cùng pipeline Hybrid của agent. OpenRouter nhận tên cột, mô tả và những đoạn bằng chứng do pipeline chọn sau bước lọc bí mật. Tối đa 5 luồng cần model được chọn theo mức liên quan. Xác minh tĩnh không chiếm ngân sách này. Một luồng có thể cần nhiều lượt gọi model. Không gửi cả ZIP. CSV và trace giữ kết luận, mã căn cứ và thống kê thay cho prompt và mã bên thứ ba.

Nếu lượt mới là lần 8, xem bằng

```powershell
python run.py score eval/run-8.csv
Get-Content eval/run-8.repository.json -Encoding utf8
```

- CSV đã chấm tự động, gồm trạng thái C1–C3, từng cột *_ok và pass toàn ca. Lỗi kỹ thuật tính trượt và được đếm riêng. Trace tại `traces/run-8.jsonl` lưu cấu hình, hash và sự kiện.
- JSON tổng hợp điểm, token, tổng thời gian xử lý từng ca (không gồm chờ giữa ca và chuẩn bị ZIP) và chi phí USD từ usage.cost. Thiếu chi phí ở bất kỳ lần gọi nào thì tổng là null.
- run_4_correct chấm lại đúng 12 đầu vào trích đoạn khi file lần 4 khớp bộ gốc. changes ghi các điểm thay đổi dạng [cũ, mới]. So sánh này dùng kết quả lịch sử, không chạy lại lần 4.
- Nếu có lỗi API, `python run.py eval --retry-errors eval/run-8.csv` gọi lại riêng các ca lỗi và ghi kết quả bổ sung, không sửa lượt gốc.

## Thay đổi ở V8

V8 giữ nhãn và ngân sách V7. C1 ghi từng lời gọi trong flows[].calls, kể cả các nhánh xác thực và thông báo. Một nhánh còn thiếu bằng chứng vẫn được tính vào pending. Trường service_identity trong trace cho biết có nguồn tài khoản dịch vụ, không loại trừ dữ liệu người dùng đi cùng.

Trong báo cáo JSON, run_7_correct và changes_vs_run_7 đối chiếu kết quả với V7 khi mã ca, đầu vào và nhãn khớp. Xem thêm second_pass.attempted, resolved và skipped_no_new_evidence để phân biệt lượt gọi bổ sung, lượt đã giải quyết được thiếu bằng chứng và lượt bỏ qua do không có mã mới phù hợp. Đối chiếu chi phí thực tế bằng cost_usd.

Sau khi chốt V8, dùng hướng dẫn [holdout C1](SCOPE-V7.md) để chạy 30 mô-đun riêng. Tên thư mục holdout-v7 chỉ phiên bản tập dữ liệu đã khóa.

## Thay đổi từ lần 7

Xem [phạm vi 12 ca và holdout C1](SCOPE-V7.md). Trình chạy giữ nguyên nhãn, model và ngân sách 5 đường cần xác minh. V7 truy đối số khóa động, biến trong vòng lặp và các trường SELECT đi vào nội dung gửi. Chỉ tái sử dụng xác minh trong cùng ca khi bằng chứng tương đương và kết quả đã rõ. Trace ghi first_gap, gap, flow_role và endpoint_id đã ẩn danh.

JSON có changes_vs_run_6 khi CSV lần 6 khớp bộ kiểm tra, flow_states cho từng đích đã xét và coverage để kiểm tra ca vượt ngân sách. metrics có count và total cho 4 tiêu chí gốc. Riêng bao_dong_gia đếm số ca cảnh báo sai, càng ít càng tốt.

## Thay đổi từ lần 6

- Dùng tệp vào đã đối chiếu để dựng đồ thị lời gọi và theo đối số từng nơi gọi. Nhãn và số dòng đáp án không dùng để xếp hạng. Kiểm tra toàn repo bằng --full vẫn bao gồm hàm ngoài phạm vi ca.
- Mặc định CALL_GRAPH_DEPTH=16, CALL_GRAPH_PATHS=8, DATA_FLOW_MAX_DEPTH=24. Trình phân tích có thể bỏ sót hàm gọi gián tiếp, import tính lúc chạy hoặc đích chứa tên miền chưa phân giải. Khi chỉ dùng regex, không có đồ thị AST.
- Xếp hạng theo vị trí, khoảng cách tới hàm vào, phụ thuộc dữ liệu và mức đầy đủ của bằng chứng. Giảm ưu tiên cho đường gọi lặp tại cùng điểm gửi. Các trọng số là giả định kỹ thuật cần kiểm tra trên tập độc lập.
- Xem sự kiện decision trong trace để biết thứ tự, lý do chọn hoặc bỏ, cờ AST và kết quả xác minh. Mã sink_id chỉ có nghĩa trong một ca. unreachable nghĩa là không tìm thấy đường gọi trong đồ thị hiện có.
- C1 giữ trạng thái CAN_LUAT_SU để tương thích. review_type=technical kèm next_action=collect_evidence không tự gán căn cứ pháp lý. review_type=legal kèm next_action=legal_review dành cho trường hợp cần đánh giá pháp lý.
- Khi có CSV lần 5 cùng mã ca, đầu vào và nhãn, báo cáo bổ sung run_5_correct và changes_vs_run_5. So sánh trên cùng các ID, chưa kiểm soát được biến động phản hồi model giữa hai lần.

## Độ phủ trên máy dựng bộ kiểm thử (mốc offline trước lần 6)

| Ca | Luồng | Dòng đối chiếu | Kết quả nguồn thật | Đối chứng tự viết |
|---|---|---:|---|---|
| dt-r01-001 | Hồ sơ khám bệnh | 3/3 | Đạt | — |
| dt-r01-002 | Đơn thuốc | 3/3 | Sai C2, C3, nhóm và căn cứ | — |
| dt-r02-001 | Chép lời cuộc gọi | 4/4 | Sai C1 và căn cứ | Sai C1 |
| dt-r02-002 | Đăng ký nhận tài liệu | 6/6 | Sai C1 và căn cứ | Đạt |
| dt-r02-003 | Chấm công GPS | 3/3 | Thiếu nhóm vị trí | Thiếu nhóm vị trí |
| dt-r02-004 | Trợ lý AI | 4/4 | Sai C1 và căn cứ | Đạt |
| dt-r02-005 | Thứ hạng SEO | 2/2 | Sai C1, C2, nhóm và căn cứ | Sai C2 |
| dt-r02-006 | Xử lý đơn từ chat | 6/6 | Sai C1 và căn cứ | Đạt |
| dt-r02-007 | Chi phí quảng cáo | 4/4 | Sai C1 và căn cứ | Đạt |
| dt-r02-008 | Giao việc qua AI | 6/6 | Sai C1 và căn cứ | Đạt |
| dt-r03-001 | Điểm danh học sinh | 3/3 | Đạt | — |
| dt-r03-002 | Mời phụ huynh | 3/3 | Đạt | — |

Ba ZIP khớp 47/47 dòng đúng vị trí, gồm 45 dòng khớp sau khi bỏ khoảng trắng hai đầu, một dòng bỏ tiền tố schema SQL và một dòng thay tên bảng đã ẩn danh. URL của cả ba nguồn được xác nhận từ bản in chỉ mục cũ trên máy. Các bản ZIP gần ngày 27/11/2026. Chưa có commit gốc để xác nhận toàn bộ mã trùng phiên bản lúc gán nhãn.

## Chạy cục bộ

Dùng Python 3.11 và các gói trong requirements.txt. Từ gốc LexFlow chạy

```powershell
python -X utf8 eval/repository.py --full --synthetic
```

- Chế độ rule, không gọi API hoặc thực thi mã bên thứ ba. Tùy chọn `--analyzer hybrid` mặc định kết hợp AST và regex, khác với hybrid gọi model. Có thể chọn `regex` hoặc `ast`.
- `--full` quét riêng từng repo bằng schema tự phát hiện. Ở mốc trước lần 6, repo-01 có 172 tệp được hỗ trợ và 119 cột, repo-03 có 128 tệp và 161 cột. Hai repo này cho C1 không kích hoạt, C2 kích hoạt, C3 cần xác nhận. Scanner không phát hiện điểm gửi ra ngoài trong hai bản này. Repo-02 có 1.212 tệp, 1.283 cột và 65 điểm gửi, cho C1 CAN_LUAT_SU, C2 KICH_HOAT_NANG và C3 CAN_NGUOI_XAC_NHAN. Một repo chứa nhiều luồng nên không dùng kết luận toàn repo chấm từng ca.
- Từng ca dùng toàn văn các tệp có dòng trích và các import cục bộ mà bộ phân giải JS/TS tìm được. Giữ schema, mô tả và giả định từ corpus, loại ID và nhãn trước khi phân tích. Có thể bỏ sót import động, liên kết qua HTTP và bảng ngoài schema đã gán. Kết quả đo khả năng phân tích với ngữ cảnh đã biết, chưa đo tự tìm luồng từ đầu.
- So trạng thái, nhóm và căn cứ bằng grade.reasons. Ca kê đơn thiếu nhóm suc_khoe. C3 của ca này dựa trên giả định hộ kinh doanh với 2.000 chủ thể. Kết quả rule với bộ phân tích hybrid trước lần 6 đạt 3/12. Riêng repo-02 có 7 ca trả CAN_LUAT_SU ở C1 khác nhãn. Cần kiểm tra liệu các import chung có đưa thêm luồng ngoài phạm vi ca vào kết quả.
- `--synthetic` chấm riêng [8 ví dụ JS tự viết](repository-fixtures/) theo nhãn tham chiếu. Điểm 5/8 không cộng vào nguồn thật. Không so trực tiếp với lần 4 chạy dữ liệu và chế độ khác.
- Báo cáo gần nhất theo bộ phân tích ghi đè tại `data/corpus/benchmark-hybrid.json` hoặc tệp tương ứng. Xem archives, cases, synthetic, missing_cases và complete. Mã thoát 1 khi thiếu ZIP trừ khi có `--allow-partial`. Sai nhãn xem trong passed và reasons. Sai hash, sai dòng, đường dẫn mơ hồ hoặc lệch chỉ mục luôn gây lỗi.

## Bổ sung nguồn

Theo [quy ước ẩn danh](../data/cases/LABELING.md), URL, commit, ZIP và kết quả có đường dẫn thật chỉ lưu trong `data/corpus/` đã được Git bỏ qua. Trên máy dựng, xem `SOURCES.local.md`. Bản clone mới cần cấp riêng các ZIP cùng tệp JSON chứa sha256.

1. Đặt bản ZIP đầy đủ tại `data/corpus/repo-NN.zip` cho từng mã 01, 02 và 03 với cấu trúc thư mục gốc như GitHub Download ZIP. Không dùng mã tự viết để điền chỗ trống.
2. Chạy `python -X utf8 eval/repository.py --full`. Mỗi tệp phải khớp tất cả dòng trích tại đúng vị trí. Khi đường dẫn bị ẩn danh, chương trình tìm duy nhất một tệp cùng đuôi và cho phép chuẩn hóa tên bảng trong .from hoặc tiền tố schema SQL. Kiểm tra thủ công các mục mapping và checks khi có thay thế.
3. Lần đầu sau khi qua kiểm tra, chương trình ghi SHA-256 nếu thiếu JSON. Ghi bổ sung slug và sha đã xác minh vào JSON cục bộ. Hash này kiểm tra tính ổn định giữa các lần chạy, không tự chứng minh xuất xứ. Chỉ báo cáo đủ khi complete là true, đã kiểm tra nguồn và đủ 47 dòng.
4. Chỉ dùng `--build` để tái tạo chỉ mục từ corpus. Không sửa nhãn theo đầu ra.
