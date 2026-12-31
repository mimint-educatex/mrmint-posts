# Schneidet eine am Stueck erzeugte Aufnahme in Folien. Nie beschleunigen, nur schneiden und auf gleiche Lautheit bringen.
# Aufruf im Videoordner: from stimme import schneide; schneide(media_dict, [(folie, wortzahl), ...], weg=[(von_wort, bis_wort)])
import json, os, re, subprocess, numpy as np
def _lufs(f): return float(re.findall(r"I:\s+(-?[\d.]+)", subprocess.run(["ffmpeg", "-nostats", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr)[-1])
def schneide(m, teile, ordner="audio_neu", quelle="audio/am_stueck.mp3", gross=(), weg=()):
    """teile: Folie und Zahl der Woerter; gross: Woerter, die gross bleiben duerfen; weg: Wortindex-Bereiche, die herausgeschnitten werden (nur an Folienraendern)"""
    os.makedirs("audio", exist_ok=True); os.makedirs(ordner, exist_ok=True)
    if m.get("url"): subprocess.run(["curl", "-sSf", "-o", quelle, m["url"]], check=True)
    W = [[w["text"].strip(), w["start"], w["end"]] for w in m["words"] if w.get("type", "word") == "word" and w["text"].strip() and w["text"].strip()[0] != "["]
    for w in W:
        k = re.sub(r"\W", "", w[0])
        if len(k) > 2 and k.isupper() and k not in gross: w[0] = w[0].lower() if k not in ("JEDES",) else w[0].lower()
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", quelle, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(float)
    rms = lambda t: np.sqrt((x[int(t * 16000):int((t + .02) * 16000)] ** 2).mean())
    def grenze(a, b):  # leiseste Stelle zwischen Wort a und b
        ts = np.arange(W[a][2] - 0.12, W[b][1] + 0.06, .005); v = [rms(t) for t in ts]; k = int(np.argmin(v)); return float(ts[k] + .01), int(v[k])
    p = 0; out = {}
    for i, n in teile:
        while any(a == p for a, _ in weg): p = [b for a, b in weg if a == p][0]
        s = 0.0 if p == 0 else grenze(p - 1, p)[0]; e, pg = (len(x) / 16000, 0) if p + n >= len(W) else grenze(p + n - 1, p + n)
        f = f"{ordner}/s{i}.wav"; subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", quelle, "-af", f"atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.008", "-c:a", "pcm_s16le", "/tmp/_s.wav"], check=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "/tmp/_s.wav", "-af", f"volume={-23 - _lufs('/tmp/_s.wav')}dB", "-c:a", "pcm_s16le", f], check=True)
        out[i] = [(w[0], round(max(w[1] - s, 0), 3), round(min(w[2], e) - s, 3)) for w in W[p:p + n]]; print(i, f"{e - s:.1f}s Pegel am Schnitt {pg}:", " ".join(w[0] for w in out[i])); p += n
    assert p == len(W) or any(b == len(W) for _, b in weg), (p, len(W))
    json.dump(dict(tempo=1.0, worte=out), open(ordner + "/worte.json", "w"), ensure_ascii=False)
