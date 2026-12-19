# RVC Voice Conversion Study

2025년 11~12월, 직접 준비한 음성 데이터를 Google Drive에 저장하고 Google Colab에서 기존 오픈소스 Applio/RVC를 활용해 음성 변환 모델을 학습했다. 학습한 모델을 다시 불러와 새로운 입력 음성을 변환하고 결과를 비교했다.

## 전체 실험 흐름

```mermaid
flowchart TD
 subgraph A[1. Environment Setup]
 A1[Mount Google Drive] --> A2[Setup Colab and Applio]
 end
 subgraph B[2. Model Training]
 B1[Drive dataset] --> B2[Preprocess Dataset]
 B2 --> B3[Extract Features]
 B3 --> B4[Generate index]
 B4 --> B5[Train model with pretrained resources]
 B5 --> B6[Export weights and index]
 end
 subgraph C[3. Inference and Evaluation]
 C1[Load trained model and index] --> C3[Run inference]
 C2[New input audio] --> C3
 C3 --> C4[Output audio and listening comparison]
 end
 A2 --> B1
 B6 --> C1
```

| 단계 | 직접 수행한 작업 | 산출물 |
|---|---|---|
| 환경 구축 | Drive 연동, Colab 실행 환경 구성 | 실행 환경 |
| 모델 학습 | 데이터 준비, 전처리, 특징 추출, 학습 설정 및 실행 | 100/200/250 epoch 모델, 인덱스 |
| 추론 | 학습 모델 불러오기, 입력 음성 변환, 비교 청취 | 변환 음성 및 관찰 기록 |

[코드 노트북](notebooks/colab_workflow.ipynb) · [원본 노트북 구성](notebooks/notebook-guide.md) · [실험 결과](results/README.md)

코드 노트북은 기존 도구를 사용하는 AI 보조 재구성본이며 실행 검증되지 않았다. 원본 음성, 모델 가중치 및 제3자 노트북 전체는 공개하지 않는다.

<details>
<summary>상세 실험 기록 및 저장소 자료</summary>


**AI 음성 변환 개인 프로젝트 | 2025년 11월 말–12월 (약 한 달)**

Google Colab · Applio NoUI · RVC · Python

## 프로젝트를 시작한 이유

AI 커버 음원을 듣다가 음성 변환 기술이 어떻게 작동하는지 궁금해졌다. 소프트웨어를 전공하는 학생으로서 이미 만들어진 모델을 사용하기보다 직접 데이터 준비와 모델 학습 과정을 경험해 보고 싶었다. 별도의 GPU 장비를 구매하지 않고 실험할 방법을 찾아 Google Colab을 활용했다.

처음에는 AI가 추천한 해외 노트북과 직접 환경을 구성하는 방법을 시도했지만 설치 및 실행 오류로 막혔다. 영어로 관련 자료를 검색하다가 RVC와 Applio NoUI를 알게 되었고, 기존에 제공된 학습 노트북을 이용해 모델을 학습하고 결과를 비교했다.

## 프로젝트 한눈에 보기

| 기간 | 데이터 | 학습 실험 | 실행 기록 |
|---|---|---|---|
| 약 1개월 | WAV 35개 (약 49.9 MB) | 100, 200, 250 epoch | 모델 3개 산출물, 100 epoch 학습 완료 로그, 음성 변환 완료 로그 |

## 진행 과정

1. 음성 변환 기술과 무료 GPU 실행 환경 조사
2. 음성 샘플 35개의 개별 편집, 전처리 및 파일 형식 변환
3. 초기 노트북 설치 오류 경험 후 Applio NoUI 발견
4. Colab에서 세 가지 학습 실험 진행 및 Drive에 산출물 보관
5. 추론 결과를 직접 청취하고 음질 차이를 비교
6. 영상 편집까지 경험

사용한 주요 도구: Bandicam, LALAL.AI, Vocal Remover, Google Colab, Applio NoUI, Google Drive, Filmora.

## 실제 실험 결과

| 모델 | Epoch | 파일명 기준 Step | Batch size | 주관적 청취 소감 |
|---|---:|---:|---:|---|
| 01 | 100 | 2,000 | 미확인 | 다소 먹먹하고 흐릿했지만 개인적으로 가장 선호 |
| 02 | 200 | 3,200 | 10 | 잡음이 증가한 느낌 |
| 03 | 250 | 4,750 | 8 | 기계음과 잡음이 상대적으로 더 느껴짐 |

처음에는 학습을 많이 할수록 음성이 더 자연스러워질 줄 알았다. 그런데 직접 들어 보니 오히려 100 epoch 모델의 결과가 가장 마음에 들었다. 과적합 때문일 수도 있겠다고 생각했지만, 입력 음성과 학습 설정을 모두 동일하게 맞춘 실험은 아니었고 별도의 평가 지표도 사용하지 않았기 때문에 정확한 원인은 알 수 없다.

### 확인 가능한 실행 기록

