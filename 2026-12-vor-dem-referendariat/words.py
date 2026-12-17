W_ = {
 1: "Angehende 0.0 0.56|Lehrkraft? 0.6 1.44|Das 1.68 1.84|hätte 1.92 2.08|ich 2.16 2.24|vor 2.32 2.48|dem 2.56 2.64|Referendariat 2.76 3.44|gern 3.48 3.68|gewusst. 3.76 4.4",
 2: "Erstens: 0.0 0.84|In 1.04 1.12|Baden-Württemberg 1.2 2.08|entscheidet 2.2 2.56|deine 2.6 2.8|Leistungszahl 2.88 3.76|über 3.84 4.0|deinen 4.04 4.24|Rangplatz 4.32 4.88|bei 4.92 4.96|der 5.04 5.12|Einstellung. 5.16 6.0|Sie 6.24 6.32|besteht 6.4 6.72|aus 6.84 6.96|Bachelornote, 7.04 8.0|Masternote 8.08 8.8|und 9.12 9.28|der 9.36 9.44|Note 9.52 9.76|der 9.8 9.84|Abschlussprüfung 9.92 10.72|im 10.8 10.88|Referendariat. 10.96 12.08",
 3: "Bachelor 0.0 0.45|und 0.48 0.613|Master 0.64 1.28|zählen 1.36 1.68|jeweils 1.72 2.16|zehnfach, 2.24 3.2|die 3.24 3.28|Abschlussprüfung 3.36 4.16|zwanzigfach. 4.32 5.4|Das 5.68 5.76|Referendariat 5.84 6.72|wiegt 6.8 6.96|also 7.04 7.28|so 7.36 7.44|viel 7.6 7.84|wie 7.92 8.0|Bachelor 8.08 8.56|und 8.64 8.72|Master 8.8 9.2|zusammen. 9.24 10.0",
 4: "Ein 0.0 0.24|Beispiel: 0.28 0.8|Bachelor 1.2 1.6|2,0, 1.68 2.64|Master 2.88 3.36|1,5, 3.44 4.64|Abschluss 4.76 5.12|2,0 5.2 5.36|ergibt 5.52 6.64|20 6.8 7.28|plus 7.52 7.76|15 7.8 8.36|plus 8.48 8.72|40, 8.84 9.52|also 9.6 9.92|75. 10.16 11.52|Je 11.6 11.68|kleiner 11.76 12.08|die 12.12 12.16|Zahl, 12.32 12.8|desto 12.92 13.12|besser 13.2 13.44|dein 13.48 13.6|Rang. 13.68 14.24",
 5: "Zweitens: 0.0 0.72|Canva. 1.04 1.6|Als 2.08 2.24|Lehrkraft 2.32 2.8|bekommst 2.88 3.2|du 3.24 3.28|die 3.36 3.44|Pro-Version 3.52 4.16|kostenlos, 4.24 5.2|für 5.28 5.36|Arbeitsblätter 5.44 6.08|und 6.16 6.24|Präsentationen, 6.28 7.28|die 7.36 7.44|richtig 7.52 7.92|gut 7.96 8.16|aussehen. 8.28 8.96",
 6: "Ich 0.0 0.16|habe 0.2 0.48|alle 0.56 0.64|meine 0.72 0.96|Arbeitsblätter 1.04 1.68|dort 1.72 1.92|in 2.0 2.08|Ordnern 2.16 2.48|gespeichert, 2.6 3.44|und 3.56 3.68|nicht 3.72 3.92|mehr 3.947 4.0|auf 4.08 4.16|einem 4.2 4.4|bestimmten 4.48 4.8|Rechner. 4.88 5.52",
 7: "Drittens: 0.0 0.64|KI. 0.96 1.6|Sie 2.16 2.24|hilft 2.32 2.48|bei 2.56 2.72|Arbeitsblättern, 2.8 3.76|beim 3.8 4.0|Brainstorming 4.08 4.72|vor 4.8 4.88|der 4.96 5.04|Stunde, 5.12 5.84|bei 5.92 6.0|Nachrichten 6.12 6.56|und 6.64 6.72|E-Mails 6.8 7.28|und 7.44 7.68|beim 7.76 7.92|Organisieren 8.0 8.64|von 8.72 8.8|Terminen. 8.92 9.6",
 8: "Was 0.0 0.24|nutzt 0.32 0.56|du 0.6 0.64|davon 0.72 0.96|schon? 1.04 1.56|Schreib 1.76 2.0|es 2.08 2.16|in 2.2 2.24|die 2.28 2.32|Kommentare. 2.4 3.28",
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
