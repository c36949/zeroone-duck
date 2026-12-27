#!/bin/sh
# 4번: 제로원이 가르친 플라밍고 오리와 점수표를 훈련장에 넣습니다. 여러 번 실행해도 괜찮습니다.
set -e
U=${DUCK_URL:-https://raw.githubusercontent.com/c36949/zeroone-duck/main}
L="$HOME/microduck-lab/microduck_local"; F="$L/src/microduck_local/behaviors/poses.py"; R="$L/runs/flamingo"
[ -f "$F" ] || { echo "1번 코드로 가상 훈련장을 먼저 설치해 주세요."; exit 1; }
T="$(mktemp)"; curl -fsSL "$U/flamingo.py" -o "$T"
N="$(mktemp)"; awk '/^# -+ flamingo$/{exit}{print}' "$F" > "$N"; cat "$T" >> "$N"; cat "$N" > "$F"    # 전에 넣은 점수표가 있으면 새것으로 바꿉니다
[ -d "$R" ] && mv "$R" "$R-$(date +%m%d-%H%M%S)"    # 직접 연습한 것이 있으면 이름을 바꿔 남겨 둡니다
mkdir -p "$R"
for f in behavior.json model.zip vecnormalize.pkl policy.onnx; do curl -fsSL "$U/flamingo/$f" -o "$R/$f"; done
echo "플라밍고 오리를 넣었습니다. 2번 창을 껐다 켠 다음, 훈련장 화면을 새로 고치세요."
