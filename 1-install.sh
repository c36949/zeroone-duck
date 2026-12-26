#!/bin/sh
# 1번: 필요한 프로그램(git, node, uv)과 오리 연습장을 설치합니다. 맥 전용, 무료, 약 4GB
set -e
[ "$(uname)" = Darwin ] || { echo "이 코드는 맥에서만 확인했습니다."; exit 1; }
curl -fsSL https://pixi.sh/install.sh | sh
export PATH="$HOME/.pixi/bin:$PATH"
pixi global install git nodejs uv
[ -d "$HOME/microduck-lab" ] || git clone https://github.com/jonathanhawkins/microduck-lab "$HOME/microduck-lab"
cd "$HOME/microduck-lab"
git checkout -q a5d17ab    # 영상에서 쓴 버전으로 고정
sed -i '' 's/"animate": body is not None and/"animate": ready and/' microduck_local/src/microduck_local/lab/robots.py    # 오리가 안 보이는 문제 수정
./scripts/setup.sh
echo; echo "설치가 끝났습니다. 이제 2번 코드를 붙여 넣으세요."
