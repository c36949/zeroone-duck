#!/bin/sh
# 2번: 오리를 움직이는 창입니다. 끄지 말고 그대로 두세요.
export PATH="$HOME/.pixi/bin:$PATH"
cd "$HOME/microduck-lab/microduck_local" && exec uv run duck-lab ../microduck/policies/alpha_walking.onnx
