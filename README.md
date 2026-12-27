# 로봇을 학습시켰습니다 — 따라 하기 코드

제로원 ZER01NE 영상 「로봇을 학습시켰습니다」에 나온 코드입니다. 로봇이 없어도 됩니다. 할 일은 복사와 붙여 넣기뿐입니다.

- 1번~4번은 전부 무료입니다. 애플 실리콘 맥(M1 이후)에서 확인했고, 여유 공간이 5GB쯤 필요합니다.
- 가상 훈련장은 개인 개발자가 공개한 무료 프로그램 [microduck-lab](https://github.com/jonathanhawkins/microduck-lab)입니다. 로봇 제조사의 공식 프로그램은 아닙니다.
- 5번~6번은 컴퓨터를 빌리는 코드라서 돈이 듭니다. 안 해도 됩니다.

**맥:** 커맨드 + 스페이스 → "터미널" → 엔터로 터미널을 열고, 순서대로 붙여 넣으세요.

**윈도우:** 여유 공간이 15GB쯤 필요합니다. 깃허브의 윈도우 컴퓨터(우분투)에서 1번~4번 설치와 화면 열기, 연습 시작을 확인했습니다.
1. 시작 메뉴에서 PowerShell을 찾아 오른쪽 클릭 → "관리자 권한으로 실행"을 누릅니다.
2. `wsl --install`을 붙여 넣고 엔터를 누른 뒤, 끝나면 컴퓨터를 다시 시작합니다.
3. 시작 메뉴에서 Ubuntu를 열고 사용자 이름과 비밀번호를 새로 만듭니다. 비밀번호는 쳐도 화면에 안 보이는 것이 정상입니다.
4. 그 Ubuntu 창에 아래 1번부터 붙여 넣습니다. 새 창이 필요하면 Ubuntu를 하나 더 엽니다.

## 내 컴퓨터로 가르치기 (무료)

**1번. 설치하기** (인터넷 속도에 따라 7분~15분)
```
curl -fsSL https://raw.githubusercontent.com/c36949/zeroone-duck/main/1-install.sh | sh
```
**2번. 오리 움직이기** (이 창은 끄지 마세요)
```
curl -fsSL https://raw.githubusercontent.com/c36949/zeroone-duck/main/2-duck.sh | sh
```
**3번. 화면 켜기** (**새 터미널 창**에 붙여 넣으세요. 맥은 커맨드 + N, 윈도우는 Ubuntu를 하나 더 열기)
```
curl -fsSL https://raw.githubusercontent.com/c36949/zeroone-duck/main/3-screen.sh | sh
```
그다음 인터넷 창에서 http://localhost:63317 을 엽니다.

**4번. 제가 가르친 플라밍고 오리 넣기** (**새 터미널 창**에 붙여 넣으세요)
```
curl -fsSL https://raw.githubusercontent.com/c36949/zeroone-duck/main/4-flamingo.sh | sh
```
1. 2번 창에서 컨트롤 + C를 눌러 끄고, 2번 코드를 다시 붙여 넣습니다.
2. 인터넷 창을 새로 고칩니다.
3. 오른쪽 위 **policies**를 누르고 **제로원이 가르친 플라밍고**를 누릅니다.
4. 화면 가운데 **오리를 한 번 누릅니다.** 오리가 한 발로 섭니다. 가끔 넘어지기도 합니다.

**직접 연습시키기** (코드 없이 버튼만 누릅니다)
1. 오른쪽 아래 **teach**를 누릅니다.
2. 가르칠 동작을 누르면 연습이 바로 시작됩니다. 처음에는 **stand on one leg**(한 발로 서기)가 쉽습니다.
3. 연습량을 바꾸려면 동작을 누르기 전에 **practice**를 누르고 1M(100만 번)~8M(800만 번) 중에서 고릅니다.

연습은 매번 조금씩 다르게 진행되어서 결과가 영상과 똑같지 않을 수 있습니다. **stand like a flamingo**(플라밍고처럼 서기)는 어려워서, 처음부터 연습시키면 실패할 때가 더 많습니다.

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
연습은 빌린 컴퓨터에서 하고, 끝나면 연습한 오리의 모습을 찍은 영상 `백덤블링.mp4`를 내 바탕화면으로 보내 줍니다. 처음부터 가르치는 것이 아니라, 공개된 백덤블링 학습 결과를 이어받아 더 연습시킵니다. 1시간이 지나면 저절로 꺼지게 해 두었습니다(최대 0.8달러쯤). 요금은 바뀔 수 있으니 충전 화면에서 확인하세요.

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
