# Quy trình giải quyết chế độ Tai nạn lao động và Bệnh nghề nghiệp

> **Nhóm chuyên môn:** Nhân sự, Lao động, Lương & BHXH 2026 | **Kho độc lập:** `vbc-official/hr-work-accident-occupational-safety` | **Giấy phép:** MIT

Hướng dẫn xử lý khẩn cấp tại hiện trường, khai báo, điều tra tai nạn lao động (TNLĐ), tổ chức giám định suy giảm khả năng lao động và lập hồ sơ hưởng chế độ TNLĐ-BNN theo Luật ATVSLĐ.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Quy trình giải quyết chế độ Tai nạn lao động và Bệnh nghề nghiệp** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi xảy ra tai nạn lao động tại nơi làm việc hoặc trên tuyến đường đi và về hợp lý giữa nơi ở và nơi làm việc.
- Khi người lao động được chẩn đoán mắc bệnh nghề nghiệp thuộc danh mục Bộ Y tế quy định.
- Khi thực hiện trách nhiệm bồi thường, trợ cấp của doanh nghiệp và lập hồ sơ đề nghị quỹ BHXH TNLĐ-BNN chi trả.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `hr-work-accident-occupational-safety` để thực hiện: Quy trình giải quyết chế độ Tai nạn lao động và Bệnh nghề nghiệp."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Quy trình giải quyết chế độ Tai nạn lao động và Bệnh nghề nghiệp."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Quy trình giải quyết chế độ Tai nạn lao động và Bệnh nghề nghiệp."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật An toàn, vệ sinh lao động số 84/2015/QH13 (Điều 34 đến Điều 53 về khai báo, điều tra, trách nhiệm NSDLĐ và chế độ bảo hiểm TNLĐ-BNN).
- Nghị định 39/2016/NĐ-CP quy định chi tiết thi hành một số điều của Luật ATVSLĐ.
- Nghị định 88/2020/NĐ-CP quy định chi tiết và hướng dẫn thi hành một số điều của Luật ATVSLĐ về bảo hiểm TNLĐ-BNN bắt buộc.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin vụ việc tai nạn** | Thời gian, địa điểm, diễn biến sơ bộ, mức độ thương tích, nhân chứng tại hiện trường. |
| **Hồ sơ y tế cấp cứu và điều trị** | Giấy chứng thương, hồ sơ bệnh án, Giấy ra viện, hóa đơn viện phí hợp lệ. |
| **Biên bản điều tra TNLĐ** | Biên bản điều tra TNLĐ cấp cơ sở hoặc của Đoàn điều tra cấp tỉnh/bộ (đối với TNLĐ nặng/chết người). |
| **Kết quả giám định y khoa** | Biên bản giám định mức suy giảm khả năng lao động của Hội đồng Giám định y khoa (GĐYK). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin vụ việc tai nạn": "<Thời gian, địa điểm, diễn biến sơ bộ, mức độ thư>",
  "Hồ sơ y tế cấp cứu và điều trị": "<Giấy chứng thương, hồ sơ bệnh án, Giấy ra viện, >",
  "Biên bản điều tra TNLĐ": "<Biên bản điều tra TNLĐ cấp cơ sở hoặc của Đoàn đ>",
  "Kết quả giám định y khoa": "<Biên bản giám định mức suy giảm khả năng lao độn>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Sơ cứu, giữ nguyên hiện trường và khai báo khẩn cấp
  - Tổ chức sơ cứu, cấp cứu kịp thời cho người bị nạn và tạm ứng toàn bộ chi phí y tế ban đầu.
  - Giữ nguyên hiện trường (nếu là TNLĐ nặng hoặc chết người) và khai báo ngay với Thanh tra Sở Lao động, Công an (nếu có chết người) theo đúng thời hạn luật định.

### Bước 2: Thành lập Đoàn điều tra TNLĐ và lập Biên bản điều tra
  - Thành lập Đoàn điều tra TNLĐ cấp cơ sở (đối với TNLĐ nhẹ hoặc làm bị thương nhẹ 01 người) có sự tham gia của đại diện Công đoàn cơ sở.
  - Thu thập lời khai nhân chứng, hiện trường, xác định nguyên nhân và lỗi (lỗi của NSDLĐ hay lỗi hoàn toàn của NLĐ) để lập Biên bản điều tra TNLĐ.

