#!/usr/bin/env python3
"""Measure a rendered video: cut times, shot stats, loudness. No external deps.

Usage: python3 tools/measure_video.py <video.mp4> <out.json>
"""
import json, subprocess, sys, re

FF = "ffmpeg"
FP = "ffprobe"


def run(cmd):
    # ffmpeg prints metadata and ebur128 summaries on stderr, so merge the two streams
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return p.stdout


def probe(path):
    j = json.loads(run([FP, "-v", "error", "-show_streams", "-show_format", "-of", "json", path]))
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    a = next((s for s in j["streams"] if s["codec_type"] == "audio"), None)
    return {
        "duration_s": round(float(j["format"]["duration"]), 3),
        "width": v["width"], "height": v["height"],
        "fps": round(eval(v["r_frame_rate"]) if "/" in v["r_frame_rate"] else float(v["r_frame_rate"]), 2),
        "video_bitrate_mbps": round(int(v.get("bit_rate", 0)) / 1e6, 2),
        "pix_fmt": v.get("pix_fmt"),
        "audio": None if not a else {
            "codec": a.get("codec_name"), "sample_rate": a.get("sample_rate"),
            "channels": a.get("channels"),
            "bitrate_kbps": round(int(a.get("bit_rate", 0)) / 1000)},
    }


def cuts(path, thr=0.28):
    out = run([FF, "-v", "info", "-i", path, "-vf", f"select='gt(scene,{thr})',metadata=print",
               "-an", "-f", "null", "-"])
    return [round(float(m), 3) for m in re.findall(r"pts_time:([0-9.]+)", out)]


def frame_stats(path, fps=2):
    out = run([FF, "-v", "info", "-i", path, "-vf", f"fps={fps},signalstats,metadata=print",
               "-an", "-f", "null", "-"])
    rows, cur = [], {}
    for line in out.splitlines():
        m = re.search(r"lavfi\.signalstats\.(YAVG|SATAVG|HUEAVG|YDIF)=([0-9.]+)", line)
        if m:
            cur[m.group(1)] = float(m.group(2))
        elif "pts_time:" in line and cur:
            t = float(re.search(r"pts_time:([0-9.]+)", line).group(1))
            rows.append({"t": t, **cur}); cur = {}
    return rows


def loudness(path):
    out = run([FF, "-v", "info", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"])
    tail = out[out.rfind("Summary:"):]
    def g(k):
        m = re.search(k + r":\s+(-?[0-9.]+)", tail)
        return float(m.group(1)) if m else None
    return {"integrated_lufs": g("I"), "lra_lu": g("LRA"), "true_peak_db": g("Peak")}


def main():
    path, out = sys.argv[1], sys.argv[2]
    info = probe(path)
    c = cuts(path)
    starts = [0.0] + c
    ends = c + [info["duration_s"]]
    stats = frame_stats(path)
    shots = []
    for i, (a, b) in enumerate(zip(starts, ends)):
        seg = [s for s in stats if a <= s["t"] < b]
        avg = lambda k: round(sum(s.get(k, 0) for s in seg) / len(seg), 2) if seg else None
        shots.append({
            "shot": i + 1, "start": round(a, 3), "end": round(b, 3),
            "len_s": round(b - a, 3),
            "yavg": avg("YAVG"), "satavg": avg("SATAVG"), "hueavg": avg("HUEAVG"),
            "motion_ydif": avg("YDIF"),
        })
    lens = sorted(s["len_s"] for s in shots)
    data = {
        "file": path, "probe": info, "cuts": c, "shot_count": len(shots),
        "shot_len_median": round(lens[len(lens) // 2], 3),
        "shot_len_min": lens[0], "shot_len_max": lens[-1],
        "shots": shots, "loudness": loudness(path),
    }
    with open(out, "w") as f:
        json.dump(data, f, indent=1)
    print(json.dumps({k: v for k, v in data.items() if k != "shots"}, indent=1))


if __name__ == "__main__":
    main()
