import sys; sys.path.insert(0, "../tools/reel_remotion")
from ton import T, lade, ton
lade()
ton({1: [2, 3, 2, 2, 1], 2: [3, 2, 3, 4, 3, 2], 3: [3, 3, 2, 3, 3, 3], 4: [3, 4, 4, 2, 2], 5: [3, 4, 4, 2]},
    sfx=[(2, T(2, "Termin"), "mouse-click", 0.25), (3, T(3, "zwei") + 0.2, "switch", 0.2), (4, T(4, "Alles"), "page-turn", 0.28)])
