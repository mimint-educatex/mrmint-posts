W_ = {
 1: "Lehrkräfte, 0 0.88|ihr 0.96 1.04|wollt 1.08 1.28|Zeit 1.36 1.52|sparen? 1.6 2.16|Mir 2.4 2.56|helfen 2.6 2.88|zwei 2.96 3.2|Dinge: 3.28 4|Selbstkontrolle 4.08 4.88|und 5.12 5.28|KI. 5.36 6.16",
 2: "Meine 0 0.24|Schüler 0.32 0.64|bekommen 0.76 1.04|bei 1.16 1.28|Arbeitsblättern 1.36 2.08|und 2.16 2.24|Buchaufgaben 2.32 3.04|die 3.12 3.2|Lösungen 3.24 3.76|und 3.92 4.08|kontrollieren 4.16 4.64|sich 4.72 4.88|selbst. 5 5.6",
 3: "Arbeitsblätter 0 0.8|gibt 0.88 1.04|es 1.12 1.2|bei 1.28 1.36|mir 1.48 1.6|nur 1.68 1.84|mit 1.92 2|Lösungen, 2.08 2.96|und 3.08 3.2|ich 3.36 3.44|nehme 3.52 3.76|öfter 3.8 4.08|das 4.16 4.24|Buch 4.32 4.48|zur 4.52 4.64|Hand. 4.72 5.28",
 4: "Das 0 0.24|klappt 0.32 0.56|nicht 0.6 0.8|von 0.88 0.96|allein: 1.08 1.84|Der 1.92 2|Umgang 2.08 2.4|mit 2.48 2.56|den 2.64 2.72|Lösungen 2.8 3.28|muss 3.36 3.52|geübt 3.6 4.08|und 4.24 4.4|zum 4.44 4.56|Ritual 4.64 5.12|werden. 5.2 5.76",
 5: "Und 0 0.16|es 0.32 0.4|geht 0.48 0.64|nicht 0.72 0.96|mit 1.04 1.12|jeder 1.2 1.44|Klasse. 1.52 2.08",
 6: "Die 0 0.16|Forschung 0.24 0.56|gibt 0.6 0.8|Hinweise, 0.84 1.6|dass 1.68 1.84|Selbstkontrolle 1.92 2.72|im 2.8 2.88|Durchschnitt 2.96 3.52|die 3.6 3.68|Leistung 3.76 4.16|verbessern 4.28 4.64|kann. 4.72 5.2",
 7: "Der 0 0.16|zweite 0.24 0.48|Zeitsparer 0.56 1.28|ist 1.36 1.44|die 1.52 1.6|KI: 1.72 2.64|Mit 2.72 2.8|einem 2.88 3.04|guten 3.12 3.36|Grundgerüst 3.44 4.16|kann 4.24 4.4|ich 4.44 4.48|ihr 4.56 4.8|viel 4.84 5.12|abgeben, 5.24 5.92|und 6 6.08|sie 6.16 6.32|erstellt 6.4 6.72|dann 6.8 6.96|gutes 7 7.28|Material. 7.56 8.16",
 8: "Am 0 0.16|Anfang 0.28 0.56|ist 0.64 0.72|das 0.8 0.88|viel 1.04 1.28|Arbeit, 1.36 2.16|und 2.24 2.4|mit 2.48 2.56|Fachwissen 2.6 3.12|schaue 3.2 3.44|ich 3.48 3.52|am 3.6 3.68|Ende 3.76 3.92|noch 4 4.16|einmal 4.24 4.4|drüber. 4.48 5.12",
 9: "Wichtig: 0 0.76|Keine 0.96 1.28|Namen 1.36 1.68|oder 1.76 1.92|Schülerdaten 2 2.64|in 2.72 2.8|KI-Tools 2.88 3.44|eingeben, 3.52 4.16|die 4.2 4.24|dafür 4.32 4.56|nicht 4.72 4.96|freigegeben 5.04 5.6|sind. 5.68 6.24",
 10: "Wie 0 0.16|sparst 0.24 0.56|du 0.6 0.64|Zeit: 0.72 1.52|mit 1.6 1.68|Lösungen 1.76 2.16|zur 2.24 2.32|Selbstkontrolle 2.4 3.28|oder 3.52 3.76|mit 3.92 4.08|KI 4.16 4.64|fürs 4.72 4.96|Material? 5.28 5.84",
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
