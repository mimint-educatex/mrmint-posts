# Optional: sfx.txt im Videoordner, je Zeile "Sekunde Name [Lautstaerke]", z. B. "2.4 whip 0.3" (Dateien in sfx/, siehe sfx/LIZENZEN.md)
# Mux: stumm.mp4 + Stimmen (audio_f/sN.mp3) + Musik -> reel.mp4. Im Videoordner ausfuehren: python3 mux.py
import subprocess, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = eval(open("aud.txt").read()); A0 = 0.4; K = 1.08; TAIL = 0.9; n = len(AUD)
DUR = [A0 + a / K + TAIL for a in AUD]; total = sum(DUR); starts = [sum(DUR[:i]) for i in range(n)]
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", "stumm.mp4", "-stream_loop", "-1", "-i", os.path.join(HERE, "musik.wav")]
for i in range(n): cmd += ["-i", f"audio_f/s{i+1}.mp3"]
SFX = [z.split("#")[0].split() for z in open("sfx.txt")] if os.path.exists("sfx.txt") else []
SFX = [(float(z[0]), z[1], float(z[2]) if len(z) > 2 else 0.3) for z in SFX if z]
for _, name, _ in SFX: cmd += ["-i", os.path.join(HERE, "sfx", name + ".wav")]
f = [f"[{i+2}:a]adelay={int((starts[i]+A0)*1000)}|{int((starts[i]+A0)*1000)}[v{i}]" for i in range(n)]
f.append("".join(f"[v{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0:dropout_transition=0[vo]")
f.append("[1:a]volume=0.09[m]")
for j, (t, _, v) in enumerate(SFX): f.append(f"[{n+2+j}:a]aresample=44100,aformat=channel_layouts=stereo,volume={v},adelay={int(t*1000)}:all=1[x{j}]")
fx = "".join(f"[x{j}]" for j in range(len(SFX)))
f.append(f"[vo][m]{fx}amix=inputs={2+len(SFX)}:normalize=0:duration=first,alimiter=limit=0.95[a]")
cmd += ["-filter_complex", ";".join(f), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", "reel.mp4"]
subprocess.run(cmd, check=True); print("reel.mp4", round(total, 1), "s")
