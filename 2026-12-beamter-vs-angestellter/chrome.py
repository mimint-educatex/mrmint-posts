import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mrmint_mint2 import *
P = Post(total=8)
K = ["BEAMTER ODER ANGESTELLT?", "GEHALT", "KRANKMELDUNG", "VERSETZUNG", "STREIKRECHT", "SICHERHEIT", "ENTSCHEIDUNG", "Und bei dir?"]
for i, k in enumerate(K, 1):
    if i == 1: img, d, y = P.cover(k, "X", "Y"); P.done(img, d, 600, dark=True)
    elif i == 8: img, d, y = P.end(k, "X", "Y"); P.done(img, d, y, dark=True)
    else: img, d, y = P.page(k, "X"); P.done(img, d, y)
P.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "chrome"), prefix="c")
