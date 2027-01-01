import sys; sys.path.insert(0, "../tools/reel_remotion")
from ton import T, lade, ton
lade()
ton(sfx=[(1, T(1, "Belege") - 0.05, "page-turn", 0.28), (2, T(2, "ausreichend") - 0.1, "mouse-click", 0.3)])
