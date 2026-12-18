# Viết kịch bản Video ngắn TikTok và Reels giữ chân người xem

> **Nhóm chuyên môn:** SEO, Nội dung, Social & Thương hiệu | **Kho độc lập:** `vbc-official/mkt-short-video-tiktok-reels-script` | **Giấy phép:** MIT

Thiết kế kịch bản video ngắn (15-60 giây) cho TikTok, Facebook Reels và YouTube Shorts với cấu trúc Hook 3 giây đầu mạnh mẽ, nhịp dựng giữ chân người xem (Retention) và lời kêu gọi hành động (CTA) chuyển đổi cao, tuân thủ chính sách nền tảng.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Viết kịch bản Video ngắn TikTok và Reels giữ chân người xem** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Cần sản xuất loạt video ngắn xây kênh thương hiệu, review sản phẩm, chia sẻ kiến thức hoặc chạy quảng cáo chuyển đổi.
- Video đăng lên có tỷ lệ xem hết thấp, người xem lướt bỏ ngay trong 2-3 giây đầu tiên.
- Đội ngũ quay dựng cần kịch bản phân cảnh chi tiết (Lời thoại, Hình ảnh, Chữ trên màn hình, Âm thanh) để bấm máy nhanh.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `mkt-short-video-tiktok-reels-script` để thực hiện: Viết kịch bản Video ngắn TikTok và Reels giữ chân người xem."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Viết kịch bản Video ngắn TikTok và Reels giữ chân người xem."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Viết kịch bản Video ngắn TikTok và Reels giữ chân người xem."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Cơ chế phân phối thuật toán Video ngắn (Watch Time, Completion Rate, Re-watch, Share, Comment).
- Chính sách nội dung TikTok Community Guidelines & Meta Reels (cấm tuyên bố chữa bệnh, cam kết tài chính quá mức, nội dung gây sốc giả tạo).
- Luật Quảng cáo sửa đổi 75/2025/QH15 về gắn nhãn nội dung quảng cáo/tài trợ khi KOL/Creator review sản phẩm.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Sản phẩm / Chủ đề video** | Điểm bán hàng cốt lõi (USP), vấn đề khách hàng gặp phải hoặc thông điệp chính. |
| **Mục tiêu video** | Tăng nhận diện/viral (Reach), kéo bình luận tư vấn, hay bán hàng trực tiếp gắn giỏ hàng (TikTok Shop). |
| **Định dạng quay** | Người nói trước ống kính (Talking Head), POV tình huống, Kể chuyện (Storytelling), hay B-roll lồng tiếng. |
| **Thời lượng & Nhân vật** | 15-30s (bán hàng nhanh) hoặc 45-60s (chia sẻ sâu); số lượng diễn viên và bối cảnh quay có sẵn. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Sản phẩm / Chủ đề video": "<Điểm bán hàng cốt lõi (USP), vấn đề khách hàng g>",
  "Mục tiêu video": "<Tăng nhận diện/viral (Reach), kéo bình luận tư v>",
  "Định dạng quay": "<Người nói trước ống kính (Talking Head), POV tìn>",
  "Thời lượng & Nhân vật": "<15-30s (bán hàng nhanh) hoặc 45-60s (chia sẻ sâu>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Chọn góc tiếp cận (Angle) và 3 phương án Hook 3 giây đầu
  - Xác định 1 thông điệp duy nhất (One Big Idea) cho video, không tham lam nhồi nhét nhiều ý.
  - Viết 3 biến thể Hook (0-3 giây) kết hợp cả Thị giác (hành động lạ, cận cảnh sản phẩm) + Thính giác (câu hỏi xoáy vào nỗi đau/con số gây tò mò) + Text Hook trên màn hình.

