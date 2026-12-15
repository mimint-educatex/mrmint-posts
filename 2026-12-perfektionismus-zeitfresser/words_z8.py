W_ = {
 1: "Das 0.0 0.24|kann 0.32 0.48|im 0.52 0.56|Referendariat 0.64 1.6|ein 1.76 1.92|echter 2.04 2.32|Zeitfresser 2.48 3.12|sein. 3.28 3.76",
 2: "Oh, 0.72 1.12|das 1.44 1.6|muss 1.64 1.76|noch 1.84 1.92|ein 2.0 2.16|bisschen 2.24 2.56|weiter 2.64 2.88|nach 2.92 3.12|links. 3.2 3.88|Und 4.88 4.96|das 5.04 5.12|vielleicht 5.16 5.52|doch 5.6 5.76|nochmal 5.84 6.16|weiter 6.2 6.4|nach 6.44 6.64|oben. 6.72 7.24|Und 8.2 8.32|das 8.4 8.56|sitzt 8.6 8.96|auch 9.0 9.12|noch 9.2 9.28|nicht 9.36 9.52|optimal. 9.64 10.4",
 3: "Hast 0.0 0.24|du 0.28 0.32|dich 0.373 0.48|gerade 0.6 0.88|selbst 0.96 1.28|erkannt? 1.36 2.08",
 4: "Perfektionismus 0.0 0.96|bei 1.04 1.2|Arbeitsblättern 1.28 2.0|und 2.04 2.08|PowerPoints 2.16 2.96|kann 3.04 3.2|dich 3.24 3.52|unnötig 3.64 4.08|viel 4.12 4.32|Zeit 4.4 4.56|kosten. 4.64 5.28",
 5: "Dabei 0.0 0.32|ist 0.4 0.48|den 0.52 0.56|Prüfern 0.64 1.12|der 1.2 1.28|Millimeter 1.36 1.92|egal. 2.2 2.64|Und 2.8 2.88|den 2.96 3.04|Schülern 3.12 3.52|auch. 3.56 4.08",
 6: "Entscheidend 0.0 0.64|sind 0.68 0.88|der 1.04 1.2|strukturelle 1.36 1.84|Aufbau 1.92 2.48|und 2.64 2.8|die 2.88 2.96|Inhalte. 3.04 3.92",
 7: "Verliere 0.0 0.48|dich 0.533 0.64|also 0.76 0.88|nicht 0.96 1.2|in 1.28 1.36|Planungsdetails, 1.44 2.52|die 2.56 2.64|am 2.72 2.8|Ende 2.88 3.12|nicht 3.2 3.44|ausschlaggebend 3.56 4.24|sind. 4.28 4.8",
 8: "Wo 0.0 0.24|investierst 0.44 0.88|du 1.0 1.12|zu 1.2 1.36|viel 1.44 1.6|Zeit? 1.68 2.08|Schreib 2.48 2.72|es 2.8 2.88|in 2.92 2.96|die 3.0 3.04|Kommentare. 3.12 4.0",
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
