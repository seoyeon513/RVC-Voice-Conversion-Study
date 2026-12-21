# RVC Voice Conversion Study

**AI 음성 변환 개인 프로젝트 | 2025년 11월 말–12월 (약 한 달)**

Google Colab · Applio NoUI · RVC · Python

[학습 과정 한눈에 보기](notebooks/workflow.md) · [실행 기록](results/README.md) · [실험별 설정과 결과](docs/experiment-log.md)

## 프로젝트를 시작한 이유

AI 커버 음원을 듣다가 목소리의 특징을 어떻게 바꿀 수 있는지 궁금해졌다. 직접 음성 샘플 35개를 편집하고 Google Colab에서 모델을 세 번 학습시켰다. 처음에는 학습을 오래 할수록 자연스럽게 들릴 거라고 생각했는데, 막상 들어 보니 가장 적게 학습한 모델의 소리가 제일 마음에 들었다.

## 직접 진행한 과정

1. **실행 환경 구성** — 처음 사용한 노트북에서 설치 오류가 반복됐다. 영어로 자료를 찾아 [Applio](https://github.com/IAHispano/Applio)의 NoUI 노트북을 선택하고 Colab에 Google Drive를 연결했다.
2. **데이터 준비와 학습** — 음성을 분리하고 하나씩 편집해 WAV 파일 35개(약 49.9 MB)를 준비했다. Drive에서 데이터를 불러와 전처리와 특징 추출을 거친 뒤 [RVC](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI) 기반 모델을 100, 200, 250 epoch까지 각각 학습시키고 가중치와 인덱스를 저장했다.
3. **추론과 비교** — 저장한 모델을 불러와 음성을 변환하고, 결과를 직접 들으면서 목소리의 선명도와 잡음에 어떤 차이가 있는지 비교했다.

## 세 모델을 들어 보니

| Epoch | Step | Batch size | 당시 청취 소감 |
|---:|---:|---:|---|
| 100 | 2,000 | 미확인 | 조금 먹먹하고 흐릿했지만 셋 중 가장 마음에 들었다. |
| 200 | 3,200 | 10 | 100 epoch 모델보다 잡음이 더 들렸다. |
| 250 | 4,750 | 8 | 기계음과 잡음이 더 두드러졌다. |

입력 음성과 배치 크기 등 실험 조건이 달랐고 음질을 수치로 평가하지 않았다. 그래서 잡음이 늘어난 이유를 학습 횟수나 과적합으로 단정하기 어렵다. 다시 실험한다면 같은 학습 과정에서 여러 시점의 모델을 저장하고 동일한 음성을 변환해 비교해 보고 싶다.

## 목소리만으로 상대를 믿을 수 있을까?

음성 처리를 처음 접한 나도 공개된 도구로 목소리를 바꿀 수 있었다. 가족이나 지인의 목소리로 전화가 온다면 나도 별다른 의심 없이 상대를 믿을 수 있겠다는 생각이 들었다. 이 경험을 계기로 음성 사칭과 위변조 탐지, 본인 확인 방법에 관심이 생겼다.

## 실험 자료

| 내용 | 관련 기록 |
|---|---|
| 데이터와 모델 | [데이터 준비](dataset/README.md) · [전처리 결과와 설정값](docs/source-artifacts.md) · [모델 파일 구성](models/README.md) · [실험 수치 CSV](models/training_runs.csv) |
| 노트북과 코드 | [원본 노트북 구성](notebooks/notebook-guide.md) · [도구와 코드 출처](code/README.md) · [프로젝트 구조](docs/architecture.md) · [재구성한 Colab 노트북](notebooks/colab_workflow.ipynb) |
| 사후 분석 | [실험 비교 노트북](notebooks/experiment-review.ipynb) · [학습 단계 비교](code/compare_runs.py) · [데이터 분석](code/analyze_dataset.py) · [설정값 확인](code/validate_config.py) |

<details>
<summary>실행 기록과 공개 범위</summary>

100 epoch 학습은 2,000 step에서 완료됐다. 최종 generator loss는 22.586이었고 최저 기록은 85 epoch, 1,699 step에서 18.005였다. 별도의 음성 변환 화면에는 처리 시간 23.95초와 출력 길이 3분 19초가 표시됐다. 이때 사용한 모델 버전은 확인하지 못했다.

학습과 추론에는 기존 오픈소스 노트북을 사용했다. 문서 정리, 사후 분석 코드 작성, Colab 노트북 재구성에는 AI의 도움을 받았다. 재구성한 노트북은 실제 실행 검증을 거치지 않았으며 별도의 환경 설정과 사용 허가를 받은 음성이 필요하다.

음성 사용 및 배포 권한을 확인하지 못해 원본 음성, 모델 가중치, 인덱스, 결과 음원과 영상, 식별 가능한 캡처와 공유 링크는 공개하지 않는다. 후속 실험에는 직접 녹음하거나 명시적으로 허가받은 음성을 사용할 계획이다. [공개 제외 파일 규칙](.gitignore)

</details>
