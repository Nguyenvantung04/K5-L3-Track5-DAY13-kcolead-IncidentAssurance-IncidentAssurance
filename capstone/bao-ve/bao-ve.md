# Bảo vệ capstone · nhóm kcolead

> Mục 1–3 nộp **trước 12:00 ngày học** (`python3 -m labkit --truoc-buoi`). Mục 4–5 nộp **trước 23:59** (`python3 -m labkit --capstone`).
> Hướng dẫn: `docs/handouts/32-bao-ve-capstone.md`.

## 1. Ba chỗ không khớp giữa các ngày, và cách đã sửa

| # | Chỗ không khớp (file và ngày) | Đã sửa thế nào, ở file nào |
|---:|---|---|
| 1 | Mục Quản trị AI (Ngày 7) trong `charter-v0.md` ghi danh mục có 10 hệ thống (6 chính thức + 4 shadow AI), trong khi mục Tuân thủ (Ngày 8) và Bộ máy (Ngày 9) dùng 7 hệ thống chính thức có thêm `A11` FaceCheck | Thống nhất sử dụng 7 hệ thống chính thức trong `capstone/khung-ai/danh-muc-ai.csv` và `capstone/khung-ai/xep-loai-rui-ro.csv`, tách nhóm shadow AI thành danh mục theo dõi riêng trong kế hoạch kiểm soát |
| 2 | Mục Chất lượng dữ liệu (Ngày 4) đặt SLA khoanh vùng sự cố mức 1 là 2 giờ, trong khi mục AI tạo sinh (Ngày 12) yêu cầu tắt Trợ lý CaseCo trong 15 phút và Sổ tay sự cố (Ngày 13) đặt hạn 30 phút | Giữ SLA 2 giờ cho lỗi chất lượng dữ liệu nội bộ không lộ DLCN; chuẩn hóa trong `capstone/van-hanh/so-tay-su-co.md` và `capstone/van-hanh/charter-v0.md` mục Ngày 13: mọi sự cố AI mức 1 hoặc có lộ dữ liệu cá nhân bắt buộc khoanh vùng trong tối đa 30 phút (15 phút với Trợ lý CaseCo) |
| 3 | `charter-v0.md` kế thừa từ Ngày 12 còn tiêu đề nhóm cũ (`OneOne`) và chưa có mục `Bảo đảm và sự cố` của Ngày 13 | Cập nhật tiêu đề nhóm `kcolead`, giữ nguyên tính liên tục các ngày 2–12 và bổ sung đầy đủ mục `Bảo đảm và sự cố` trong `capstone/van-hanh/charter-v0.md` |

## 2. Kịch bản 7 phút

| Phần | Phút | Ai nói | Một câu chính |
|---|---|---|---|
| Sự cố hôm nay đã dạy gì | 1 | Nguyễn Văn Tùng | Sự cố lộ địa chỉ khách cho thấy một thay đổi cấu hình không qua cổng kiểm định có thể vượt qua rào chắn, và chỉ nhật ký cùng quy trình khoanh vùng 30 phút mới chứng minh được mức độ kiểm soát |
| Hiện trạng và rủi ro của CaseCo | 1 | Nguyễn Minh Nhân | CaseCo vận hành 7 hệ thống AI chính thức (gồm các hệ thống tác động cao như DriverFast, SafeScore, FaceCheck và Trợ lý CaseCo), hiện ở mức trưởng thành 2 với rủi ro lớn nhất là rò rỉ dữ liệu cá nhân và phụ thuộc bên thứ ba |
| Framework: vai trò, chính sách, kiểm soát | 2 | Nguyễn Văn Tùng | Chúng tôi gắn kết Hội đồng quản trị dữ liệu và Ủy ban Quản trị AI theo mô hình 3 tuyến, khóa chặt 5 cổng phê duyệt vòng đời AI, 4 rào chắn GenAI và sổ tay sự cố một chỉ huy |
| Năm ưu tiên | 1 | Nguyễn Quang Đạo | Lộ trình 12 tháng chia 4 quý để nâng từ mức 2 lên mức 3, ưu tiên: (1) chuẩn hóa rào chắn & kiểm thử hồi quy GenAI, (2) đàm phán phụ lục hợp đồng bên thứ ba, (3) tự động hóa quét PII & niêm phong nhật ký, (4) kiểm định công bằng định kỳ, (5) diễn tập sự cố hàng quý |
| Chi phí và chỉ số | 1 | Nguyễn Minh Nhân | Theo dõi bằng bộ 8–10 chỉ số quản trị có công thức, ngưỡng dừng và chủ sở hữu rõ ràng (từ thời gian khoanh vùng, tỷ lệ chặn tấn công đến tuân thủ hợp đồng NCC) với nguồn lực nội bộ và hạ tầng kiểm thử hiện có |
| Quyết định cần lãnh đạo ký | 1 | Nguyễn Quang Đạo | Đề nghị Ban Giám đốc phê duyệt Sổ tay sự cố AI, phụ lục ràng buộc SLA 4 giờ với nhà cung cấp mô hình và ngân sách triển khai bộ kiểm soát kỹ thuật cho Q1–Q2 |

