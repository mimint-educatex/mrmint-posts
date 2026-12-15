import sys, os
sys.path.insert(0, "/home/claude/mrmint-posts/tools")
from mrmint_mint2 import *
P = Post(total=7)
K = ["AUS MEINEM REFERENDARIAT", "AUSTAUSCH", "VERGLEICHBAR?", "EIGENE KLASSE", "METHODEN", "NOTE", "Und bei dir?"]
for i, k in enumerate(K, 1):
    if i == 1: img, d, y = P.cover(k, "X", "Y"); P.done(img, d, 600, dark=True)
    elif i == 7: img, d, y = P.end(k, "X", "Y"); P.done(img, d, y, dark=True)
    else: img, d, y = P.page(k, "X"); P.done(img, d, y)
P.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "chrome"), prefix="c")
