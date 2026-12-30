# LexFlow · Dàn ý và bằng chứng

| Trang | Điểm cần nói | Nguồn |
|---|---|---|
| 1 | Giới thiệu LexFlow và câu hỏi về tuân thủ trước khi phát hành. | [Minh họa](lexflow-intro.svg) · [Lời mở đầu](ghi-chu.md) |
| 2 | Người bàn giao cần hiểu dữ liệu gửi đi. | [Khảo sát nhóm, câu 1, 2, 9, 16](https://github.com/ddkhoa2605/K5-Day15-L3B-MKTT/blob/main/evidence/survey/results.csv) |
| 3 | Từ nhu cầu trích dẫn và bằng chứng tới lựa chọn rà soát từ mã nguồn. | [Câu 11 và 13](https://github.com/ddkhoa2605/K5-Day15-L3B-MKTT/blob/main/evidence/survey/results.csv) |
| 4 | Quét mã → Phân tích Hybrid → Đối chiếu pháp luật C1–C3 → Bổ sung thông tin → Đánh giá lại và xuất báo cáo. | [Xác minh](../codebase/verify.py) · [Quy tắc](../codebase/rules.py) · [Hỏi đáp](../codebase/assessment.py) |
| 5 | Demo Bookminton bằng Hybrid. | [Video](demo.mp4) · [Báo cáo](Bookminton-report.md) |
| 6 | Bốn tiêu chí và mục tiêu. | [Ngưỡng](../eval/metric_spec.yaml) |
| 7 | Ghép từng biểu hiện với cách cải thiện. | [Ví dụ](../eval/benchmark-100.jsonl) · new-042, new-021, new-035 |
| 8 | So sánh bốn tiêu chí trên cùng 100 ca. | [Rule](../eval/results-100/20261229-120945-888149-rule.csv) · [Hybrid](../eval/results-100/20261229-121003-759010-hybrid.csv) |
| 9 | Hai giới hạn khi chọn trạng thái C1. LexFlow có thể mất dấu giá trị qua biến đổi hoặc thiếu mã xác định nguồn dữ liệu. | [Báo cáo](../eval/report-v10-100.md) |
| 10 | Phí AI đo trên 5 kho mã và chi phí ước tính mỗi tác vụ đạt. | [Nhật ký](repo-costs.json) · [Tỷ lệ tham chiếu](../eval/report-v10-100.md) |
| 11 | Ba kịch bản sử dụng và tác động dự kiến. | [Mẫu báo cáo](https://github.com/ddkhoa2605/K5-Day15-L3B-MKTT/blob/main/cost/cost-estimate.md) |
| 12 | Kết luận và cách sử dụng kết quả. | [Quy tắc](../codebase/rules.py) |

## Phạm vi M4

M4 đối chiếu trạng thái cần xác minh với đáp án. Bộ 100 tình huống có 10 ca C3 cần người dùng xác nhận và 5 ca C1 cần luật sư. Bộ này chưa đo khả năng từ chối câu hỏi ngoài phạm vi.

## Đọc đúng kết quả trích dẫn

Theo [bộ chấm gốc](../eval/grade.py), mỗi tình huống chỉ đạt M2 khi tập mã căn cứ của C1–C3 khớp hoàn toàn với đáp án và mọi mã đều hợp lệ. Kết quả đạt 54/57 (94,74%). Ba ca new-053, new-076 và new-093 thiếu Luat91 D20.1 và Luat91 D20.2. Kết quả đối chiếu với đáp án giả lập chưa được thẩm định pháp lý độc lập.

## Phạm vi khảo sát

[Bảng hỏi của nhóm](https://docs.google.com/forms/d/e/1FAIpQLSfFu04Nt_aY6IYf8el2ThDUPlg6OT1vMF19rR_G_DRiJ3spGg/viewform) có 16 câu trùng với tiêu đề cột trong CSV. Dùng bản xuất của nhóm có 31 phản hồi. Bốn người trả lời Không ở câu 1 nên nhóm đã xây ứng dụng có 27 người. Câu 9 có 11 người chưa nghe, 2 mới nghe tên và 11 biết sơ qua. Câu 16 có 15 phản hồi tự do.

Câu 11 có một ô trống và hai người chưa từng hỏi chatbot. Trong 24 người đã hỏi, 11 không chắc, 4 phát hiện sai và 9 thấy hữu ích. Câu 13 cho chọn nhiều tính năng nên các tỷ lệ có thể cộng vượt 100%. Mẫu tự khai chưa đại diện thị trường. Tên biểu mẫu gốc là Lextrace. Kết quả phản ánh nhu cầu trước khi dùng thử.

## Phí AI trên 5 dự án công khai, ngày 30/12/2026

[Nhật ký đo](repo-costs.json) lưu phiên bản kho mã, số tệp, số dòng, số lần gọi, token và phí OpenRouter trả về cho từng lượt gọi. Chạy một lần cho mỗi ZIP qua service.scan và service.analyze ở chế độ Hybrid. Mẫu gồm 5 dự án có lời gọi ra ngoài. Mỗi lượt nhận kết quả C1–C3 nhưng độ phủ còn giới hạn, trường gaps báo số tệp chưa phân tích đầy đủ. Đây là phép đo phí, không đánh giá độ chính xác.

- Đếm dòng không trống trong tất cả tệp mà bộ lọc của LexFlow nạp, kể cả chú thích và cấu hình. Loại tệp nhị phân, thư mục phụ thuộc và tệp bị bỏ qua. Đây là thước đo kích thước đầu vào, không phải số dòng gửi lên AI.
- 5 lượt quét, 43.901 dòng, 542 tệp, 15 lượt gọi. Tổng phí AI là 0,045645075 USD. Bình quân 0,009129015 USD/lượt, trung vị 0,01062 USD. Quy đổi theo tổng số dòng được 0,01040 USD cho 10.000 dòng. Số lần gọi, mô hình và lượng token quyết định phí thực tế. Không suy rộng tuyến tính sang repo lớn.

## Chi phí mỗi tác vụ thành công và ba kịch bản

Một tác vụ là quét một kho mã và trả kết quả C1–C3. Đạt yêu cầu khi kết quả khớp đáp án về trạng thái, nhóm nhạy cảm và căn cứ theo bộ chấm. Mẫu đo phí có 5/5 lượt hoàn thành kỹ thuật. Chưa có đáp án độc lập cho 5 kho mã nên chỉ dùng 94/100 từ benchmark Hybrid V10 làm giả định tham chiếu. Nếu tỷ lệ đạt thực tế thấp hơn, chi phí cho mỗi kết quả đạt sẽ cao hơn.

- Chi phí mỗi kết quả đạt ước tính bằng 0,009129015 USD ÷ 0,94 ≈ 0,00971 USD theo [cách tính trong mẫu](https://github.com/ddkhoa2605/K5-Day15-L3B-MKTT/blob/main/cost/cost-estimate.md).
- Lấy ba mức 200, 1.000, 3.000 người của mẫu để minh họa. Giả định mỗi người quét 10 lần/tháng. Phí AI tháng bằng số lượt quét × 0,009129015 USD. Tính trên mọi lượt, tránh tính hai lần phí của lượt chưa đạt.
- Số kết quả đạt dự kiến bằng số lượt × 0,94. Mỗi kết quả đạt giả định tiết kiệm ròng 5 phút tìm mã và tra luật sau khi xem lại báo cáo. Lượt chưa đạt giả định không tiết kiệm thời gian. Chưa đo được phần thời gian có thể mất thêm do sửa lỗi.
- Với 1.000 người, phí AI khoảng 0,0913 USD/người/tháng và tác động giả định 47 phút/người/tháng. Kiểm chứng bằng cách đo thời gian làm cùng nhiệm vụ có và không có LexFlow, gồm cả thời gian kiểm tra và chỉnh sửa, ở cùng mức chất lượng.
