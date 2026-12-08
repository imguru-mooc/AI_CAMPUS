#!/bin/bash
# SafetyCam Edge — 40핀 7번 (PQ.06) 을 출력으로 쓰기 위한 준비 (JetPack 6 · Orin Nano)
#   사용: sudo bash ~/work/YE-day6/data/gpio_setup.sh
#   배선: 40핀 케이블 → KS3014 T보드 GPIO4 (= 7번) → L293D 1A → 1Y → 능동 부저 · LED (6교시 안내 페이지)
#   ① pinmux (부팅마다 한 번)  ② gpio 그룹 · udev 규칙 (처음 한 번 → 다시 로그인)
#   참고: NVIDIA Jetson Linux Developer Guide — "Configuring the 40-Pin Expansion Header" 의 MCLK05 / SOC_GPIO33 / PQ6 예
set -e
if [ "$(id -u)" != "0" ]; then echo "sudo 로 실행하세요: sudo bash $0"; exit 1; fi
U=${SUDO_USER:-$USER}
REG=0x02430070            # 40핀 7번 (PQ.06) 의 pinmux 레지스터

command -v busybox  >/dev/null || { echo "busybox 설치";  apt-get install -y busybox; }
command -v gpiofind >/dev/null || { echo "gpiod 설치";    apt-get install -y gpiod; }

echo "── ① pinmux: 7번 핀을 GPIO 출력으로"
echo "   전: $(busybox devmem $REG)   (보통 0x00000054 — 입력)"
busybox devmem $REG w 0x004
echo "   후: $(busybox devmem $REG)   (0x00000004 이면 성공)"

echo "── ② 권한: gpio 그룹 + udev 규칙 (sudo 없이 gpioset)"
groupadd -f -r gpio
usermod -aG gpio "$U"
echo 'SUBSYSTEM=="gpio", KERNEL=="gpiochip*", GROUP="gpio", MODE="0660"' > /etc/udev/rules.d/99-safetycam-gpio.rules
udevadm control --reload-rules && udevadm trigger
ls -l /dev/gpiochip*

echo "── ③ 핀 이름 확인"
gpiofind PQ.06 && echo "   ↑ 'gpiochip0 숫자' 가 나오면 OK"

echo
echo "✅ 끝. 처음 실행했다면 PuTTY 를 한 번 끊고 다시 로그인 (gpio 그룹 적용)"
echo "   확인: groups  → gpio 가 보이면 됨"
echo "   재부팅하면 ① 이 풀립니다 → 부팅 후 이 스크립트를 다시 실행"
