import sys, os; POSTDIR = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(POSTDIR, "..", "tools"))
from mrmint_mint2 import *
s = Image.open(os.path.join(POSTDIR, "jungs_1.png")).convert("RGB")
sc = 1250 / H; t = s.resize((int(W * sc), 1250), Image.LANCZOS)
c = Image.new("RGB", (1080, 1920), DG); c.paste(t, ((1080 - t.width) // 2, 250))
d = ImageDraw.Draw(c)
d.text((540, 1580), "Neuer Post im Profil", font=BODY(40, "SemiBold"), fill=WHITE, anchor="mm")
c.save(os.path.join(POSTDIR, "story.png"))
