#!/usr/bin/env bash
# Re-render only the diner section of Ep. 1 (23.40 -> 36.40) and upscale it to 1080x1920.
set -u
cd "$(dirname "$0")/.."
KIT=/workspace/chats/d5b0def6bd4449dce4bd01a2/skill-set
export PATH=$HOME/.local/bin:$PATH
export LD_LIBRARY_PATH=$KIT/.local-libs/x86_64-linux-gnu:$KIT/.local-libs
export CHROME=$HOME/.cache/ms-playwright/chromium_headless_shell-1259/chrome-headless-shell-linux64/chrome-headless-shell
export SOFTWARE_GL=1
export "QS=&res=0.6&aa=0&shadow=512"
export PLAYWRIGHT_BROWSERS_PATH=$HOME/.cache/ms-playwright
export FPS=18

rm -f renders/dn*.mp4 renders/dn_list.txt
i=1
for range in "23.40 27.60" "27.60 31.80" "31.80 36.40"; do
  set -- $range
  echo "[chunk $i] $1 -> $2"
  node tools/capture.mjs video renders/dn$i.mp4 "$1" "$2" || { echo "FAIL chunk $i"; exit 1; }
  echo "file 'dn$i.mp4'" >> renders/dn_list.txt
  i=$((i + 1))
done

ffmpeg -v error -y -f concat -safe 0 -i renders/dn_list.txt -c copy renders/dn_raw.mp4 || exit 1
ffmpeg -v error -y -i renders/dn_raw.mp4 \
  -vf "scale=1080:1920:flags=lanczos,eq=saturation=1.06:contrast=1.03,unsharp=5:5:0.35" \
  -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart \
  renders/dn_1080.mp4 || exit 1
echo "DONE $(ffprobe -v error -show_entries format=duration -of csv=p=0 renders/dn_1080.mp4)"
