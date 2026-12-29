# Khảo sát trước khi giới thiệu LexFlow

Mục tiêu là tìm hiểu cách nhóm phát triển rà soát dữ liệu cá nhân khi đưa ứng dụng vào sử dụng. Thời gian dự kiến 3 phút. Trả lời tự nguyện và ẩn danh. Vui lòng không gửi mã nguồn, thông tin khách hàng hay tên dự án. Kết quả sẽ được tổng hợp cho bài thuyết trình. Có thể bỏ qua câu không muốn trả lời.

## Nội dung có thể đưa vào Google Forms

1. Trong 6 tháng gần đây, bạn có tham gia phát triển hoặc bàn giao ứng dụng web cho người dùng thật không? Có / Không. Nếu không, kết thúc tại đây.
2. Vai trò chính ở lần phát hành gần nhất? Lập trình viên tự do / Nhân sự agency / Thành viên startup / Nhóm phát triển nội bộ / Khác.
3. Trong 30 ngày qua, bạn đã kiểm tra việc xử lý dữ liệu cá nhân trong mã nguồn bao nhiêu lần? Điền số, kể cả 0, hoặc chọn Không nhớ.
4. Trong lần phát hành gần nhất, ứng dụng có sử dụng API hoặc dịch vụ bên ngoài không? Có / Không / Không rõ.
5. Nếu có, bạn đã xác định được những trường dữ liệu cá nhân nào gửi tới từng dịch vụ chưa? Đã kiểm tra và xác định đầy đủ / Chỉ xác định một phần / Chưa kiểm tra / Đã kiểm tra và không có trường cá nhân nào được gửi / Không nhớ.
6. Trong lần phát hành đó, khi cần đối chiếu nghĩa vụ bảo vệ dữ liệu cá nhân, bạn gặp khó khăn gì nhất? Trả lời tự do, có thể ghi Không gặp khó khăn hoặc Chưa từng kiểm tra.
7. Bạn có tìm được cả vị trí trong mã nguồn và căn cứ pháp lý liên quan cho một luồng dữ liệu cụ thể không? Tìm được cả hai / Chỉ tìm được mã / Chỉ tìm được căn cứ / Không tìm được cả hai / Chưa thử / Không áp dụng.
8. Lần rà soát gần nhất bạn mất bao nhiêu phút? Điền số hoặc chọn Không nhớ / Chưa rà soát.
9. Bạn có đồng ý cho trích nguyên văn câu trả lời tự do sau khi loại thông tin nhận diện không? Có / Không.

## Quy ước trước khi thu thập

- Mục tiêu đề xuất là ít nhất 20 người đủ điều kiện ngoài nhóm. Ghi rõ kênh tuyển, thời gian và số người theo vai trò. Không coi mẫu thuận tiện là đại diện cả thị trường.
- Chỉ xét người trả lời Có ở câu 1. Báo cáo từng câu với mẫu số thật, bỏ riêng các câu trống. Với câu 5, chỉ xét người có dùng dịch vụ ngoài. Tách chưa kiểm tra khỏi kiểm tra chưa đủ và không nhớ.
- Chỉ báo cáo tỷ lệ tìm được cả hai ở câu 7 trong nhóm đã thử, công bố riêng số chưa thử. Với câu 3 và 8 báo cáo trung vị trong số câu trả lời có số, không thay không nhớ bằng 0.
- Trích câu 6 nếu câu 9 đồng ý. Không dùng lời tự soạn như trích dẫn người dùng.
- Để đo thời gian tiết kiệm, cho cùng người làm hai tác vụ tương đương, một thủ công và một với LexFlow, đảo thứ tự giữa người tham gia. Ghi thời gian, độ đúng, số lượt gọi và chi phí. Phân tích cả những ca không hoàn thành. Chưa có dữ liệu để khẳng định mức tiết kiệm.

## Nguồn độc lập để dùng trước khi có kết quả

- [IPS, tài liệu chính sách 2025, trang 3](https://ips.org.vn/uploads/%5BIPS%5D-20250506_PDP-Policy-Brief_revisedx-1.pdf#page=3) dẫn khảo sát NCA năm 2024 trên 4.935 tổ chức, đơn vị Việt Nam. 58,82% cho biết gặp nhiều vướng mắc về thủ tục, quy trình và pháp lý. Đây là bối cảnh Nghị định 13, không đo hiểu biết Luật 91.
- [Bridging the privacy gap, Journal of Systems and Software](https://doi.org/10.1016/j.jss.2026.113087) khảo sát 31 người làm phần mềm tại Brazil. Nghiên cứu báo cáo 53,6% gặp khó vì hướng dẫn pháp lý thiếu rõ ràng và 42,9% do thiếu đào tạo. Không quy đổi phần trăm từng câu thành số người trên toàn bộ 31 người.
- [LexFlow V8, holdout C1](../eval/report-run-8.md) có 30 mô-đun từ 6 kho mã, 9 ca có nhãn cần hành động, trong đó V8 nhận diện đúng 4. Nhãn chưa được thẩm định độc lập. Đây là phép đo kỹ thuật trên tập chọn trước, không đo tỷ lệ doanh nghiệp vi phạm.
