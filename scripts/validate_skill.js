#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
