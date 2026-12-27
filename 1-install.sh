#!/bin/sh
# 1번: 필요한 프로그램(git, node, uv)과 가상 훈련장(microduck-lab)을 설치합니다. 무료. 맥은 약 5GB, 윈도우(우분투)는 약 15GB가 필요합니다.
set -e
case "$(uname)" in
  Darwin) need=5 ;;
  Linux) need=15 ;;
  *) echo "윈도우에서는 우분투(Ubuntu) 창을 열고 붙여 넣어 주세요."; exit 1 ;;
esac
free=$(df -Pk "$HOME" | awk 'NR==2{print int($4/1048576)}')
[ -d "$HOME/microduck-lab" ] || [ "$free" -ge "$need" ] || { echo "남은 공간이 ${free}GB입니다. ${need}GB 이상 비우고 다시 붙여 넣어 주세요."; exit 1; }
curl -fsSL https://pixi.sh/install.sh | sh
export PATH="$HOME/.pixi/bin:$PATH"
pixi global install git nodejs uv
[ -d "$HOME/microduck-lab" ] || git clone https://github.com/jonathanhawkins/microduck-lab "$HOME/microduck-lab"
cd "$HOME/microduck-lab"
git checkout -q a5d17ab    # 영상에서 쓴 버전으로 고정
sed -i.bak 's/"animate": body is not None and/"animate": ready and/' microduck_local/src/microduck_local/lab/robots.py && rm -f microduck_local/src/microduck_local/lab/robots.py.bak    # 오리가 안 보이는 문제 수정
./scripts/setup.sh
echo; echo "설치가 끝났습니다. 이제 2번 코드를 붙여 넣으세요."