## 3. Slide và quyết định cần ký

- Slide (file trong `capstone/bao-ve/` hoặc link xem được không cần đăng nhập): `capstone/bao-ve/slide-bao-ve-v1.md` (bản Markdown 6 slide theo kịch bản 7 phút)
- Quyết định nhóm xin lãnh đạo CaseCo ký hôm nay (một câu, có người ký, có hạn): Đề nghị Tổng Giám đốc và Chủ tịch Ủy ban Quản trị AI ký ban hành Sổ tay sự cố AI v1, áp dụng cơ chế một Chỉ huy sự cố (`AN_NINH`) và yêu cầu đàm phán phụ lục SLA sự cố 4 giờ với nhà cung cấp NovaLM trước ngày 31/01/2027.
- Câu trả lời đã chuẩn bị cho ba câu hỏi chung:
  - Ai chịu trách nhiệm khi trợ lý làm lộ dữ liệu lần nữa: Về pháp lý trước cơ quan quản lý và khách hàng là **CaseCo** (bên kiểm soát dữ liệu); trong nội bộ, Chủ hệ thống (`CHU_HT`, Giám đốc CSKH) chịu trách nhiệm giải trình về Trợ lý CaseCo, `AN_NINH` chịu trách nhiệm chỉ huy khoanh vùng kỹ thuật, `DPO` chịu trách nhiệm đánh giá và thông báo 72 giờ — không đẩy trách nhiệm cho `NHOM_PT` hay `NCC`.
  - Năm đầu tốn bao nhiêu, lấy từ ngân sách nào: Chi phí năm đầu gồm chi phí nhân sự vận hành kiêm nhiệm của các tuyến (Tuyến 1–2), thời gian kiểm định định kỳ, hạ tầng lưu trữ/niêm phong nhật ký và công cụ quét PII/kiểm thử hồi quy từ ngân sách Công nghệ & Rủi ro thường niên (rẻ hơn nhiều so với rủi ro phạt vi phạm Luật 91/2025 và mất uy tín theo quy tắc 1-10-100).
  - Luật nào bắt buộc CaseCo làm việc ưu tiên số 1, và nhóm đã kiểm ở nguồn nào: **Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15** (Điều 23 về thông báo vi phạm trong 72 giờ) và **Nghị định 356/2025/NĐ-CP** (Điều 28–29 về nội dung thông báo và thông báo cho chủ thể dữ liệu), cùng **Luật Công nghiệp công nghệ số 134/2025/QH15** cho phân loại/minh bạch AI; nhóm đã đối chiếu tại `du-lieu/tom-tat-su-co.md` và văn bản gốc đính kèm trong Charter Ngày 6 & Ngày 8.

## 4. Câu hỏi của hội đồng và câu trả lời

> Ba câu hỏi và phần trả lời tại buổi bảo vệ do Đạo xác nhận. Cột cuối ghi phần đối chiếu với hồ sơ của nhóm sau buổi.

