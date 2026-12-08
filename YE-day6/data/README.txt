SafetyCam Edge Day 6 데이터 (Jetson Orin Nano Super · 터미널판)

이 폴더 (YE-day6/data) 는 python3 ye.py 를 처음 실행할 때 필요한 곳으로 복사됩니다.
  영상 → ~/safetycam-data/videos/ · dets_v03.json → ~/safetycam-data/dets_v03.json

[영상] 출처: Intel IoT DevKit sample-videos — https://github.com/intel-iot-devkit/sample-videos
       라이선스: Creative Commons Attribution 4.0 International (CC BY 4.0)
       변경 사항: 수업용으로 구간을 자르고 크기 · FPS 를 바꾸었으며 소리를 제거함 (Day 4 · 5 와 같은 파일)
  videos/one_by_one.mp4    ← one-by-one-person-detection.mp4 · 768 폭 · 10 FPS     (1교시 — IoU 로 잇기)
  videos/people_walk.mp4   ← people-detection.mp4 · 768 폭 · 10 FPS                 (2교시 — ByteTrack)
  videos/store_aisle.mp4   ← store-aisle-detection.mp4 · 768 폭 · 10 FPS           (3교시 — 짝짓기)
  videos/worker_zone.mp4   ← worker-zone-detection.mp4 · 768 폭 · 10 FPS           (4교시 — 위험 구역)
  videos/hallway_walk.mp4  ← face-demographics-walking.mp4 · 768 폭 · 10 FPS       (5교시 — 지속 시간 규칙)
  videos/worker_cam.mp4    ← worker-zone-detection.mp4 30~50초 · 1280×720 · 30 FPS (6교시 — 경보 · 기록)
  videos/store_cam.mp4     ← store-aisle-detection.mp4 10~30초 · 1280×720 · 30 FPS (7교시 — v0.6 통합)

[탐지 기록] dets_v03.json — 위 영상 7개의 프레임마다 실제 탐지
       helmet_v0.3.pt (YOLO26n 전이학습) · imgsz 640 · NMS-free · 점수 0.10 이상 · person · helmet · head
       강사 개발 PC (CPU) 에서 만든 값. 1 ~ 6교시의 추적 · 규칙 실습과 제품의 --replay 가 이 파일을 씁니다.
       형식: {영상: {"fps", "wh": [W, H], "frames": [[[x1, y1, x2, y2, 점수, 클래스], …], …]}}

[저장소] base_v0.5/safetycam-edge/ — 강사 기준 v0.5 저장소 (폴더) (터미널판: TRTModel · build_engine · calib · postprocess · Detector v0.5 · evaluate · bench · profiles)
       deploy/calib.zip = INT8 보정 사진 100장 (deploy/calib/ 폴더를 zip 하나로 — GitHub 웹 업로드는 한 번에 파일 100개까지)
         → python3 ye.py 가 저장소를 풀 때 deploy/calib/ 로 자동으로 풉니다. 손으로 풀려면:
           cd ~/work/safetycam-edge/deploy && python3 -m zipfile -e calib.zip .
       ~/work/safetycam-edge 가 없을 때만 풉니다. config.yaml 의 영상 경로는 이 보드의 홈 폴더로 고칩니다.
       기준 저장소의 프로파일은 보드에서 바로 빌드되는 FP16 엔진 (accurate · balanced = 640, fast = 480) 입니다 — 측정으로 고른 값이 아님.
       models/ 에 엔진이 없으면 7교시 첫 실행 때 build_engine 으로 몇 분 동안 빌드합니다.

[40핀] gpio_setup.sh — 6교시 LED · 부저용 (KS3014: T보드 GPIO4 → L293D → 능동 부저 · LED). sudo bash ~/work/YE-day6/data/gpio_setup.sh
       ① 40핀 7번 (PQ.06) pinmux 를 GPIO 출력으로 (busybox devmem 0x02430070 w 0x004 — 재부팅하면 풀림 → 부팅마다)
       ② gpio 그룹 · udev 규칙 (처음 한 번 → 다시 로그인)   ③ gpiofind PQ.06 확인
       참고: NVIDIA Jetson Linux Developer Guide · Configuring the 40-Pin Expansion Header (MCLK05 / SOC_GPIO33 / PQ6 예)

[모델] YOLO26n (Ultralytics, AGPL-3.0) 전이학습 결과 — helmet_v0.3
