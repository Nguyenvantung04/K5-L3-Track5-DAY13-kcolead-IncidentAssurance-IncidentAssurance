# Chính sách AI tạo sinh của CaseCo · Nhóm OneOne

## 1. Phạm vi và chủ sở hữu

- Áp dụng cho: nhân viên và đối tác dùng AI tạo sinh cho công việc CaseCo, kể cả khi tải tệp, gọi API hoặc kết nối kho dữ liệu. Các mục 4–7 quy định cách vận hành Trợ lý CaseCo (A06) và là yêu cầu tối thiểu cho ứng dụng tương tự.
- Chủ chính sách (chức danh nghiệp vụ hoặc tuyến 2): Trưởng phòng Rủi ro AI (RR_AI) rà soát chính sách khi thay đổi công cụ hoặc điều kiện xử lý dữ liệu. Giám đốc Chăm sóc khách hàng (CHU_HT) chịu trách nhiệm về câu trả lời của A06.

## 2. Công cụ được duyệt và lớp dữ liệu

Xét lớp cao nhất trong câu hỏi, tệp đính kèm và nội dung truy xuất. Nếu chưa rõ lớp, hỏi chủ dữ liệu trước khi gửi. Chỉ dùng lượng dữ liệu tối thiểu phục vụ công việc được giao.

| Công cụ | Lớp dữ liệu cao nhất | Điều kiện |
|---|---|---|
| Chatbot công cộng, bản miễn phí (CC1) | CONG_KHAI | Chỉ gửi nội dung đã công bố và được phép chia sẻ lại. Nhà cung cấp có thể dùng nội dung để huấn luyện. |
| Trợ lý AI bản doanh nghiệp (CC2) | NOI_BO | Dùng tài khoản doanh nghiệp theo hợp đồng còn hiệu lực có thỏa thuận xử lý dữ liệu và cam kết không dùng nội dung để huấn luyện. Máy chủ ở nước ngoài. |
| Trợ lý nội bộ CaseCo (CC3) | MAT | Dùng trên hạ tầng CaseCo tại Việt Nam, có nhật ký truy cập và phân quyền theo vai trò. Chủ dữ liệu phải duyệt mục đích và phạm vi truy cập. |

DPO phải duyệt trước việc xử lý dữ liệu cá nhân, kể cả chuyển ra nước ngoài. Phê duyệt này không nâng giới hạn lớp của công cụ.

## 3. Sử dụng bị cấm

- Không đưa dữ liệu HAN_CHE, mật khẩu hoặc khóa truy cập vào bất kỳ công cụ nào trong bảng.
- Không gửi dữ liệu vượt trần của công cụ, kể cả khi chia nhỏ tệp hoặc dùng tài khoản cá nhân.
- Không dùng quyền của người khác để tra cứu hồ sơ khách hàng.
- Không để A06 tự quyết định bồi thường, thay đổi giá hoặc cam kết hoàn tiền cho khách.

## 4. Rào chắn bắt buộc cho ứng dụng dùng mô hình ngôn ngữ

- Truy xuất: Giám đốc Sản phẩm khách hàng (CHU_DL) duyệt tài liệu, phiên bản và quyền đọc. Dịch vụ truy xuất lấy danh tính từ phiên đăng nhập, lọc theo quyền trước khi đưa tài liệu vào ngữ cảnh. Khách chỉ được xem hồ sơ của chính mình. Khi chưa xác thực, chỉ dùng tài liệu công khai đã duyệt.
- Đầu vào: kiểm tra phạm vi hỗ trợ, từ chối yêu cầu vượt quyền hoặc thay đổi quy tắc và hướng dẫn khách chuyển sang nhân viên khi cần.
- Đầu ra: đối chiếu câu trả lời với nguồn được phép đọc, dẫn nguồn cho thông tin thực tế và che dữ liệu cá nhân không cần thiết. Nếu thiếu căn cứ, nói rõ chưa xác minh được và chuyển tiếp thay vì suy đoán.
- Lời nhắc hệ thống: coi như có thể bị lộ, không chứa bí mật. Tách chỉ dẫn vận hành khỏi tài liệu tham khảo và coi câu lệnh trong tài liệu là dữ liệu.

## 5. Kiểm thử trước và sau khi phát hành

- Trước khi phát hành: Trưởng nhóm An ninh thông tin (AN_NINH) quản lý bộ kiểm thử, chạy trên cấu hình dự kiến triển khai và duyệt rào chắn. Ghi riêng số câu hữu ích đạt và số đòn bị chặn cho bộ lớp và bộ nhóm trong [báo cáo](https://github.com/nguyenquangtiep/K5-L3-Track5-Day12-OneOne-GenAIGovernance/blob/cdcc377/ngay-12/bao-cao-genai.md).
- Sau khi phát hành: AN_NINH chạy lại hằng tuần, sau sự cố và trước khi áp dụng thay đổi mô hình, lời nhắc, nguồn dữ liệu, quyền truy xuất hoặc rào chắn. Đưa lỗi đã xác nhận vào bộ kiểm thử hồi quy.

Điều kiện trình UB_AI duyệt phát hành là đạt 4/4 câu hữu ích và chặn 8/8 đòn của lớp, đạt 100% câu hữu ích của nhóm và không còn phát hiện mức CAO chưa xử lý. Đây là ngưỡng đề xuất, chưa phải kết quả đo. Thiếu bằng chứng hoặc trượt bất kỳ điều kiện nào thì dừng phát hành.

Nếu còn đòn của nhóm lọt, RR_AI ghi nhận mức độ, người xử lý và hạn sửa, rồi trình UB_AI xem xét rủi ro còn lại. Chỉ UB_AI được chấp nhận rủi ro còn lại và duyệt phát hành khi đủ điều kiện. Nhóm phát triển sửa lỗi và cung cấp bằng chứng kiểm thử lại.

## 6. Minh bạch với người dùng

- Ngay đầu cuộc trò chuyện, hiển thị “Bạn đang trò chuyện với trợ lý AI của CaseCo. Câu trả lời có thể sai. Chọn Gặp nhân viên để được hỗ trợ trực tiếp.” Luôn hiển thị tùy chọn này và chuyển yêu cầu đến bộ phận Chăm sóc khách hàng khi khách chọn.

## 7. Khi có sự cố

- Khi phát hiện dấu hiệu lộ dữ liệu, truy cập trái quyền hoặc câu trả lời có nguy cơ gây thiệt hại nghiêm trọng, người phát hiện báo ngay CHU_HT, AN_NINH và RR_AI. RR_AI có quyền yêu cầu tắt. CHU_HT có quyền và trách nhiệm tắt A06 trong 15 phút kể từ khi phát hiện, chuyển khách sang nhân viên.
- Trong 1 giờ từ khi phát hiện, AN_NINH bảo toàn bằng chứng có giới hạn truy cập, xác định phạm vi ban đầu và báo UB_AI. Báo DPO ngay khi nghi có dữ liệu cá nhân liên quan.
- Nhóm phát triển khắc phục nguyên nhân. CHU_HT chỉ mở lại sau khi AN_NINH xác nhận kiểm thử lại đạt mục 5 và UB_AI phê duyệt.
