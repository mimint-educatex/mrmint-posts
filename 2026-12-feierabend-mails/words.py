W_ = {
 1: "Lehrkraft 0.0 0.72|und 0.8 1.04|abends 1.12 1.44|noch 1.52 1.6|schnell 1.64 1.84|Schulkram? 1.92 2.56|Das 2.96 3.12|kostet 3.16 3.44|dich 3.48 3.68|mehr, 3.76 4.053|als 4.107 4.16|du 4.24 4.32|denkst. 4.4 5.12",
 2: "Du 0.0 0.16|kennst 0.2 0.48|das: 0.64 1.0|Um 1.2 1.36|20 1.44 1.76|Uhr 1.92 2.08|kommt 2.12 2.24|eine 2.32 2.48|Mail 2.56 2.8|von 2.88 2.96|Schülern, 3.04 3.68|Eltern 3.8 4.16|oder 4.24 4.32|Kollegen. 4.4 4.96|Du 5.36 5.44|liest 5.52 5.76|sie 5.84 5.92|und 6.0 6.08|denkst: 6.16 6.48|Ich 6.88 6.96|antworte 7.04 7.36|schnell. 7.44 8.0",
 3: "Aber 0.0 0.16|dann 0.24 0.32|hast 0.36 0.56|du 0.64 0.72|nie 0.8 1.04|richtig 1.16 1.44|Feierabend, 1.52 2.56|und 2.6 2.64|dein 2.68 2.88|Kopf 2.933 3.12|schaltet 3.16 3.52|nie 3.68 3.92|ab, 4.04 4.4|weil 4.44 4.64|immer 4.72 4.88|noch 4.96 5.12|etwas 5.2 5.44|offen 5.52 5.68|ist. 5.76 6.24",
 4: "Das 0.0 0.24|kann 0.293 0.4|auf 0.48 0.56|Dauer 0.64 0.88|die 0.96 1.04|Psyche 1.12 1.6|und 1.76 1.92|die 1.96 2.0|Gesundheit 2.08 2.56|belasten 2.64 3.2|und 3.36 3.6|die 3.68 3.84|Arbeitsbelastung 3.92 4.64|erhöhen. 4.72 5.44",
 5: "Der 0.0 0.16|Tipp 0.2 0.4|gilt 0.44 0.64|für 0.72 0.8|Mails 0.88 1.28|und 1.36 1.52|für 1.6 1.68|alles 1.84 2.0|andere: 2.08 2.96|Setz 3.08 3.24|dir 3.28 3.36|eine 3.44 3.68|feste 3.787 4.0|Uhrzeit, 4.08 4.72|ab 4.8 4.88|der 4.96 5.04|Schule 5.12 5.36|vorbei 5.44 5.76|ist. 5.84 6.4",
 6: "Zum 0.0 0.16|Beispiel 0.2 0.64|keine 0.88 1.12|Mails 1.2 1.6|mehr 1.64 1.76|ab 1.84 2.0|18 2.12 2.4|Uhr, 2.48 3.04|und 3.12 3.2|am 3.28 3.36|besten 3.48 3.68|auch 3.76 3.92|keine 4.0 4.16|Benachrichtigungen 4.24 5.12|mehr. 5.16 5.68",
 7: "Ab 0.0 0.16|dieser 0.24 0.48|Uhrzeit 0.56 1.04|muss 1.093 1.2|dein 1.24 1.36|Kopf 1.44 1.76|frei 1.92 2.08|sein 2.16 2.32|vom 2.4 2.56|Thema 2.6 2.8|Schule, 2.88 3.68|und 3.76 3.84|am 3.92 4.0|Wochenende 4.107 4.56|so 4.72 4.88|gut 4.92 5.04|es 5.12 5.28|geht 5.32 5.52|auch. 5.56 6.08",
 8: "Ich 0.0 0.16|sage 0.2 0.4|meinen 0.44 0.72|Schülern 0.8 1.2|und 1.28 1.36|den 1.44 1.52|Eltern 1.6 1.92|immer, 2.0 2.48|bis 2.6 2.72|wann 2.8 3.04|ich 3.12 3.2|erreichbar 3.28 3.76|bin. 3.88 4.24|Wie 4.48 4.64|machst 4.68 4.88|du 4.92 4.96|das? 5.04 5.48|Schreib 5.68 5.92|es 5.96 6.0|in 6.04 6.08|die 6.12 6.16|Kommentare. 6.24 7.12",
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
