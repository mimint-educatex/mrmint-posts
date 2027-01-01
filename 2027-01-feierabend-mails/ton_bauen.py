import sys; sys.path.insert(0, "../tools/reel_remotion")
from ton import T, lade, ton
lade()
ton(sfx=[(1, T(1, "eine") - 0.05, "mouse-click", 0.3), (3, T(3, "aus") - 0.05, "switch", 0.3)])
