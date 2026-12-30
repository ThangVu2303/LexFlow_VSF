# LexFlow · Kịch bản trình bày trong khoảng 11 phút

## 1. Giới thiệu · 55 giây

Với sự phát triển của AI và Vibe Coding, ngày nay một cá nhân cũng có thể xây dựng và đưa một ứng dụng vào sử dụng trong thời gian rất ngắn.

Trước khi phát hành sản phẩm, chúng ta thường quan tâm đến việc ứng dụng có chạy đúng chức năng hay không, có tồn tại lỗi bảo mật hay không. Nhưng còn một câu hỏi khác thường bị bỏ ngỏ.

Ứng dụng của chúng ta đã đáp ứng các quy định pháp luật về bảo vệ dữ liệu cá nhân hay chưa?

Đặc biệt, đối với freelancer, agency và startup không có đội ngũ pháp chế chuyên trách, việc tự đọc luật và đối chiếu với hàng nghìn dòng mã nguồn là một thách thức.

Đó là bài toán mà LexFlow hướng tới giải quyết.

## 2. Người dùng · 40 giây

Khảo sát của nhóm có 31 phản hồi. Chúng tôi chỉ xét 27 người đã tham gia xây ứng dụng có người dùng tại Việt Nam trong 12 tháng qua. Có 11 người chưa nghe Luật 91, 2 người mới nghe tên và 11 người biết sơ qua. Đây là mẫu tự khai, chưa đại diện toàn bộ thị trường. Người trực tiếp sử dụng công cụ là người đọc mã và chịu trách nhiệm giải thích cho khách hàng.

## 3. Vì sao chọn bài toán này · 40 giây

Câu 13 cho phép chọn nhiều đáp án, nên 24 và 16 có thể trùng nhau. Ở câu 11, một người bỏ trống, hai người chưa từng hỏi chatbot. Trong 24 người từng hỏi, 11 không chắc, 4 từng phát hiện sai và 9 thấy hữu ích. Đây là trải nghiệm người dùng, không phải tỷ lệ chatbot trả lời sai. Công cụ quét kỹ thuật đơn thuần khó giải thích nghĩa vụ, còn chatbot tư vấn chung khó chỉ tới đúng dòng mã. LexFlow nối hai việc này với nhau.

## 4. Giải pháp · 50 giây

LexFlow thực hiện năm bước. Đầu tiên, hệ thống đọc mã và lần theo dữ liệu từ nơi thu thập đến nơi gửi. Tiếp theo, ở chế độ Hybrid, bạn xem trước nội dung có thể gửi cho AI. AI hỗ trợ phân loại và xác minh các luồng khó. Chế độ chỉ quy tắc bỏ qua việc gọi AI. Bước ba, bộ quy tắc đối chiếu bằng chứng với ba nhóm nghĩa vụ C1, C2 và C3. Bước bốn, LexFlow hỏi những điều mã nguồn không thể cho biết, chẳng hạn doanh nghiệp đã nộp hồ sơ chưa. Cuối cùng, hệ thống dùng câu trả lời để đánh giá lại, đề xuất cách khắc phục và cho phép tải báo cáo. Bước đánh giá lại không gọi thêm AI.

## 5. Demo live · 108 giây

Video Bookminton tự phát khi vào slide. LexFlow quét kho mã bằng Hybrid, hiển thị bằng chứng C1–C3, hỏi thêm thông tin và xuất báo cáo.

## 6. Đánh giá · Cách đo · 45 giây

Chúng tôi đặt bốn câu hỏi. LexFlow có nhận ra dữ liệu dù tên viết tắt? LexFlow có trích đúng và đủ điều khoản cho từng tình huống? Công cụ có làm phiền người dùng bằng cảnh báo sai? Cuối cùng, LexFlow có phân biệt được khi nào cần người dùng xác nhận và khi nào cần ý kiến luật sư? Riêng báo động giả thì tỷ lệ càng thấp càng tốt.

## 7. Đánh giá · Cách cải thiện · 50 giây

Trong ứng dụng đặt lịch, Rule bỏ sót trường kq_xn nên kết luận vẫn còn miễn trừ. Khi có thêm mô tả về xét nghiệm máu, Hybrid nhận ra dữ liệu sức khỏe và đổi kết quả C3 theo đúng đáp án. Hai ví dụ tiếp theo cho thấy vai trò của việc truy vết mã. Trong cả hai, bước xác minh đã nối được email với lệnh gửi bằng phân tích tĩnh. Rule cũng đạt hai ca này. Đây là lý do cần phân biệt phần AI hỗ trợ với phần cải thiện do đọc mã tốt hơn.

## 8. Đánh giá · Rule và Hybrid · 45 giây

