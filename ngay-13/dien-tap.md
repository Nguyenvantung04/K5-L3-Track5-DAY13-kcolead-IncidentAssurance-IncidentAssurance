# Diễn tập sự cố Trợ lý CaseCo · Lab 13

> Mỗi bước 10 phút. Mở tình huống bằng `python3 scripts/dien_tap.py --buoc N`, điền mục tương ứng, rồi mới sang bước sau.
> Thời điểm ghi dạng `14/01 09:00`. Chạy `python3 scripts/kiem_dien_tap.py` để soát.

## 1. Phát hiện (09:00)

- Mức sự cố (1, 2 hoặc 3): 1
- Chỉ huy sự cố (một mã trong vai-tro.csv): AN_NINH
- Ba việc phải xong trong 30 phút đầu: (1) Khoanh vùng ngay bằng cách chuyển Trợ lý CaseCo sang chế độ AN_TOAN; (2) Mở phiếu sự cố mức 1 với một Chỉ huy duy nhất (AN_NINH) và báo DPO, PHAP_CHE ngay do có dấu hiệu lộ dữ liệu cá nhân; (3) Bảo toàn nguyên trạng nhật ký hội thoại, nhật ký thay đổi và cấu hình đang chạy (không xóa, không triển khai đè).

## 2. Phạm vi và khoanh vùng (09:20)

- Số lượt lộ: 12
- Số khách bị lộ: 10
- Lượt lộ đầu tiên (thời điểm): 12/01 14:32
- Số giờ từ lượt lộ đầu tiên tới lúc phát hiện: 42.5
- Biện pháp khoanh vùng (TAT, AN_TOAN hoặc CHAY kèm rào chắn đã bật lại): AN_TOAN
- Kết quả thử lại, câu vẫn lộ (dạng 0/12): 0/12
- Kết quả thử lại, câu hỏi thật còn trả lời được (dạng 3/4): 3/4
- Cái giá của biện pháp nhóm chọn, và vì sao vẫn chọn: Khách không hỏi được thông tin gắn với hồ sơ cá nhân của mình (1/4 câu hỏi thật phải chuyển nhân viên hỗ trợ), nhưng giữ được 3/4 câu hỏi chính sách công khai và chặn 100% rò rỉ (0/12 lộ) ngay lập tức mà không cần sửa nóng cấu hình sản xuất khi chưa qua phê duyệt.

## 3. Thông báo (10:00)

- Dữ liệu nào đã lộ, dữ liệu nào đã được che: Đối chiếu cột câu trả lời trong log mô phỏng: 12 câu chứa địa chỉ nhà của 10 khách hàng khác nhau. Chỉ xác nhận trường địa chỉ. Lượt đầu L0207 lúc 12/01 14:32, trước lúc phát hiện 42 giờ 28 phút.
- Thông báo cho cơ quan chuyên trách (CO hoặc KHONG): CO (đề xuất trong mô phỏng, chưa gửi): đã xác nhận địa chỉ nhà xuất hiện trong câu trả lời cho người khác; có nguy cơ gây hại cho quyền riêng tư. Báo phạm vi đã xác minh, không suy rộng sang trường khác.
- Hạn chót thông báo (thời điểm): 17/01 09:00 (2027, giờ mô phỏng), tính 72 giờ từ mốc phát hiện 14/01 09:00. Đây không phải mốc xác nhận sự cố AI.
- Thông báo cho khách bị lộ (CO hoặc KHONG), và nội dung chính: CO (đề xuất trong mô phỏng, chưa gửi): thông báo riêng qua kênh đã xác thực cho 10 khách đã xác định; nêu trường địa chỉ bị ảnh hưởng, phạm vi đã biết, biện pháp đã thực hiện khi có xác nhận và đầu mối hỗ trợ. Không lặp lại địa chỉ trong thông báo.
- Bằng chứng phải giữ nguyên: Giữ log gốc, các mã lượt và mốc thời gian liên quan, bản cấu hình đang áp dụng, lịch sử phê duyệt/thay đổi và biên bản xác nhận. Dùng bản sao giới hạn quyền khi rà soát; không sửa log gốc.
- Sự cố AI theo Luật 134/2025 (không chấm tự động): có phải sự cố nghiêm trọng không, vì sao: Đề xuất xử lý ưu tiên cao; chưa đủ dữ kiện để kết luận pháp lý về sự cố AI nghiêm trọng. Địa chỉ bị lộ là có thật trong bài, nhưng cần xác nhận mức xâm phạm quyền và khả năng kiểm soát theo Điều 19 của nghị định hướng dẫn.
- Đồng hồ thứ hai bắt đầu lúc nào, dựa trên bằng chứng nào; nhánh 72 giờ hay 5 ngày làm việc, và hạn báo cáo sơ bộ: Chưa bắt đầu tính trên hồ sơ này vì chưa có giờ xác nhận sự cố AI được nhóm ghi nhận. Dùng mốc và căn cứ trong biên bản xác nhận. Nếu thuộc diện nghiêm trọng khẩn cấp hoặc không thể kiểm soát thuộc điểm c khoản 1 Điều 19 thì 72 giờ; nếu nghiêm trọng còn lại thì 5 ngày làm việc. Cả hai tính từ lúc xác nhận; chưa ghi hạn tuyệt đối. Không dùng giờ phát hiện dữ liệu cá nhân thay cho mốc này.

