W_ = {
 1: "Lehrkräfte, 0 1.04|mal 1.16 1.28|zugespitzt: 1.36 2.32|Viele 2.36 2.56|Textaufgaben 2.64 3.44|sind 3.52 3.76|eher 3.8 4|Leseaufgaben 4.08 5.04|als 5.12 5.28|Rechenaufgaben. 5.36 6.48",
 2: "Wer 0 0.16|daran 0.2 0.48|scheitert, 0.56 1.28|bekommt 1.36 1.6|schnell 1.64 1.92|das 2 2.08|Etikett: 2.16 2.72|kann 3.04 3.2|nicht 3.28 3.44|rechnen. 3.52 4.24",
 3: "Studien 0 0.48|deuten 0.52 0.8|darauf 0.853 1.12|hin: 1.24 1.84|Sprachkompetenz 1.96 2.96|hängt 3.04 3.28|in 3.36 3.44|Mathetests 3.56 4.24|enger 4.32 4.56|mit 4.64 4.72|der 4.76 4.8|Leistung 4.88 5.28|zusammen 5.32 5.76|als 5.84 6.08|reine 6.16 6.48|Lesekompetenz. 6.6 7.76",
 4: "Gleichzeitig 0 0.72|können 0.8 1.04|schwer 1.12 1.44|lesbare 1.56 1.92|Aufgaben 2 2.48|die 2.56 2.64|Lösungsquote 2.72 3.52|aller 3.6 3.84|senken, 3.92 4.64|nicht 4.72 4.88|nur 4.96 5.04|bei 5.12 5.2|Lernenden 5.24 5.68|mit 5.76 5.84|Sprachhürden. 5.92 6.88",
 5: "Im 0 0.16|Bildungsplan 0.2 0.8|Baden-Württemberg 0.88 1.76|heißt 1.8 2.04|es: 2.08 2.6|Leseverständnis 2.88 3.92|ist 4 4.24|spätestens 4.32 5.04|in 5.08 5.12|der 5.2 5.28|Sekundarstufe 5.32 6.08|eins 6.24 6.48|Sache 6.8 7.12|aller 7.36 7.6|Fächer. 7.64 8.32",
 6: "Eine 0 0.32|Hilfe: 0.373 1|erst 1.28 1.52|die 1.6 1.68|Frage 1.76 2.08|finden 2.16 2.56|und 2.64 2.72|unterstreichen, 2.84 3.92|dann 4 4.24|die 4.32 4.4|wichtigen 4.44 4.8|Zahlen 4.96 5.28|markieren. 5.4 6.08",
 7: "Eine 0 0.24|verbreitete 0.32 0.8|Empfehlung: 0.92 1.92|die 2 2.08|Aufgabe 2.2 2.64|in 2.76 2.88|eigenen 2.92 3.28|Worten 3.36 3.68|erzählen 3.76 4.16|lassen, 4.24 4.64|bevor 4.76 5.04|gerechnet 5.16 5.52|wird. 5.6 6.08",
 8: "Bei 0 0.16|der 0.2 0.24|Skizze 0.32 0.8|zählt 0.88 1.12|offenbar 1.2 1.6|die 1.64 1.68|Qualität: 1.76 2.48|Die 2.96 3.04|bloße 3.12 3.44|Aufforderung 3.52 4.16|zu 4.24 4.32|zeichnen 4.4 4.96|brachte 5.12 5.44|in 5.48 5.52|einer 5.6 5.76|Studie 5.84 6.24|noch 6.36 6.48|keinen 6.56 6.8|Vorteil. 6.88 7.68",
 9: "Wie 0 0.24|stark 0.32 0.56|jeder 0.64 0.88|Trick 0.96 1.2|einzeln 1.24 1.68|wirkt, 1.72 2.08|ist 2.2 2.32|teils 2.36 2.56|noch 2.64 2.8|offen, 2.88 3.52|zum 3.6 3.76|Ausprobieren 3.84 4.48|taugen 4.52 4.72|sie 4.8 4.88|trotzdem. 4.92 5.68",
 10: "Was 0 0.32|hilft 0.4 0.64|bei 0.72 0.8|dir, 0.88 1.2|wenn 1.24 1.36|eine 1.4 1.6|Textaufgabe 1.68 2.4|nur 2.48 2.72|angestarrt 2.84 3.44|wird? 3.52 4",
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
