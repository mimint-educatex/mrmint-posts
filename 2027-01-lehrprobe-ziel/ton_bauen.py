import sys; sys.path.insert(0, "../tools/reel_remotion")
from ton import T, lade, ton
lade()
ton(sfx=[(1, T(1, "können") - 0.1, "whoosh", 0.2), (2, T(2, "festgenagelt") - 0.1, "mouse-click", 0.3), (4, T(4, "bearbeiten") - 0.2, "page-turn", 0.25)])