### Bước 2: Xây dựng thân bài giữ nhịp (Retention Body)
  - Áp dụng cấu trúc phù hợp: Problem - Agitate - Solution (cho bán hàng), Myth vs. Fact (cho chuyên gia) hoặc Hook - Story - Lesson (cho xây kênh).
  - Thiết kế chuyển cảnh (Pattern Interrupt) mỗi 3-5 giây (đổi góc máy, chèn B-roll, zoom nhẹ, hiện chữ minh họa) để mắt người xem không bị chán.

### Bước 3: Viết lời thoại tự nhiên theo văn nói và Kịch bản phân cảnh 2 cột
  - Viết câu ngắn, ngôn ngữ nói đời thường, dễ đọc thành tiếng; cắt bỏ mọi từ nối rườm rà.
  - Trình bày bảng phân cảnh gồm: Thời gian (0-3s, 3-15s...) | Hình ảnh & Góc quay | Lời thoại (Audio) | Chữ hiển thị (On-screen Text).

### Bước 4: Thiết kế CTA thông minh và Kiểm tra chính sách nền tảng
  - Đặt CTA tự nhiên gắn với lợi ích (ví dụ: 'Bấm vào giỏ hàng góc trái để xem màu hợp da bạn' hoặc 'Bình luận từ khóa X để nhận bảng tính').
  - Rà soát ngôn từ vi phạm chính sách TikTok/Reels (tránh từ 'giảm cân cấp tốc', 'trị dứt điểm', 'cam kết 100%', hình ảnh phản cảm hoặc nhắc tên nền tảng đối thủ).

### Bước 5: Chuẩn bị Caption, Hashtag và Ghim bình luận điều hướng
  - Viết caption ngắn chứa từ khóa tìm kiếm TikTok SEO (2-3 dòng) và bộ 3-5 hashtag liên quan (ngành + ngách + thương hiệu).
  - Soạn sẵn 1 bình luận ghim (Pinned Comment) để kích thích thảo luận hoặc hướng dẫn mua hàng.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Tốc độ nói chuẩn Video ngắn: Khoảng 150-170 từ/phút (tương đương video 45 giây có khoảng 110-130 chữ lời thoại).
- Công thức 3 lớp Hook (0-3s): Visual Hook (Chuyển động/Cận cảnh) + Verbal Hook (Câu mở gây chú ý) + Text Hook (Tiêu đề lớn vùng an toàn giữa màn hình).
- Quy tắc Vùng an toàn (Safe Zone): Đặt chữ và phụ đề ở khoảng giữa màn hình, tránh 15% phía trên và 25% phía dưới/phải bị che bởi nút bấm TikTok/Reels.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Mở đầu bằng câu chào dài dòng ('Xin chào mọi người, hôm nay mình sẽ giới thiệu...') khiến 70% người xem lướt qua ngay.
- [!] Viết kịch bản theo văn viết báo chí dài lê thê, khó đọc trôi chảy trước ống kính.
- [!] Dùng các từ ngữ khẳng định tuyệt đối hoặc y khoa nhạy cảm khiến video bị bóp tương tác (shadowban) hoặc khóa giỏ hàng.

### Checklist đầu ra bắt buộc
- [ ] 3 phương án Hook 3 giây đầu để quay test A/B.
- [ ] Bảng kịch bản phân cảnh chi tiết (Timeline, Cảnh quay, Lời thoại, Text on-screen, Gợi ý âm thanh).
- [ ] Caption chuẩn TikTok SEO, bộ Hashtag và nội dung Bình luận ghim.
- [ ] Checklist kiểm tra từ khóa nhạy cảm / chính sách nền tảng trước khi đăng.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/mkt-short-video-tiktok-reels-script.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\mkt-short-video-tiktok-reels-script` (Windows) hoặc `~/.gemini/config/plugins/mkt-short-video-tiktok-reels-script` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/mkt-short-video-tiktok-reels-script/` vào `.agents/skills/mkt-short-video-tiktok-reels-script` hoặc `.claude/skills/mkt-short-video-tiktok-reels-script`.

### Cấu trúc tệp trong Repository
```text
mkt-short-video-tiktok-reels-script/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/mkt-short-video-tiktok-reels-script/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