| # | Câu hỏi | Nhóm đã trả lời | Sau buổi, nhóm trả lời lại thế nào |
|---:|---|---|---|
| 1 | Nếu trợ lý làm lộ dữ liệu lần nữa vào tháng sau, chức danh nào của CaseCo chịu trách nhiệm, và control nào lẽ ra phải chặn? | Về pháp lý trước cơ quan quản lý và khách hàng là **CaseCo** (bên kiểm soát dữ liệu); trong nội bộ, Chủ hệ thống (`CHU_HT`, Giám đốc CSKH) chịu trách nhiệm giải trình về Trợ lý CaseCo, `AN_NINH` chịu trách nhiệm chỉ huy khoanh vùng kỹ thuật, `DPO` chịu trách nhiệm đánh giá và thông báo 72 giờ — không đẩy trách nhiệm cho `NHOM_PT` hay `NCC`. | Đối chiếu [Sổ tay sự cố, mục 2](../van-hanh/so-tay-su-co.md) về phân vai. [Chính sách GenAI, mục 4–5](../khung-ai/chinh-sach-genai.md) nêu kiểm soát phòng ngừa: lọc quyền truy xuất theo danh tính đã xác thực trước khi đưa tài liệu vào ngữ cảnh, rồi kiểm thử trên cấu hình dự kiến triển khai. |
| 2 | Năm đầu framework này tốn bao nhiêu (người, tiền, thời gian), lấy từ ngân sách nào? | Chi phí năm đầu gồm chi phí nhân sự vận hành kiêm nhiệm của các tuyến (Tuyến 1–2), thời gian kiểm định định kỳ, hạ tầng lưu trữ/niêm phong nhật ký và công cụ quét PII/kiểm thử hồi quy từ ngân sách Công nghệ & Rủi ro thường niên (rẻ hơn nhiều so với rủi ro phạt vi phạm Luật 91/2025 và mất uy tín theo quy tắc 1-10-100). | [Slide 5](slide-bao-ve-v1.md) ghi nguồn nhân sự, hạ tầng và ngân sách; [Lộ trình 12 tháng](../van-hanh/lo-trinh.md) ghi phạm vi triển khai. Các tài liệu này chưa nêu số người, thời gian công hoặc tổng kinh phí cụ thể cho năm đầu. |
| 3 | Văn bản nào bắt buộc CaseCo làm việc ưu tiên số 1, và nhóm đã kiểm ở nguồn nào? | **Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15** (Điều 23 về thông báo vi phạm trong 72 giờ) và **Nghị định 356/2025/NĐ-CP** (Điều 28–29 về nội dung thông báo và thông báo cho chủ thể dữ liệu), cùng **Luật Công nghiệp công nghệ số 134/2025/QH15** cho phân loại/minh bạch AI; nhóm đã đối chiếu tại `du-lieu/tom-tat-su-co.md` và văn bản gốc đính kèm trong Charter Ngày 6 & Ngày 8. | Đối chiếu các văn bản gốc dẫn tại [Biên bản diễn tập, mục 3](../../ngay-13/dien-tap.md). Trong mô phỏng, hạn thông báo dữ liệu cá nhân tính từ lúc phát hiện. Biên bản chưa có giờ xác nhận sự cố AI để chốt hạn báo cáo AI. |

**Nguồn đối chiếu sau buổi cho ba chủ đề ở mục 3 (không phải biên bản hỏi đáp):**

- Trách nhiệm và kiểm soát phòng ngừa: [Sổ tay sự cố, mục 2](../van-hanh/so-tay-su-co.md) và [Chính sách GenAI, mục 4–5](../khung-ai/chinh-sach-genai.md).
- Nguồn lực và ngân sách năm đầu: [Slide 5](slide-bao-ve-v1.md) và [Lộ trình 12 tháng](../van-hanh/lo-trinh.md).
- Căn cứ pháp lý: [Tóm tắt sự cố, mục 3](../../du-lieu/tom-tat-su-co.md) và các liên kết văn bản gốc trong [Biên bản diễn tập, mục 3](../../ngay-13/dien-tap.md).

## 5. Việc đã sửa sau bảo vệ

| Góp ý (từ hội đồng, nhóm phản biện hoặc diễn tập) | Đã sửa ở file nào | Chưa sửa thì vì sao |
|---|---|---|
| Nhân, rà soát diễn tập: phân biệt lượt truy xuất sai quyền với câu trả lời thực sự lộ địa chỉ. | [Biên bản diễn tập, mục 3](../../ngay-13/dien-tap.md) ghi kết quả đối chiếu cột trả lời: 12 câu chứa địa chỉ nhà của 10 khách. [Sổ tay v1, mục 3](../van-hanh/so-tay-su-co.md) bổ sung cách đếm phạm vi từ nhật ký. | Đã hoàn tất đối chiếu trường địa chỉ nhà. Không suy rộng sang các trường khác. |
| Rà soát diễn tập, phần DPO: tách thời điểm phát hiện vi phạm dữ liệu cá nhân khỏi thời điểm xác nhận sự cố AI. | [Sổ tay v1, mục 4](../van-hanh/so-tay-su-co.md) tách hai mốc. [Biên bản diễn tập, mục 3](../../ngay-13/dien-tap.md) tính hạn 72 giờ từ 09:00 ngày 14/01/2027 đến 09:00 ngày 17/01/2027 cho thông báo dữ liệu cá nhân. | Đã tách hai mốc. Chưa có giờ xác nhận sự cố AI trong biên bản. Khi có căn cứ xác nhận, DPO sẽ đối chiếu diện phải báo cáo và tính hạn nếu áp dụng. |
