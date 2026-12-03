#!/usr/bin/env bash
# Portable to bash 3.2 (macOS default).
set -euo pipefail
export LC_ALL=C

usage() {
  cat >&2 <<'USAGE'
usage: make-gif.sh <video> <out.gif> [--segments LIST] [--width PX] [--fps N] [--allow-cut]
  --segments  comma-separated START-END[@SPEED] in seconds; END may be "end".
              Example: 0-6.2,6.2-19@4,19-end keeps the first and last parts at
              real speed and plays 6.2s-19s four times faster. Default: 0-end.
  --width     output width in pixels, height follows the aspect. Default: the video's.
  --fps       output frame rate. Default: 12.
  --allow-cut accept a segment that does not start where the previous one ends,
              which removes the time between them from the gif.
Prints the gif's path, then the second at which each segment starts in the gif.
USAGE
  exit 2
}

[ $# -ge 2 ] || usage
video=$1 out=$2
shift 2
segments="0-end" width="" fps=12 allow_cut=0
while [ $# -gt 0 ]; do
  case "$1" in
    --segments) segments=${2:?}; shift 2 ;;
    --width) width=${2:?}; shift 2 ;;
    --fps) fps=${2:?}; shift 2 ;;
    --allow-cut) allow_cut=1; shift ;;
    *) usage ;;
  esac
done

command -v ffmpeg >/dev/null || { echo "ffmpeg is required: install ffmpeg" >&2; exit 2; }
[ -r "$video" ] || { echo "cannot read $video" >&2; exit 2; }

number='[0-9]+(\.[0-9]+)?'
segment_re="^(${number})-(${number}|end)(@${number})?$"
filters="" labels="" count=0 offset=0 timeline="" previous_end=""
reject() { echo "invalid segment: $part ($1)" >&2; exit 2; }
is_true() { awk "BEGIN { exit !($1) }"; }
IFS=',' read -r -a parts <<< "$segments"
for part in "${parts[@]}"; do
  [[ $part =~ $segment_re ]] || { echo "malformed segment: $part (expected START-END[@SPEED])" >&2; exit 2; }
  start=${part%%-*}
  rest=${part#*-}
  finish=${rest%%@*}
  speed=1
  case "$rest" in *@*) speed=${rest#*@} ;; esac
  is_true "$speed > 0" || reject "speed must be above 0"
  [ "$finish" = end ] || is_true "$finish > $start" || reject "END must be after START"
  if [ -n "$previous_end" ] && [ "$allow_cut" = 0 ]; then
    [ "$previous_end" != end ] && is_true "$start == $previous_end" \
      || reject "starts away from where the previous segment ends; pass --allow-cut to remove that time"
  fi
  previous_end=$finish
  range="start=${start}"
  [ "$finish" = end ] || range="${range}:end=${finish}"
  timeline="${timeline}$(awk -v o="$offset" -v p="$part" 'BEGIN { printf "%s starts at %.2fs", p, o }')
"
  if [ "$finish" = end ]; then
    finish=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$video")
  fi
  offset=$(awk -v o="$offset" -v a="$start" -v b="$finish" -v s="$speed" 'BEGIN { print o + (b - a) / s }')
  filters="${filters}[0:v]trim=${range},setpts=(PTS-STARTPTS)/${speed}[s${count}];"
  labels="${labels}[s${count}]"
  count=$((count + 1))
done

scale=""
[ -z "$width" ] || scale=",scale=${width}:-2:flags=lanczos"
filters="${filters}${labels}concat=n=${count}:v=1:a=0,fps=${fps}${scale},split[a][b];"
filters="${filters}[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle"

ffmpeg -v error -y -i "$video" -filter_complex "$filters" -loop 0 "$out"
echo "$out"
printf "%s" "$timeline"
