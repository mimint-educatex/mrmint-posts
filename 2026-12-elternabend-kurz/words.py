W_ = {
 1: "Dein 0 0.24|Elternabend 0.32 0.96|muss 1.12 1.36|keine 1.44 1.68|zwei 1.76 1.92|Stunden 2 2.4|dauern. 2.48 3.12",
 2: "Ich 0 0.16|halte 0.24 0.4|meinen 0.44 0.72|Elternabend 0.8 1.44|kurz, 1.52 2.24|aber 2.4 2.56|sehr 2.72 2.88|informativ. 2.96 4",
 3: "Alle 0 0.24|kommen 0.32 0.56|müde 0.64 0.96|vom 1.04 1.2|Tag, 1.4 1.92|und 2.04 2.16|keiner 2.24 2.56|hat 2.64 2.72|Lust 2.8 2.96|auf 3.08 3.2|zwei 3.24 3.44|Stunden. 3.52 4.32",
 4: "In 0 0.16|Baden-Württemberg 0.24 0.96|ist 1.04 1.12|die 1.2 1.28|Klassenpflegschaft 1.32 2.24|für 2.32 2.4|die 2.48 2.56|Themen 2.64 2.88|der 2.96 3.04|ganzen 3.12 3.44|Klasse 3.52 3.76|da, 3.84 4.56|Einzelfälle 4.6 5.28|gehören 5.36 5.76|laut 5.813 5.92|Kultusministerium 6 7.12|grundsätzlich 7.2 7.84|nicht 7.92 8.16|dorthin. 8.2 8.88",
 5: "Dafür 0 0.32|gibt 0.36 0.48|es 0.56 0.72|Elternsprechstunden 0.8 1.92|und 2.08 2.32|Elternsprechtage. 2.4 3.84",
 6: "Nach 0 0.24|dem 0.32 0.4|Elternabend 0.48 1.2|wollen 1.28 1.52|oft 1.6 1.84|Eltern 1.92 2.16|noch 2.24 2.32|kurz 2.4 2.64|persönlich 2.76 3.2|sprechen, 3.24 4.08|bei 4.16 4.24|mir 4.32 4.4|kam 4.48 4.72|so 4.8 4.88|eine 4.96 5.12|halbe 5.2 5.52|bis 5.6 5.84|eine 5.92 6.08|Stunde 6.24 6.56|dazu. 6.693 7.28",
 7: "Das 0 0.24|bringt 0.28 0.48|Austausch 0.56 1.2|und 1.28 1.44|kommt 1.52 1.68|gut 1.76 1.92|an, 2 2.56|aber 2.64 2.96|du 3.12 3.28|bleibst 3.36 3.6|eben 3.68 3.84|länger. 3.88 4.48",
 8: "Du 0 0.16|kannst 0.213 0.4|mit 0.52 0.64|gutem 0.68 0.96|Gewissen 1.04 1.44|sagen, 1.48 2|dass 2.053 2.16|der 2.24 2.32|Abend 2.4 2.72|nicht 2.76 3.04|für 3.12 3.2|Einzelgespräche 3.28 4|gedacht 4.08 4.4|ist, 4.52 4.96|und 5.12 5.28|einen 5.36 5.6|Termin 5.68 5.92|vereinbaren 6 6.56|lassen. 6.72 7.12",
 9: "Am 0 0.16|Ende 0.24 0.48|muss 0.56 0.8|jeder 0.84 1.04|für 1.12 1.28|sich 1.32 1.52|entscheiden, 1.64 2.12|was 2.16 2.32|für 2.36 2.4|ein 2.48 2.56|Typ 2.64 2.88|er 2.92 2.96|ist. 3.04 3.6",
 10: "Wie 0 0.16|lange 0.24 0.48|dauert 0.52 0.8|dein 0.96 1.2|Elternabend? 1.28 2.32",
 11: "Ich 0 0.16|plane 0.32 0.48|ihn 0.56 0.64|von 0.76 0.88|Anfang 0.96 1.28|an 1.36 1.44|kurz: 1.52 2.32|Was 2.44 2.56|ist 2.68 2.8|wirklich 2.88 3.28|relevant, 3.56 4|und 4.12 4.24|was 4.4 4.56|ist 4.64 4.72|nur 4.76 4.88|zur 4.92 5.04|Info? 5.12 5.76",
 12: "Die 0 0.16|wichtigen 0.24 0.56|Punkte 0.64 1.04|formuliere 1.12 1.6|ich 1.72 1.84|kurz 1.96 2.24|und 2.32 2.4|knapp. 2.48 3.12",
 13: "Alles 0 0.32|Weitere 0.4 0.8|bekommen 0.88 1.2|die 1.24 1.28|Eltern 1.36 1.6|danach 1.72 2.08|per 2.16 2.24|Elternbrief 2.32 3.04|oder 3.2 3.36|als 3.48 3.6|Folien, 3.68 4.56|mitschreiben 4.68 5.12|muss 5.16 5.28|also 5.36 5.6|niemand. 5.68 6.4",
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
