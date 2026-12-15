W_ = {
 1: "Noten 0.0 0.48|abschaffen? 0.6 1.28|Ich 1.52 1.6|bin 1.68 1.76|als 1.84 1.92|Lehrer 2.0 2.32|trotzdem 2.36 2.8|dafür. 2.84 3.52",
 2: "Klar, 0.0 0.72|eine 0.76 0.96|Note 1.04 1.36|sagt 1.4 1.6|nicht 1.68 1.84|viel 1.92 2.08|aus. 2.28 2.68|Eine 2.88 3.12|einzige 3.16 3.52|Zahl 3.68 4.0|zeigt 4.08 4.4|nicht, 4.48 4.76|was 4.8 4.96|ein 5.04 5.12|Kind 5.2 5.44|wirklich 5.52 5.92|kann. 6.0 6.48",
 3: "Ich 0.0 0.16|habe 0.2 0.4|andere 0.48 0.72|Bewertungssysteme 0.8 1.68|beobachtet. 1.76 2.6|Sie 2.8 2.96|klingen 3.0 3.28|pädagogisch 3.36 4.0|sinnvoll, 4.04 4.88|sind 4.92 5.12|aber 5.24 5.36|umständlich 5.44 6.24|und 6.32 6.4|viel 6.56 6.8|aufwendiger. 6.88 7.84",
 4: "Und 0.0 0.16|was 0.24 0.32|ich 0.4 0.48|dabei 0.587 0.8|oft 0.92 1.04|gesehen 1.12 1.44|habe: 1.52 2.08|Eltern 2.32 2.72|und 2.76 2.8|Schüler 2.96 3.36|rechnen 3.44 3.76|sich 3.8 3.92|die 4.0 4.08|Rückmeldung 4.12 4.72|trotzdem 4.76 5.28|in 5.36 5.44|eine 5.493 5.6|Note 5.68 6.0|um, 6.12 6.48|um 6.52 6.56|sich 6.64 6.8|einzuschätzen. 6.88 7.84",
 5: "Der 0.0 0.16|Aufwand 0.28 0.56|ist 0.64 0.72|also 0.8 1.04|doppelt, 1.12 1.92|und 2.0 2.08|am 2.16 2.24|Ende 2.32 2.56|steht 2.64 2.88|doch 2.96 3.12|wieder 3.2 3.44|eine 3.493 3.6|Note. 3.68 4.4",
 6: "Dabei 0.0 0.32|sind 0.373 0.48|Lehrkräfte 0.56 1.12|schon 1.16 1.28|am 1.36 1.44|Limit. 1.52 2.16|Noch 2.4 2.56|mehr 2.64 2.8|Arbeit 2.88 3.2|schadet 3.28 3.6|dem 3.68 3.76|Arbeitspensum 3.84 4.64|und 4.8 4.96|der 5.04 5.12|Gesundheit. 5.2 6.08",
 7: "Deshalb 0.0 0.4|bin 0.48 0.56|ich 0.64 0.72|für 0.8 0.96|Noten, 1.04 1.84|bis 1.92 2.0|jemand 2.08 2.32|ein 2.4 2.48|besseres 2.56 2.88|System 2.96 3.28|zeigt, 3.44 3.84|das 3.92 4.0|sich 4.053 4.16|im 4.24 4.32|Alltag 4.4 4.8|pragmatisch 4.84 5.44|umsetzen 5.52 5.92|lässt. 6.0 6.56",
 8: "Wie 0.0 0.16|siehst 0.2 0.4|du 0.48 0.56|das? 0.72 1.08|Schreib 1.28 1.52|es 1.56 1.6|in 1.68 1.733|die 1.787 1.84|Kommentare. 1.92 2.8",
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
