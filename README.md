# RVC Voice Conversion Study

**Applio NoUI 기반 AI 음성 변환 모델 학습 및 보안 탐구**

`Google Colab` · `Python` · `RVC` · `Applio` · `Audio Security`

소프트웨어학부 개인 프로젝트 · 원본 실험 기록: 2025년 11~12월 · 문서화: 2026년 12월

## Overview

인공지능이 음성의 특징을 어떻게 학습하고 변환할 수 있는지 탐구하기 위해 오픈소스 Applio/RVC를 활용하여 개인 학습 실험을 진행했다. GUI 환경 대신 Google Colab의 NoUI 노트북을 활용해 데이터 준비, 전처리, 특징 추출, 학습, 모델 내보내기까지의 과정에 접근했다. 이 과정에서 음성 변환 기술의 편리함과 동시에 음성 위변조, 타인 사칭 등 보안 문제에도 관심을 갖게 되었다.

## Key findings

| 데이터셋 | 모델 산출물 확인 | 실험 횟수 |
|---|---|---|
| 35개 WAV · 약 49.9 MB | 100 / 200 / 250 epoch로 표기된 파일 | 3회 |

> 데이터셋 크기는 Drive의 표시값을 합산한 근사치다. 세 실험의 모델 파일, 인덱스 및 ZIP 존재를 확인했다. 정량적 성능 평가나 학습 성공의 독립적인 검증은 진행하지 않았다.

## Workflow

```mermaid
graph LR
    A[Dataset] --> B[Preprocessing]
    B --> C[Feature extraction]
    C --> D[Model training]
    C --> E[Index generation]
    D --> F[Export artifacts]
    E --> F
    F --> G[Evaluation and security review]
```

확인한 노트북 설정에서는 ContentVec 기반 특징 추출, RMVPE 피치 추출, HiFi-GAN 보코더, 40 kHz 모델 설정을 사용한다. 한 노트북의 설치 코드는 Applio 3.6.0과 Python 3.11 환경을 지정한다.

## Experiment summary

| Run | Epoch | Batch size | 증거 |
|---|---:|---:|---|
| 01 | 100 | 미확인 | 모델 파일 · 인덱스 · ZIP |
| 02 | 200 | 10 | 모델 파일 · 인덱스 · ZIP · 노트북 설정 |
| 03 | 250 | 8 | 모델 파일 · 인덱스 · ZIP · 노트북 설정 |

200 epoch와 250 epoch의 배치 크기도 다르므로 학습 횟수만의 영향을 검증한 통제 실험은 아니다. 파일 존재와 모델 품질은 구분한다.

## Repository

| 파일 | 내용 |
|---|---|
| [docs/experiment-log.md](docs/experiment-log.md) | 데이터셋·학습 설정·산출물의 확인 기록 및 한계 |
| [notebooks/experiment-review.ipynb](notebooks/experiment-review.ipynb) | 확인한 메타데이터를 비교하는 Jupyter 분석 노트북 |
| [.gitignore](.gitignore) | 원본 음성, 가중치, 인증정보 및 실행 산출물 제외 규칙 |

분석 노트북은 원본 Applio 학습 코드가 아니라 실제 설정과 메타데이터를 기반으로 별도로 정리한 문서·코드다. Python 코드 셀은 데이터셋 및 실험 정보를 출력하며 학습·음성 변환을 수행하지 않는다.

## Security & Responsible AI

- 음성 변환 기술은 타인의 목소리를 모방하거나 음성 기반 인증을 위협하는 데 악용될 가능성이 있어 원본 음성, 가중치 및 인덱스는 보관만 하고 배포하지 않는다.
- 공개 시연과 추가 학습에는 직접 녹음한 음성이나 명시적으로 사용 허가를 받은 음성만 활용한다.
- 개인 경로, 인증정보, 개인 Drive 링크를 제거하고 문서와 비식별 실험 정보만 정리한다.
- 후속 학습 목표: 음성 위변조의 탐지 원리, 생체 인증의 취약성, 데이터 보호 및 안전한 개발 환경을 조사한다.

## Attribution and contribution

- [Applio](https://github.com/iahispano/Applio): 사용한 오픈소스 음성 변환 도구
- [RVC](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI): 기반 기술
- 개인 작업: 오픈소스 및 실행 환경 탐색, 데이터 준비, 학습 실험, 설정 변경 및 모델 산출물 관리
- 문서와 분석 노트북: 사용자 제공 자료를 근거로 AI의 지원을 받아 작성한 검토용 정리. 원본 학습 코드를 직접 개발했다고 주장하지 않는다.

**Status:** 포트폴리오 검토 중 · 실제 추론 결과와 원본 로그의 추가 검증 예정.
