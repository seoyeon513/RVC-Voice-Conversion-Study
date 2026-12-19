# Execution evidence

2025년 12월 18~19일 당시 실행 화면 3장을 바탕으로 정리한 기록이다. 아래는 원본 이미지가 아닌 식별 정보를 제외한 전사 및 요약이다.

## 01. Training completed

```text
Training has been successfully completed with 100 epoch, 2000 steps and 22.586 loss gen.
Lowest generator loss: 18.005 at epoch 85, step 1699
```

학습 완료 후 모델 저장 메시지가 표시되었다. 이어 multiprocessing resource_tracker 관련 경고가 표시되었으며 원인은 확인하지 않았다.

## 02. Generated artifacts

```text
run_01/ (익명화한 예시 이름)
├── eval/
├── extracted/
├── f0/
├── f0_voiced/
├── sliced_audios/
├── sliced_audios_16k/
├── config.json
├── filelist.txt
├── model_info.json
├── G_*.pth
├── D_*.pth
├── model_100e_2000s.pth
└── model.index
```

Drive 화면에서 확인한 구성이다. 파일 내용이나 정상 동작을 재검증하지 않았다.

## 03. Inference completed

```text
Using HiFi-GAN vocoder
Conversion completed at '/content/output.wav' in 23.95 seconds.
```

출력 플레이어 길이: 3분 19초. 표시된 embedder: ContentVec. 사용 모델 버전은 확인되지 않았다.

## Project workflow

```mermaid
flowchart TD
 A[Audio dataset: 35 WAV files] --> B[Data preparation]
 B --> C[Feature extraction]
 C --> D[Model training]
 D --> E[Saved artifacts]
 E --> F[Inference and listening comparison]
```

원본 음성, 가중치, 개인 경로 및 공유 링크는 포함하지 않는다.
