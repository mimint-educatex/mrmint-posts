W_ = {
1: "Vergleich 0 .48|dich .52 .64|im .72 .8|Referendariat .96 1.84|nicht 1.92 2.16|ständig 2.32 2.64|mit 2.72 2.88|anderen. 3.04 3.68",
2: "Austausch 0 .64|tut .68 .88|ab .96 1.04|und 1.12 1.2|zu 1.28 1.36|gut, 1.44 2.16|denn 2.2 2.4|viele 2.56 2.8|haben 2.88 3.12|dieselben 3.227 3.52|Probleme. 3.6 4.4",
3: "Aber 0 .16|vieles .32 .64|ist .76 .88|nicht .96 1.12|vergleichbar: 1.2 2.24|andere 2.32 2.56|Mentoren, 2.6 3.52|andere 3.6 3.84|Schule, 3.92 4.64|andere 4.72 4.96|Abläufe, 5.04 5.92|andere 6 6.24|Erwartungen 6.32 6.96|und 7.28 7.44|vor 7.52 7.6|allem 7.68 7.92|eine 8 8.24|andere 8.32 8.56|Schülerschaft. 8.64 9.64|Deshalb 9.92 10.2|kann 10.24 10.4|bei 10.48 10.56|anderen 10.64 10.96|etwas 11.04 11.28|besser 11.36 11.6|laufen 11.68 12.16|oder 12.24 12.48|besser 12.64 12.88|rüberkommen 12.96 13.52|als 13.6 13.76|bei 13.84 13.92|dir. 14 14.56",
4: "Übernimm 0 .4|deshalb .44 .8|keine .88 1.2|Stunden 1.28 1.68|von 1.8 1.92|anderen. 2.08 2.64|Du 2.88 3.04|kennst 3.12 3.36|deine 3.4 3.6|Schüler 3.68 3.92|am 4 4.08|besten. 4.24 4.8|Im 5.04 5.12|Entwurf 5.2 5.6|steht 5.68 5.84|nicht 5.893 6|umsonst 6.12 6.48|ein 6.56 6.72|eigenes 6.76 7.12|Kapitel 7.2 7.52|zur 7.6 7.68|Klasse, 7.76 8.48|und 8.56 8.64|das 8.8 8.96|lesen 9.04 9.28|die 9.32 9.36|Besucher 9.44 9.84|vorher. 9.96 10.56",
5: "Bei 0 .16|einer .24 .4|starken .48 .8|Klasse .88 1.28|klappen 1.36 1.68|vielleicht 1.72 2.08|drei 2.16 2.4|Methoden 2.6 2.88|in 2.92 2.96|einer 3.04 3.2|Stunde. 3.28 3.68|Das 4.16 4.32|macht 4.373 4.48|die 4.52 4.56|Stunde 4.64 4.88|nicht 4.96 5.12|besser. 5.2 5.76|Entscheidend 6 6.56|ist, 6.68 6.96|ob 7.04 7.12|sie 7.2 7.28|zu 7.32 7.36|deiner 7.44 7.6|Klasse 7.68 8|passt. 8.08 8.64",
6: "Und 0 .24|wer .4 .56|sehr .64 .8|engagiert .88 1.44|wirkt, 1.52 2|bekommt 2.12 2.4|nicht 2.48 2.64|automatisch 2.84 3.28|die 3.36 3.44|bessere 3.493 3.76|Note. 3.84 4.48",
7: "Hast 0 .24|du .28 .32|dich .4 .48|im .56 .64|Referendariat 0.76 1.44|schon 1.48 1.6|mal 1.68 1.76|verglichen? 1.84 2.56|Schreib 2.8 3.04|es 3.12 3.2|in 3.24 3.28|die 3.32 3.36|Kommentare. 3.44 4.32"}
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
