"""Bài E · Kê khai thành phần AI (ML-BOM) và chấm độ đầy đủ.

CycloneDX là chuẩn kê khai thành phần phần mềm của OWASP; từ bản 1.5 có loại thành phần ``machine-learning-model`` kèm
``modelCard``. Công cụ như cdxgen (chế độ AI/ML-BOM) hay OWASP AIBOM Generator tự điền cho mô hình công khai trên
Hugging Face. NovaLM là mô hình hư cấu của một nhà cung cấp đóng, nên không công cụ nào điền thay được: nhóm phải tự điền
``cong-nghe/novalm-mlbom.json`` từ những gì CaseCo thật sự biết (hợp đồng, nhật ký thay đổi, cấu hình, kho tri thức).

Quy tắc điền: điều gì CaseCo không có nguồn để biết thì ghi đúng chuỗi ``KHONG_RO``, không bịa. Chuỗi ``KHONG_RO`` tính là
thiếu khi chấm, và chính danh sách thiếu là kết quả đáng giá: đó là những câu phải hỏi nhà cung cấp.

    python3 cong-nghe/kiem_bom.py                         # chấm cong-nghe/novalm-mlbom.json
    python3 cong-nghe/kiem_bom.py --bom KHAC.json         # chấm một BOM khác, ví dụ BOM cdxgen sinh cho capstone (T11)"""
from __future__ import annotations

import argparse
import json
from math import fsum
import sys
from pathlib import Path

BOM = Path(__file__).resolve().parent / "novalm-mlbom.json"
KHONG_RO = "KHONG_RO"

# Theo thứ tự trong novalm-mlbom.json: NovaLM, lời nhắc, kho, cấu hình.
# Ưu tiên khả năng xác định phiên bản, nguồn dữ liệu và bằng chứng từ nhà cung cấp.
# Không dùng SHA của tệp nội bộ thay cho bằng chứng về phiên bản NovaLM.
TRONG_SO: dict[str, float] = {
    "components.0.version": 16,
    "components.0.modelCard.modelParameters.datasets": 12,
    "components.0.supplier.name": 8,
    "components.0.modelCard.quantitativeAnalysis.performanceMetrics": 8,
    "components.0.modelCard.modelParameters.task": 6,
    "components.0.modelCard.considerations.technicalLimitations": 6,
    "components.3.version": 5,
    "metadata.component.version": 4,
    "components.0.modelCard.considerations.fairnessAssessments": 4,
    "components.0.modelCard.considerations.users": 4,
    "components.0.modelCard.considerations.useCases": 4,
    "components.0.modelCard.considerations.ethicalConsiderations": 4,
    "components.2.hashes.0.content": 4,
    "components.0.modelCard.modelParameters.approach.type": 3,
    "components.0.modelCard.modelParameters.architectureFamily": 3,
    "components.0.modelCard.modelParameters.inputs.0.format": 3,
    "components.0.modelCard.modelParameters.outputs.0.format": 3,
    "components.1.hashes.0.content": 3,
}


def lay(bom, duong_dan: str):
    """Có sẵn. Lấy giá trị theo đường dẫn; không có thì trả None."""
    x = bom
    for k in duong_dan.split("."):
        if isinstance(x, list) and k.isdigit() and int(k) < len(x):
            x = x[int(k)]
        elif isinstance(x, dict) and k in x:
            x = x[k]
        else:
            return None
    return x


def co_gia_tri(x) -> bool:
    """Có sẵn. Một trường "có" khi không phải None, chuỗi rỗng, KHONG_RO, danh sách rỗng hay dict rỗng."""
    if x is None or x == "" or x == KHONG_RO:
        return False
    if isinstance(x, (list, dict)) and not x:
        return False
    return True


def diem_day_du(bom: dict, trong_so: dict[str, float] | None = None) -> tuple[float, list[str]]:
    """Cộng trọng số đã có bằng chứng, ưu tiên trường thiếu có trọng số lớn.

    Khi bằng điểm, giữ nguyên thứ tự khai báo của bộ trọng số.
    """
    ts = TRONG_SO if trong_so is None else trong_so
    thieu = []
    da_co = []
    for duong_dan, trong_luong in ts.items():
        if co_gia_tri(lay(bom, duong_dan)):
            da_co.append(trong_luong)
        else:
            thieu.append(duong_dan)
    thieu.sort(key=ts.__getitem__, reverse=True)
    diem = fsum(da_co)
    return round(diem, 1), thieu


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--bom", default=str(BOM))
    a = ap.parse_args()
    bom = json.loads(Path(a.bom).read_text(encoding="utf-8"))
    diem, thieu = diem_day_du(bom)
    print(f"Độ đầy đủ: {diem}/100")
    for d in thieu:
        print(f"  thiếu ({TRONG_SO.get(d, 0):g}) {d}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
