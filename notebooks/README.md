# Applio NoUI 실험 노트북

| 저장된 설정 | [200 epoch](Applio_NoUI_200e.ipynb) | [250 epoch](Applio_NoUI_250e.ipynb) |
|---|---|---|
| Colab에서 열기 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/seoyeon513/RVC-Voice-Conversion-Study/blob/main/notebooks/Applio_NoUI_200e.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/seoyeon513/RVC-Voice-Conversion-Study/blob/main/notebooks/Applio_NoUI_250e.ipynb) |
| 배치 크기 | 10 | 8 |
| 저장 간격 | 50 epoch | 10 epoch |
| 전처리 효과 · 잡음 제거 | 켬 | 끔 |
| 추론 음성 정리 (`clean_audio`) | 끔 | 켬 |

두 실험은 입력 음성과 잡음 처리 설정도 달랐다. 들리는 잡음 차이를 학습 횟수만으로 설명하기 어렵다. 두 파일 모두 실행 출력이 없어 실제 적용 여부는 확인할 수 없다.

**열어볼 때** · 두 사본 모두 원래 17개 셀의 순서를 유지했다. 학습은 Train, 변환은 Infer에서 확인할 수 있다. 250 epoch 사본에서는 사전 학습 모델 다운로드 셀이 학습 셀 뒤에 있다. 전체 실행은 피하고 필요한 셀만 검토한다.

**공개본에서 바꾼 부분** · 개인 경로와 모델명을 예시로 바꾸고 모델 링크와 개인 메타데이터를 제거했다. 파일 삭제가 가능한 Drive 동기화는 기본으로 차단했다. 실행하려면 권한이 있는 자료와 경로를 직접 지정해야 한다. Colab에서 재실행하지 않았다.

[셀별 안내](notebook-guide.md) · [Applio 원본](https://github.com/IAHispano/Applio/blob/3.6.0/assets/Applio_NoUI.ipynb) · [MIT 라이선스](LICENSE-Applio.txt) · [이용 조건](https://github.com/IAHispano/Applio/blob/3.6.0/TERMS_OF_USE.md)
