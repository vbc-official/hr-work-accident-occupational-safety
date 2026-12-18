#!/usr/bin/env python3
"""Python runner and input validator for hr-work-accident-occupational-safety."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "057",
  "slug": "hr-work-accident-occupational-safety",
  "title": "Quy trình giải quyết chế độ Tai nạn lao động và Bệnh nghề nghiệp",
  "description": "Hướng dẫn xử lý khẩn cấp tại hiện trường, khai báo, điều tra tai nạn lao động (TNLĐ), tổ chức giám định suy giảm khả năng lao động và lập hồ sơ hưởng chế độ TNLĐ-BNN theo Luật ATVSLĐ.",
  "category": "Nhân sự, Lao động, Lương & BHXH 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin vụ việc tai nạn",
      "detail": "Thời gian, địa điểm, diễn biến sơ bộ, mức độ thương tích, nhân chứng tại hiện trường."
    },
    {
      "field": "Hồ sơ y tế cấp cứu và điều trị",
      "detail": "Giấy chứng thương, hồ sơ bệnh án, Giấy ra viện, hóa đơn viện phí hợp lệ."
    },
    {
      "field": "Biên bản điều tra TNLĐ",
      "detail": "Biên bản điều tra TNLĐ cấp cơ sở hoặc của Đoàn điều tra cấp tỉnh/bộ (đối với TNLĐ nặng/chết người)."
    },
    {
      "field": "Kết quả giám định y khoa",
      "detail": "Biên bản giám định mức suy giảm khả năng lao động của Hội đồng Giám định y khoa (GĐYK)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Sơ cứu, giữ nguyên hiện trường và khai báo khẩn cấp",
      "actions": [
        "Tổ chức sơ cứu, cấp cứu kịp thời cho người bị nạn và tạm ứng toàn bộ chi phí y tế ban đầu.",
        "Giữ nguyên hiện trường (nếu là TNLĐ nặng hoặc chết người) và khai báo ngay với Thanh tra Sở Lao động, Công an (nếu có chết người) theo đúng thời hạn luật định."
      ]
    },
    {
      "stepTitle": "Thành lập Đoàn điều tra TNLĐ và lập Biên bản điều tra",
      "actions": [
        "Thành lập Đoàn điều tra TNLĐ cấp cơ sở (đối với TNLĐ nhẹ hoặc làm bị thương nhẹ 01 người) có sự tham gia của đại diện Công đoàn cơ sở.",
        "Thu thập lời khai nhân chứng, hiện trường, xác định nguyên nhân và lỗi (lỗi của NSDLĐ hay lỗi hoàn toàn của NLĐ) để lập Biên bản điều tra TNLĐ."
      ]
    },
    {
      "stepTitle": "Thực hiện nghĩa vụ chi trả trực tiếp của doanh nghiệp",
      "actions": [
        "Thanh toán toàn bộ chi phí y tế từ khi sơ cứu đến khi điều trị ổn định (phần không thuộc phạm vi BHYT chi trả).",
        "Trả đủ 100% tiền lương theo HĐLĐ trong suốt thời gian NLĐ phải nghỉ điều trị, phục hồi chức năng.",
        "Chi trả tiền bồi thường TNLĐ (nếu không do lỗi hoàn toàn của NLĐ) hoặc trợ cấp TNLĐ (nếu do lỗi của NLĐ) sau khi có kết luận GĐYK."
      ]
    },
    {
      "stepTitle": "Giới thiệu giám định y khoa và nộp hồ sơ BHXH TNLĐ-BNN",
      "actions": [
        "Lập giấy giới thiệu NLĐ đi giám định tại Hội đồng Giám định y khoa sau khi thương tật ổn định.",
        "Nếu suy giảm khả năng lao động >= 5%, lập hồ sơ gửi cơ quan BHXH để NLĐ hưởng trợ cấp 1 lần (5% - 30%) hoặc hàng tháng (>= 31%)."
      ]
    },
    {
      "stepTitle": "Bố trí lại công việc và báo cáo định kỳ",
      "actions": [
        "Sắp xếp công việc phù hợp với sức khỏe của NLĐ theo kết luận của Hội đồng GĐYK.",
        "Lưu trữ hồ sơ TNLĐ theo thời hạn quy định (tối thiểu 15 năm hoặc đến khi nghỉ hưu) và tổng hợp vào báo cáo TNLĐ 6 tháng/hàng năm."
      ]
    }
  ],
  "rules": [
    "Ngưỡng hưởng trợ cấp từ Quỹ BHXH TNLĐ-BNN: Suy giảm khả năng lao động từ 5% đến 30% hưởng trợ cấp 1 lần; từ 31% trở lên hưởng trợ cấp hàng tháng.",
    "Bồi thường của NSDLĐ (không do lỗi của NLĐ): Tối thiểu 1.5 tháng lương (suy giảm 5%-10%), cộng thêm 0.4 tháng lương cho mỗi 1% tăng thêm (từ 11%-80%); >= 81% hoặc chết: tối thiểu 30 tháng lương.",
    "Trợ cấp của NSDLĐ (do lỗi của NLĐ hoặc tai nạn trên đường đi/về): Tối thiểu bằng 40% mức bồi thường nêu trên tương ứng tỷ lệ suy giảm."
  ],
  "pitfalls": [
    "Không khai báo ngay khi có TNLĐ nặng hoặc tự ý dọn dẹp hiện trường làm mất dấu vết điều tra.",
    "Nhầm lẫn dùng Giấy chứng nhận nghỉ việc hưởng chế độ ốm đau thay cho hồ sơ TNLĐ khiến NLĐ mất quyền lợi bồi thường và trợ cấp.",
    "Không trả đủ 100% lương trong thời gian điều trị hoặc quên trả khoản bồi thường/trợ cấp của doanh nghiệp song song với quỹ BHXH."
  ],
  "checklist": [
    "Biên bản hiện trường, lời khai nhân chứng và Biên bản điều tra TNLĐ đúng mẫu Nghị định 39/2016/NĐ-CP.",
    "Bảng tính chi phí y tế, tiền lương trong thời gian điều trị và khoản bồi thường/trợ cấp doanh nghiệp chi trả.",
    "Bộ hồ sơ giới thiệu giám định y khoa và hồ sơ đề nghị hưởng chế độ TNLĐ-BNN nộp cơ quan BHXH.",
    "Quyết định chi trả chế độ và báo cáo tình hình TNLĐ định kỳ gửi Sở Lao động."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
