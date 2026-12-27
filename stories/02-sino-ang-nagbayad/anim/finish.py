"""Paint fixes + the "Animadong Pinoy Tales" sign for the five new Episode 2 pictures -> frames/final/."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f"{H}/../../01-hindi-ka-pa-rito-bababa/tools")
from finish_frames import paint, mask, arr, img, GOLD, K
from PIL import Image
import numpy as np
F = f"{H}/../frames"; os.makedirs(f"{F}/final", exist_ok=True)
def lap(im):            # Nanay had a third hand in her lap: dark trousers instead
    a = arr(im); m = mask(im.size, [(84, 1104), (100, 1090), (128, 1078), (168, 1090), (196, 1128), (192, 1170), (150, 1172), (112, 1140)], 5)
    h = mask(im.size, [(100, 1078), (118, 1072), (134, 1074), (138, 1094), (126, 1098), (98, 1098)], 1.8); a = a*(1-h)+np.array([74, 38, 48])*h
    return img(a*(1-m)+np.roll(a, (-int(66*K), -int(52*K)), (0, 1))*m)
def onecoin(im):        # the edge of a second coin under the first one: palm instead, in the shade of the coin
    a = arr(im); P = lambda q: [(((x-800)+400)/K, (y+1300)/K) for x, y in q]
    m = mask(im.size, P([(1096, 379), (1125, 391), (1165, 394), (1200, 390), (1236, 377), (1256, 356), (1266, 372), (1246, 402), (1205, 416), (1160, 414), (1118, 402)]), 1.6)
    return img(a*(1-m)+np.roll(a, -46, 0)*.9*m)
S = {"d1": (lap, [([(264, 110), (440, 108), (440, 243), (264, 243)], dict(ink=(70, 52, 40))), ([(392, 806), (556, 800), (556, 842), (392, 848)], dict(ink=(104, 118, 126)))]),
     "d2": (None, [([(462, 752), (712, 800), (712, 985), (462, 890)], dict(ink=(240, 196, 92)))]),
     "d3": (None, [([(196, 996), (596, 996), (596, 1054), (196, 1054)], dict(ink=GOLD))]),
     "d4": (onecoin, [([(104, 975), (430, 975), (430, 1060), (104, 1060)], dict(ink=GOLD))]),
     "d5": (None, [([(494, 830), (694, 830), (694, 940), (494, 940)], dict(ink=GOLD))])}
if __name__ == "__main__":
    for n, (fix, signs) in S.items():
        im = Image.open(f"{F}/{n}_v1.png").convert("RGB"); im = fix(im) if fix else im
        for q, o in signs: im = paint(im, [(x*K, y*K) for x, y in q], "ink", **o)
        im.save(f"{F}/final/{n}.png")
