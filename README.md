# Luận văn tiếng Việt

Skill này hỗ trợ viết, chỉnh sửa, phản biện và hoàn thiện luận văn tiếng Việt theo chuẩn học thuật của các trường đại học Việt Nam. Trọng tâm gồm luận văn thạc sĩ, đề án tốt nghiệp thạc sĩ, khóa luận tốt nghiệp, chuyên đề tốt nghiệp và các chương nghiên cứu ứng dụng.

## Phạm vi sử dụng

Skill phù hợp với các yêu cầu sau:

- Xây dựng tên đề tài, vấn đề nghiên cứu, mục tiêu, câu hỏi nghiên cứu, đối tượng và phạm vi.
- Lập đề cương chi tiết theo hướng nghiên cứu hoặc hướng ứng dụng.
- Viết các chương: mở đầu, cơ sở lý luận, thực trạng, phương pháp, kết quả, giải pháp, kết luận.
- Phản biện bản thảo theo logic hội đồng.
- Chuẩn hóa văn phong học thuật tiếng Việt.
- Thiết kế phương pháp định tính, định lượng hoặc hỗn hợp.
- Hỗ trợ SPSS, AMOS, SmartPLS, PLS-SEM, EFA, CFA, hồi quy, phân tích chủ đề và phân tích nội dung.
- Chuẩn bị câu hỏi bảo vệ.

## Cấu trúc skill

```text
luan-van-tieng-viet/
├── SKILL.md
├── README.md
├── STYLE_GUIDE.md
├── STRUCTURE_TEMPLATE.md
├── CITATION_GUIDE.md
├── REVIEWER_CHECKLIST.md
├── ANTI_PATTERNS.md
├── ETHICS_AND_INTEGRITY.md
├── DEFENSE_GUIDE.md
├── PROMPT_LIBRARY.md
├── CHAPTER_TEMPLATES/
├── METHOD_GUIDES/
├── templates/
├── scripts/
├── manifest.json
└── .gitignore
```

## Cách upload lên Claude

Nén cả thư mục `luan-van-tieng-viet` thành file ZIP rồi upload vào Claude Skills. Không nén riêng các file nằm rời ở root vì Claude cần nhận diện skill như một thư mục có `SKILL.md`.

## Cách kiểm tra nhanh

Chạy lệnh sau trong thư mục skill:

```bash
python3 scripts/check_skill.py
```

Nếu hợp lệ, script trả về: `Skill validation passed`.
