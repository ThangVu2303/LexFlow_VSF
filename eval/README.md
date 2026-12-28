# Tự chạy benchmark LexFlow

Chạy các lệnh PowerShell tại thư mục chứa `run.py`. Cài bộ phân tích bằng lệnh `python -m pip install -r requirements.txt` trước khi chạy. V4 đã được kiểm tra với Python 3.11. Có thể chạy độc lập với web.

Dùng `python run.py eval --repository --wait 4` để chạy Hybrid với OpenRouter có phí. Xem [benchmark mã nguồn của 12 ca corpus](REPOSITORY_BENCHMARK.md) để kiểm tra bản ZIP, độ phủ và kết quả theo luồng.

## Kiểm tra dữ liệu

```powershell
python run.py check
python data/cases/validate_cases.py
python eval/build_benchmark.py --dry
```

[benchmark.csv](benchmark.csv) gồm 29 câu đánh giá C1–C3 và 1 yêu cầu ngoài phạm vi. Cột `expected` là đáp án dùng để chấm. Giữ nguyên đầu vào, đáp án và [tiêu chí chấm](metric_spec.yaml) giữa các lần đo để so sánh. Các lệnh trên chỉ kiểm tra dữ liệu.

## Kiểm thử luồng dữ liệu

Chạy `python eval/test_context.py -v` để kiểm tra [16 ca C1 và C2 có mã đầy đủ](benchmark-context.csv) bằng quy tắc cục bộ. Các ca gồm danh sách nhân viên và danh mục sản phẩm đi qua hai hàm, thư gửi khách và thư nội bộ, ba cách ghép chủ thể với mục đích đồng ý và URL chưa được gọi. Các kiểm thử bổ sung dùng phản hồi AI giả lập để kiểm tra bằng chứng, lọc bí mật và bản xem trước. Lệnh không gọi API và không ghi kết quả vào các lượt benchmark.

Bộ quét Regex lần qua tối đa ba tầng hàm bọc và bốn bước gán biến. Với JSON ngắn có mã rời rạc, bước xác minh có thể nhận thêm tối đa 12 dòng liên quan và mô tả ứng dụng. Cờ `dich_tu_mo_ta` cho biết nhà cung cấp chỉ được nêu trong mô tả. Kiểm tra C2 so sánh các biểu thức chủ thể và mục đích nhận diện được trong cùng tệp và hàm. Luồng ghi qua hàm dùng chung hoặc tên biến khác nhau có thể cần đối chiếu thủ công.

## Đo phiên bản thứ tư

Chạy tại thư mục gốc. Hai lệnh đầu kiểm thử cục bộ. Lệnh eval gọi model có tính phí khi cấu hình OpenRouter. Dùng đúng số lượt mà chương trình in ra nếu đã có run-4.csv.

~~~powershell
python eval/test_context.py -v
python eval/holdout.py --mode hybrid --check
$env:LEXFLOW_MODE = "hybrid"
$env:LEXFLOW_ANALYZER = "hybrid"
python run.py eval --wait 4
python eval/grade.py eval/run-4.csv
python run.py score eval/run-4.csv
python eval/compare_runs.py eval/run-2.csv eval/run-3.csv eval/run-4.csv
~~~

Bộ xác minh chấp nhận tối đa tám đoạn mã riêng biệt. Kết quả C1 lưu các đoạn khớp cùng vị trí trong trường doan_ma. Nếu thiếu mã gửi dữ liệu hoặc chưa truy ra người nhận, xem thieu_bang_chung và lời giải thích ở trạng thái CAN_LUAT_SU. Bộ quét tĩnh hỗ trợ URL nội bộ viết trực tiếp, các route Next.js, đối số theo vị trí và một số kiểu gán biến. Route động và mã tạo khi chạy vẫn cần đối chiếu thủ công.

Nếu có ca lỗi API, chạy `python run.py eval --retry-errors eval/run-4.csv`. Kết quả bổ sung lưu riêng trong eval và traces với tiền tố retry. Lệnh chỉ nhận đầu vào khớp bộ gốc. Không cộng kết quả bổ sung vào điểm chính thức.

Xem [phương pháp đánh giá](../docs/benchmark-methodology.md) để chạy đối chứng cục bộ và đọc các chỉ số C1.

### Đánh giá cuối trên holdout

Quy ước tại [mục 9](../data/cases/LABELING.md#L244) dành 10 ca holdout cho một lần chấm sau khi chốt mã. Lệnh dưới đây gọi model và có thể phát sinh phí. Để đo bằng quy tắc cục bộ, chọn chế độ rule thay cho hybrid trước khi chạy. Không sử dụng kết quả để chỉnh prompt.

~~~powershell
python eval/holdout.py --mode hybrid
~~~

Kết quả tổng hợp lưu ở eval/holdout-result.json kèm mã băm phiên bản lõi. Lệnh từ chối ghi đè kết quả cũ. Đầu vào gửi cho agent loại bỏ id và nhãn. Lệnh không thay đổi benchmark 30 ca hoặc tạo lượt run-N.

## Đo bộ quy tắc cục bộ

```powershell
python run.py benchmark
```

Lệnh tự đặt `LEXFLOW_MODE=rule` cho tiến trình đánh giá. Có thể chạy ngay khi chưa có `.env` hay API key. Mỗi lần chạy ghi đè `eval/core-rule.csv`. Nếu cần so sánh trước và sau khi sửa, hãy lưu bản trước bằng tên riêng trước lượt tiếp theo.

## Đo với AI

Tạo file cấu hình nếu chưa có.

```powershell
if (!(Test-Path .env)) { Copy-Item .env.example .env }
```

Điền các giá trị trong `.env` ở thư mục gốc. Biến đã đặt trong PowerShell được ưu tiên hơn file này.

| Biến | Cấu hình |
|---|---|
| `LEXFLOW_MODE` | `hybrid` để kết hợp AI và bộ quy tắc |
| `MODEL_PROVIDER` | `openrouter`, `openai` hoặc `anthropic`. Để trống sẽ chạy mô phỏng |
| `MODEL_NAME` | ID model được tài khoản cho phép gọi qua Chat Completions hoặc Anthropic Messages |
| `API_KEY` | Khóa API của nhà cung cấp đã chọn |
| `MODEL_NAME_VERIFY` | Tùy chọn, model kiểm chứng cùng nhà cung cấp. Mặc định dùng `MODEL_NAME` |
| `MODEL_MAX_TOKENS` | Tùy chọn, số nguyên dương |
| `MODEL_TEMPERATURE` | Tùy chọn, để trống nếu model không hỗ trợ |

Với OpenRouter, đặt `MODEL_PROVIDER=openrouter`, `MODEL_NAME=openai/gpt-6-luna`, `MODEL_NAME_VERIFY=openai/gpt-6.1-terra` và dùng khóa OpenRouter trong `API_KEY`.

Chạy thử ba câu trước. Các lệnh gọi AI sẽ gửi dữ liệu benchmark tới nhà cung cấp và có thể phát sinh phí.

```powershell
$env:LEXFLOW_MODE = "hybrid"
python run.py eval --try 3
```

Khi lượt thử kết nối thành công, chạy toàn bộ bằng `python run.py eval`. Dùng tên file mà lệnh in ra để chấm. Ví dụ với lượt đầu tiên:

```powershell
python eval/grade.py eval/run-1.csv
python run.py score eval/run-1.csv
```

Mỗi lượt AI chính thức tạo `eval/run-N.csv` và `traces/run-N.jsonl`. Giữ cặp tệp cùng số để đối chiếu khi chấm. Các lượt thử và mô phỏng không được tính vào kết quả AI chính thức.
