W_ = {
1: "Deine 0.0 0.32|erste 0.4 0.64|Klassenleitung? 0.8 1.68|Mach 2.16 2.32|dir 2.4 2.48|nicht 2.533 2.64|zu 2.68 2.72|viel 2.8 2.96|Stress. 3.04 3.76",
2: "Plötzlich 0.0 0.48|gibt 0.533 0.64|es 0.76 0.88|viele 1.04 1.28|neue 1.36 1.52|To-dos, 1.6 2.4|und 2.44 2.48|ich 2.56 2.64|wollte 2.68 2.96|jede 3.04 3.28|Frist 3.36 3.68|sofort 3.8 4.16|erledigen. 4.24 4.8|Das 5.2 5.36|war 5.44 5.52|zu 5.68 5.84|viel 5.92 6.16|Stress. 6.24 6.96",
3: "Schreib 0.0 0.32|dir 0.4 0.64|alles 0.72 1.04|auf. 1.12 1.68|Aber 1.84 2.08|eine 2.32 2.48|verpasste 2.56 2.96|Frist 3.12 3.44|ist 3.52 3.6|nicht 3.68 3.84|schlimm. 3.88 4.44|Meistens 4.72 5.2|erinnert 5.28 5.52|dich 5.6 5.76|ein 5.8 5.84|netter 5.92 6.16|Kollege. 6.2 6.96",
4: "Bei 0.0 0.16|der 0.2 0.24|Klasse 0.32 0.64|gilt: 0.68 1.24|Sei 1.44 1.6|authentisch, 1.72 2.56|bleib 2.64 2.8|dran 2.88 3.2|und 3.44 3.6|sei 3.72 3.84|fair. 4.0 4.24|Deine 4.72 4.88|Schüler 5.04 5.28|müssen 5.32 5.6|deine 5.68 5.92|Linie 6.0 6.32|spüren 6.4 6.88|und 7.04 7.2|wissen, 7.24 7.76|was 7.92 8.08|wann 8.16 8.4|passiert. 8.52 9.2",
5: "Starte 0.0 0.4|zu 0.48 0.56|Beginn 0.64 0.96|etwas 1.04 1.28|strenger, 1.4 2.16|auch 2.2 2.32|wenn 2.4 2.48|das 2.56 2.64|vielleicht 2.68 3.04|nicht 3.12 3.28|unbedingt 3.36 3.76|zu 3.8 3.84|dir 3.92 4.08|passt. 4.16 5.04|Nimm 5.08 5.2|dir 5.28 5.36|bei 5.44 5.52|Sanktionen 5.627 6.32|und 6.44 6.56|positiver 6.72 7.12|Verstärkung 7.2 7.76|am 7.84 7.92|Anfang 8.0 8.4|nicht 8.48 8.64|zu 8.76 8.88|viel 8.92 9.2|vor. 9.32 9.68",
6: "Es 0.0 0.16|gibt 0.24 0.4|viele 0.48 0.72|Modelle. 0.88 1.44|Such 1.68 1.92|eins, 1.96 2.24|das 2.32 2.4|zu 2.44 2.48|dir 2.56 2.72|passt 2.8 3.12|und 3.2 3.28|einfach 3.36 3.76|ist, 3.92 4.32|sonst 4.4 4.56|hältst 4.64 4.8|du 4.84 4.88|es 4.92 4.96|nach 5.04 5.12|ein 5.2 5.28|paar 5.36 5.44|Monaten 5.52 5.92|nicht 5.973 6.08|mehr 6.16 6.24|durch. 6.28 6.96|Regeln 7.28 7.68|und 7.76 7.84|Rituale 7.88 8.48|sollen 8.56 8.72|das 8.84 8.96|ganze 9.04 9.36|Jahr 9.44 9.68|gelten. 9.76 10.4",
7: "Im 0 0.16|zweiten 0.24 0.56|Jahr 0.64 0.88|kannst 0.96 1.2|du 1.24 1.28|lockerer 1.36 1.76|sein. 1.92 2.4|Dann 2.44 2.64|reichen 2.68 2.96|Worte, 3.04 3.76|denn 3.813 3.92|die 3.96 4.0|Schüler 4.08 4.32|wissen, 4.36 4.8|welche 4.88 5.04|Konsequenzen 5.12 5.76|drohen. 5.84 6.4",
8: "Wie 0.0 0.16|war 0.24 0.32|dein 0.36 0.56|erstes 0.64 0.96|Jahr 1.04 1.12|als 1.2 1.36|Klassenlehrer? 1.44 2.48|Schreib 2.56 2.8|es 2.84 2.88|in 2.96 3.0|die 3.04 3.12|Kommentare. 3.16 4.0"}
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
