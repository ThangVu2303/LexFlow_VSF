# Đánh giá LexFlow V4

Giữ nguyên 30 câu dev và đáp án của benchmark gốc. Thống kê lỗi chạy riêng. Một ca chỉ kiểm tra từ chối nên có tối đa 29 ca tính trạng thái C1–C3.

## Chạy cục bộ

~~~powershell
python -m pip install -r requirements.txt
python run.py check
python eval/test_context.py
python -m unittest discover -s eval/tests
python eval/ablation.py
python eval/ablation.py --context
~~~

Hai lệnh ablation mặc định đặt LEXFLOW_MODE=rule và không tạo run-N. Lệnh đầu lưu kết quả đối chứng cục bộ theo thời gian. Lệnh sau kiểm tra riêng cặp trạng thái C1 và C2 trên mã tổng hợp. Ba repo demo được kiểm tra qua dịch vụ web trong test_analysis.py.

| Bộ kiểm tra | Regex | AST | Kết hợp |
|---|---:|---:|---:|
| 30 câu gốc, thuần quy tắc | 17/30 | 16/30 | 17/30 |
| 16 cặp C1 và C2 tổng hợp | 11/16 | 16/16 | 16/16 |

Bộ tổng hợp tập trung vào trường hợp đã biết và không dùng để ước lượng điểm trên repo mới. Không suy ra điểm có AI từ hai bảng cục bộ. Để đo riêng A, B, C, D, E, dùng eval/ablation.py với --analyzer regex, ast hoặc hybrid và --mode rule hoặc hybrid. Chế độ hybrid của --mode gửi dữ liệu cho model và có thể phát sinh phí. Khi chọn --mode hybrid mà không chỉ định --analyzer sẽ chạy cả ba bộ phân tích.

## Lượt chính thức

Xem [hướng dẫn lần 4](../eval/README.md). Giữ model và nhãn cố định. Dùng compare_runs.py để tính lại điểm từ output và liệt kê ca đổi kết quả. Precision, recall, F1 và tỷ lệ bỏ sót xem KICH_HOAT là lớp dương của C1. Ca lỗi dịch vụ được tính trượt toàn ca, loại khỏi chỉ số C1 và báo riêng. Review rate là phần kết luận C1 cần xem xét trên số ca có trạng thái. Verified evidence share là tỷ lệ bằng chứng được bộ xác minh nội bộ chấp nhận trong các bằng chứng có trạng thái, loại NO_PERSONAL_DATA. Đây không phải tỷ lệ chính xác do chuyên gia đánh giá. Giá trị null nghĩa là không đủ mẫu. Thời gian được cộng theo từng ca.

Không dùng lệnh chấm holdout để thử cấu hình. Chỉ sử dụng 10 ca độc lập một lần sau khi đã chốt phiên bản.
