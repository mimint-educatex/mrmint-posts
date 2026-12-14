W_ = {
1: "Dein 0 .32|Ziel .4 .64|in .68 .72|der .8 .88|Lehrprobe .96 1.6|kann 1.64 1.76|dir 1.84 1.92|zum 1.96 2.08|Verhängnis 2.16 2.72|werden. 2.8 3.52|Ein 3.64 3.76|Wort 3.84 4.08|solltest 4.12 4.4|du 4.48 4.56|dabei 4.64 4.8|vermeiden: 4.88 5.92|können. 6 6.64",
2: "Warum? 0 .72|Dein .96 1.12|Ziel 1.28 1.52|steht 1.6 1.76|schwarz 1.84 2.24|auf 2.32 2.48|weiß 2.6 2.8|im 2.84 2.88|Entwurf. 2.96 3.64|Die 3.84 3.92|Prüfer 4 4.32|können 4.36 4.48|dich 4.56 4.64|am 4.72 4.8|Ende 4.88 5.04|genau 5.12 5.6|darauf 5.68 6|festnageln. 6.08 7.04",
3: "Steht 0 .32|da: .44 .64|Die 1.12 1.2|Schüler 1.28 1.52|können 1.6 1.84|Brüche 1.92 2.24|addieren, 2.32 3.04|musst 3.08 3.28|du 3.36 3.44|zeigen, 3.52 4|dass 4.05 4.16|das 4.24 4.32|am 4.4 4.48|Ende 4.56 4.8|wirklich 4.88 5.36|alle 5.44 5.6|können. 5.68 6.4|Das 6.48 6.56|ist 6.64 6.72|in 6.8 6.88|einer 6.92 7.12|Stunde 7.2 7.52|schwer 7.6 7.92|zu 8 8.08|zeigen. 8.16 8.8",
4: "Schreib 0 .32|stattdessen, .4 1.04|was 1.12 1.2|die 1.28 1.36|Schüler 1.44 1.76|in 1.8 1.84|der 1.88 1.92|Stunde 2 2.32|konkret 2.4 2.88|tun. 2.96 3.6|Zum 3.84 3.92|Beispiel: 4 4.48|Die 5.04 5.12|Schüler 5.2 5.52|addieren 5.6 6|Brüche 6.08 6.48|mit 6.56 6.64|gleichnamigen 6.72 7.44|Nennern. 7.48 7.92|Oder: 8.32 8.72|Sie 9.2 9.28|bearbeiten 9.36 9.92|einfache 10 10.56|anwendungsorientierte 10.72 11.84|Aufgaben. 11.92 12.8",
5: "Das 0 .16|kannst .2 .4|du .44 .48|beobachten, .56 1.52|und 1.6 1.84|in 1.92 1.96|der 2 2.08|Sicherung 2.16 2.56|wird 2.6 2.72|es 2.8 2.88|sichtbar. 2.92 3.68",
6: "Und 0 .16|der .24 .32|typische .44 .72|Fehler: .88 1.28|Einheitsziele 1.76 2.64|statt 2.72 2.96|Stundenziele. 3.04 4.32|Dein 4.36 4.48|Ziel 4.64 4.8|muss 4.88 5.04|in 5.12 5.2|genau 5.36 5.76|dieser 5.84 6.08|Stunde 6.16 6.48|sichtbar 6.56 6.96|werden. 7.04 7.6",
7: "Halte 0 .24|dich .32 .48|außerdem .56 1.04|an 1.12 1.2|das, 1.36 1.6|was 1.68 1.76|deine 1.84 2|Seminarleitung 2.08 2.96|bei 3.04 3.12|der 3.16 3.2|Formulierung 3.28 3.84|von 3.92 4|dir 4.08 4.16|verlangt. 4.24 4.72|Das 5.2 5.28|kann 5.36 5.52|von 5.6 5.68|Fach 5.76 6|zu 6.08 6.16|Fach 6.24 6.4|anders 6.48 6.8|sein. 6.96 7.36",
8: "Welches 0 .4|Wort .48 .72|hat .8 .88|dir .96 1.12|im 1.2 1.28|Referendariat 1.4 2.16|schon 2.2 2.32|mal 2.44 2.56|Ärger 2.6 2.88|gemacht? 3 3.76|Schreib 3.8 4|es 4.08 4.16|in 4.2 4.24|die 4.28 4.32|Kommentare. 4.4 5.28"}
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
