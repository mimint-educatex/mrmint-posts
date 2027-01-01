import sys; sys.path.insert(0, "../tools/reel_remotion")
from ton import T, lade, ton
lade()
ton(sfx=[(4, T(4, "nicht"), "whoosh", 0.2), (5, T(5, "nicht"), "whip", 0.18)])
