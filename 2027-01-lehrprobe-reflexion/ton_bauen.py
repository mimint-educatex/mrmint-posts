import sys; sys.path.insert(0, "../tools/reel_remotion")
from ton import T, lade, ton
lade()
ton(sfx=[(1, T(1, "nicht"), "whip", 0.2), (3, T(3, "ändern") - 0.3, "switch", 0.25)])
