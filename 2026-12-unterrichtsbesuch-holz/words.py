W_ = {
1: "Dein 0 .16|Unterrichtsbesuch .24 1.04|läuft 1.16 1.28|nicht 1.32 1.44|nach 1.52 1.68|Plan? 1.88 2.32|Keine 2.56 2.8|Panik. 2.96 3.44|Gerade 3.84 4.16|dann 4.24 4.4|kannst 4.48 4.72|du 4.76 4.8|zeigen, 4.88 5.25|was 5.31 5.36|du 5.4 5.44|draufhast. 5.52 6.16|Bei 6.48 6.56|mir 6.64 6.8|war 6.88 6.96|es 7.04 7.12|so. 7.24 7.6",
2: "Mein 0 .24|Besuch .36 .64|war .72 .8|in .88 .96|Technik. 1.12 1.72|Thema 1.92 2.32|Holzverbindungen, 2.48 3.6|Stationenarbeit, 3.84 5.04|und 5.12 5.2|jede 5.24 5.44|Gruppe 5.52 5.84|sollte 5.88 6.24|alle 6.36 6.48|Verbindungen 6.56 7.12|üben. 7.2 7.76",
3: "Dann 0 .19|kam .24 .44|das .48 .61|Problem. .64 1.28|Die 1.76 1.84|Holzlatten 1.92 2.48|waren 2.56 2.72|schon 2.76 2.88|zu 2.96 3.04|dick 3.12 3.28|gekauft. 3.36 4.08|Ich 4.32 4.4|hatte 4.44 4.56|meine 4.6 4.8|Zeit 4.88 5.12|gemessen 5.2 5.68|und 5.76 5.92|etwas 6 6.24|draufgerechnet. 6.32 7.2|Aber 7.68 7.84|dass 7.88 8|die 8.04 8.08|Schüler 8.16 8.48|so 8.56 8.8|viel 8.88 9.04|länger 9.12 9.36|brauchen 9.48 9.92|und 10 10.16|auf 10.28 10.4|so 10.48 10.56|viele 10.64 10.8|Probleme 10.88 11.28|stoßen, 11.36 12.16|hat 12.24 12.32|mir 12.36 12.4|die 12.44 12.48|Erfahrung 12.56 12.96|noch 13.04 13.2|nicht 13.25 13.36|gezeigt. 13.44 14.2|Die 14.48 14.56|Gruppe 14.64 14.88|mit 14.96 15.04|dem 15.12 15.2|Dübel 15.28 15.6|brauchte 15.76 16.08|die 16.2 16.32|ganzen 16.44 16.8|sechzig 16.88 17.2|Minuten. 17.36 18.08",
4: "Also 0 .32|habe .48 .64|ich .68 .72|spontan .8 1.28|umgebaut. 1.36 2.16|Jede 2.4 2.56|Gruppe 2.64 2.96|wurde 3 3.2|Experte 3.36 3.84|für 3.92 4|ihre 4.04 4.16|Verbindung 4.24 4.8|und 4.96 5.12|hat 5.2 5.28|sie 5.36 5.44|den 5.52 5.6|anderen 5.72 5.92|vorgestellt. 6 6.96",
5: "Bewertet 0 .56|wurde .6 .8|nicht .84 1.04|mein 1.08 1.28|Plan. 1.36 1.96|Das 2.16 2.24|flexible 2.32 2.8|Umlenken 2.88 3.44|wurde 3.52 3.68|mir 3.8 3.92|hoch 4 4.24|angerechnet. 4.36 5.28",
6: "Drei 0 .24|Dinge .4 .64|für .72 .8|deinen .88 1.12|Besuch. 1.2 1.92|Erstens: 2.16 2.96|Was 3.2 3.36|für 3.4 3.44|dich 3.52 3.68|fünf 3.76 4|Minuten 4.08 4.4|dauert, 4.48 5.04|dauert 5.09 5.28|für 5.36 5.44|Schüler 5.52 5.84|oft 5.92 6.16|viel 6.32 6.48|länger. 6.56 7.16|Zweitens: 7.44 8.2|Kippt 8.4 8.64|die 8.68 8.72|Stunde, 8.8 9.44|plan 9.52 9.84|um 9.96 10.08|und 10.24 10.32|rette 10.4 10.64|das 10.72 10.8|Wichtigste. 10.88 11.72|Drittens: 12 12.56|Plane 12.88 13.2|mehrere 13.28 13.68|Stundenenden 13.76 14.48|als 14.6 14.72|Notfallplan 14.84 15.52|und 15.6 15.76|vermerke 15.84 16.16|sie 16.24 16.4|im 16.44 16.48|Entwurf. 16.56 17.28",
7: "Ist 0 .16|dir .24 .32|auch .36 .48|mal .56 .72|eine .77 .88|Stunde .96 1.2|gekippt? 1.28 1.92|Schreib 2.16 2.4|es 2.48 2.56|mir 2.6 2.64|in 2.68 2.72|die 2.76 2.8|Kommentare. 2.88 3.76"}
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
