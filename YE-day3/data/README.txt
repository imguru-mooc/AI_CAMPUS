SafetyCam Edge Day 3 데이터

[영상] 출처: Intel IoT DevKit sample-videos — https://github.com/intel-iot-devkit/sample-videos
       라이선스: Creative Commons Attribution 4.0 International (CC BY 4.0)
       변경 사항: 수업용으로 구간을 자르고, 크기 768 폭 · 10 FPS 로 줄였으며 소리를 제거함
  people_walk.mp4   ← people-detection.mp4               (1교시 · 7교시 테스트 영상)
  store_aisle.mp4   ← store-aisle-detection.mp4          (2교시 — 처음 보는 장면 오류)
  worker_zone.mp4   ← worker-zone-detection.mp4          (3교시 증강 예 · 7교시 bench · 테스트 영상)
  hallway_walk.mp4  ← face-demographics-walking.mp4      (4교시 — imgsz 와 작은 머리)
  site_train.mp4    ← worker-zone-detection.mp4 30~76초  (5교시 — Day 2 학습 프레임의 원본)
  one_by_one.mp4    ← one-by-one-person-detection.mp4    (6교시 — .pt vs ONNX 비교)

[데이터셋] helmet3 — construction-ppe (Ultralytics, CC BY 4.0, https://docs.ultralytics.com/datasets/detect/construction-ppe)
       를 3 클래스 (person · helmet · head) 로 리매핑 + 현장 프레임 30장. 데이터 셀이 없으면 다시 만듦.
  site_split.zip    현장 프레임 30장 (train 21 · val 6 · test 3) 과 라벨 (Day 2 결과)

[모델] YOLO26n (Ultralytics, AGPL-3.0) 전이학습 결과
  helmet_v03_base.pt   강사 v0.3 기준 모델 — helmet_v0.2 에서 helmet3 로 5 epoch 더 (CPU · imgsz 480)
                       5교시 학습이 부족할 때 대체용

[저장소] safetycam-edge_v0.2.zip — Day 2 결과 (tools · models/helmet_v0.2.pt), 어제 저장소가 없을 때만 사용
