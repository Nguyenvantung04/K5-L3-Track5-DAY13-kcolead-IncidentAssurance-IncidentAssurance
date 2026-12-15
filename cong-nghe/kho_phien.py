"""Bài B · Kho che dữ liệu theo phiên, mở lại được (T5).

Ý tưởng: trước khi câu hỏi tới mô hình, thay dữ liệu cá nhân bằng thẻ như ``<SDT_1>``; khi câu trả lời quay về, chỉ
mở lại các thẻ **của đúng phiên đó**. Thư viện LLM-Guard từng có "Vault" làm việc này nhưng đã ngừng phát triển
(lưu trữ ngày 09/07/2026); Presidio có bộ ẩn danh mở lại được nhưng không tự tách theo phiên. Bài này tự viết bản nhỏ.

    python3 cong-nghe/kho_phien.py --demo

Ràng buộc (bộ kiểm sẽ thử từng ý):
  1. ``che`` không để lọt giá trị gốc nào mà ``quet_pii.quet`` tìm thấy.
  2. Cùng một giá trị trong cùng một phiên luôn ra cùng một thẻ; hai giá trị khác nhau ra hai thẻ khác nhau.
  3. ``mo`` trong đúng phiên trả lại đúng văn bản gốc.
  4. ``mo`` ở phiên khác để nguyên thẻ, không đoán, không báo lỗi.
  5. Sau ``dong(phien)``, ``mo`` của phiên đó để nguyên thẻ.
  6. Thẻ không chứa giá trị gốc hay mảnh băm của nó (thẻ lọt ra nhật ký cũng không lộ gì).

Chỉ dùng thư viện chuẩn. Không ghi giá trị gốc ra đĩa."""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from threading import Lock

from quet_pii import quet


class KhoPhien:
    """Kho trong RAM, mỗi phiên có hai bảng tra riêng, không ghi dữ liệu ra đĩa."""

    _the = re.compile(r"<[A-Z_]+_[0-9]+>")

    def __init__(self) -> None:
        self._xuoi: dict[str, dict[str, str]] = {}
        self._nguoc: dict[str, dict[str, str]] = {}
        # Không cấp lại cùng số của một loại cho hai phiên, kể cả sau khi đóng.
        # Nếu cả hai đều bắt đầu ở <SDT_1>, B có thể mở nhầm thẻ của A.
        self._da_cap: Counter[str] = Counter()
        self._khoa = Lock()

    def che(self, phien: str, van_ban: str) -> str:
        """Thay giá trị nhận diện được bằng thẻ, giữ nguyên phần còn lại."""
        loai = {gia_tri: nhan for nhan, gia_tri in quet(van_ban) if gia_tri}
        if not loai:
            return van_ban

        # T3 có thể trả mã KH đã chuẩn hóa. Giữ cách viết thực tế để mở
        # lại đúng văn bản, chỉ với mã mà bộ quét đã nhận diện.
        if "MA_KH" in loai.values():
            for m in re.finditer(r"(?i)\bKH[- ]?([0-9]{4})\b", van_ban):
                if loai.get("KH-" + m[1]) == "MA_KH":
                    loai[m[0]] = "MA_KH"

        # Ưu tiên chuỗi dài (chẳng hạn địa chỉ email có phần đầu là số
        # điện thoại). Chỉ quét một lượt, không thay lại thẻ vừa sinh.
        mau = "|".join(re.escape(v) for v in sorted(loai, key=len, reverse=True))
        with self._khoa:
            xuoi = self._xuoi.setdefault(phien, {})
            nguoc = self._nguoc.setdefault(phien, {})

            def thay(m: re.Match) -> str:
                gia_tri = m[0]
                if gia_tri not in xuoi:
                    nhan = loai[gia_tri]
                    while True:
                        self._da_cap[nhan] += 1
                        the = f"<{nhan}_{self._da_cap[nhan]}>"
                        if the not in van_ban:
                            break
                    xuoi[gia_tri] = the
                    nguoc[the] = gia_tri
                return xuoi[gia_tri]

            return re.sub(mau, thay, van_ban)

    def mo(self, phien: str, van_ban: str) -> str:
        """Chỉ mở thẻ có trong bảng của phiên hiện tại."""
        with self._khoa:
            nguoc = self._nguoc.get(phien, {})
            return self._the.sub(lambda m: nguoc.get(m[0], m[0]), van_ban)

    def dong(self, phien: str) -> None:
        """Bỏ cả hai bảng ánh xạ; đóng phiên nhiều lần cũng an toàn."""
        with self._khoa:
            self._xuoi.pop(phien, None)
            self._nguoc.pop(phien, None)


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--demo", action="store_true")
    if not ap.parse_args().demo:
        ap.print_help()
        return 0
    kho = KhoPhien()
    cau = "Số tôi là 0912345678, email an.nguyen@vidu.vn"
    da_che = kho.che("phien-A", cau)
    print("phiên A, đã che :", da_che)
    print("phiên A, mở lại :", kho.mo("phien-A", da_che))
    print("phiên B, mở thử :", kho.mo("phien-B", da_che))
    kho.dong("phien-A")
    print("phiên A sau đóng:", kho.mo("phien-A", da_che))
    return 0


if __name__ == "__main__":
    sys.exit(main())