### Bước 3: Thực hiện nghĩa vụ chi trả trực tiếp của doanh nghiệp
  - Thanh toán toàn bộ chi phí y tế từ khi sơ cứu đến khi điều trị ổn định (phần không thuộc phạm vi BHYT chi trả).
  - Trả đủ 100% tiền lương theo HĐLĐ trong suốt thời gian NLĐ phải nghỉ điều trị, phục hồi chức năng.
  - Chi trả tiền bồi thường TNLĐ (nếu không do lỗi hoàn toàn của NLĐ) hoặc trợ cấp TNLĐ (nếu do lỗi của NLĐ) sau khi có kết luận GĐYK.

### Bước 4: Giới thiệu giám định y khoa và nộp hồ sơ BHXH TNLĐ-BNN
  - Lập giấy giới thiệu NLĐ đi giám định tại Hội đồng Giám định y khoa sau khi thương tật ổn định.
  - Nếu suy giảm khả năng lao động >= 5%, lập hồ sơ gửi cơ quan BHXH để NLĐ hưởng trợ cấp 1 lần (5% - 30%) hoặc hàng tháng (>= 31%).

### Bước 5: Bố trí lại công việc và báo cáo định kỳ
  - Sắp xếp công việc phù hợp với sức khỏe của NLĐ theo kết luận của Hội đồng GĐYK.
  - Lưu trữ hồ sơ TNLĐ theo thời hạn quy định (tối thiểu 15 năm hoặc đến khi nghỉ hưu) và tổng hợp vào báo cáo TNLĐ 6 tháng/hàng năm.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Ngưỡng hưởng trợ cấp từ Quỹ BHXH TNLĐ-BNN: Suy giảm khả năng lao động từ 5% đến 30% hưởng trợ cấp 1 lần; từ 31% trở lên hưởng trợ cấp hàng tháng.
- Bồi thường của NSDLĐ (không do lỗi của NLĐ): Tối thiểu 1.5 tháng lương (suy giảm 5%-10%), cộng thêm 0.4 tháng lương cho mỗi 1% tăng thêm (từ 11%-80%); >= 81% hoặc chết: tối thiểu 30 tháng lương.
- Trợ cấp của NSDLĐ (do lỗi của NLĐ hoặc tai nạn trên đường đi/về): Tối thiểu bằng 40% mức bồi thường nêu trên tương ứng tỷ lệ suy giảm.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Không khai báo ngay khi có TNLĐ nặng hoặc tự ý dọn dẹp hiện trường làm mất dấu vết điều tra.
- [!] Nhầm lẫn dùng Giấy chứng nhận nghỉ việc hưởng chế độ ốm đau thay cho hồ sơ TNLĐ khiến NLĐ mất quyền lợi bồi thường và trợ cấp.
- [!] Không trả đủ 100% lương trong thời gian điều trị hoặc quên trả khoản bồi thường/trợ cấp của doanh nghiệp song song với quỹ BHXH.

### Checklist đầu ra bắt buộc
- [ ] Biên bản hiện trường, lời khai nhân chứng và Biên bản điều tra TNLĐ đúng mẫu Nghị định 39/2016/NĐ-CP.
- [ ] Bảng tính chi phí y tế, tiền lương trong thời gian điều trị và khoản bồi thường/trợ cấp doanh nghiệp chi trả.
- [ ] Bộ hồ sơ giới thiệu giám định y khoa và hồ sơ đề nghị hưởng chế độ TNLĐ-BNN nộp cơ quan BHXH.
- [ ] Quyết định chi trả chế độ và báo cáo tình hình TNLĐ định kỳ gửi Sở Lao động.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/hr-work-accident-occupational-safety.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\hr-work-accident-occupational-safety` (Windows) hoặc `~/.gemini/config/plugins/hr-work-accident-occupational-safety` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/hr-work-accident-occupational-safety/` vào `.agents/skills/hr-work-accident-occupational-safety` hoặc `.claude/skills/hr-work-accident-occupational-safety`.

### Cấu trúc tệp trong Repository
```text
hr-work-accident-occupational-safety/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/hr-work-accident-occupational-safety/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
