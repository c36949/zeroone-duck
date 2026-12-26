# 로봇을 학습시켰습니다 — 따라 하기 코드

제로원 ZER01NE 영상 「로봇을 학습시켰습니다」에 나온 코드입니다. 로봇이 없어도 됩니다. 할 일은 복사와 붙여 넣기뿐입니다.

- 1번~4번은 전부 무료입니다. 맥에서 확인했고, 여유 공간이 5GB쯤 필요합니다.
- 5번~6번은 컴퓨터를 빌리는 코드라서 돈이 듭니다. 안 해도 됩니다.

**커맨드 + 스페이스 → "터미널" → 엔터**로 터미널을 열고, 순서대로 붙여 넣으세요.

## 내 컴퓨터로 가르치기 (무료)

**1번. 설치하기** (인터넷 속도에 따라 7분~15분)
```
curl -fsSL https://raw.githubusercontent.com/c36949/zeroone-duck/main/1-install.sh | sh
```
**2번. 오리 움직이기** (이 창은 끄지 마세요)
```
curl -fsSL https://raw.githubusercontent.com/c36949/zeroone-duck/main/2-duck.sh | sh
```
**3번. 화면 켜기** (커맨드 + N으로 터미널을 하나 더 열고 붙여 넣으세요)
```
curl -fsSL https://raw.githubusercontent.com/c36949/zeroone-duck/main/3-screen.sh | sh
```
그다음 인터넷 창에서 http://localhost:63317 을 엽니다.

**4번. 플라밍고처럼 한 발로 서기 연습시키기** (커맨드 + N으로 하나 더 열고 붙여 넣으세요)
```
curl -fsSL https://raw.githubusercontent.com/c36949/zeroone-duck/main/4-flamingo.sh | sh
```
연습은 매번 조금씩 다르게 진행되어서, 결과가 영상과 똑같지 않을 수 있습니다. 잘 안 되면 한 번 더 붙여 넣으세요.

## 컴퓨터를 빌려서 가르치기 (유료, 한 번에 0.5달러쯤)

1. 가입하기: https://huggingface.co/join
2. 충전하기: https://huggingface.co/settings/billing

**5번. 내 컴퓨터 연결하기**
```
curl -fsSL https://raw.githubusercontent.com/c36949/zeroone-duck/main/5-login.sh | sh
```
엔터를 한 번 누르면 여덟 글자가 나옵니다. https://huggingface.co/device 에 넣고, **첫 번째 네모 칸(Jobs)을 체크**한 뒤 Authorize를 누르세요. 여덟 글자는 5분이 지나면 못 씁니다. 그때는 5번을 다시 붙여 넣으면 됩니다.

**6번. 빌린 컴퓨터에서 백덤블링 연습시키기**
```
curl -fsSL https://raw.githubusercontent.com/c36949/zeroone-duck/main/6-cloud.sh | sh
```
끝나면 바탕화면에 `백덤블링.mp4`가 생깁니다. 처음부터 가르치는 것이 아니라, 공개된 백덤블링 학습 결과를 이어받아 더 연습시킵니다. 1시간이 지나면 저절로 꺼지게 해 두었습니다(최대 0.8달러쯤). 요금은 바뀔 수 있으니 충전 화면에서 확인하세요.

## 남이 가르친 재주 가져오기 (무료, 설치 없음)

주소를 누르고 주황색 버튼(WADDLE IN)을 누르면 됩니다.

- 플라밍고 서기: https://pollen-robotics-microduck-simulator.hf.space/?move=RemiFabre%2Fmicroduck-flamingo-cycle
- 백덤블링: https://pollen-robotics-microduck-simulator.hf.space/?move=HannesVonEssen%2Fmicroduck-backflip
- 전력 질주: https://pollen-robotics-microduck-simulator.hf.space/?move=HannesVonEssen%2Fmicroduck-running
- 깡충 뛰기 (R 누르기): https://pollen-robotics-microduck-simulator.hf.space/?move=joanfox%2Fmicroduck-happy-hop
- 모이 쪼기 (R 누르기): https://pollen-robotics-microduck-simulator.hf.space/?move=tfrere%2Fmicroduck-move-hen-pecking-seeds
- 춤추기 (R 누르기): https://pollen-robotics-microduck-simulator.hf.space/?move=kramp%2Fmicroduck-groove
- 옆으로 구르기 (R 누르기): https://pollen-robotics-microduck-simulator.hf.space/?move=guang384%2Fmicroduck-side-roll-right

"R 누르기"라고 적힌 재주는 키보드의 R을 누를 때마다 한 번씩 합니다. 2026년 12월 27일에 하나씩 눌러서 움직이는 것을 확인했습니다.

구경만 하기:
- 양말 줍기: https://huggingface.co/cagataydev/microduck-sock-pick
- 부리로 공 던지기: https://huggingface.co/q2p/microduck-beak-throw

진짜 오리에 넣기: https://huggingface.co/spaces/pollen-robotics/microduck-policy-playground

## 눈 가르치기 (무료, 가입 없음)

https://teachablemachine.withgoogle.com/train/image

## 출처
- 연습장: [jonathanhawkins/microduck-lab](https://github.com/jonathanhawkins/microduck-lab) (Apache-2.0)
- 백덤블링 원본 학습 결과: [HannesVonEssen/microduck-backflip](https://huggingface.co/HannesVonEssen/microduck-backflip) (Apache-2.0)
- 로봇: Pollen Robotics Microduck
- 이 저장소의 코드도 Apache-2.0입니다.
