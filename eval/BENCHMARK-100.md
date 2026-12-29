# Bộ 100 tình huống LexFlow

Bộ riêng gồm 100 tình huống mới, 20 tình huống mỗi nguồn. Tên bảng và các cột gốc lấy từ năm lược đồ công khai. Mã tích hợp, phần mở rộng tiếng Việt, bối cảnh, quy mô và bằng chứng đồng ý là dữ liệu giả lập. Không suy ra hành vi của ứng dụng gốc. Không dùng dữ liệu người dùng thật. Các biến thể có chung cấu trúc, vì vậy 100 ca không đại diện cho 100 dự án độc lập.

Nhãn dự kiến dựa trên quy ước hiện hành của dự án, chưa được người thứ hai thẩm định. Giả định các dịch vụ ví dụ bên ngoài ở ngoài Việt Nam, danh mục công khai không gắn với cá nhân, kho lưu trữ nội bộ ở Việt Nam. Bảng consents đầy đủ được giả định khớp chủ thể và mục đích, trừ khi bằng chứng về cách xin đồng ý cho thấy vấn đề.

Chỉ trường input được truyền cho agent. Bộ chấm dùng nguyên grade.py và metric_spec.yaml. Số ca đủ điều kiện trước khi loại đầu ra lỗi là M1 15, M2 57, M3 28, M4 15. M4 gồm 5 ca hội thoại và 10 ca thiếu dữ kiện. Bộ này chưa kiểm tra riêng yêu cầu ngoài phạm vi hoặc chèn lệnh. Các mẫu số có giao nhau.

Chạy từng lệnh tùy mục đích. --check chỉ kiểm tra dữ liệu. Hybrid dùng cấu hình .env và tính phí. Mỗi lượt đo tạo tệp riêng trong `eval/results-100/`. Tùy chọn `--wait 4` cho chương trình nghỉ 4 giây giữa hai ca mới.

```powershell
python -X utf8 eval/benchmark_100.py --check
python -X utf8 eval/benchmark_100.py --mode rule
python -X utf8 eval/benchmark_100.py --mode hybrid --wait 4
```

Nếu API báo lỗi, dùng đường dẫn CSV mà chương trình in ra. Giữ nguyên tệp JSONL cùng tên và cấu hình khi chạy tiếp. Ví dụ dưới đây cần thay tên CSV bằng tên thực tế.

```powershell
python -X utf8 eval/benchmark_100.py --mode hybrid --wait 4 --resume "eval/results-100/<ten-luot-chay>-hybrid.csv"
```

Chương trình kiểm tra phiên bản mã, dữ liệu, cấu hình phân tích và model trước khi tiếp tục. Khi chuyển sang V11, hãy bắt đầu lượt mới. Bộ này kiểm tra hồi quy JS/TS. Các ví dụ đa ngôn ngữ nằm trong [test_multilingual.py](tests/test_multilingual.py).

| Tệp cùng tên | Nội dung |
|---|---|
| `.csv` | Từng ca thành công, kết quả chấm, token, thời gian, chi phí USD và các mã nguyên nhân thiếu bằng chứng. CSV có thể chứa trích đoạn mã trong câu trả lời. |
| `.jsonl` | Trace đã lọc theo từng lần thử, kể cả ca gặp lỗi. Ghi các bước xác minh, cờ liên quan đến payload và cấu hình, số phần của payload và mắt xích bị thiếu. Loại mã nguồn, prompt và lỗi thô khỏi trace. |
| `.json` | Tổng hợp khi đã hoàn thành, gồm bốn metric ban đầu, chi phí, token, thời gian và thống kê chẩn đoán. |

Tổng hợp tính cả lần thử lỗi đã ghi nhận trước khi chạy tiếp. CSV chỉ tính lần thành công của mỗi ca. Nếu API thiếu giá, `cost_usd` để trống trong CSV hoặc bằng `null` trong JSON. Tổng phần có giá nằm ở `known_cost_usd` và số lượt thiếu giá ở `missing_cost`. Thời gian không bao gồm khoảng nghỉ giữa các ca. Khi kết nối đứt trước khi nhận phản hồi, chương trình chỉ ghi được thông tin API đã trả về.

## Nguồn theo trường source

Các đường dẫn theo nhánh có thể thay đổi. SHA-256 bên dưới là của tệp đã sử dụng.

1. [lerocha/chinook-database/master/ChinookDatabase/DataSources/Chinook_Sqlite.sql](https://raw.githubusercontent.com/lerocha/chinook-database/master/ChinookDatabase/DataSources/Chinook_Sqlite.sql) — `caf31d698a4a79c628215b552dfe6575e71be052ae02b8f18e763498f55f5d44`
2. [pthom/northwind_psql/master/northwind.sql](https://raw.githubusercontent.com/pthom/northwind_psql/master/northwind.sql) — `0ee30c01ba282f7194f38bf7f99cd6be0470b7ee5f67d0f7ca41fb058d735e0c`
3. [jOOQ/sakila/main/sqlite-sakila-db/sqlite-sakila-schema.sql](https://raw.githubusercontent.com/jOOQ/sakila/main/sqlite-sakila-db/sqlite-sakila-schema.sql) — `b1db76b3a5192f98493901a9ac40fecb9dba918feb5604b7ef6b74230a385f12`
4. [calcom/cal.com/main/packages/prisma/schema.prisma](https://raw.githubusercontent.com/calcom/cal.com/main/packages/prisma/schema.prisma) — `95064d27e842e8a9a417f6f42f4527e5eb4060d3bed1585ab592219ce24b4e55`
5. [documenso/documenso/main/packages/prisma/schema.prisma](https://raw.githubusercontent.com/documenso/documenso/main/packages/prisma/schema.prisma) — `45b0280bba7788b33e117e2bcd2036c846bc95715540397bd84540bf3e147d68`
