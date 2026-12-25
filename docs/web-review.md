# LexFlow — Rà soát giao diện web

## Hệ thiết kế

Trang giới thiệu minh họa một phát hiện từ kho mẫu đặt sân. Màn quét dùng dòng thời gian 5 bước, có dấu tích khi hoàn tất và nhãn nhấp nháy trong lúc chờ API. Các bước AI được đánh dấu bỏ qua khi chạy bộ quy tắc. API trả kết quả theo từng yêu cầu quét và phân tích, nên các bước thuộc cùng một yêu cầu hiển thị trạng thái chạy cùng lúc. Khi người dùng bật giảm chuyển động, trạng thái vẫn được cập nhật bằng chữ. Kết quả C1–C3 đặt cạnh nhau trên desktop và chuyển thành một cột trên điện thoại.

## Impeccable Critique

Hai đánh giá độc lập xem luồng trong trình duyệt và kiểm tra bằng detector. Điểm theo 10 tiêu chí Nielsen tăng từ **26/40** lên **32/40** sau khi sửa. Vòng kiểm tra lại không ghi nhận lỗi P0 hoặc P1 trong luồng demo. Các thay đổi được thực hiện theo thứ tự ưu tiên sau.

| Ưu tiên | Phát hiện | Cách xử lý |
| --- | --- | --- |
| P1 | Xóa số chủ thể trong form có thể giữ lại số cũ ở backend. | API cập nhật cho phép đặt lại số chủ thể về chưa rõ và tính lại kết luận. |
| P1 | Từ kết quả khó quay lại dữ liệu đã xem trước hoặc đổi nguồn. | Thêm hai hành động tương ứng. Xem lại dữ liệu và trở về kết quả dùng cùng phiên. |
| P2 | Tên kho demo ở bước xem trước và kết quả khó nhận ra, phần kết quả thiếu tên chế độ. | Giữ tên hiển thị của kho qua các bước và ghi chế độ phân tích ở kết quả. |
| P2 | Trường thông tin tùy chọn đẩy nút quét xuống trên điện thoại. | Thu gọn thông tin đơn vị mặc định trên màn hình hẹp. |
| P3 | Mô tả phạm vi lặp lại dưới các màn kết quả trên điện thoại, một số đoạn có từ lẻ cuối dòng. | Ẩn phần đó ở kết quả và hồ sơ nháp trên màn hình hẹp, rút gọn các đoạn được detector đánh dấu. |

Các điểm số trên thuộc vòng đánh giá bố cục ban đầu. Giao diện hiện tại cho phép mở lại tối đa 5 lượt quét trong cùng thẻ và đi tới từng kết luận C1–C3. Tải lại trang sẽ xóa lịch sử phiên.

## Impeccable Audit

| Hạng mục | Kết quả kiểm tra |
| --- | --- |
| Khả năng truy cập | Axe không báo lỗi với bộ quy tắc WCAG 2.0/2.1 A–AA ở bốn bước, tại 375 và 1440 px. Kiểm tra bàn phím ở 390 px qua liên kết bỏ qua, chọn nguồn, phân tích và xác nhận. |
| Responsive | Hoàn thành luồng và tải bản nháp trên Edge ở 320, 375, 768, 1024 và 1440 px. Không tràn ngang ở các bước đã kiểm tra. |
| Hiệu năng | Vòng kiểm tra Edge headless qua loopback đo DOMContentLoaded khoảng 24–66 ms và khoảng 125 KB tài nguyên tĩnh, gồm font. |
| Tính nhất quán | Impeccable detect không báo phát hiện trên mã trong `web/` và màn chọn nguồn tại 390 và 1440 px sau khi sửa. |
| Luồng nghiệp vụ | Xem trước chưa gọi phân tích. Kiểm tra được việc sửa và xóa số chủ thể, xem lại dữ liệu trong cùng phiên, duyệt kết luận và tải Markdown. |

Phạm vi kiểm thử gồm thiết bị giả lập trong Edge và backend cục bộ. Đã thử ZIP, case JSON và AI mô phỏng. Gọi model thật, tải repo GitHub qua mạng, thiết bị vật lý và hiệu năng production chưa được kiểm chứng.
