# 실제 학습 산출물 분석

제공된 config.json, model_info.json, filelist.txt에서 확인한 기록이다. 특정 epoch 실험과의 대응은 미확정이다.

- 원본 번호 35개, 음성 조각 128개, 무음 목록 항목 2개.
- 데이터 길이 288.037825초 (4분 48초).
- ContentVec, 40 kHz, learning rate 0.0001, seed 1234.
- filelist의 각 행은 WAV, extracted NPY, F0 NPY, voiced F0 NPY, speaker ID 순으로 구성된다.

## 공개 자료

- [설정값 전사](../models/observed_config.json)
- [모델 메타데이터](../models/observed_model_info.json)
- [번호별 조각 수](../dataset/segment_counts.csv)

원본 경로 및 식별 정보는 제외했다. 설정값은 실제 파일에서 전사했으며 재학습 검증은 하지 않았다. 원본 노트북과 음성 및 가중치는 이 커밋에 포함되지 않는다.
