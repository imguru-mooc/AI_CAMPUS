시퀀스 특강 (RNN → LSTM → Attention → Transformer) 데이터

[궤적] tracks.csv — 6,032줄 · 영상 7개 · 사람 62명
  열: video, frame, id, cx, cy, w, h, conf, W, H  (좌표는 폭 768 로 줄인 프레임의 px, 10 FPS)
  만든 방법: Intel IoT DevKit sample-videos 의 원본 영상을 10 FPS · 폭 768 로 맞춘 뒤
            YOLO26n (Ultralytics 8.4.226, AGPL-3.0) 사람 탐지 (conf 0.3) + ByteTrack 추적 (persist=True)
  영상 이름 ← 원본
    people        ← people-detection.mp4                 (test 묶음 · 7교시 시연 영상 people_walk 와 같은 장면)
    store         ← store-aisle-detection.mp4
    worker        ← worker-zone-detection.mp4
    hallway       ← face-demographics-walking.mp4
    hallway_pause ← face-demographics-walking-and-pause.mp4
    one_by_one    ← one-by-one-person-detection.mp4
    street        ← person-bicycle-car-detection.mp4
  원본 출처: https://github.com/intel-iot-devkit/sample-videos — Creative Commons Attribution 4.0 (CC BY 4.0)

[영상] people_walk.mp4 는 Day 3 자료 (YE-day3/data) 의 것을 그대로 내려받아 씁니다.
