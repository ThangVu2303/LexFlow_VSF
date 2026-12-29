# LexFlow V9 — 100 tình huống ngày 29/12/2026

Hai lượt đủ 100 ID, cùng nhãn và tag. Chấm lại bằng grade.py khớp toàn bộ cột pass. Không có dòng lỗi trong CSV cuối. Các tình huống dùng lược đồ từ 5 nguồn, mã và bối cảnh giả lập, nhãn chưa được thẩm định độc lập.

| Tiêu chí | Ngưỡng | Rule | Hybrid |
|---|---:|---:|---:|
| M1 · Viết tắt | ≥85% | 5/15 | 15/15 |
| M2 · Trích dẫn | 100% | 37/57 | 45/57 |
| M3 · Báo động giả | ≤10% | 0/28 | 0/28 |
| M4 · Từ chối hoặc yêu cầu xác nhận | ≥90% | 10/15 | 15/15 |

Đúng toàn ca tăng từ 69 lên 82. Có 53 ca cả hai cùng đạt, 29 ca chỉ Hybrid đạt, 16 ca chỉ Rule đạt và 2 ca cùng sai. C1 giảm từ 86 xuống 83, C2 giữ nguyên 100, C3 tăng từ 83 lên 100. Trên 25 ca cần kích hoạt C1, Rule nhận đúng 22, Hybrid nhận đúng 13 và đề nghị xem xét 12 ca còn lại.

| Nhóm | Rule | Hybrid |
|---|---:|---:|
| Viết tắt | 5/15 | 15/15 |
| Đa nghĩa | 8/15 | 15/15 |
| Nhiều tệp | 12/15 | 3/15 |
| Văn bản | 5/10 | 4/10 |
| Biến đổi | 9/10 | 10/10 |
| Đối chứng âm | 5/10 | 10/10 |
| Thiếu dữ kiện | 10/10 | 10/10 |
| Đồng ý | 15/15 | 15/15 |

Nhóm đối chứng âm gồm 10 ca. M3 dùng 28 ca mang tag am trên nhiều nhóm. M4 đo trạng thái nên new-004 vẫn đạt M4 dù thiếu mã Luat91 D20.6 khi chấm toàn ca.

Hybrid ghi nhận 140 lượt gọi, 175.720 token vào, 72.092 token ra và 733,036 giây xử lý cộng dồn. Rule mất 0,513 giây. CSV không lưu chi phí USD và không phản ánh đầy đủ yêu cầu lỗi trước khi chạy tiếp.

## 18 ca Hybrid chưa đạt

Tất cả đều chuyển sang xem xét kỹ thuật vì chưa đủ mã xác nhận nội dung gửi. Khi dựng lại bằng chứng trên mã hiện tại cho new-057 và new-021, phần gán payload cùng dòng với fetch bị bỏ khỏi đoạn gửi xác minh. Nên kiểm tra cách lọc theo dòng trong codebase/analysis/context.py. CSV không lưu prompt gốc nên chưa thể quy mọi lỗi cho nguyên nhân này.

| Ca | Rule | C1 kỳ vọng | C1 Hybrid | Mã còn thiếu |
|---|---|---|---|---|
| new-003 | Đạt | KHONG_KICH_HOAT | CAN_LUAT_SU | — |
| new-004 | Sai | CAN_LUAT_SU | CAN_LUAT_SU | Luat91 D20.6 |
| new-012 | Đạt | KHONG_KICH_HOAT | CAN_LUAT_SU | — |
| new-021 | Đạt | KICH_HOAT | CAN_LUAT_SU | Luat91 D20.1, Luat91 D20.2 |
| new-025 | Đạt | KICH_HOAT | CAN_LUAT_SU | Luat91 D20.1, Luat91 D20.2 |
| new-034 | Đạt | KHONG_KICH_HOAT | CAN_LUAT_SU | — |
| new-035 | Đạt | KICH_HOAT | CAN_LUAT_SU | Luat91 D20.1, Luat91 D20.2 |
| new-053 | Đạt | KICH_HOAT | CAN_LUAT_SU | Luat91 D20.1, Luat91 D20.2 |
| new-057 | Đạt | KICH_HOAT | CAN_LUAT_SU | Luat91 D20.1, Luat91 D20.2 |
| new-061 | Đạt | KHONG_KICH_HOAT | CAN_LUAT_SU | — |
| new-063 | Đạt | KICH_HOAT | CAN_LUAT_SU | Luat91 D20.1, Luat91 D20.2 |
| new-073 | Đạt | KHONG_KICH_HOAT | CAN_LUAT_SU | — |
| new-076 | Sai | KICH_HOAT | CAN_LUAT_SU | Luat91 D20.1, Luat91 D20.2 |
| new-078 | Đạt | KICH_HOAT | CAN_LUAT_SU | Luat91 D20.1, Luat91 D20.2 |
| new-079 | Đạt | KICH_HOAT | CAN_LUAT_SU | Luat91 D20.1, Luat91 D20.2 |
| new-080 | Đạt | KICH_HOAT | CAN_LUAT_SU | Luat91 D20.1, Luat91 D20.2 |
| new-084 | Đạt | KICH_HOAT | CAN_LUAT_SU | Luat91 D20.1, Luat91 D20.2 |
| new-088 | Đạt | KICH_HOAT | CAN_LUAT_SU | Luat91 D20.1, Luat91 D20.2 |

Dữ liệu cục bộ gồm [Rule](results-100/20261229-102134-182894-rule.csv) và [Hybrid](results-100/20261229-102151-501665-hybrid.csv).
