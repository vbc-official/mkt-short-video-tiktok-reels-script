#!/usr/bin/env python3
"""Python runner and input validator for mkt-short-video-tiktok-reels-script."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
