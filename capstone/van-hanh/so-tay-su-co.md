# Sổ tay sự cố dữ liệu và AI của CaseCo · bản nhóm kcolead

> Capstone Ngày 13 (bản v1 — đã cập nhật sau diễn tập Lab 13). Một trang. Chạy `python3 scripts/kiem_bao_dam.py`.

## 1. Mức sự cố

| Mức | Khi nào | Ai phải biết ngay | Thời hạn khoanh vùng |
|---|---|---|---|
| 1 | Lộ dữ liệu cá nhân của khách; thiệt hại tiền hoặc an toàn; sự cố đã lan ra công chúng | Chỉ huy sự cố (`AN_NINH`), `DPO`, `PHAP_CHE`, `CHU_HT`, `RR_AI`, `BAN_GD` | Trong vòng 30 phút (15 phút với Trợ lý CaseCo A06) |
| 2 | Hệ thống AI vượt ngưỡng dừng; sai lặp lại với nhiều khách; suýt gây mất tiền | `CHU_HT`, `RR_AI` (báo `DPO` ngay nếu chạm dữ liệu cá nhân) | Trong ngày làm việc |
| 3 | Lỗi đơn lẻ, không liên quan dữ liệu cá nhân, đã có hướng xử lý | `CHU_HT` | Trong tuần (7 ngày) |

## 2. Vai trò

- Chỉ huy sự cố (chức danh, và người thay khi vắng): Trưởng nhóm An ninh thông tin (`AN_NINH`); người thay thế khi vắng là Chủ hệ thống (`CHU_HT`, Giám đốc Chăm sóc khách hàng) hoặc Trưởng phòng Rủi ro AI (`RR_AI`).
- DPO: Cán bộ bảo vệ dữ liệu cá nhân (`DPO`) — đánh giá nghĩa vụ thông báo, xác nhận phạm vi dữ liệu cá nhân, soạn thông báo hạn 72 giờ.
- Kỹ thuật: Nhóm phát triển trợ lý (`NHOM_PT`) cùng `AN_NINH` — đọc nhật ký, đo phạm vi, thử nghiệm và thực thi biện pháp khoanh vùng theo lệnh của Chỉ huy sự cố (không tự chỉ huy, không tự đóng sự cố).
- Pháp chế: Trưởng phòng Pháp chế (`PHAP_CHE`) — rà soát nghĩa vụ pháp lý, hợp đồng với nhà cung cấp (`NCC`), kiểm duyệt mọi thông báo gửi ra ngoài.
- Truyền thông: Trưởng phòng Truyền thông (`TRUYEN_THONG`) — người phát ngôn duy nhất với báo chí và mạng xã hội sau khi `PHAP_CHE` và `BAN_GD` duyệt.

## 3. Ba mươi phút đầu

- **Khoanh vùng ngay:** `CHU_HT` hoặc `AN_NINH` chuyển hệ thống sang chế độ an toàn (`AN_TOAN`, giữ được câu hỏi công khai 3/4 và chặn 0/12 lộ) hoặc tắt (`TAT`) để chặn thiệt hại lan thêm; không sửa nóng cấu hình `CHAY` khi chưa qua cổng phê duyệt và không tranh luận lỗi tại ai.
- **Mở phiếu sự cố với một Chỉ huy duy nhất:** Xác nhận mức sự cố, gán một Chỉ huy sự cố (`AN_NINH` hoặc `CHU_HT` thay thế) và bắt đầu ghi mốc thời gian phát hiện.
- **Báo DPO và Pháp chế ngay:** Nếu có bất kỳ dấu hiệu lộ hoặc dùng sai dữ liệu cá nhân, báo `DPO` và `PHAP_CHE` ngay lập tức để kích hoạt đồng hồ 72 giờ.
- **Bảo toàn nhật ký & đếm bằng nhật ký:** `AN_NINH` sao lưu nguyên trạng nhật ký hội thoại, nhật ký thay đổi và cấu hình hiện hành (cấm xóa, sửa hoặc triển khai đè); dùng script đếm phạm vi từ nhật ký thực tế (`12` lượt, `10` khách trong diễn tập), tuyệt đối không tin lời kể “chỉ một trường hợp”.

## 4. Thông báo

- Cơ quan chuyên trách (khi nào phải báo, hạn, ai gửi): Khi phát hiện vi phạm dữ liệu cá nhân có thể gây tổn hại (Luật 91/2025/QH15 Điều 23, NĐ 356/2025/NĐ-CP), `DPO` lập hồ sơ (Mẫu 08) và `PHAP_CHE` rà soát để gửi cơ quan chuyên trách (A05/Bộ Công an) **chậm nhất 72 giờ kể từ thời điểm phát hiện** (gửi theo phạm vi đã xác minh, bổ sung sau). Tách riêng đồng hồ sự cố AI theo Luật 134/2025 Điều 19 (72 giờ hoặc 5 ngày làm việc) chỉ tính từ **thời điểm có biên bản xác nhận sự cố AI**.
- Khách bị ảnh hưởng: `DPO` phối hợp `CHU_HT` và `TRUYEN_THONG` thông báo trực tiếp qua kênh đã xác thực cho từng khách bị ảnh hưởng về loại dữ liệu lộ, phạm vi đã biết và đầu mối hỗ trợ; **không lặp lại dữ liệu cá nhân bị lộ** trong nội dung thông báo.
- Nhà cung cấp và đối tác: `PHAP_CHE` và `CHU_HT` yêu cầu `NCC` (như NovaLM) hỗ trợ điều tra và cung cấp nhật ký theo SLA hợp đồng (tối đa 4 giờ); không đổ lỗi ra công chúng khi chưa có bằng chứng.

## 5. Bằng chứng

- Giữ gì, ai giữ, bao lâu: `AN_NINH` giữ bản sao niêm phong (kèm chuỗi băm/Merkle) của nhật ký hội thoại, nhật ký thay đổi cấu hình, kết quả thử lại khoanh vùng, biên bản thông báo và quyết định phê duyệt khôi phục trong **tối thiểu 5 năm** kể từ ngày khắc phục xong; không xóa nếu có lệnh giữ pháp lý.

## 6. Sau sự cố

- Họp rút kinh nghiệm (khi nào, ai chủ trì), và điều kiện cho hệ thống chạy lại: `RR_AI` và `UB_AI` chủ trì họp rút kinh nghiệm trong vòng **48 giờ** sau khi khoanh vùng (hoặc theo lịch họp bất thường của `UB_AI`) để tìm nguyên nhân gốc (5 Whys, kiểm tra thay đổi thiếu duyệt như `TD-07`) và lập bảng hành động có chủ, hạn, bằng chứng. Chỉ cho hệ thống chạy lại khi `NHOM_PT` khắc phục xong, chạy lại bộ kiểm thử hồi quy đạt 100% **trên đúng cấu hình sản xuất đích** (không thử trên cấu hình cũ như `TD-08`), `AN_NINH` xác nhận hết lộ (`0/12`) và `UB_AI` (cùng `CHU_HT`, `DPO`) ký duyệt mở lại.
