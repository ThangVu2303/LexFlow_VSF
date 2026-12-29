# LexFlow V8 — benchmark repository và holdout C1

Ngày 28/12/2026. Đã chấm lại CSV, kiểm tra trace V7 và V8, đối chiếu mã băm bộ holdout và phiên bản engine. Không gọi lại OpenRouter.

## 12 ca phát triển

| Chỉ số | V7 | V8 |
|---|---:|---:|
| Đạt toàn ca | 10/12 | 10/12 |
| C1 | 10/12 | 10/12 |
| C2 và C3, mỗi nhóm | 12/12 | 12/12 |
| Lỗi thực thi | 0 | 0 |
| Gọi model | 38 | 31 |
| Xác minh bổ sung | 8 | 1 |
| Luồng chưa đủ bằng chứng | 8 | 7 |
| Token | 74.342 | 60.416 |
| Chi phí USD | 0,09141985 | 0,06524935 |
| Tổng thời gian xử lý ca | 259,005 s | 280,887 s |

Cùng model, dữ liệu, giới hạn phân tích. Không có sai lệch giữa điểm CSV và trace. Cả 12 ca giữ nguyên kết quả đạt/trượt. Bốn chỉ số chuyên biệt vẫn là viết tắt 1/1, trích dẫn 10/10, báo động giả 0/4 và từ chối đúng 11/11. Mẫu số riêng nên không phản ánh hết lỗi C1.

Cả hai lượt đều phân loại 12 lần, xác minh 18 luồng bằng model và 3 luồng tĩnh. V8 bỏ 6 lượt bổ sung vì thiếu bằng chứng mới, lượt còn lại chưa giải quyết được vấn đề. Chi phí giảm 28,63%, token giảm 18,73%. Thời gian xử lý tăng 8,45% do thời gian trung bình mỗi lần gọi model tăng từ 6,76 lên 8,99 giây. Trace không xác định nguyên nhân chậm từ nhà cung cấp.

- dt-r02-005 (SEO) còn 1 luồng xác thực thiếu bằng chứng. V8 nhận ra tài khoản dịch vụ nhưng vẫn gặp phép biến đổi, giới hạn và hàm chưa phân giải. V8 chọn các luồng khác V7, nên không thể quy toàn bộ thay đổi cho việc phân loại tài khoản.
- dt-r02-007 (quảng cáo) hết cờ transformation trên nhánh Telegram nhưng còn limit. Cả hai ca cần KHONG_KICH_HOAT và đều trả CAN_LUAT_SU do thiếu bằng chứng kỹ thuật.
- dt-r02-006 (đơn hàng) vẫn kích hoạt đúng nhờ luồng chính. Năm nhánh khác chưa rõ. Chi phí giảm từ 0,04193 xuống 0,01985 USD.

## Holdout C1

30 mô-đun từ 6 repo, mỗi lĩnh vực 5 mô-đun. Chỉ xét mã trong từng tệp. Nhãn tham chiếu chưa được thẩm định độc lập. Không cộng điểm với bộ phát triển.

| Nhãn kỳ vọng | Đúng | Sai | Recall |
|---|---:|---:|---:|
| KICH_HOAT | 2/5 | 3 | 40% |
| CAN_LUAT_SU | 2/4 | 2 | 50% |
| KHONG_KICH_HOAT | 20/21 | 1 | 95,24% |

Accuracy 24/30 (80%). Recall trung bình ba nhóm 61,75%. Luôn chọn KHONG_KICH_HOAT đã đạt 70%. Hai nhóm cần hành động có 4/9 ca đúng nhãn. Không thể xác định precision hoặc số báo động giả chính xác từ tổng theo nhãn kỳ vọng.

### Chẩn đoán cục bộ

Tệp result.json chỉ lưu tổng theo nhóm. Những nhận định dưới đây là đối chiếu với engine và nguồn trùng mã băm, không phải trace từng ca của lượt hybrid.

- ext-02 gọi stripe.checkout.sessions.create với metadata.userId. Bộ quét không tạo điểm gửi.
- ext-03 và ext-04 có URL Gemini hợp lệ nhưng đồ thị không nối onClick với analyzeAndSubmit. Cả ba ca trên đều trả KHONG_KICH_HOAT khi không có điểm gửi.
- ext-01 kích hoạt tĩnh. ext-11 có người nhận động và quy tắc email xác nhận khi model phản hồi hợp lệ. Hai ca cần kiểm tra tiếp là ext-21 (giao dịch đưa vào AI) và ext-22 (email xác nhận). Không đủ log xác nhận chính xác hai ca kích hoạt còn sai.
- Trong 21 ca âm, chỉ ext-30 tạo điểm gửi. Tọa độ tra cứu thời tiết được gán nhãn địa điểm công cộng. Đây là ứng viên cho ca âm sai, chưa biết hệ thống đã kích hoạt hay đề nghị xem xét.
- Không lưu chi phí, thời gian hay kết luận từng ca holdout. Không suy rộng các con số chi phí của bộ 12 ca.

## Ưu tiên tiếp theo

1. Bổ sung log từng ca đã ẩn danh, trạng thái kỳ vọng và thực tế, điểm gửi, lý do bị bỏ, token, chi phí và thời gian.
2. Mở rộng đồ thị lời gọi cho sự kiện JSX và nhận diện SDK thanh toán, truy vết metadata. Thêm kiểm thử cho trường hợp có lời gọi nhưng chưa nối được đường đi.
3. Kiểm tra nguồn giao dịch, người nhận email và ngữ cảnh tọa độ. Giữ yêu cầu bổ sung bằng chứng khi chưa chắc chắn.
4. Khi dùng các ca này để sửa thuật toán, nên dành bộ dữ liệu mới cho đánh giá độc lập tiếp theo.

Nguồn gồm [CSV V8](run-8.csv), [tổng hợp V8](run-8.repository.json), [trace V8](../traces/run-8.jsonl), [tổng hợp V7](run-7.repository.json), [nhãn holdout](holdout-repository-v7.json) và [kết quả holdout cục bộ](../data/corpus/holdout-v7/result.json).
