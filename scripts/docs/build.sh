#!/usr/bin/env bash
# 영어·일본어 문서 PDF를 다시 만들어 public/ 에 넣고 기간 자리 좌표(src/lib/docSlots.json)를 갱신한다.
# 실행: bash scripts/docs/build.sh   (내용은 scripts/docs/{portfolio,career,resume}.py 에서 고친다)
set -euo pipefail
cd "$(dirname "$0")/../.."
W=$(mktemp -d); mkdir -p "$W/A" "$W/B"
for s in portfolio career resume; do
  python3 scripts/docs/$s.py "$W/A" X   # 좌표 측정용(자리에 표시가 보임)
  python3 scripts/docs/$s.py "$W/B" ""  # 배포용(자리가 비어 있음)
done
node scripts/docs/render.mjs "$W/A"; node scripts/docs/render.mjs "$W/B"
rm -f src/lib/docSlots.json
for k in portfolio_en portfolio_ja career_en career_ja resume_en resume_ja; do
  python3 scripts/docs/slots.py "$W/A/$k.pdf" "$k" >/dev/null
  n=${k%%_*}; l=${k##*_}; N="$(tr '[:lower:]' '[:upper:]' <<<"${n:0:1}")${n:1}"
  cp "$W/B/$k.pdf" "public/${N}_YuJihyeok_${l}.pdf"
done
echo "done: public/*_YuJihyeok_{en,ja}.pdf, src/lib/docSlots.json"
