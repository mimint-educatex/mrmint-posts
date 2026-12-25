W_ = {
 1: "Die 0 0.16|Lehrprobe 0.24 0.8|ist 0.92 1.04|realitätsfern. 1.16 2.48|Trotzdem 2.52 3.12|hat 3.2 3.36|sie 3.4 3.44|ihren 3.48 3.76|Sinn. 3.8 4.4",
 2: "Im 0 0.16|Referendariat 0.28 1.12|wechseln 1.2 1.52|sich 1.56 1.76|normale 1.92 2.24|Alltagsstunden 2.32 3.28|und 3.36 3.6|aufwendig 3.76 4.32|vorbereitete 4.36 5.04|Lehrproben 5.12 5.68|ab. 5.76 6.16",
 3: "An 0 0.16|einer 0.24 0.4|Lehrprobenstunde 0.44 1.44|hängen 1.52 1.84|locker 2.04 2.24|zehn 2.4 2.64|bis 2.72 2.88|zwanzig 2.96 3.36|Stunden 3.44 3.76|Vorbereitung, 3.84 4.88|vor 4.96 5.04|allem 5.12 5.28|für 5.36 5.52|selbst 5.6 5.84|erstelltes 5.92 6.32|Material. 6.4 7.2",
 4: "Im 0 0.16|Alltag 0.24 0.64|ist 0.72 0.8|das 0.88 0.96|nicht 1 1.2|machbar, 1.28 2.08|und 2.2 2.32|dort 2.48 2.64|erwartet 2.72 3.12|es 3.2 3.28|auch 3.333 3.44|niemand. 3.48 4.16",
 5: "Die 0 0.16|Prüfer 0.24 0.56|wollen 0.64 0.8|sehen, 0.88 1.173|was 1.227 1.28|du 1.36 1.52|kannst 1.6 2.08|und 2.32 2.56|was 2.64 2.8|das 2.88 2.96|Bestmögliche 3.12 3.84|wäre, 3.92 4.4|wenn 4.427 4.48|du 4.56 4.64|die 4.72 4.8|Zeit 4.88 5.12|hättest. 5.147 5.84",
 6: "Die 0 0.16|Beurteilung 0.24 0.8|der 0.88 0.96|Unterrichtspraxis 1.04 2.16|ist 2.24 2.4|ein 2.52 2.64|eigener 2.68 3.04|Teil 3.12 3.28|der 3.36 3.44|Abschlussprüfung. 3.56 4.64",
 7: "Meine 0 0.32|Einordnung: 0.44 1.44|Wer 1.52 1.6|es 1.72 1.84|einmal 1.96 2.16|richtig 2.24 2.56|gemacht 2.64 2.96|hat, 3.04 3.44|setzt 3.52 3.84|später 3.92 4.24|mit 4.36 4.48|weniger 4.6 4.88|Aufwand 4.96 5.44|gute 5.6 5.84|Stunden 5.92 6.32|um. 6.4 6.88",
 8: "Im 0 0.16|Alltag 0.28 0.64|speckt 0.72 0.96|man 1.04 1.12|die 1.16 1.2|Stunde 1.28 1.6|ab 1.76 1.92|und 2.08 2.32|pickt 2.4 2.587|sich 2.613 2.88|einzelne 3 3.36|Elemente 3.44 3.92|heraus. 4.04 4.72",
 9: "Ob 0 0.16|der 0.24 0.32|Aufwand 0.4 0.8|in 0.88 0.96|diesem 1.04 1.36|Ausmaß 1.44 1.92|sinnvoll 1.96 2.4|ist, 2.48 3.12|weiß 3.2 3.36|ich 3.44 3.52|selbst 3.6 3.84|nicht. 3.92 4.4",
 10: "Wie 0 0.16|war 0.24 0.32|das 0.4 0.48|bei 0.56 0.64|dir: 0.8 1.04|Hat 1.44 1.6|dir 1.68 1.76|die 1.8 1.84|Lehrprobe 1.92 2.4|etwas 2.48 2.72|gebracht, 2.8 3.6|oder 3.76 3.92|war 4 4.16|der 4.2 4.24|Aufwand 4.32 4.72|zu 4.76 4.8|groß? 4.88 5.6",
}
WORDS = {k: [(p.split()[0], float(p.split()[1]), float(p.split()[2])) for p in v.split('|')] for k, v in W_.items()}
def chunks(i, maxw=4, maxc=24):
    ws = WORDS[i]; out = []; cur = []
    for w in ws:
        if cur and (len(cur) >= maxw or len(" ".join(x[0] for x in cur + [w])) > maxc):
            out.append(cur); cur = []
        cur.append(w)
        if w[0][-1] in ".?!:": out.append(cur); cur = []
    if cur: out.append(cur)
    res = []
    for k, c in enumerate(out):
        s = c[0][1]; e = out[k + 1][0][1] if k + 1 < len(out) else c[-1][2] + 0.4
        e = min(e, c[-1][2] + 0.5)
        res.append((s - 0.05, max(e, s + 0.5), [x[0] for x in c]))
    return res
