"""Signs inside the Episode 5 pictures -> frames/final/."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f"{H}/../../01-hindi-ka-pa-rito-bababa/tools")
from finish_frames import paint, GOLD, K
from PIL import Image
F = f"{H}/../frames"; os.makedirs(f"{F}/final", exist_ok=True); YEL = dict(ink=(246, 206, 112))
S = {"g1": [([(262, 226), (458, 226), (458, 256), (262, 256)], dict(ink=(226, 184, 104))), ([(190, 1010), (530, 1010), (530, 1072), (190, 1072)], dict(ink=GOLD))],
     "g2": [([(140, 140), (552, 92), (549, 200), (138, 250)], YEL)], "g3": [([(364, 107), (672, 107), (672, 154), (364, 154)], YEL)],
     "g4": [([(430, 122), (632, 106), (629, 246), (430, 246)], dict(ink=(84, 62, 46))), ([(424, 431), (694, 436), (694, 474), (424, 469)], dict(ink=(38, 74, 60)))]}
if __name__ == "__main__":
    for n, signs in S.items():
        im = Image.open(f"{F}/{n}_v1.png").convert("RGB")
        for q, o in signs: im = paint(im, [(x*K, y*K) for x, y in q], "ink", **o)
        im.save(f"{F}/final/{n}.png")
