# Applio NoUI Notebook Guide

**개인 프로젝트에서 사용한 원본 Colab 노트북의 구성 및 활용 기록**

[200 epoch 공개본](Applio_NoUI_200e.ipynb) · [250 epoch 공개본](Applio_NoUI_250e.ipynb)

2025년 12월에 사용한 두 노트북의 셀 순서와 실험 설정을 유지했다. 개인 경로와 모델명을 바꾸고 모델 링크를 비웠다. 파일 삭제가 가능한 Drive 동기화와 빈 링크로 실행하는 다운로드를 차단했다.

## 1. 도구를 선택한 이유

별도의 GPU 장비 없이 음성 변환 모델 학습을 경험하기 위해 Google Colab을 사용했다. 초기에는 다른 해외 노트북과 Python 환경 구성을 시도했으나 설치 과정에서 오류가 발생했다. 이후 영어로 자료를 찾아 RVC 및 Applio NoUI를 발견했다. Applio NoUI는 실행 셀과 설정 인터페이스가 이미 구성되어 있었고 기존 시도보다 오류가 적었다고 회고한다.

## 2. 원본 노트북의 구조

확인한 두 노트북 모두 17개 셀(텍스트 셀 4개, 코드 셀 13개)을 포함한다. 사전 학습 자료 관련 셀과 학습 셀의 순서가 일부 다르다.

| 구분 | 원본 노트북에서 확인한 섹션 | 역할 |
|---|---|---|
| 소개 | Applio NoUI, Acknowledgments, Disclaimer | 사용 도구와 기여자, 이용 조건 안내 |
| 환경 | Install Applio, Mount Google Drive, Setup runtime environment | 실행 환경과 보관 공간 관련 기능 |
| 추론 | Infer, Sync with Google Drive, Download model, Run Inference | 보관된 모델 및 기존 추론 기능 관련 섹션 |
| 후처리 | Enable post-processing effects for inference | 출력 후처리 기능 관련 섹션 |
| 데이터·특징 | Setup model parameters, Preprocess Dataset, Extract Features, Generate index file | 학습 입력과 특징 처리 관련 섹션 |
| 학습 | Start Training, Download Pretraineds | 학습 상태와 관련 설정·자원 관리 |
| 산출물 | Export model | 모델 내보내기 관련 섹션 |

기존 도구의 기능을 관찰하고 활용한 것으로, 해당 기능이나 기반 알고리즘을 직접 구현한 것이 아니다.

## 3. 확인 근거와 역할 구분

| 자료 | 확인 범위 |
|---|---|
| 노트북 A | 250 epoch 설정이 저장되어 있음 |
| 노트북 B | 200 epoch 설정이 저장되어 있음 |
| 런타임 표시 | 두 노트북에 T4가 표시됨(실행 당시 실제 GPU는 미확인) |
| 파일 목록 | 학습 실험 100/200/250 epoch 산출물의 존재 |
| 캡처 | 100 epoch 학습 완료 및 별도의 음성 변환 완료 메시지 |

구체적인 실험 수치와 청취 관찰은 [실험 기록](../docs/experiment-log.md)에서 확인할 수 있다. [실험 분석 노트북](experiment-review.ipynb)은 원본 NoUI 학습 스크립트가 아닌 메타데이터 비교용 별도 문서이다.

## 4. 기여 및 공개 범위

- 직접 수행: 자료 탐색, 데이터 준비, Colab 환경 및 기존 도구 활용, 학습·추론 실험, 산출물 보관, 비교 청취 및 회고.
- 외부 제공: Applio NoUI 원본 노트북, 기존 RVC 기반 코드, 사전 학습 자료와 각 기능.
- 재배포하지 않는 정보: 개인 경로가 남은 학습 노트북 원본, 개인 공유 링크, 학습된 가중치 및 인덱스.

## References

- [Applio GitHub](https://github.com/IAHispano/Applio)
- [Applio Terms of Use](https://github.com/IAHispano/Applio/blob/main/TERMS_OF_USE.md) — 원본 노트북에 연결된 이용 조건 안내
- [RVC project](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI)

> 원본 노트북 화면과 본인의 회고를 AI의 도움으로 문서화했다. 기존 노트북의 작성자 및 기여자의 작업을 본인이 작성한 것으로 표현하지 않는다.
