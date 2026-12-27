#!/bin/sh
# 3번: 가상 훈련장 화면을 켭니다. 켜지면 http://localhost:63317 을 여세요.
export PATH="$HOME/.pixi/bin:$PATH"
cd "$HOME/microduck-lab/duck-viewer" && exec npm run dev
