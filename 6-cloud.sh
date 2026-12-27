#!/bin/sh
# 6번: 빌린 컴퓨터에서 백덤블링을 더 연습시킵니다. 약 30분, 0.5달러쯤 듭니다. 길어도 1시간이면 저절로 꺼집니다(최대 0.8달러).
set -e
export PATH="$HOME/.pixi/bin:$PATH"
U=${DUCK_URL:-https://raw.githubusercontent.com/c36949/zeroone-duck/main}
command -v uv >/dev/null || { echo "1번 코드로 가상 훈련장을 먼저 설치해 주세요."; exit 1; }
mkdir -p "$HOME/microduck-lab/cloud"; cd "$HOME/microduck-lab/cloud"; curl -fsSL "$U/cloud.py" -o cloud.py
exec uv run --no-project --with "huggingface_hub>=1.0" python cloud.py
