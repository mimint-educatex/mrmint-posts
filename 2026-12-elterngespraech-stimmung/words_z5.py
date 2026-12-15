W_ = {
1: "Schwieriges 0.0 0.56|Elterngespräch? 0.64 1.52|So 2.0 2.16|läuft 2.28 2.4|es 2.48 2.56|gut. 2.64 3.2",
2: "Weißt 0.0 0.28|du 0.32 0.48|vorher, 0.6 0.96|dass 1.013 1.12|es 1.2 1.28|schwierig 1.32 1.68|wird, 1.76 2.32|dann 2.4 2.56|biete 2.64 2.88|Getränke 2.96 3.44|und 3.52 3.6|kleine 3.68 3.92|Snacks 4.0 4.32|an. 4.4 5.04|Das 5.12 5.2|sorgt 5.28 5.44|am 5.52 5.6|Anfang 5.68 6.0|für 6.08 6.16|gute 6.2 6.4|Stimmung. 6.48 7.12",
3: "Deine 0.0 0.32|Haltung 0.36 0.8|ist 0.88 0.96|dabei 1.0 1.2|das 1.28 1.36|Wichtigste: 1.44 2.08|Es 2.48 2.64|geht 2.68 2.8|immer 3.04 3.36|um 3.44 3.52|das 3.6 3.76|Wohl 3.84 4.0|des 4.08 4.16|Kindes. 4.24 5.04",
4: "Starte 0.0 0.4|freundlich, 0.48 1.36|zum 1.44 1.52|Beispiel 1.6 1.92|so: 2.0 2.32|Hallo, 2.88 3.52|ich 3.6 3.68|freue 3.76 3.92|mich, 4.0 4.133|Sie 4.187 4.24|zu 4.32 4.4|sehen. 4.56 5.12|Wie 5.2 5.28|kann 5.333 5.44|ich 5.48 5.52|Ihnen 5.56 5.68|helfen? 5.76 6.4",
5: "Oder 0.0 0.24|so: 0.32 0.88|Es 1.2 1.36|gibt 1.44 1.6|ein, 1.68 1.84|zwei 1.88 2.0|Dinge, 2.16 2.48|über 2.6 2.72|die 2.76 2.8|wir 2.88 2.96|reden 3.04 3.28|müssen, 3.36 4.0|weil 4.04 4.16|mir 4.2 4.24|die 4.32 4.4|Leistungen 4.44 4.96|Ihres 4.987 5.2|Kindes 5.28 5.68|sehr 5.76 5.92|am 6.0 6.08|Herzen 6.16 6.48|liegen. 6.56 7.12",
6: "Achte 0.0 0.32|auf 0.4 0.48|deine 0.56 0.72|Wortwahl. 0.8 1.68|Formuliere 1.92 2.4|deine 2.44 2.64|Sätze 2.72 3.04|bewusst 3.12 3.68|wohlwollend 3.84 4.48|gegenüber 4.56 4.96|dem 5.04 5.12|Kind. 5.2 5.76",
7: "Wie 0.0 0.24|startest 0.4 0.72|du 0.8 1.04|in 1.12 1.2|schwierige 1.24 1.68|Elterngespräche? 1.76 2.88|Schreib 3.12 3.36|es 3.44 3.52|in 3.56 3.6|die 3.64 3.68|Kommentare. 3.76 4.64"}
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
