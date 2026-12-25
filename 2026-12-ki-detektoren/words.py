W_ = {
 1: "Lehrkräfte, 0 1.12|KI-Detektoren 1.2 2.32|erkennen 2.4 2.8|KI-Hausaufgaben 2.88 4|nicht 4.08 4.32|zuverlässig. 4.4 5.28",
 2: "Wegen 0 0.24|ChatGPT 0.32 1.2|lässt 1.36 1.6|sich 1.653 1.76|bei 1.84 1.92|Hausaufgaben 1.96 2.64|nicht 2.72 2.96|gewährleisten, 3.04 3.92|dass 4 4.16|jeder 4.24 4.48|sie 4.56 4.64|selbst 4.72 5.04|macht. 5.08 5.6",
 3: "OpenAI 0 0.8|hat 0.88 0.96|seinen 1 1.28|eigenen 1.36 1.68|Detektor 1.76 2.24|2023 2.32 3.52|wieder 3.6 3.84|abgeschaltet, 3.92 4.88|wegen 4.96 5.2|niedriger 5.28 5.68|Genauigkeit. 5.76 6.72",
 4: "Auf 0 0.16|einem 0.24 0.4|englischen 0.48 0.88|Testset 0.96 1.52|erkannte 1.6 2.08|er 2.16 2.24|nur 2.293 2.4|rund 2.44 2.64|ein 2.72 2.88|Viertel 3.04 3.36|der 3.44 3.52|KI-Texte, 3.6 4.72|und 4.8 4.88|etwa 4.96 5.2|neun 5.28 5.44|Prozent 5.52 5.92|menschlicher 6 6.48|Texte 6.56 6.96|stufte 7.12 7.44|er 7.56 7.68|fälschlich 7.76 8.24|als 8.36 8.48|KI 8.56 8.88|ein. 8.96 9.44",
 5: "Eine 0 0.24|Studie 0.28 0.56|aus 0.68 0.8|Stanford: 0.96 1.92|Sieben 2 2.16|Detektoren 2.24 2.96|stuften 3.04 3.52|englische 3.64 3.92|Prüfungsaufsätze 4 4.96|von 5.04 5.28|Nicht-Muttersprachlern 5.36 6.48|im 6.88 6.96|Schnitt 7.04 7.36|zu 7.44 7.68|über 7.84 8|sechzig 8.08 8.4|Prozent 8.56 8.96|fälschlich 9.04 9.6|als 9.68 9.84|KI 9.92 10.32|ein. 10.48 10.88",
 6: "Eine 0 0.24|Studie 0.32 0.64|einer 0.72 0.88|Berliner 0.96 1.36|Hochschule 1.4 1.92|mit 2 2.24|vierzehn 2.32 2.72|Tools 2.8 3.2|kam 3.28 3.52|zu 3.56 3.6|dem 3.68 3.76|Ergebnis: 3.84 4.4|weder 4.88 5.12|genau 5.2 5.6|noch 5.92 6.08|zuverlässig. 6.16 7.12",
 7: "Auch 0 0.16|das 0.24 0.4|Zentrum 0.44 0.8|für 0.88 0.96|Schulqualität 1.04 1.84|und 1.92 2|Lehrerbildung 2.08 2.72|in 2.76 2.8|Baden-Württemberg 2.88 3.68|schreibt: 3.72 4.16|Eine 4.72 4.96|hundertprozentige 5 5.84|Erkennung 5.92 6.4|ist 6.52 6.64|nicht 6.72 6.96|möglich, 7.04 7.76|solche 7.84 8.08|Tools 8.16 8.48|sind 8.64 8.88|nicht 8.96 9.2|zu 9.24 9.28|empfehlen. 9.36 10.16",
 8: "Eine 0 0.24|Möglichkeit 0.267 0.8|sind 0.84 1.04|Aufgaben, 1.12 1.84|bei 1.92 2|denen 2.08 2.24|der 2.32 2.4|Lösungsweg 2.48 3.12|sichtbar 3.16 3.52|wird, 3.6 4.16|etwa 4.24 4.56|mit 4.64 4.72|Notizen 4.8 5.36|oder 5.44 5.6|Zwischenständen. 5.68 6.72",
 9: "Dazu 0 0.4|kommt 0.48 0.64|eine 0.68 0.88|kurze 0.96 1.28|mündliche 1.36 1.76|Nachfrage: 1.84 2.56|Erklär 3.12 3.52|mir, 3.6 4|wie 4.08 4.16|du 4.2 4.24|darauf 4.32 4.56|gekommen 4.64 4.96|bist. 5.04 5.68",
 10: "Wie 0 0.16|gehst 0.24 0.48|du 0.52 0.56|bei 0.64 0.8|Hausaufgaben 0.88 1.6|damit 1.68 1.92|um? 2.04 2.48",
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
