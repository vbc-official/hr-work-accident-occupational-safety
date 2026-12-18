#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="057"
SKILL_SLUG="hr-work-accident-occupational-safety"
REPO_URL="https://github.com/vbc-official/hr-work-accident-occupational-safety.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin vụ việc tai nạn" "Thời gian, địa điểm, diễn biến sơ bộ, mức độ thương tích, nhân chứng tại hiện trường."
  printf '  - %s: %s\n' "Hồ sơ y tế cấp cứu và điều trị" "Giấy chứng thương, hồ sơ bệnh án, Giấy ra viện, hóa đơn viện phí hợp lệ."
  printf '  - %s: %s\n' "Biên bản điều tra TNLĐ" "Biên bản điều tra TNLĐ cấp cơ sở hoặc của Đoàn điều tra cấp tỉnh/bộ (đối với TNLĐ nặng/chết người)."
  printf '  - %s: %s\n' "Kết quả giám định y khoa" "Biên bản giám định mức suy giảm khả năng lao động của Hội đồng Giám định y khoa (GĐYK)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Biên bản hiện trường, lời khai nhân chứng và Biên bản điều tra TNLĐ đúng mẫu Nghị định 39/2016/NĐ-CP."
  printf '%s\n' "2. [ ] Bảng tính chi phí y tế, tiền lương trong thời gian điều trị và khoản bồi thường/trợ cấp doanh nghiệp chi trả."
  printf '%s\n' "3. [ ] Bộ hồ sơ giới thiệu giám định y khoa và hồ sơ đề nghị hưởng chế độ TNLĐ-BNN nộp cơ quan BHXH."
  printf '%s\n' "4. [ ] Quyết định chi trả chế độ và báo cáo tình hình TNLĐ định kỳ gửi Sở Lao động."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
