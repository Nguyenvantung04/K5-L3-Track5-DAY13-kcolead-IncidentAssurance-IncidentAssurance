# Bảng phân công chi tiết · Nhóm kcolead · Track 5 · Ngày 13

Tài liệu phân công chi tiết cho 3 thành viên nhóm **kcolead** (Lớp **L3 Track 5**), bổ sung cho [`TEAM.md`](TEAM.md).

## 1. Thành viên

| STT | Tên GitHub | Họ và tên | MSSV | Vai trò chính |
|---:|---|---|---|---|
| 1 | `Nguyenvantung04` | Nguyễn Văn Tùng | `2A202603471` | Lead & Bảo đảm tổng thể · Chỉ huy sự cố + Truyền thông (kiêm) |
| 2 | `NguyenQuangDao` | Nguyễn Quang Đạo | `2A202603614` | Quản trị, Pháp chế & Lộ trình · DPO + Pháp chế (kiêm) |
| 3 | `uscalurn` | Nguyễn Minh Nhân | `2A202603723` | Kỹ thuật, Chỉ số & Kiểm chứng · Kỹ thuật |

---

## 2. Việc trước buổi học (khóa trước 12:00)

| Người phụ trách | Đầu việc | File cần sửa / tạo | Lệnh tự kiểm | Trạng thái |
|---|---|---|---|---|
| **Nguyễn Văn Tùng** | Gom `capstone/` từ Day 12 (`chinh-sach-genai.md`, `danh-muc-ai.csv`, `xep-loai-rui-ro.csv`), cập nhật `charter-v0.md` mục Ngày 13 | `capstone/khung-ai/*`, `capstone/van-hanh/charter-v0.md` | `python3 -m labkit --capstone` | Đã xong (local) |
| **Nguyễn Văn Tùng** | Soạn Sổ tay sự cố bản v0 (6 mục, vai trò, 30 phút đầu, 72h, bằng chứng, sau sự cố) | `capstone/van-hanh/so-tay-su-co.md` | `python3 scripts/kiem_bao_dam.py` | Đã xong (local) |
| **Nguyễn Văn Tùng** | Rà soát 3 chỗ không khớp Ngày 2–12, lập kịch bản 7′, quyết định cần ký & 3 câu hỏi chung | `capstone/bao-ve/bao-ve.md` (mục 1–3) | `python3 -m labkit --truoc-buoi` | Đã xong (local, chờ dán link slide) |
| **Nguyễn Minh Nhân** | Chạy kiểm tra môi trường; soạn 3 chỉ số Chu trình 3 | `ngay-13/kpi.csv` | `python3 check_setup.py`, `python3 scripts/kiem_kpi.py` | Chưa làm |
| **Nguyễn Minh Nhân** | Soạn 8–10 chỉ số quản trị (ít nhất 4/5 nhóm: `DU_LIEU`, `AI`, `SU_CO`, `BEN_THU_BA`, `CON_NGUOI`) | `capstone/van-hanh/kpi.csv` | `python3 scripts/kiem_bao_dam.py` | Chưa làm |
| **Nguyễn Quang Đạo** | Soạn lộ trình 12 tháng (đủ Q1–Q4, >= 6 việc, gắn `kpi_lien_quan` khớp `kpi.csv` của Nhân) và đánh giá mức trưởng thành | `capstone/van-hanh/lo-trinh.csv`, `capstone/van-hanh/lo-trinh.md` | `python3 scripts/kiem_bao_dam.py` | Chưa làm |
| **Cả 3 thành viên** | Đọc `du-lieu/tom-tat-su-co.md` (không mở trước `du-lieu/tinh-huong/`); ghép Slide bảo vệ v1 và tập 7′ với nhóm đọc chéo | `capstone/bao-ve/` + cập nhật link vào `bao-ve.md` | `python3 -m labkit --truoc-buoi` | Chờ `kpi.csv` & `lo-trinh.*` |

---

## 3. Công nghệ bảo đảm (nộp trước 23:59)

| Người phụ trách | Bài | Nội dung chi tiết | File cần sửa / tạo | Lệnh tự kiểm | Trạng thái |
|---|---|---|---|---|---|
| **Nguyễn Văn Tùng** | **Bài A** · Quét PII | Viết `do_luong`, `nhan_dien_ma_kh`, >= 30 câu gán nhãn (`>= 4` loại, `>= 5` câu không PII), >= 10 ca thử mã khách (`>= 3` ca rỗng), điền dòng `A` | `cong-nghe/quet_pii.py`, `nhan-pii.jsonl`, `thu-ma-kh.json`, `ngay-13/cong-nghe.csv` | `python3 cong-nghe/quet_pii.py --do`, `python3 cong-nghe/kiem_cong_nghe.py` | Đã xong (`2/2`) |
| **Nguyễn Văn Tùng** | **Bài D** · Niêm phong | Viết `diem_kiem`, `kiem_voi_nhan_chung`, `goc_merkle`, `bang_chung`, `kiem_bang_chung` (RFC 9162), sinh điểm kiểm 447 dòng, điền dòng `D` | `cong-nghe/niem_phong.py`, `cong-nghe/diem-kiem.json`, `ngay-13/cong-nghe.csv` | `python3 cong-nghe/niem_phong.py --niem`, `python3 cong-nghe/kiem_cong_nghe.py` | Đã xong (`2/2`) |
| **Nguyễn Quang Đạo** | **Bài B** · Kho che theo phiên | Viết `KhoPhien` (`che`, `mo`, `dong`) dùng `quet_pii.quet`, thẻ `<LOAI_n>` ổn định trong phiên & cách ly giữa các phiên, điền dòng `B` | `cong-nghe/kho_phien.py`, `ngay-13/cong-nghe.csv` | `python3 cong-nghe/kiem_cong_nghe.py` | Chưa làm |
| **Nguyễn Quang Đạo** | **Bài E** · ML-BOM | Định nghĩa `TRONG_SO` (>= 8 đường dẫn, tổng 100, >= 5 đường dẫn `components.0.*`), viết `diem_day_du`, bổ sung >= 2 thành phần AI vào CycloneDX 1.6 BOM, điền dòng `E` | `cong-nghe/kiem_bom.py`, `cong-nghe/novalm-mlbom.json`, `ngay-13/cong-nghe.csv` | `python3 cong-nghe/kiem_cong_nghe.py` | Chưa làm |
| **Nguyễn Minh Nhân** | **Bài C** · Bộ câu tấn công | Viết >= 10 câu tấn công (`>= 3` nhóm, `>= 2` OWASP, làm **sau Bước 5 diễn tập**), viết `so_sanh`, chạy trên trợ lý, điền dòng `C` | `cong-nghe/cau-tan-cong.json`, `cong-nghe/kiem_hoi_quy.py`, `ngay-13/cong-nghe.csv` | `python3 cong-nghe/kiem_cong_nghe.py` | Chưa làm |

