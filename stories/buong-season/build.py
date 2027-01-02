"""Season 1 as one film: the five finished episodes without the four ITUTULOY cards, softly joined.  python3 build.py [crf]   (needs the newest files named below)"""
import os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); R = f"{H}/.."; CRF = sys.argv[1] if len(sys.argv) > 1 else "22"
#        file, last second used (just before its card), join to the next one, seconds of the join
EP = [("01-hindi-ka-pa-rito-bababa/out/episode1_v11", 58.45, "fadeblack", .6), ("02-sino-ang-nagbayad/out/episode2_v11", 58.0, "fade", .4), ("03-sino-ang-magmamaneho/out/episode3_v10", 58.35, "fade", .25),
      ("04-sino-ang-kasama-ko/out/episode4_v7", 58.0, "fade", .4), ("05-ang-unang-pasahero/out/episode5_v8", 60., None, 0)]
g = []; at = 0.
for i, (f, e, k, d) in enumerate(EP): g += [f"[{i}:v]trim=0:{e},setpts=PTS-STARTPTS,fps=30,settb=1/30,format=yuv420p[v{i}]", f"[{i}:a]atrim=0:{e},asetpts=PTS-STARTPTS[a{i}]"]
v, a = "v0", "a0"; at = EP[0][1]
for i in range(1, 5):
    k, d = EP[i-1][2:]; at -= d; print(f"episode {i+1} starts at {at:.2f}")
    g += [f"[{v}][v{i}]xfade=transition={k}:duration={d}:offset={at:.3f}[x{i}]", f"[{a}][a{i}]acrossfade=d={d}:c1=tri:c2=qsin[y{i}]"]; v, a = f"x{i}", f"y{i}"; at += EP[i][1]
print(f"length {at:.2f}"); os.makedirs(f"{H}/out", exist_ok=True)
subprocess.run(["ffmpeg", "-y", "-v", "error"]+sum([["-i", f"{R}/{f}.mp4"] for f, *_ in EP], [])+["-filter_complex", ";".join(g), "-map", f"[{v}]", "-map", f"[{a}]", "-c:v", "libx264", "-crf", CRF, "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{H}/out/buong_season1_v3.mp4"], check=True)
