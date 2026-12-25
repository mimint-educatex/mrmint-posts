import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mrmint_mint2 import *
P = Post(total=10)
K = ["DETEKTOR? NICHT SICHER", "KEINE GARANTIE", "OPENAI SCHALTET AB", "25 UND 9 PROZENT", "FALSCHER ALARM", "14 TOOLS GETESTET", "LANDESZENTRUM WARNT", "DEN WEG SEHEN", "KURZ NACHFRAGEN", "Und bei dir?"]
for i, k in enumerate(K, 1):
    if i == 1: img, d, y = P.cover(k, "X", "Y"); P.done(img, d, 600, dark=True)
    elif i == 10: img, d, y = P.end(k, "X", "Y"); P.done(img, d, y, dark=True)
    else: img, d, y = P.page(k, "X"); P.done(img, d, y)
P.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "chrome"), prefix="c")
