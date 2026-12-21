# RVC Voice Conversion Study

**AI 음성 변환 개인 프로젝트** · 2025년 11월 말–12월 · Google Colab · Applio NoUI

AI 커버를 듣다가 노래하는 사람의 목소리를 어떻게 바꾸는지 궁금해졌다. 직접 편집한 WAV 파일 35개로 RVC 모델을 세 번 학습시켰다. 오래 학습할수록 목소리가 선명해질 줄 알았는데, **100 epoch 모델의 목소리가 가장 마음에 들었다.**

![직접 편집한 WAV 35개의 길이와 샘플링 레이트](assets/clip-duration.svg)

[데이터셋 통계](dataset/README.md) · [학습 설정](models/observed_config.json) · [모델 정보](models/observed_model_info.json)

## 세 모델은 어떻게 들렸을까?

| 학습 횟수 | Step | 변환한 음성을 듣고 느낀 차이 |
|---:|---:|---|
| 100 epoch | 2,000 | 목소리가 조금 먹먹하고 흐릿했지만 셋 중 가장 듣기 좋았다. |
| 200 epoch | 3,200 | 100 epoch 때보다 잡음이 더 들렸다. |
| 250 epoch | 4,750 | 잡음에 기계음까지 두드러졌다. |

과적합이었을까? 모델마다 입력한 음원이 일부 달랐고, 200 epoch와 250 epoch 실험은 배치 크기도 각각 10과 8로 달랐다. 당시 청취 소감만으로는 잡음이 늘어난 원인을 가려내기 어렵다.

다시 실험한다면 한 번의 학습에서 100·200·250 epoch마다 모델을 저장하고, 같은 말소리와 노래를 각각 변환해 비교해 보고 싶다.

## 음성 35개를 준비하고 첫 모델을 저장하기까지

말소리와 노래를 하나씩 편집해 WAV 35개를 준비했다. 전처리 후에는 [음성 조각 128개](dataset/segment_counts.csv)가 나왔다.

처음 쓴 Colab 노트북은 설치 단계에서 계속 오류가 났다. 영어로 자료를 찾아 [Applio](https://github.com/IAHispano/Applio) NoUI로 옮겼고, Google Drive에 올린 음성을 불러와 전처리와 특징 추출을 진행했다. 학습 도중 Colab 런타임이 중단되기도 했다. 처음으로 학습을 마쳤을 때는 완료 메시지가 반가워서 화면을 캡처해 뒀다.

```text
Training has been successfully completed with 100 epoch, 2000 steps and 22.586 loss gen.
```

Drive에 저장된 모델 가중치(`.pth`)와 인덱스(`.index`)를 확인한 뒤, 추론 단계에서 모델을 불러와 다른 음성을 변환했다.

[학습부터 추론까지 한눈에 보기](notebooks/workflow.md) · [실행 화면 기록](results/README.md) · [세 실험의 설정 비교](docs/experiment-log.md)

## 목소리만으로 상대를 믿을 수 있을까?

음성 처리를 처음 접한 나도 공개된 도구로 목소리를 바꿀 수 있었다. 그러고 나니 가족이나 친구의 목소리로 전화가 왔을 때 내가 과연 의심부터 할까 싶었다. 이 경험을 계기로 음성 사칭을 어떻게 탐지하고 통화 상대의 신원을 어떻게 확인할 수 있을지 궁금해졌다.

<details>
<summary>데이터 · 모델 · 노트북 · 분석 코드</summary>

- [데이터 준비](dataset/README.md) · [전처리 결과와 설정값](docs/source-artifacts.md) · [모델 파일 구성](models/README.md) · [실험 수치 CSV](models/training_runs.csv)
- [원본 노트북 구성](notebooks/notebook-guide.md) · [도구와 코드 출처](code/README.md) · [프로젝트 구조](docs/architecture.md) · [재구성한 Colab 노트북](notebooks/colab_workflow.ipynb)
- [실험 비교 노트북](notebooks/experiment-review.ipynb) · [학습 단계 비교](code/compare_runs.py) · [데이터 분석](code/analyze_dataset.py) · [설정값 확인](code/validate_config.py)

학습과 추론에는 [RVC](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI) 기반의 Applio NoUI 노트북을 사용했다. 문서 정리, 사후 분석 코드 작성, 노트북 재구성에는 AI의 도움을 받았다. 재구성한 노트북은 실행 검증을 거치지 않았다.

</details>

음성 사용·배포 권한을 확인하지 못해 원본 음성, 변환 결과, 모델 가중치와 인덱스, 식별 가능한 캡처 및 공유 링크는 공개하지 않는다. 후속 실험에는 직접 녹음하거나 사용 허가를 받은 음성을 쓸 계획이다.
