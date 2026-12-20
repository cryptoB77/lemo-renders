"""Slice renderer for the NoCodeHack animation engine (third-party, pinned commit cloned at run time).
Usage:
  ae_shard.py shard  ENGINE_ROOT FILM_DIR QUALITY SHOT A B OUT.mp4 HASHES.txt [--hash-only]
  ae_shard.py mix    ENGINE_ROOT FILM_DIR SHOT PICTURE.mp4 OUT.mp4
SHOT is a shot name or '-' for the whole film. A, B index into that shot's frame list (B exclusive).
The engine draws every frame as a pure function of its frame number, so slices are independent."""
import hashlib, json, runpy, subprocess, sys
from pathlib import Path

def load(root, film):
    sys.path.insert(0, str(root))
    scene = runpy.run_path(str(Path(film) / "scene.py"))["scene"]
    if isinstance(scene, dict):
        raise SystemExit("variant scenes are not supported here")
    return scene

def main():
    mode, root, film = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
    scene = load(root, film)
    if mode == "shard":
        quality, shot, a, b, out, hashes = sys.argv[4], sys.argv[5], int(sys.argv[6]), int(sys.argv[7]), sys.argv[8], sys.argv[9]
        hash_only = "--hash-only" in sys.argv
        from engine.renderer import Renderer
        from engine.voice import _validate
        from engine.audio import ffmpeg
        words = _validate(json.loads((film / "words.json").read_text(encoding="utf-8-sig")))
        size = {"draft": 540, "preview": 1080, "final": 2160}[quality]
        frames = list(scene.frames(None if shot == "-" else shot))[a:b]
        r = Renderer(scene, size, words)
        w, h = r.w, r.h
        pipe = None
        if not hash_only:
            cmd = [ffmpeg(), "-loglevel", "error", "-y", "-f", "rawvideo", "-pixel_format", "bgr24", "-s", f"{w}x{h}",
                   "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "fast", "-threads", "4",
                   "-crf", "17" if w == 540 else "14", "-bf", "0", "-g", "30",
                   "-vf", "scale=out_color_matrix=bt709,format=yuv420p", "-colorspace", "bt709",
                   "-color_primaries", "bt709", "-color_trc", "bt709", out]
            pipe = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        with open(hashes, "w") as hf:
            for f in frames:
                data = r.draw(f).tobytes()
                hf.write(f"{f} {hashlib.md5(data).hexdigest()}\n")
                if pipe:
                    pipe.stdin.write(data)
        if pipe:
            pipe.stdin.close()
            if pipe.wait():
                raise SystemExit("encode failed")
        print(f"slice {a}-{b}: {len(frames)} frames")
    elif mode == "count":
        print(len(list(scene.frames(None if sys.argv[4] == "-" else sys.argv[4]))))
    elif mode == "mix":
        shot, picture, out = sys.argv[4], sys.argv[5], sys.argv[6]
        from engine.audio import ffmpeg, mix
        from engine.review import decode
        frames = scene.frames(None if shot == "-" else shot)
        wav = Path(out).with_suffix(".wav")
        mix(scene, film / "voice.mp3", frames, wav)
        subprocess.run([ffmpeg(), "-loglevel", "error", "-y", "-i", picture, "-i", str(wav), "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out], check=True)
        print(decode(Path(out)))
    else:
        raise SystemExit(__doc__)

main()
