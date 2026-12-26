#!/bin/sh
# 4번: 플라밍고 한 발 서기 점수표를 넣고 연습을 시작합니다. 여러 번 실행해도 괜찮습니다.
set -e
U=${DUCK_URL:-https://raw.githubusercontent.com/c36949/zeroone-duck/main}
F="$HOME/microduck-lab/microduck_local/src/microduck_local/behaviors/poses.py"
[ -f "$F" ] || { echo "1번 코드로 연습장을 먼저 설치해 주세요."; exit 1; }
if ! grep -q 'id="flamingo"' "$F"; then
  T="$(mktemp)"; curl -fsSL "$U/flamingo.py" -o "$T"; printf '\n\n' >> "$F"; cat "$T" >> "$F"; rm -f "$T"
fi
echo "플라밍고 점수표를 넣었습니다. 연습을 시작합니다."
export PATH="$HOME/.pixi/bin:$PATH"; cd "$HOME/microduck-lab/microduck_local"
N="${STEPS:-8000000}"
T="uv run python -m microduck_local.train_behavior flamingo --envs 32 --steps $N --plateau-min-steps $N"
echo "[1/2] 플라밍고 자세를 익힙니다. (M2 맥북에서 약 16분)"
FLAMINGO_V3=0 FLAMINGO_MIX=0.5 $T --run-name flamingo-1
echo "[2/2] 무게중심을 옮긴 뒤 발을 들도록 이어서 연습합니다. (약 18분)"
FLAMINGO_V3=1 FLAMINGO_MIX=0.15 $T --run-name flamingo --init-from runs/flamingo-1
echo "연습이 끝났습니다."
