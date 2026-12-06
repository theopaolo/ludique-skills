#!/usr/bin/env python3
"""Draft narration with the macOS `say` voice, in the same file layout as tts.py.

Usage: python tts_say.py narration.json --voice Thomas --out audio/ [--rate 175] [--only s01_x]

Writes audio/<key>.mp3 and audio/<key>.align.json. The alignment has exact sentence starts
(each sentence is synthesized alone, then concatenated) and interpolated character times
inside a sentence. narrated.py only reads sentence starts, so scenes sync the same way as
with ElevenLabs. Timings change when the final voice replaces this one: re-render after tts.py.
"""
import argparse
import json
import pathlib
import re
import subprocess
import tempfile

SENTENCE_SPLIT = r"(?<=[.:?!])\s+"  # same as narrated.py
GAP = 0.3  # silence between sentences, in seconds


def dur(p):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("narration")
    ap.add_argument("--voice", default="Thomas")
    ap.add_argument("--rate", type=int, default=175)
    ap.add_argument("--out", default="audio")
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    narr = json.loads(pathlib.Path(a.narration).read_text())
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for key, text in narr.items():
        if a.only and key not in a.only:
            continue
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            chars, starts, ends, files, t, pos = [], [], [], [], 0.0, 0
            for n, sent in enumerate(s for s in re.split(SENTENCE_SPLIT, text) if s):
                i = text.index(sent, pos)
                for c in text[pos:i]:  # whitespace between sentences falls in the gap
                    chars.append(c); starts.append(t); ends.append(t)
                f = tmp / f"{n}.aiff"
                subprocess.run(["say", "-v", a.voice, "-r", str(a.rate), "-o", str(f), sent], check=True)
                d = dur(f)
                for k, c in enumerate(sent):
                    chars.append(c); starts.append(t + d * k / len(sent)); ends.append(t + d * (k + 1) / len(sent))
                files.append((f, d))
                t += d + GAP
                pos = i + len(sent)
            inputs = [x for f, _ in files for x in ("-i", str(f))]
            pads = "".join(f"[{n}:a]apad=pad_dur={GAP}[a{n}];" for n in range(len(files)))
            graph = pads + "".join(f"[a{n}]" for n in range(len(files))) + f"concat=n={len(files)}:v=0:a=1[o]"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inputs, "-filter_complex", graph, "-map", "[o]",
                            "-ar", "44100", "-b:a", "128k", str(out / f"{key}.mp3")], check=True)
        (out / f"{key}.align.json").write_text(json.dumps(
            {"characters": chars, "character_start_times_seconds": starts, "character_end_times_seconds": ends}))
        print(f"ok {key} {ends[-1]:.1f}s")


if __name__ == "__main__":
    main()
