import sys; sys.path.insert(0, "../tools/reel_remotion")
from ton import T, lade, ton
lade()
ton(sfx=[(1, T(1, "Pflicht"), "mouse-click", 0.35), (4, 1.2, "whoosh", 0.15)])
