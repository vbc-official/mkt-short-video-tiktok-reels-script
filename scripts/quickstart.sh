#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="159"
SKILL_SLUG="mkt-short-video-tiktok-reels-script"
REPO_URL="https://github.com/vbc-official/mkt-short-video-tiktok-reels-script.git"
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
  printf '  - %s: %s\n' "Sản phẩm / Chủ đề video" "Điểm bán hàng cốt lõi (USP), vấn đề khách hàng gặp phải hoặc thông điệp chính."
  printf '  - %s: %s\n' "Mục tiêu video" "Tăng nhận diện/viral (Reach), kéo bình luận tư vấn, hay bán hàng trực tiếp gắn giỏ hàng (TikTok Shop)."
  printf '  - %s: %s\n' "Định dạng quay" "Người nói trước ống kính (Talking Head), POV tình huống, Kể chuyện (Storytelling), hay B-roll lồng tiếng."
  printf '  - %s: %s\n' "Thời lượng & Nhân vật" "15-30s (bán hàng nhanh) hoặc 45-60s (chia sẻ sâu); số lượng diễn viên và bối cảnh quay có sẵn."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] 3 phương án Hook 3 giây đầu để quay test A/B."
  printf '%s\n' "2. [ ] Bảng kịch bản phân cảnh chi tiết (Timeline, Cảnh quay, Lời thoại, Text on-screen, Gợi ý âm thanh)."
  printf '%s\n' "3. [ ] Caption chuẩn TikTok SEO, bộ Hashtag và nội dung Bình luận ghim."
  printf '%s\n' "4. [ ] Checklist kiểm tra từ khóa nhạy cảm / chính sách nền tảng trước khi đăng."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --playbook)
    printf 'Workflow Playbook for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. Chọn góc tiếp cận (Angle) và 3 phương án Hook 3 giây đầu"
  printf '   - %s\n' "Xác định 1 thông điệp duy nhất (One Big Idea) cho video, không tham lam nhồi nhét nhiều ý."
  printf '   - %s\n' "Viết 3 biến thể Hook (0-3 giây) kết hợp cả Thị giác (hành động lạ, cận cảnh sản phẩm) + Thính giác (câu hỏi xoáy vào nỗi đau/con số gây tò mò) + Text Hook trên màn hình."
  printf '%s\n' "2. Xây dựng thân bài giữ nhịp (Retention Body)"
  printf '   - %s\n' "Áp dụng cấu trúc phù hợp: Problem - Agitate - Solution (cho bán hàng), Myth vs. Fact (cho chuyên gia) hoặc Hook - Story - Lesson (cho xây kênh)."
  printf '   - %s\n' "Thiết kế chuyển cảnh (Pattern Interrupt) mỗi 3-5 giây (đổi góc máy, chèn B-roll, zoom nhẹ, hiện chữ minh họa) để mắt người xem không bị chán."
  printf '%s\n' "3. Viết lời thoại tự nhiên theo văn nói và Kịch bản phân cảnh 2 cột"
  printf '   - %s\n' "Viết câu ngắn, ngôn ngữ nói đời thường, dễ đọc thành tiếng; cắt bỏ mọi từ nối rườm rà."
  printf '   - %s\n' "Trình bày bảng phân cảnh gồm: Thời gian (0-3s, 3-15s...) | Hình ảnh & Góc quay | Lời thoại (Audio) | Chữ hiển thị (On-screen Text)."
  printf '%s\n' "4. Thiết kế CTA thông minh và Kiểm tra chính sách nền tảng"
  printf '   - %s\n' "Đặt CTA tự nhiên gắn với lợi ích (ví dụ: 'Bấm vào giỏ hàng góc trái để xem màu hợp da bạn' hoặc 'Bình luận từ khóa X để nhận bảng tính')."
  printf '   - %s\n' "Rà soát ngôn từ vi phạm chính sách TikTok/Reels (tránh từ 'giảm cân cấp tốc', 'trị dứt điểm', 'cam kết 100%', hình ảnh phản cảm hoặc nhắc tên nền tảng đối thủ)."
  printf '%s\n' "5. Chuẩn bị Caption, Hashtag và Ghim bình luận điều hướng"
  printf '   - %s\n' "Viết caption ngắn chứa từ khóa tìm kiếm TikTok SEO (2-3 dòng) và bộ 3-5 hashtag liên quan (ngành + ngách + thương hiệu)."
  printf '   - %s\n' "Soạn sẵn 1 bình luận ghim (Pinned Comment) để kích thích thảo luận hoặc hướng dẫn mua hàng."
    printf '\nRules & Guardrails:\n'
  printf '  * %s\n' "Tốc độ nói chuẩn Video ngắn: Khoảng 150-170 từ/phút (tương đương video 45 giây có khoảng 110-130 chữ lời thoại)."
  printf '  * %s\n' "Công thức 3 lớp Hook (0-3s): Visual Hook (Chuyển động/Cận cảnh) + Verbal Hook (Câu mở gây chú ý) + Text Hook (Tiêu đề lớn vùng an toàn giữa màn hình)."
  printf '  * %s\n' "Quy tắc Vùng an toàn (Safe Zone): Đặt chữ và phụ đề ở khoảng giữa màn hình, tránh 15% phía trên và 25% phía dưới/phải bị che bởi nút bấm TikTok/Reels."
    ;;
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