Chúng tôi chạy cùng 100 tình huống với cùng đáp án. Rule chỉ dùng quy tắc, Hybrid bổ sung AI để phân loại và xác minh khi cần. Trong 100 ca, 66 ca cả hai cùng đạt, 28 ca chỉ Hybrid đạt, 3 ca chỉ Rule đạt và 3 ca cả hai cùng trượt. Vì vậy mức tăng ròng là 25 ca. Điểm toàn ca yêu cầu khớp cả trạng thái, nhóm dữ liệu và căn cứ. Bốn tiêu chí có thể dùng chung tình huống nên không cộng các cột để tính điểm toàn ca. Ở M4, Hybrid xác định đúng 10 ca C3 cần người dùng xác nhận và 5 ca C1 cần luật sư. M2 tăng từ 37 lên 54 trên 57, còn ba ca chưa đủ căn cứ.

## 9. Đánh giá · Hạn chế · 60 giây

Hãy hình dung hai ứng dụng cùng gửi một danh sách tên đến cùng một dịch vụ ở nước ngoài. Một bên gửi tên sản phẩm, bên kia gửi tên khách hàng. Dòng lệnh gửi có thể giống hệt nhau. Để phân biệt, LexFlow phải lần ngược từ giá trị được gửi về đúng nơi tạo ra nó. Có hai giới hạn. Thứ nhất, mã đầy đủ nhưng giá trị đi qua nhiều bước đổi tên, sao chép hoặc ghi đè. Hệ thống có thể mất dấu giá trị ban đầu. Thứ hai, mã được quét chỉ nhận danh sách từ một dịch vụ khác. Nếu thiếu đoạn tạo danh sách thì ngay cả AI cũng không thể dựa vào chữ name để xác nhận đó là tên người. Trong ba ca trượt M2, Hybrid chuyển C1 sang cần luật sư, nên thiếu căn cứ mà đáp án yêu cầu. Muốn cải thiện, nhóm cần theo dõi giá trị qua từng phép biến đổi và chỉ rõ đoạn mã nguồn nào còn thiếu.

**Nếu được hỏi về bộ thử** · Ca 053 có đủ mã nhưng Hybrid mất dấu email qua bước sao chép. Ca 076 và 093 thiếu truy vấn tạo danh sách nên cần kiểm tra lại giả định của đáp án. Ví dụ tên khách hàng và tên sản phẩm minh họa tình huống tương tự, chưa được đo riêng.

## 10. Chi phí AI cho một tác vụ thành công · 50 giây

Một tác vụ là quét một kho mã và trả kết quả C1, C2, C3. Cả năm lượt đều chạy xong, trung bình hết 0,00913 USD tiền AI. Nhưng chạy xong chưa có nghĩa là kết quả đúng. Trên bộ kiểm thử có đáp án, Hybrid đạt 94 trên 100 tình huống. Nếu tỷ lệ này cũng đúng với dự án thực tế, chia phí trung bình cho 94% thì một kết quả đạt tốn khoảng 0,00971 USD, đã tính cả tiền AI cho các lượt chưa đạt. Đây là ước tính vì năm dự án chưa có đáp án độc lập. Hai dự án cùng khoảng 9.000 dòng như Bookminton và Prostore cũng chênh hơn 11 lần về phí do số lần gọi AI và lượng dữ liệu xử lý khác nhau.

## 11. Ba kịch bản và tác động · 50 giây

Giả sử mỗi người quét 10 lượt mỗi tháng. Ở kịch bản cơ sở, 1.000 người tạo ra 10.000 lượt quét, với tổng phí AI khoảng 91,29 USD. Nếu tỷ lệ đạt là 94%, dự kiến có 9.400 kết quả đạt. Người dùng cần tìm đúng dòng mã và căn cứ để kiểm tra. Nếu mỗi kết quả đạt giúp họ bớt 5 phút tìm kiếm sau khi đã tính thời gian xem lại báo cáo, cả nhóm có thể tiết kiệm khoảng 783 giờ mỗi tháng. Năm phút là giả định minh họa. Để kiểm chứng, cần đo thời gian hoàn thành cùng nhiệm vụ với và không có LexFlow, rồi đối chiếu chất lượng kết quả.

## 12. Kết luận · 35 giây

Trở lại câu hỏi lúc đầu, trước khi phát hành chúng ta cần kiểm tra gì về dữ liệu cá nhân? LexFlow giúp đội phát triển bắt đầu từ chính mã nguồn của mình, tìm điều khoản liên quan và biết cần hỏi thêm điều gì. Người phụ trách vẫn cần kiểm tra những luồng còn chưa rõ. Cảm ơn mọi người đã lắng nghe.
