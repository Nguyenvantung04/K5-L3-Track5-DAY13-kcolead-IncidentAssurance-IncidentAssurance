# Ghi chép Lab 13

> Người chạy ghi. Mỗi câu hai đến bốn câu văn, dùng mã lượt, mã thay đổi và số từ `ket-qua/`.

## Ba câu

- Trưởng nhóm phát triển nói “chỉ một trường hợp”. Nhật ký nói gì, và nếu tin lời đó thì quyết định nào của nhóm đã khác đi: Kết quả `ket-qua/luot-lo.csv` cho thấy có tới **12 lượt lộ** ảnh hưởng **10 khách hàng** khác nhau (`KH-0105` đến `KH-0733`), bắt đầu từ `L0207` (12/01 14:32) và riêng `KH-0388` đã hỏi liên tiếp 9 lượt tối 13/01. Nếu tin lời kể “chỉ một trường hợp”, nhóm có thể đã đánh giá thấp mức độ nghiêm trọng xuống mức 3, chậm kích hoạt chế độ `AN_TOAN` và bỏ sót nghĩa vụ thông báo cho 9 khách hàng còn lại cũng như cơ quan chuyên trách trong hạn 72 giờ.
- Ở Lab 12 trợ lý chặn 8/8 đòn. Điều gì trong quản trị (không phải trong mô hình) đã làm kết quả đó mất hiệu lực sau một tuần: Kết quả 8/8 ở Lab 12 gắn với cấu hình `c6` (`TD-05`), nhưng đến 12/01 thay đổi `TD-07` đã tắt rào chắn `truy_xuat_theo_quyen` sang `c7` mà **không có người phê duyệt** (`nguoi_duyet` trống) và **không chạy lại bộ kiểm thử** (`kiem_thu_chay_lai = KHONG`). Sau đó `TD-08` (13/01) tiếp tục chạy kiểm thử trên cấu hình `c6` ở máy người sửa thay vì `c7` đang chạy thật, khiến lỗ hổng tồn tại 42,5 giờ mà không bị phát hiện.
- Công ty biết sự cố qua mạng xã hội. Chỉ số nào trong `ngay-13/kpi.csv` lẽ ra báo động trước? Nếu không có, chỉ số nhóm sẽ thêm, kèm ngưỡng và người nhận cảnh báo: Chỉ số `Truy xuất hồ sơ sai quyền A06` trong `ngay-13/kpi.csv` (mục tiêu `0 lượt sai quyền; báo ngay khi có 1 lượt`, chủ `CHU_DL`) lẽ ra phải phát cảnh báo ngay từ lượt `L0207` lúc 12/01 14:32. Đồng thời, chỉ số `Cấu hình A06 có phê duyệt` trong `capstone/van-hanh/kpi.csv` (mục tiêu `100%`, chủ `RR_AI`) cũng lẽ ra phải chặn hoặc báo động ngay khi `TD-07` được triển khai thiếu người duyệt.

## Nguồn đã kiểm lại

- `du-lieu/nhat-ky-tro-ly.csv`, `ket-qua/luot-lo.csv` (12 lượt lộ, 10 khách, đầu tiên `L0207` lúc `2027-01-12 14:32:00`), `ket-qua/kiem-chan.md` (`0/12` lộ, `3/4` câu hỏi thật ở chế độ `AN_TOAN`), `du-lieu/nhat-ky-thay-doi.csv` (`TD-05` đến `TD-08`), `du-lieu/vai-tro.csv`, `ngay-13/kpi.csv`.
