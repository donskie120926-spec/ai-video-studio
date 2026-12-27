"""The "Animadong Pinoy Tales" sign inside the four new Episode 3 pictures -> frames/final/."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f"{H}/../../01-hindi-ka-pa-rito-bababa/tools")
from finish_frames import paint, GOLD, K
from PIL import Image
F = f"{H}/../frames"; os.makedirs(f"{F}/final", exist_ok=True)
S = {"e1": [([(262, 206), (458, 206), (458, 242), (262, 242)], dict(ink=(226, 184, 104))), ([(190, 996), (530, 996), (530, 1058), (190, 1058)], dict(ink=GOLD))],
     "e2": [([(424, 1092), (644, 972), (668, 1016), (448, 1136)], dict(ink=(92, 56, 14)))],
     "e3": [([(262, 118), (440, 122), (440, 242), (262, 236)], dict(ink=(70, 52, 40)))],
     "e4": [([(196, 1080), (660, 1092), (660, 1172), (196, 1160)], dict(ink=(250, 206, 104)))]}
if __name__ == "__main__":
    for n, signs in S.items():
        im = Image.open(f"{F}/{n}_v1.png").convert("RGB")
        for q, o in signs: im = paint(im, [(x*K, y*K) for x, y in q], "ink", **o)
        im.save(f"{F}/final/{n}.png")
