# Umbau eines Stimm-Reels ohne neue Stimme: Folien streichen/umstellen, Pausen kuerzen, groessere Bilder, lauter Ton, Soundeffekte.
# Nutzung: siehe umbau_film.py im Videoordner (Beispiel 2026-12-lehrprobe-sinnvoll). Laedt die Szenen aus dessen anim.py.
import sys, os, math, re, subprocess, cv2, numpy as np
from PIL import Image, ImageDraw
TOOL = os.path.dirname(os.path.abspath(__file__))
FPS = 30; K = 1.08; LEAD0 = 0.1; LEAD = 0.13; TAIL = 0.08; CAPY = 1345; OFF = 100; TOP, BOT = 150, 1165

class Film:
    def __init__(self, anim, order, kick, dark, scenes=None, path=None, sfx=(), cuts=None, endtail=0.8, subs=None, musik=0.09, zone=None, audio="audio_f", sanft=False, musikdatei="musik.wav", musikende=None, farbe=None, boden=None):
        """order: alte Foliennummern; cuts: {folie: (start, ende)} in Rohzeit; sfx: (folie, rohzeit, name, lautstaerke)"""
        self.a = anim; self.order = order; self.kick = kick; self.dark = dark; self.path = path or {}; self.sfx = sfx; self.audio = audio; self.sanft = sanft; self.musikdatei = musikdatei; self.musikende = musikende; self.farbe = farbe or {}; self.boden = boden or {}; self.musik = musik; self.zone = zone or {}  # zone: {folie: y}, ab dieser Hoehe wird gezoomt, die Ueberschrift darueber bleibt stehen
        self.scenes = dict(anim.SCENES); self.scenes.update(scenes or {})
        if hasattr(anim, "pop"):  # was bei 0 einblenden wuerde, ist im ersten Bild schon da
            alt = anim.pop; anim.pop = lambda t0, d=0.35: 1.0 if t0 <= 0.1 else alt(t0, d)
        self.seg = []; t = 0
        for n, i in enumerate(order):
            ws = anim.WORDS[i]; s, e = (cuts or {}).get(i, (0.0, ws[-1][2]))
            lead = LEAD0 if n == 0 else LEAD; tail = endtail if n == len(order) - 1 else TAIL
            d = round((lead + (e - s) / K + tail) * FPS) / FPS
            self.seg.append(dict(i=i, s=s, e=e, lead=lead, t0=t, d=d)); t += d
        self.total = t; self.subs = {}
        for g in self.seg:
            sub = (subs or {}).get(g["i"]) or anim.chunks(g["i"])
            self.subs[g["i"]] = [(a, b, w) for a, b, w in sub if a >= g["s"] - 0.1 and a < g["e"]]
    def cam(self, i, ta):
        kf = self.path[i]
        if ta <= kf[0][0]: return kf[0][1:]
        for a, b in zip(kf, kf[1:]):
            if ta < b[0]:
                u = (ta - a[0]) / (b[0] - a[0]); u = u * u * (3 - 2 * u)
                return tuple(a[k] + (b[k] - a[k]) * u for k in (1, 2, 3))
        return kf[-1][1:]
    def frame(self, n, ta):
        a = self.a; i = self.order[n]; dk = i in self.dark; bg = self.farbe.get(i, a.DG if dk else (255, 255, 255)); bo = self.boden.get(i)  # boden: (y, farbe) laeuft bis zum unteren Bildrand
        a.TA = ta; a.TXT.clear()
        L = np.empty((1350, 1080, 3), np.uint8); L[:] = bg
        if bo: L[bo[0]:] = bo[1]
        L = self.scenes[i](L)
        if a.TXT: L = a.text(L, a.TXT)
        if i in self.path:
            s, fx, fy = self.cam(i, ta)
            if s > 1.002:
                Z = self.zone.get(i, TOP); w, h = 1080 / s, (BOT - Z) / s
                x0 = min(max(fx - w / 2, 0), 1080 - w); y0 = min(max(fy - h / 2, Z), BOT - h)
                M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s + Z]]); head = L[:Z].copy()
                L = cv2.warpAffine(L, M, (1080, 1350), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); L[:Z] = head
        C = np.empty((1920, 1080, 3), np.uint8); C[:] = bg
        if bo: C[bo[0] + OFF:] = bo[1]
        C[TOP + OFF:BOT + OFF] = L[TOP:BOT]
        im = Image.fromarray(C); d = ImageDraw.Draw(im)
        d.text((60, 190), self.kick[n], font=a.HEAD(38), fill=a.MINT, anchor="ls")
        d.text((1020, 190), f"{n + 1}/{len(self.order)}", font=a.BODY(38, "SemiBold"), fill=(255, 255, 255) if dk else (90, 105, 100), anchor="rs")
        lg = self.logo(dk); im.paste(lg, (60, 1436), lg)
        d.text((1020, 1500), "@mrmint18", font=a.BODY(34, "Medium"), fill=(190, 215, 208) if dk else (90, 105, 100), anchor="rm")
        return self.caption(im, i, ta)
    def logo(self, dk):
        if not hasattr(self, "_lg"):
            import mrmint_mint2 as m
            self._lg = {}
            for k, src in ((0, m.LOGO_GREEN), (1, getattr(m, "LOGO_WHITE", m.LOGO_GREEN))):
                l = src.convert("RGBA"); self._lg[k] = l.resize((int(l.width * 120 / l.height), 120), Image.LANCZOS)
        return self._lg[int(dk)]
    def caption(self, im, i, ta):
        cur = None
        for s, e, ws in self.subs[i]:
            if s <= ta < e: cur = ws
        if ta < self.subs[i][0][0] + 0.2: cur = self.subs[i][0][2]
        if not cur: return np.array(im)
        a = self.a; d = ImageDraw.Draw(im, "RGBA"); sz = 70
        while True:
            f = a.HEAD(sz); sp = d.textlength(" ", font=f); wd = [d.textlength(w, font=f) for w in cur]; tw = sum(wd) + sp * (len(cur) - 1)
            if tw < 930 or sz < 44: break
            sz -= 3
        key = max(range(len(cur)), key=lambda k: len(cur[k])) if max(len(w) for w in cur) >= 7 else -1
        x = 540 - tw / 2; d.rounded_rectangle([x - 34, CAPY - 66, x + tw + 34, CAPY + 66], radius=34, fill=(8, 40, 32, 235))
        for k, w in enumerate(cur):
            d.text((x, CAPY), w, font=f, fill=(94, 214, 202) if k == key else (255, 255, 255), anchor="lm"); x += wd[k] + sp
        return np.array(im)
    def ta(self, g, t): return g["s"] + (t - g["lead"]) * K
    def stills(self, out, step=None):
        """Kontaktbogen: je Folie Bilder nach 5, 35, 65, 95 Prozent; Folie 1 zusaetzlich Bild 0"""
        ims = []
        for n, g in enumerate(self.seg):
            for f in (0.0, 0.33, 0.66, 0.97): ims.append(Image.fromarray(self.frame(n, self.ta(g, g["d"] * f))).resize((360, 640)))
        sh = Image.new("RGB", (360 * 8, 640 * math.ceil(len(ims) / 8)), (128, 128, 128))
        for k, im in enumerate(ims): sh.paste(im, (360 * (k % 8), 640 * (k // 8)))
        sh.save(out)
    def video(self, out="stumm.mp4"):
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for n, g in enumerate(self.seg):
            for f in range(round(g["d"] * FPS)): p.stdin.write(self.frame(n, self.ta(g, f / FPS)).tobytes())
        p.stdin.close(); assert p.wait() == 0
    def ton(self, video="stumm.mp4", out="reel.mp4", ziel=None):
        ziel = ziel or (-16.5 if self.sanft else -14.5)
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", os.path.join(TOOL, self.musikdatei)]; f = []; n = 1
        for g in self.seg:
            cmd += ["-i", next(p for p in (f"{self.audio}/s{g['i']}.wav", f"{self.audio}/s{g['i']}.mp3") if os.path.exists(p))]; a0 = g["s"] / K; a1 = min(g["e"] / K + 0.12, 1e9); dl = int((g["t0"] + g["lead"]) * 1000)
            f.append(f"[{n}:a]aresample=44100,aformat=channel_layouts=stereo,atrim={a0:.3f}:{a1:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={a1 - a0 - 0.05:.3f}:d=0.05,adelay={dl}:all=1[v{n}]"); n += 1
        nv = n - 1
        f.append("".join(f"[v{k}]" for k in range(1, n)) + f"amix=inputs={nv}:normalize=0:dropout_transition=0," + ("acompressor=threshold=0.1:ratio=1.8:attack=15:release=180" if self.sanft else "acompressor=threshold=0.08:ratio=3:attack=5:release=90") + "[vo]")
        fx = ""
        for i, tr, name, vol in self.sfx:
            g = [q for q in self.seg if q["i"] == i][0]; t = g["t0"] + g["lead"] + (tr - g["s"]) / K
            cmd += ["-i", os.path.join(TOOL, "sfx", name + ".wav")]; f.append(f"[{n}:a]aresample=44100,aformat=channel_layouts=stereo,volume={vol},adelay={int(t * 1000)}:all=1[x{n}]"); fx += f"[x{n}]"; n += 1
        me = self.total if self.musikende is None else next(q["t0"] for q in self.seg if q["i"] == self.musikende)  # Musik endet vor dieser Folie
        f.append(f"[0:a]aresample=44100,aformat=channel_layouts=stereo,volume={self.musik},atrim=0:{self.total},afade=t=out:st={me - 0.35}:d=0.35[m]")
        f.append(f"[m][vo]{fx}amix=inputs={2 + len(self.sfx)}:normalize=0:duration=first[a]")
        subprocess.run(cmd + ["-filter_complex", ";".join(f), "-map", "[a]", "-t", f"{self.total:.3f}", "/tmp/_mix.wav"], check=True)
        LA, LR = (12, 200) if self.sanft else (5, 50)
        def lufs(af):
            r = subprocess.run(["ffmpeg", "-nostats", "-i", "/tmp/_mix.wav", "-af", af + ",ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
            return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
        db = 0.0
        for _ in range(6): db += ziel - lufs(f"volume={db}dB,alimiter=limit=0.72:attack={LA}:release={LR}:level=false")
        af = f"volume={db}dB,alimiter=limit=0.72:attack={LA}:release={LR}:level=false"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", "/tmp/_mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", af, "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{self.total:.3f}", "-movflags", "+faststart", out], check=True)
        print(out, round(self.total, 1), "s, Lautheit", lufs(af), "LUFS, Verstaerkung", round(db, 1), "dB")
def blase(L, x0, y0, x1, y1, tx, fill, line, th=8, r=36):
    """Sprechblase ohne Naht am Zipfel"""
    m = np.zeros(L.shape[:2], np.uint8)
    cv2.rectangle(m, (x0 + r, y0), (x1 - r, y1), 255, -1); cv2.rectangle(m, (x0, y0 + r), (x1, y1 - r), 255, -1)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)): cv2.circle(m, (cx, cy), r, 255, -1, cv2.LINE_AA)
    cv2.fillPoly(m, [np.array([(tx, y1 - 2), (tx + 56, y1 - 2), (tx + 14, y1 + 56)], np.int32)], 255, cv2.LINE_AA)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * th + 1, 2 * th + 1)); o = cv2.dilate(m, k)
    for mk, c in ((o, line), (m, fill)):
        a = (mk.astype(np.float32) / 255)[..., None]; L[:] = (L * (1 - a) + np.array(c, np.float32) * a).astype(np.uint8)
def kopf(A, alt, neu, size, y, col, bg=(255, 255, 255)):
    """Ueberschrift ab dem ersten Bild: alten Text entfernen, neuen setzen"""
    A.TXT[:] = [x for x in A.TXT if x[2] != alt]
    if neu: A.TXT.append((540, y, neu, A.HEAD(size), col, "mm"))
def main(film):
    m = sys.argv[1] if len(sys.argv) > 1 else "alles"
    if m == "stills": film.stills(sys.argv[2])
    if m in ("alles", "bild"): film.video()
    if m in ("alles", "ton"): film.ton(out=sys.argv[2] if len(sys.argv) > 2 else "reel.mp4")
    if m == "alles": Image.fromarray(film.frame(0, film.ta(film.seg[0], getattr(film, "coverzeit", 0)))).save("cover.png")