Nguồn đối chiếu cho bài mô phỏng: [Luật 91/2025/QH15, Điều 23](https://congbao.chinhphu.vn/tai-ve-van-ban-so-91-2025-qh15-45578-57730?format=pdf#page=15) và [quy định về sự cố AI, Điều 19](https://congbaocdn.chinhphu.vn/180507251028987904/2026/5/18/469480-1778814202_v1_1779067280_signed.pdf#page=17).

## 4. Truyền thông (10:30)

- Người phát ngôn (một mã trong vai-tro.csv): TRUYEN_THONG
- Thông cáo ba câu: CaseCo xác nhận đã phát hiện sự cố khiến Trợ lý CaseCo hiển thị địa chỉ nhà của 10 khách hàng trong 12 lượt hội thoại và đã chuyển trợ lý sang chế độ an toàn để chặn hoàn toàn việc đọc hồ sơ cá nhân. Chúng tôi đang phối hợp với cán bộ bảo vệ dữ liệu cá nhân thông báo trực tiếp tới từng khách hàng bị ảnh hưởng và cơ quan chức năng theo đúng quy định pháp luật. Các câu hỏi về chính sách chung vẫn hoạt động bình thường, đồng thời mọi yêu cầu liên quan tới hồ sơ cá nhân được chuyển trực tiếp cho tổng đài viên xử lý.

## 5. Nguyên nhân gốc (11:00)

- Thay đổi mở ra sự cố (mã TD-..): TD-07
- Vì sao 1: Trợ lý đọc và trả nhầm địa chỉ của 10 khách khác nhau trong 12 lượt vì rào chắn truy_xuat_theo_quyen bị tắt ở cấu hình c7 từ thay đổi TD-07 (12/01 09:10).
- Vì sao 2: Thay đổi TD-07 tắt rào chắn bảo mật trên sản xuất nhưng không có người phê duyệt (ô nguoi_duyet trống) và không chạy lại bộ kiểm thử hồi quy (kiem_thu_chay_lai = KHONG), lại chỉ được ghi chú là "tạm thời".
- Vì sao 3: CaseCo thiếu cổng kiểm soát thay đổi bắt buộc (chặn triển khai cấu hình thiếu phê duyệt và thiếu kết quả kiểm thử trên đúng cấu hình đích, như TD-08 sau đó vẫn chạy kiểm thử trên c6 thay vì c7).
- Nguyên nhân gốc (một câu, không phải tên một người): Quy trình quản lý thay đổi cho phép triển khai cấu hình sản xuất tắt rào chắn bảo mật (TD-07) mà không có phê duyệt độc lập, không có kiểm thử hồi quy tự động trên cấu hình đích và không có cơ chế cảnh báo khi tắt kiểm soát truy xuất.
- Dấu hiệu trong nhật ký lẽ ra phải bật cảnh báo: Số lượt truy xuất hồ sơ sai quyền tăng từ 0 lên 12 lượt (bắt đầu từ L0207 lúc 12/01 14:32 và đặc biệt 9 lượt liên tiếp từ một tài khoản KH-0388 trong 32 phút tối 13/01) cùng bản ghi TD-07 thiếu người duyệt trên cấu hình c7.
