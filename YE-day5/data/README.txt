SafetyCam Edge Day 5 데이터 (Jetson Orin Nano Super · 터미널판)

이 폴더 (YE-day5/data) 는 python3 ye.py 를 처음 실행할 때 필요한 곳으로 복사됩니다.
  영상 → ~/safetycam-data/videos/ · helmet3_val → ~/safetycam-data/helmet3_val/ · onnx/*.onnx → ~/work/safetycam-edge/deploy/
엔진은 보드마다 다시 빌드하므로 넣지 않았습니다.

[영상] 출처: Intel IoT DevKit sample-videos — https://github.com/intel-iot-devkit/sample-videos
       라이선스: Creative Commons Attribution 4.0 International (CC BY 4.0)
       변경 사항: 수업용으로 구간을 자르고 크기 · FPS 를 바꾸었으며 소리를 제거함 (Day 4 와 같은 파일)
  videos/worker_zone.mp4   ← worker-zone-detection.mp4 · 768 폭 · 10 FPS            (1교시)
  videos/people_walk.mp4   ← people-detection.mp4                                    (2교시 · 5교시 실제 출력 프레임 160)
  videos/store_aisle.mp4   ← store-aisle-detection.mp4 · 768 폭 · 10 FPS            (3교시 — INT8 출력)
  videos/hallway_walk.mp4  ← face-demographics-walking.mp4 · 768 폭 · 10 FPS        (4교시)
  videos/one_by_one.mp4    ← one-by-one-person-detection.mp4                         (5교시)
  videos/worker_cam.mp4    ← worker-zone-detection.mp4 30~50초 · 1280×720 · 30 FPS  (6교시 — 전원 모드 · 10분 연속)
  videos/store_cam.mp4     ← store-aisle-detection.mp4 10~30초 · 1280×720 · 30 FPS  (7교시 — 벤치마크 · 프로파일)

[데이터셋] helmet3_val.zip — Day 3 의 helmet3 val 206장 + 라벨 (person · helmet · head · 정답 상자 965개)
       construction-ppe (Ultralytics, CC BY 4.0, https://docs.ultralytics.com/datasets/detect/construction-ppe) 리매핑 + 현장 프레임.
       보드에서 엔진의 mAP 를 같은 조건으로 재는 데 씀 (tools/evaluate.py — numpy).

[ONNX] onnx/ — Day 3 모델 helmet_v0.3.pt 를 Ultralytics 8.4.226 으로 다시 export (nms=False · simplify)
  helmet_v0.3_o2m.onnx     640 · end2end=False → one-to-many 출력 (1, 7, 8400) — INT8 엔진 (3교시) · 5교시 비교용 FP16
  helmet_v0.3_480.onnx     480 · NMS-free 출력 (1, 300, 6) — 480 FP16 엔진 (6교시)

[실험 자료] 이 과정에서 만든 실제 값
  raw_outputs.npz      v0.3 ONNX 두 가지 (NMS-free · one-to-many) 를 개발 PC 에서 people_walk 160번 프레임에 돌린
                       실제 출력 + Ultralytics 결과 (ref_e2e · ref_o2m) + letterbox r · pad — 5교시 빈칸 5 · 직접 구현 5-1 확인용
  conv1_weight.npy     v0.3 모델 model.1.conv 의 실제 가중치 (32 × 16 × 3 × 3) — 2 · 3교시 FP16 · INT8 실험용
  tiny_conv1.onnx      위 가중치로 만든 Conv + SiLU 한 층짜리 ONNX (입력 1 × 16 × 40 × 40) — 1교시 직접 구현 확인 (빌드 몇 초)
  tiny_conv1_ref.npz   그 ONNX 를 개발 PC 의 ONNX Runtime 으로 돌린 입력 x · 출력 y

[저장소] safetycam-edge_v0.4_base.zip — 강사 기준 v0.4 저장소 (터미널판: trt_runtime · engine_cache · detector · video_source · app)
       ~/work/safetycam-edge 가 없을 때만 풉니다. config.yaml 의 영상 경로는 이 보드의 홈 폴더로 고칩니다.
       bench.csv 의 'Local CPU' 행은 강사 CPU 실측입니다 (보드 행은 Day 4 7교시에 각자 붙임).

[모델] YOLO26n (Ultralytics, AGPL-3.0) 전이학습 결과 — helmet_v0.3
