import sys; sys.path.insert(0, "../tools/reel_remotion")
from ton import T, lade, ton
lade()
ton(sfx=[(1, T(1, "nicht") + 0.1, "switch", 0.3), (3, T(3, "früher") - 0.1, "mouse-click", 0.2)])
