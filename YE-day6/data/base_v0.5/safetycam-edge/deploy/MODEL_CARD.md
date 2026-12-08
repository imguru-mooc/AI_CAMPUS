# 모델 카드 — SafetyCam Edge helmet v0.3

## 모델
- 파일: helmet_v0.3.onnx (NMS-free, 출력 1 × 300 × 6)
- 출발점: helmet_v0.2.pt → 기준 모델
- 입력: 640 × 640
- Ultralytics: 8.4.226

## 데이터
- 학습: helmet3 — construction-ppe (CC BY 4.0) 리매핑 1,000장 + site_train 현장 프레임 30장
- 클래스: 0 person · 1 helmet · 2 head
- 평가: helmet3 val 206장

## 지표
| 클래스 | P | R | AP50 | AP50-95 |
|---|---|---|---|---|
| person | 0.881 | 0.901 | 0.934 | 0.749 |
| helmet | 0.859 | 0.790 | 0.842 | 0.639 |
| head | 0.835 | 0.553 | 0.644 | 0.375 |
| all | 0.858 | 0.748 | 0.807 | 0.588 |

## 알려진 한계
- head Recall 0.55 — 멀리 있는 작은 머리를 자주 놓친다 (2교시 오류 분석)
- 모자 · 두건을 helmet 으로 볼 수 있다 (store_aisle)
- 현장 프레임에는 미착용 (head) 예가 없다 — 현장 미착용 데이터 보강 필요
- 실내 · 낮 장면 위주 — 야간 · 역광은 확인하지 않았다

## 권장 설정
- conf: 0.35
- imgsz: 640
- 후보 imgsz (4교시): [480, 640]
