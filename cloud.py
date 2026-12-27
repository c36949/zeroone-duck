"""빌린 컴퓨터(허깅페이스 L4)에서 백덤블링을 이어서 연습시키고, 결과 영상을 내려받습니다.
출발점: HannesVonEssen/microduck-backflip (Apache-2.0)이 공개한 뇌."""
import os, shutil, subprocess, sys, time
from huggingface_hub import HfApi, Volume, get_token

ITER, DUCKS, LIMIT = os.environ.get("ITER", "300"), os.environ.get("DUCKS", "4096"), "1h"
if not get_token(): sys.exit("5번 코드로 허깅페이스에 먼저 연결해 주세요.")
api = HfApi(); name = time.strftime("backflip-%m%d-%H%M"); bucket = api.whoami()["name"] + "/duck-train"
api.create_bucket(bucket, private=True, exist_ok=True)      # 결과를 담아 둘 나만 보는 보관함

SCRIPT = r"""
set -eo pipefail
export DEBIAN_FRONTEND=noninteractive WANDB_MODE=disabled MUJOCO_GL=egl UV_LINK_MODE=copy
O=/out/$RUN; mkdir -p $O; echo "준비" > $O/step
apt-get update -qq; apt-get install -qq -y --no-install-recommends git curl ca-certificates libegl1 libgl1 libglib2.0-0 ffmpeg >/dev/null
curl -LsSf https://astral.sh/uv/0.11.30/install.sh | sh >/dev/null; export PATH=/root/.local/bin:$PATH
git clone -q https://github.com/Vottivott/microduck-playground /work; cd /work; git checkout -q b6aed572587b52e41a452a9b2be517c95d2b3d96
uv sync --no-progress 2>&1 | tail -1
curl -fsSL https://huggingface.co/HannesVonEssen/microduck-backflip/resolve/6c0f514ba79b1ad789a824963b7c294bf4661076/checkpoint.pt -o /tmp/start.pt
echo "f7e523c19de5cd5e2ced430f3d9bb46bef1ed69ad0003cb45955d56169929cdd  /tmp/start.pt" | sha256sum -c
echo "연습" > $O/step
uv run python scripts/resume_release.py --recipe experiments/parkour/resume.json --profile backflip --checkpoint /tmp/start.pt --output /tmp/res --num-envs $DUCKS --iterations $ITER > /tmp/train.log 2>&1 || { tail -30 /tmp/train.log; exit 1; }
cp /tmp/res/continued.pt $O/; cp /tmp/res/*.onnx $O/ 2>/dev/null || true
echo "촬영" > $O/step
export MICRODUCK_FLIP_DIR=back MICRODUCK_FLIP_H_MIN=0.8 MICRODUCK_FLIP_H_MAX=0.8 MICRODUCK_FLIP_MIDFLIP_PROB=0
cat > /tmp/film.py <<'PY'
import torch
from dataclasses import asdict
from mjlab.envs import ManagerBasedRlEnv
from mjlab.rl import RslRlVecEnvWrapper
from mjlab.tasks.registry import load_env_cfg, load_rl_cfg, load_runner_cls
from mjlab.utils.wrappers import VideoRecorder
from rsl_rl.runners import OnPolicyRunner
import mjlab_microduck.tasks
T = "Mjlab-Flip-MicroDuck"; c = load_env_cfg(T, play=True); a = load_rl_cfg(T)
c.scene.num_envs = 1; c.seed = 7; c.episode_length_s = 20.0; c.events["set_flip_state"].params["midflip_prob"] = 0.0
v = c.viewer; v.width, v.height, v.distance, v.azimuth, v.elevation = 1280, 720, 1.9, 90.0, -8.0
e = ManagerBasedRlEnv(cfg=c, device="cuda:0", render_mode="rgb_array"); n = round(4.0 / e.step_dt)
w = RslRlVecEnvWrapper(VideoRecorder(e, video_folder="/tmp/v", step_trigger=lambda s: s == 0, video_length=n, disable_logger=True), clip_actions=a.clip_actions)
r = (load_runner_cls(T) or OnPolicyRunner)(w, asdict(a), device="cuda:0"); r.load("/tmp/res/continued.pt", map_location="cuda:0"); pi = r.get_inference_policy(device="cuda:0"); o = w.get_observations()
for _ in range(n + 2):
    with torch.no_grad(): o = w.step(pi(o))[0]
w.close()
PY
mkdir -p /tmp/v; uv run python /tmp/film.py > /tmp/v.log 2>&1 || tail -20 /tmp/v.log
f=$(find /tmp/v -name '*.mp4' | head -1); if [ -n "$f" ]; then ffmpeg -v error -y -i "$f" -c:v libx264 -pix_fmt yuv420p $O/backflip.mp4; else echo "촬영 실패"; fi
echo "끝" > $O/step
"""
job = api.run_job(image="pytorch/pytorch:2.5.1-cuda12.4-cudnn9-runtime", command=["bash", "-c", SCRIPT], env=dict(RUN=name, ITER=ITER, DUCKS=DUCKS),
                  flavor="l4x1", timeout=LIMIT, volumes=[Volume(type="bucket", source=bucket, mount_path="/out")])
print(f"컴퓨터를 빌렸습니다. 오리 {DUCKS}마리가 연습합니다. 이 창은 켜 두세요.\n(중간에 멈추려면 https://huggingface.co/settings/jobs 에서 Cancel을 누르세요.)")
t0 = time.time()
while True:
    s = str(api.inspect_job(job_id=job.id).status.stage).split(".")[-1]
    if s in ("COMPLETED", "ERROR", "CANCELED", "DELETED"): break
    print(f"\r{int((time.time()-t0)//60)}분째 연습하고 있습니다...   ", end="", flush=True); time.sleep(20)
if s != "COMPLETED":
    print("\n연습이 중간에 멈췄습니다:", s); [print(x) for x in list(api.fetch_job_logs(job_id=job.id))[-15:]]; sys.exit(1)
def desktop():
    if shutil.which("powershell.exe"):    # 윈도우의 우분투 창이면 윈도우 바탕화면을 찾습니다
        try:
            w = subprocess.run(["powershell.exe", "-NoProfile", "-Command", "[Console]::OutputEncoding=[Text.Encoding]::UTF8;[Environment]::GetFolderPath('Desktop')"], capture_output=True, timeout=30).stdout.decode("utf-8", "ignore").strip()
            d = subprocess.run(["wslpath", "-u", w], capture_output=True, text=True).stdout.strip() if w else ""
            if d and os.path.isdir(d): return d
        except (OSError, subprocess.TimeoutExpired): pass
    return os.path.join(os.path.expanduser("~"), "Desktop")
out = desktop(); os.makedirs(out, exist_ok=True); v = os.path.join(out, "백덤블링.mp4")
os.makedirs(name, exist_ok=True)
files = [f.path for f in api.list_bucket_tree(bucket, prefix=name, recursive=True) if hasattr(f, "size")]
api.download_bucket_files(bucket, files=[(p, v if p.endswith(".mp4") else os.path.join(name, os.path.basename(p))) for p in files])
print(f"\n연습이 끝났습니다. {int((time.time()-t0)//60)}분 걸렸습니다.", "바탕 화면의 '백덤블링.mp4'를 열어 보세요." if os.path.exists(v) else "영상은 못 찍었지만 배운 뇌는 저장했습니다.")
if sys.platform == "darwin" and os.path.exists(v): subprocess.run(["open", v])
