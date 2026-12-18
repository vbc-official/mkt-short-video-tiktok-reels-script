#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "159",
  "slug": "mkt-short-video-tiktok-reels-script",
  "title": "Viết kịch bản Video ngắn TikTok và Reels giữ chân người xem",
  "description": "Thiết kế kịch bản video ngắn (15-60 giây) cho TikTok, Facebook Reels và YouTube Shorts với cấu trúc Hook 3 giây đầu mạnh mẽ, nhịp dựng giữ chân người xem (Retention) và lời kêu gọi hành động (CTA) chuyển đổi cao, tuân thủ chính sách nền tảng.",
  "category": "SEO, Nội dung, Social & Thương hiệu",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Sản phẩm / Chủ đề video",
      "detail": "Điểm bán hàng cốt lõi (USP), vấn đề khách hàng gặp phải hoặc thông điệp chính."
    },
    {
      "field": "Mục tiêu video",
      "detail": "Tăng nhận diện/viral (Reach), kéo bình luận tư vấn, hay bán hàng trực tiếp gắn giỏ hàng (TikTok Shop)."
    },
    {
      "field": "Định dạng quay",
      "detail": "Người nói trước ống kính (Talking Head), POV tình huống, Kể chuyện (Storytelling), hay B-roll lồng tiếng."
    },
    {
      "field": "Thời lượng & Nhân vật",
      "detail": "15-30s (bán hàng nhanh) hoặc 45-60s (chia sẻ sâu); số lượng diễn viên và bối cảnh quay có sẵn."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chọn góc tiếp cận (Angle) và 3 phương án Hook 3 giây đầu",
      "actions": [
        "Xác định 1 thông điệp duy nhất (One Big Idea) cho video, không tham lam nhồi nhét nhiều ý.",
        "Viết 3 biến thể Hook (0-3 giây) kết hợp cả Thị giác (hành động lạ, cận cảnh sản phẩm) + Thính giác (câu hỏi xoáy vào nỗi đau/con số gây tò mò) + Text Hook trên màn hình."
      ]
    },
    {
      "stepTitle": "Xây dựng thân bài giữ nhịp (Retention Body)",
      "actions": [
        "Áp dụng cấu trúc phù hợp: Problem - Agitate - Solution (cho bán hàng), Myth vs. Fact (cho chuyên gia) hoặc Hook - Story - Lesson (cho xây kênh).",
        "Thiết kế chuyển cảnh (Pattern Interrupt) mỗi 3-5 giây (đổi góc máy, chèn B-roll, zoom nhẹ, hiện chữ minh họa) để mắt người xem không bị chán."
      ]
    },
    {
      "stepTitle": "Viết lời thoại tự nhiên theo văn nói và Kịch bản phân cảnh 2 cột",
      "actions": [
        "Viết câu ngắn, ngôn ngữ nói đời thường, dễ đọc thành tiếng; cắt bỏ mọi từ nối rườm rà.",
        "Trình bày bảng phân cảnh gồm: Thời gian (0-3s, 3-15s...) | Hình ảnh & Góc quay | Lời thoại (Audio) | Chữ hiển thị (On-screen Text)."
      ]
    },
    {
      "stepTitle": "Thiết kế CTA thông minh và Kiểm tra chính sách nền tảng",
      "actions": [
        "Đặt CTA tự nhiên gắn với lợi ích (ví dụ: 'Bấm vào giỏ hàng góc trái để xem màu hợp da bạn' hoặc 'Bình luận từ khóa X để nhận bảng tính').",
        "Rà soát ngôn từ vi phạm chính sách TikTok/Reels (tránh từ 'giảm cân cấp tốc', 'trị dứt điểm', 'cam kết 100%', hình ảnh phản cảm hoặc nhắc tên nền tảng đối thủ)."
      ]
    },
    {
      "stepTitle": "Chuẩn bị Caption, Hashtag và Ghim bình luận điều hướng",
      "actions": [
        "Viết caption ngắn chứa từ khóa tìm kiếm TikTok SEO (2-3 dòng) và bộ 3-5 hashtag liên quan (ngành + ngách + thương hiệu).",
        "Soạn sẵn 1 bình luận ghim (Pinned Comment) để kích thích thảo luận hoặc hướng dẫn mua hàng."
      ]
    }
  ],
  "rules": [
    "Tốc độ nói chuẩn Video ngắn: Khoảng 150-170 từ/phút (tương đương video 45 giây có khoảng 110-130 chữ lời thoại).",
    "Công thức 3 lớp Hook (0-3s): Visual Hook (Chuyển động/Cận cảnh) + Verbal Hook (Câu mở gây chú ý) + Text Hook (Tiêu đề lớn vùng an toàn giữa màn hình).",
    "Quy tắc Vùng an toàn (Safe Zone): Đặt chữ và phụ đề ở khoảng giữa màn hình, tránh 15% phía trên và 25% phía dưới/phải bị che bởi nút bấm TikTok/Reels."
  ],
  "pitfalls": [
    "Mở đầu bằng câu chào dài dòng ('Xin chào mọi người, hôm nay mình sẽ giới thiệu...') khiến 70% người xem lướt qua ngay.",
    "Viết kịch bản theo văn viết báo chí dài lê thê, khó đọc trôi chảy trước ống kính.",
    "Dùng các từ ngữ khẳng định tuyệt đối hoặc y khoa nhạy cảm khiến video bị bóp tương tác (shadowban) hoặc khóa giỏ hàng."
  ],
  "checklist": [
    "3 phương án Hook 3 giây đầu để quay test A/B.",
    "Bảng kịch bản phân cảnh chi tiết (Timeline, Cảnh quay, Lời thoại, Text on-screen, Gợi ý âm thanh).",
    "Caption chuẩn TikTok SEO, bộ Hashtag và nội dung Bình luận ghim.",
    "Checklist kiểm tra từ khóa nhạy cảm / chính sách nền tảng trước khi đăng."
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