- **100 epoch 학습 완료:** 2,000 step, 최종 generator loss 22.586, 최저 기록 18.005 (epoch 85, step 1699).
- **음성 변환 완료:** 저장된 실행 화면에는 23.95초의 변환 소요 시간과 3분 19초의 출력 음원 길이가 표시된다. 사용된 모델 버전은 미확인이다.
- 세 모델의 가중치·인덱스·내보낸 ZIP 파일의 존재도 확인했다.

위 수치는 당시 찍어 둔 캡처와 Drive 화면을 다시 확인해 정리했다. 아직 같은 조건에서 실험을 다시 진행하거나 음질을 객관적으로 평가하지는 않았다. 자세한 내용은 [실험 기록](docs/experiment-log.md)에 정리했다.

## 실험하면서 어려웠던 점

- 초기 노트북에서 Python 환경 설정이 잘 되지 않아 다른 자료를 찾아 실행 환경을 바꿨다.
- 데이터 35개를 하나씩 편집하는 과정에 시간이 많이 들었다.
- 긴 학습 과정에서 Colab 런타임 중단을 경험했다.
- 학습 횟수를 늘린다고 무조건 결과가 좋아지는 것은 아니었다. 이후 인공지능 수업을 들으면서 당시 실험 결과를 다시 생각해 보게 되었다.

## 정보보안에 대한 관심

직접 음성 변환 기술을 경험하면서 타인의 음성을 모방하는 도구가 쉽게 접근 가능한 경우 음성 사칭, 보이스피싱, 음성 인증 등과 관련한 문제가 생길 수 있겠다고 생각했다. 앞으로는 음성 위변조를 탐지하는 방법과 안전한 인증 기술에 대해 공부하고 싶다.

과거 실험의 음성 사용 및 배포 권한은 확인되지 않았으므로 원본 음성, 모델 가중치, 인덱스, 결과 음원·영상, 식별 가능한 캡처와 공유 링크는 이 저장소에서 배포하지 않는다. 후속 실험은 직접 녹음하거나 명시적으로 허가받은 음성으로 진행할 계획이다.

## Repository

- [results/README.md](results/README.md): 실제 실행 화면 3장의 익명화된 기록 및 프로젝트 구조도

- [models/training_runs.csv](models/training_runs.csv): 기존 실험에서 확인한 모델별 수치 데이터
- [code/compare_runs.py](code/compare_runs.py): CSV를 읽고 학습 step을 비교하는 Python 시각화 코드 (문서 정리 단계에서 AI 도움으로 추가, 원본 학습 코드는 아님)

- [code/README.md](code/README.md): 원본 프로젝트 출처 및 코드 구성
- [models/README.md](models/README.md): 세 학습 모델의 파일 크기와 산출물 기록

- [dataset/README.md](dataset/README.md): 데이터셋의 구성, 준비 경험, 메타데이터와 공개 범위
- [notebooks/notebook-guide.md](notebooks/notebook-guide.md): 실제 Applio NoUI 노트북의 구성 및 본인 기여 범위
- [docs/experiment-log.md](docs/experiment-log.md): 원본 화면에서 확인한 실험 설정, 결과 및 한계
- [notebooks/experiment-review.ipynb](notebooks/experiment-review.ipynb): 실험 메타데이터 비교용 Jupyter 노트북 (학습·추론 코드는 아님)
- [.gitignore](.gitignore): 원본 음성, 가중치 및 민감한 실행 산출물 제외 규칙

이 저장소는 실행 가능한 음성 모델을 배포하는 것이 아니라 개인 학습 프로젝트를 문서화한 것이다.

## Attribution

- [Applio](https://github.com/iahispano/Applio), [RVC](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI): 활용한 오픈소스 도구 및 기반 기술
- 직접 진행한 작업: 자료 탐색, 데이터 편집, 도구 활용, 학습·추론 실험, 비교 청취 및 산출물 관리
- 당시 실험하면서 남긴 자료와 기억을 바탕으로 작성했으며, 문서 정리에는 AI의 도움을 받았다. 기존 학습 노트북을 활용한 프로젝트로, RVC 알고리즘이나 원본 학습 코드를 직접 개발한 것은 아니다.


## 실제 학습 산출물 분석

[설정 및 데이터 전처리 기록](docs/source-artifacts.md) — 35개 원본 번호, 128개 음성 조각, 4분 48초 데이터와 실제 모델 설정값.

## Workflow & local analysis

- [Architecture](docs/architecture.md)
- [Colab workflow map](notebooks/workflow.md)
- [Dataset analysis script](code/analyze_dataset.py)
- [Configuration validation script](code/validate_config.py)

Run from the repository root: `python code/analyze_dataset.py` and `python code/validate_config.py`. These are AI-assisted post-experiment utilities, not original RVC training code.

## Colab code workflow

[Open the reconstructed Colab notebook](notebooks/colab_workflow.ipynb) — AI-assisted code organized from Drive mounting to inference, using recorded settings and upstream Applio. Not the original notebook; requires upstream environment setup and authorized audio. Not runtime-tested.


</details>
