SafetyCam Edge Day 2 데이터

[영상] 출처: Intel IoT DevKit sample-videos — https://github.com/intel-iot-devkit/sample-videos
       라이선스: Creative Commons Attribution 4.0 International (CC BY 4.0)
       변경 사항: 수업용으로 구간을 자르고, 크기 768 폭 · 10 FPS 로 줄였으며 소리를 제거함
  site_train.mp4   ← worker-zone-detection.mp4 의 30 ~ 76초 (459 프레임) — 4교시 학습 프레임용
                     (worker_zone.mp4 와 겹치지 않는 구간)
  worker_zone.mp4  ← worker-zone-detection.mp4 — 시연 · 확인용 (학습에 넣지 않음)
  people_walk.mp4  ← people-detection.mp4 — 시연 · 확인용 (학습에 넣지 않음)

[사진 데이터셋] construction-ppe — Ultralytics (https://docs.ultralytics.com/datasets/detect/construction-ppe)
       라이선스: CC BY 4.0 · 노트북 2교시에서 직접 내려받음 (이 폴더에는 없음)
       변경 사항: 3교시에서 12 클래스 → 3 클래스 (person · helmet · head) 로 리매핑, 긴 변 640 으로 축소

[모델] helmet_v02_base.pt — YOLO26n (Ultralytics, AGPL-3.0) 을 construction-ppe (리매핑) 로 전이학습한 강사 기준 모델
       (CPU · imgsz 480 · 20 epoch) — 4교시 자동 라벨 초안, 학습이 부족할 때 7교시 대체용

[저장소] safetycam-edge_v0.1.zip — Day 1 결과 (어제 저장소가 없을 때만 사용)
