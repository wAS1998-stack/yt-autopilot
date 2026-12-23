"""Final loudness for YouTube without squashing the voice. Usage: master.py <mix.wav> <out.m4a>"""
import re
import subprocess as sp
import sys

COMP = "acompressor=threshold=-20dB:ratio=2:attack=12:release=160:knee=6"
TARGET = -15.0


def loud(f, af="anull"):
    r = sp.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", af + ",ebur128=peak=true:framelog=verbose", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+)", r)[-1])


def main(src, out):
    g = TARGET - loud(src, COMP)[0]
    sp.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-af", f"{COMP},volume={g}dB,aresample=192000,alimiter=limit=0.84:attack=4:release=80:level=false,aresample=48000",
            "-c:a", "aac", "-b:a", "320k", out], check=True)
    print("gain %.1f dB, final loudness %.1f LUFS, peak %.1f dB" % (g, *loud(out)))


if __name__ == "__main__":
    main(*sys.argv[1:3])
