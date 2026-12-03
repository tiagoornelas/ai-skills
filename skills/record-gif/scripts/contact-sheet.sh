#!/usr/bin/env bash
# Portable to bash 3.2 (macOS default).
set -euo pipefail

usage() {
  echo "usage: contact-sheet.sh <video-or-gif> <out.png> <second>... [--cols N]" >&2
  echo "  Grabs one frame at each second given and lays them out left to right, top to bottom." >&2
  exit 2
}

[ $# -ge 3 ] || usage
video=$1 out=$2
shift 2
cols=3 times=()
while [ $# -gt 0 ]; do
  case "$1" in
    --cols) cols=${2:?}; shift 2 ;;
    *) times+=("$1"); shift ;;
  esac
done
[ ${#times[@]} -gt 0 ] || usage
[ "$cols" -ge 1 ] 2>/dev/null || usage
command -v ffmpeg >/dev/null || { echo "ffmpeg is required: install ffmpeg" >&2; exit 2; }

inputs=()
for t in "${times[@]}"; do
  inputs+=(-ss "$t" -i "$video")
done

grid="" i=0
for _ in "${times[@]}"; do grid="${grid}[${i}:v]trim=end_frame=1,setpts=PTS-STARTPTS[f${i}];"; i=$((i + 1)); done
i=0 labels=""
for _ in "${times[@]}"; do labels="${labels}[f${i}]"; i=$((i + 1)); done

offset() {
  local term=$1 n=$2 sum="0"
  [ "$n" -eq 0 ] || { sum=$term; while [ "$n" -gt 1 ]; do sum="${sum}+${term}"; n=$((n - 1)); done; }
  echo "$sum"
}

positions="" i=0
for _ in "${times[@]}"; do
  col=$((i % cols)) row=$((i / cols))
  x=$(offset w0 "$col")
  y=$(offset h0 "$row")
  positions="${positions}${positions:+|}${x}_${y}"
  i=$((i + 1))
done

if [ ${#times[@]} -eq 1 ]; then
  filter="${grid}[f0]null"
else
  filter="${grid}${labels}xstack=inputs=${#times[@]}:layout=${positions}:fill=white"
fi
rm -f "$out"
ffmpeg -v error -y "${inputs[@]}" -filter_complex "$filter" -frames:v 1 "$out"
[ -s "$out" ] || { echo "no frame at one of the seconds given: each must be inside the video" >&2; exit 1; }
echo "$out"
