import sys; sys.path.insert(0, "../tools/reel_remotion")
from ton import T, lade, ton
lade()
ton(sfx=[(1, T(1, "Überraschung") - 0.1, "page-turn", 0.28), (3, T(3, "zeigen") - 0.1, "whoosh", 0.2)])
