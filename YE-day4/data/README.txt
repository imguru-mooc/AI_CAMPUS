SafetyCam Edge Day 4 데이터 (Jetson Orin Nano Super)

YE-day4 폴더를 보드의 ~/work/YE-day4/ 에 두고 python3 ye.py 를 처음 실행하면, 영상을 ~/safetycam-data/videos/ 로 복사합니다.
영상 · 엔진은 GitHub 25 MB 제한 때문에 저장소에 넣지 않습니다.

[영상] 출처: Intel IoT DevKit sample-videos — https://github.com/intel-iot-devkit/sample-videos
       라이선스: Creative Commons Attribution 4.0 International (CC BY 4.0)
       변경 사항: 수업용으로 구간을 자르고 크기 · FPS 를 바꾸었으며 소리를 제거함
  videos/classroom_1080p.mp4 ← classroom.mp4  5~15초 · 1920×1080 · 30 FPS          (1교시 — 영상 사양 · 디코딩)
  videos/hallway_walk.mp4    ← face-demographics-walking.mp4 · 768 폭 · 10 FPS        (2교시 — 전력 기록 중 탐지 부하)
  videos/store_aisle.mp4     ← store-aisle-detection.mp4 · 768 폭 · 10 FPS            (3교시 — 엔진 출력 읽기)
  videos/worker_cam.mp4      ← worker-zone-detection.mp4 30~50초 · 1280×720 · 30 FPS  (4교시 — realtime · 건너뛰기)
  videos/people_walk.mp4 · one_by_one.mp4 · street_mix.mp4  ← people-detection · one-by-one-person-detection · person-bicycle-car-detection
                                                                                     (5교시 — 폴더 입력 · RTSP 송출)
  videos/store_cam.mp4       ← store-aisle-detection.mp4 10~30초 · 1280×720 · 30 FPS  (6 · 7교시 — 보드 실시간 탐지)
  videos/worker_zone.mp4     ← worker-zone-detection.mp4 · 768 폭 · 10 FPS            (7교시 bench — Day 3 와 같은 영상)

[저장소] safetycam-edge_v0.3_base.zip — 강사 기준 v0.3 저장소 (models/helmet_v0.3.pt · deploy/ — onnx · calib 100장 · MODEL_CARD · bench)
       Day 3 결과 저장소가 보드에 없을 때만 ~/work 에 풉니다 (yecommon.py). bench.csv 의 'Local CPU' 행은 강사 CPU 실측입니다.

[모델] YOLO26n (Ultralytics, AGPL-3.0) 전이학습 결과 — helmet_v0.3
