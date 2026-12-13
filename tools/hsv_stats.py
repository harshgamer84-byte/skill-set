#!/usr/bin/env python3
"""Mean HSV saturation + value + luma of sampled frames, comparable to the 0-1 style targets.

Usage: python3 tools/hsv_stats.py <video.mp4> [n_frames]
"""
import subprocess, sys

def sample(path, n=24, w=90, h=160):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps=2,scale={w}:{h}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    nf = len(raw) // (w * h * 3)
    tot_s = tot_v = tot_l = 0.0
    for f in range(nf):
        base = f * w * h * 3
        s_sum = v_sum = l_sum = 0.0
        for i in range(base, base + w * h * 3, 3):
            r, g, b = raw[i], raw[i + 1], raw[i + 2]
            mx, mn = max(r, g, b), min(r, g, b)
            s_sum += 0 if mx == 0 else (mx - mn) / mx
            v_sum += mx / 255
            l_sum += (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255
        px = w * h
        tot_s += s_sum / px; tot_v += v_sum / px; tot_l += l_sum / px
    return {"frames": nf, "mean_saturation": round(tot_s / nf, 3),
            "mean_value": round(tot_v / nf, 3), "mean_luma": round(tot_l / nf, 3)}

if __name__ == "__main__":
    print(sample(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 24))
