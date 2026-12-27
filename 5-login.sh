#!/bin/sh
# 5번: 내 컴퓨터를 허깅페이스에 연결합니다. 여덟 글자가 나오면 인터넷 창에 넣으세요.
export PATH="$HOME/.pixi/bin:$PATH"
command -v uvx >/dev/null || { echo "1번 코드로 가상 훈련장을 먼저 설치해 주세요."; exit 1; }
echo "아래에 여덟 글자가 나옵니다. https://huggingface.co/device 를 열어 그대로 넣어 주세요."
echo "허락 화면에서는 첫 번째 네모 칸(Jobs)을 꼭 체크하고 Authorize를 누르세요."
exec uvx --from "huggingface_hub>=1.0" hf auth login