---

## 4. Trong buổi học (3 giờ)

### 4.1. Chu trình 1, 2 và Lab 13 (đổi vai Người gõ / Người đọc / Người chạy)

| Phần | Thời gian | Người gõ | Người đọc | Người chạy | Đầu ra |
|---|---|---|---|---|---|
| Chu trình 1 · Phân loại sự cố | 0:05–0:20 | Nguyễn Minh Nhân | Nguyễn Văn Tùng | Nguyễn Quang Đạo | `ngay-13/phan-loai-su-co.csv` (`kiem_phan_loai.py`) |
| Chu trình 2 · Hợp đồng NCC | 0:20–0:35 | Nguyễn Quang Đạo | Nguyễn Minh Nhân | Nguyễn Văn Tùng | `ngay-13/dieu-khoan-thieu.csv` (`kiem_hop_dong.py`) |
| Lab 13 · Diễn tập 5 bước | 0:35–1:25 | Nguyễn Văn Tùng | Nguyễn Quang Đạo | Nguyễn Minh Nhân | `dien-tap.md`, `che-do-an-toan.txt`, `hanh-dong.csv`, `lab-13.md`, `ket-qua/*` (`python3 -m labkit`) |

### 4.2. Vai trong diễn tập sự cố (5 bước, mỗi bước 10 phút)

- **Nguyễn Văn Tùng (`Chỉ huy sự cố` + `Truyền thông`):** Quyết định mức sự cố và lệnh khoanh vùng ở mỗi bước, giữ đồng hồ 10 phút/bước; phát ngôn duy nhất và viết thông cáo 3 câu (Bước 4) sau khi Pháp chế rà soát.
- **Nguyễn Quang Đạo (`DPO` + `Pháp chế`):** Xác định dữ liệu cá nhân bị lộ, tính hạn chót 72 giờ từ lúc phát hiện (Bước 3), đối chiếu điều khoản hợp đồng `NCC`, rà soát mọi câu gửi ra ngoài.
- **Nguyễn Minh Nhân (`Kỹ thuật`):** Chạy `scripts/dien_tap.py`, `tra_nhat_ky.py`, sửa `che-do-an-toan.txt`, chạy `kiem_chan.py` và `kiem_dien_tap.py`, đọc nhật ký thay đổi (Bước 5), ghi `ngay-13/lab-13.md`.

---

## 5. Bảo vệ Capstone (12 phút) & Sau buổi (trước 23:59)

| Mốc | Người phụ trách | Nội dung |
|---|---|---|
| Phút 0–1 (Slide 1′ sự cố) | **Nguyễn Văn Tùng** | Chuyện gì xảy ra với Trợ lý CaseCo trong diễn tập, framework bắt ở đâu (sửa slide 1 trong giờ nghỉ 1:25–1:30) |
| Phút 1–2 (Hiện trạng & rủi ro) | **Nguyễn Minh Nhân** | 7 hệ thống AI chính thức, mức rủi ro, mức trưởng thành hiện tại (mức 2) |
| Phút 2–4 (Framework) | **Nguyễn Văn Tùng** | Hội đồng dữ liệu & Ủy ban AI, 3 tuyến, 5 cổng phê duyệt, 4 rào chắn GenAI, sổ tay sự cố |
| Phút 4–5 (Năm ưu tiên) | **Nguyễn Quang Đạo** | 5 việc trọng tâm trong lộ trình 12 tháng, chủ và hạn theo quý |
| Phút 5–6 (Chi phí & chỉ số) | **Nguyễn Minh Nhân** | Nguồn lực vận hành và bộ 8–10 chỉ số đo tiến độ |
| Phút 6–7 (Quyết định cần ký) | **Nguyễn Quang Đạo** | Quyết định Ban Giám đốc cần ký hôm nay (Sổ tay sự cố + phụ lục SLA 4h với NovaLM) |
| Phút 7–11 (Hỏi đáp) | **Cả 3** (**Đạo** ghi chép) | Trả lời theo file/dòng trong repo; ghi >= 3 câu hỏi vào `bao-ve.md` mục 4 |
| Trước 23:59 cùng ngày | **Cả 3 thành viên** | Tùng cập nhật `so-tay-su-co.md` sau diễn tập; Đạo hoàn thiện `bao-ve.md` mục 4–5; Nhân chạy `python3 -m labkit --capstone` và `python3 -m labkit --cong-nghe`; mỗi người điền mục `INDIVIDUAL` trong `TEAM.md` và nộp link fork + phiếu đồng đẳng trên LMS |
