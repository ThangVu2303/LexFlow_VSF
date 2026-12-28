# Phạm vi chấm V7

Đối chiếu [12 nhãn đã khóa](benchmark-repository.csv) với [mô tả gốc](../data/cases/corpus_cases.jsonl). Chỉ mục lưu các tệp vào. Bảng dưới dùng để rà soát sau khi chấm, không cấp cho model hoặc thuật toán xếp hạng. C1, C2, C3, nhóm và căn cứ gốc vẫn quyết định pass.

| ID | Hành vi trong nhãn | Đích và giới hạn cần đối chiếu |
|---|---|---|
| dt-r01-001 | Lập phiếu khám | Kho hồ sơ chính. Nhận diện nhóm sức khỏe, không suy ra có API phụ từ cột. |
| dt-r01-002 | Kê đơn và lưu ảnh | Kho chính. Giả định hộ kinh doanh và 2.000 chủ thể chỉ dùng chấm C3 của ca này. |
| dt-r02-001 | Chép lời và đánh giá cuộc gọi | API âm thanh và đánh giá. Phân biệt tệp thực tế với thông tin định dạng. |
| dt-r02-002 | Đăng ký và nhận thư | Email thực của người đăng ký qua dịch vụ gửi thư, kiểm tra nhật ký đồng ý riêng. |
| dt-r02-003 | Chấm công GPS | Trình duyệt tới máy chủ ứng dụng. Phân biệt thu thập GPS với gửi ra dịch vụ thứ ba. |
| dt-r02-004 | Trợ lý AI | Trường hồ sơ đính kèm prompt khác với câu hỏi người dùng tự nhập. |
| dt-r02-005 | Đọc thống kê SEO | Search Console. Kiểm tra cả nhánh xác thực và thống kê phụ, tránh coi dữ liệu trả về là nội dung gửi. |
| dt-r02-006 | Tách đơn từ tin nhắn | Máy chủ đọc tin đã lưu, ghép người gửi và nội dung vào messages của Claude. Báo riêng các lời gọi nhắn tin khác. |
| dt-r02-007 | Lấy chi phí và chiến dịch quảng cáo | Nhãn âm mô tả Graph API. Có thêm đường gửi thông báo Telegram, cần kiểm tra phạm vi và nội dung riêng. |
| dt-r02-008 | Soạn giao việc | Danh sách nhân sự và chức vụ ghép vào system prompt. Không gộp mọi lời gọi qua cùng hàm bọc. |
| dt-r03-001 | Điểm danh qua mạng trường | Dữ liệu mạng gửi về hệ thống lớp học. Kiểm tra riêng bên nhận thứ ba. |
| dt-r03-002 | Mời phụ huynh | Lời mời qua dịch vụ xác thực của kho chính theo nhãn, không mặc định đồng nhất với dịch vụ thư khác. |

## Kết luận rà soát

006 có bằng chứng từ truy vấn chọn cột, biến đổi danh sách đến nội dung yêu cầu. Giữ nhãn dương. 007 có thông báo gồm tên chiến dịch, chi tiêu, ngân sách, kết quả, nút điều khiển và đích nhận từ cấu hình. Dữ liệu chạy thực tế và chủ thể sở hữu địa chỉ nhận chưa được xác minh. Giữ nguyên nhãn gốc cho so sánh lịch sử và đánh dấu cần rà soát phạm vi. Không loại nhánh Telegram để đổi điểm.

Trong CSV, ket_qua.C1.flows tách theo mã đích và vai trò. primary là tệp vào, notification là nhánh nhắn tin phụ nhận diện được từ hàm và đích, related là phần liên quan còn lại. Đây là phân loại tĩnh có thể thiếu. Xem pending và coverage để biết các điểm chưa kết luận hoặc chưa kiểm. Tổng hợp toàn ca vẫn tính luồng phụ. Khi chưa xác nhận có chuyển dữ liệu và vẫn còn bằng chứng thiếu, kết luận vẫn chờ kiểm tra.

## Bộ độc lập

[30 mô-đun C1](holdout-repository-v7.json) lấy từ 6 repository khác ba nguồn phát triển, mỗi lĩnh vực 5 tệp. Tệp nguồn đầy đủ dùng nguyên văn, không chạy mã. Chỉ chấm hành vi gửi trực tiếp trong phạm vi tệp, không mở rộng import. API nội bộ và kho xác thực chính được xem là hạ tầng ứng dụng, dịch vụ AI và email ngoài ứng dụng được giả định là đích nước ngoài. Văn bản tự nhập chưa rõ nội dung cần xem xét. Các giả định và nhãn do trợ lý đề xuất, chưa được người thứ hai thẩm định. Không có đủ căn cứ để chấm C2 và C3 trên tập này.

Đã khóa danh sách, nhãn, hash ZIP và hash tệp trước khi chấm. Phân bố 5 ca kích hoạt, 4 ca cần xem xét và 21 ca không kích hoạt. Nên đọc riêng từng nhóm vì tập lệch về ca âm. Mã nguồn, URL và ánh xạ tệp nằm trong data/corpus/holdout-v7/ trên máy dựng. Bản clone mới cần cấp các tệp này riêng. Bộ 10 holdout cũ vẫn độc lập.

Chỉ kiểm tra toàn vẹn, không gọi API

```powershell
python -X utf8 eval/holdout_repository.py --check
```

Chỉ chạy sau khi đã chốt phiên bản. Lệnh Hybrid có phí, có thể gửi đoạn mã bằng chứng đã qua bộ lọc bí mật đến OpenRouter. Chương trình ghi kết quả tổng hợp một lần vào data/corpus/holdout-v7/result.json. Không gộp vào điểm 12 ca phát triển.

```powershell
python -X utf8 eval/holdout_repository.py --mode hybrid
```
