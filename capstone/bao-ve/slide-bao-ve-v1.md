# Slide bảo vệ Capstone (v1) · Nhóm kcolead

> Khung 7 phút (6 slide chính). Slide 1 sẽ được cập nhật ngắn gọn theo kết quả diễn tập Lab 13 trong giờ nghỉ 1:25–1:30.

---

## Slide 1 (0:00–1:00) · Sự cố hôm nay đã dạy gì — *Nguyễn Văn Tùng*
- **Bối cảnh:** Trợ lý CaseCo (A06) đang vận hành với năm rào chắn nhưng để lọt địa chỉ nhà của khách cho người khác.
- **Lỗ hổng kiểm soát:** Thay đổi cấu hình chưa qua cổng phê duyệt kết hợp kiểm tra quyền truy xuất không chặt ở lớp đọc hồ sơ.
- **Framework lẽ ra bắt được ở đâu:** Cổng thay đổi cấu hình có mã băm (`Cấu hình A06 có phê duyệt`), bộ kiểm hồi quy trước phát hành (`Hồi quy trước phát hành A06`) và cơ chế khoanh vùng 15–30 phút theo Sổ tay sự cố.

---

## Slide 2 (1:00–2:00) · Hiện trạng và rủi ro của CaseCo — *Nguyễn Minh Nhân*
- **Danh mục AI (`danh-muc-ai.csv`):** 7 hệ thống chính thức (nổi bật: DriverFast `A10`, SafeScore `A08`, FaceCheck `A11`, Trợ lý CaseCo `A06`).
- **Mức trưởng thành hiện tại:** **Mức 2** — đã có chính sách, phân vai 3 tuyến và kiểm soát nền, nhưng chưa tự động hóa đồng bộ.
- **Ba rủi ro lớn nhất:** Rò rỉ dữ liệu cá nhân qua GenAI/shadow AI; thiên lệch lịch sử & trôi dạt mô hình trên DriverFast; phụ thuộc nhà cung cấp bên thứ ba (`NovaLM`) chưa khóa SLA sự cố 4 giờ.

---

## Slide 3 (2:00–4:00) · Framework: vai trò, chính sách, kiểm soát — *Nguyễn Văn Tùng*
- **Quản trị & 3 tuyến (`charter-v0.md`):** Hội đồng Quản trị dữ liệu liên thông Ủy ban Quản trị AI (`UB_AI`); Tuyến 1 (`CHU_HT`, `CHU_DL`), Tuyến 2 (`RR_AI`, `DPO`, `AN_NINH`, `PHAP_CHE`), Tuyến 3 (Kiểm toán nội bộ).
- **Vòng đời & 5 cổng (`G1–G5`):** Không thay đổi nào lên production thiếu kiểm định độc lập và chữ ký Owner.
- **4 rào chắn GenAI (`chinh-sach-genai.md`):** Kiểm tra đầu vào → Lọc quyền truy xuất theo phiên → Tách chỉ dẫn khỏi dữ liệu → Che PII & chuyển người khi thiếu nguồn.
- **Bảo đảm sự cố (`so-tay-su-co.md`):** Một Chỉ huy sự cố (`AN_NINH`), khoanh vùng ≤ 30 phút (≤ 15′ với A06), báo DPO/A05 trong 72 giờ, niêm phong nhật ký 5 năm.

---

## Slide 4 (4:00–5:00) · Năm ưu tiên 12 tháng (Mức 2 → Mức 3) — *Nguyễn Quang Đạo*
1. **Q1 (`RR_AI`):** Khóa cổng phê duyệt thay đổi cấu hình A06 có mã băm & lọc quyền đọc hồ sơ theo phiên.
2. **Q1 (`PHAP_CHE`):** Ký phụ lục SLA sự cố 4 giờ, cấm dùng dữ liệu huấn luyện và báo trước 14 ngày với `NovaLM`.
3. **Q2 (`AN_NINH`):** Tự động hóa quét PII tiếng Việt, kho che phiên và bộ kiểm hồi quy trước phát hành A06.
4. **Q2 (`CHU_HT`):** Diễn tập sự cố mức 1 đo thời gian tạm dừng ≤ 15′ và hồ sơ thông báo 72 giờ.
5. **Q3–Q4 (`RR_AI`, `AN_NINH`, `DPO`, `UB_AI`):** Giám sát PSI/công bằng DriverFast, niêm phong nhật ký Merkle và kiểm toán 7/7 hệ thống theo NIST AI RMF / ISO 42001.

---

## Slide 5 (5:00–6:00) · Chi phí và chỉ số — *Nguyễn Minh Nhân*
- **Nguồn lực năm đầu:** Tận dụng nhân sự kiêm nhiệm 3 tuyến hiện hữu, hạ tầng kiểm thử nội bộ và ngân sách Công nghệ & Rủi ro thường niên (chi phí phòng ngừa nhỏ hơn nhiều so với thiệt hại sự cố/phạt theo quy tắc 1-10-100).
- **Bộ 10 KPI (`capstone/van-hanh/kpi.csv`):** Đủ 4 nhóm (`AI`, `SU_CO`, `DU_LIEU`, `BEN_THU_BA`), có công thức, ngưỡng dừng, tần suất và Owner cụ thể (ví dụ: `0` lượt sai quyền A06, tạm dừng `≤ 15 phút`, `100%` xác nhận NovaLM trong `4 giờ`).

---

## Slide 6 (6:00–7:00) · Quyết định cần lãnh đạo ký — *Nguyễn Quang Đạo*
- **Đề nghị Ban Giám đốc & Chủ tịch `UB_AI` ký ban hành hôm nay:**
  1. Phê duyệt **Sổ tay sự cố dữ liệu & AI v1** (áp dụng cơ chế 1 Chỉ huy `AN_NINH` và ngưỡng khoanh vùng 15–30 phút).
  2. Giao `PHAP_CHE` đàm phán và ký phụ lục **SLA 4 giờ** với `NovaLM` trước **31/01/2027**.
  3. Phê duyệt lộ trình Q1–Q4 nâng trưởng thành từ **Mức 2 lên Mức 3** gắn với 10 KPI vận hành.
