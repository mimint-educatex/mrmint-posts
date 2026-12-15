W_ = {
1: "Als 0.0 0.24|Lehrkraft 0.32 0.8|hast 0.84 0.96|du 1.04 1.2|viele 1.28 1.52|Aufgaben 1.6 2.16|außerhalb 2.24 2.64|des 2.72 2.8|Unterrichts. 2.88 3.84|So 3.92 4.08|sparst 4.16 4.48|du 4.52 4.56|dir 4.64 4.8|Zeit 4.88 5.04|im 5.12 5.2|Schulalltag. 5.28 6.24",
2: "Formuliere 0.0 0.64|Elternbriefe 0.72 1.36|einmal 1.44 1.84|vor 1.92 2.24|und 2.4 2.64|speichere 2.76 3.2|sie 3.28 3.36|als 3.44 3.52|Vorlagen. 3.6 4.4|Danach 4.64 5.04|setzt 5.12 5.28|du 5.36 5.44|nur 5.48 5.6|noch 5.68 5.76|den 5.84 5.92|Namen 5.96 6.24|ein. 6.32 6.8",
3: "Hat 0.0 0.16|deine 0.2 0.4|Schule 0.48 0.72|iServ, 0.8 1.6|legst 1.68 1.84|du 1.88 1.92|die 2.0 2.08|Vorlagen 2.16 2.64|direkt 2.8 3.12|im 3.2 3.28|Modul 3.4 3.68|Elternbriefe 3.76 4.48|ab. 4.6 4.96",
4: "Dort 0.0 0.24|wählst 0.28 0.52|du 0.56 0.64|auch 0.68 0.8|die 0.84 0.88|Rückmeldung: 0.96 1.68|Der 2.0 2.08|Brief 2.16 2.48|gilt 2.56 2.72|automatisch 2.8 3.44|als 3.52 3.6|gelesen, 3.68 4.4|oder 4.48 4.72|die 4.96 5.04|Eltern 5.12 5.36|müssen 5.44 5.6|aktiv 5.68 6.08|bestätigen 6.16 6.8|oder 6.88 7.04|ablehnen. 7.12 7.68|Ideal 8.16 8.56|für 8.64 8.72|Einladungen 8.84 9.36|zu 9.44 9.52|Elternabend 9.6 10.32|und 10.4 10.48|Elterngespräch. 10.56 11.6",
5: "Mit 0.0 0.16|Vorlagen 0.24 0.72|gibst 0.8 0.96|du 1.04 1.12|den 1.16 1.2|Eltern 1.28 1.6|auch 1.653 1.76|schnell 1.813 2.08|Rückmeldung 2.12 2.72|zu 2.8 2.88|Verhalten, 2.96 3.68|Mitarbeit 3.72 4.4|und 4.48 4.56|Leistung. 4.64 5.6|Schreib 5.64 5.84|einmal 5.92 6.16|im 6.24 6.32|Halbjahr 6.4 6.88|mehrere 6.92 7.36|Versionen 7.56 7.92|vor, 8.04 8.48|auch 8.52 8.72|positive. 9.04 9.76|Die 9.84 9.92|gehen 10.0 10.16|am 10.24 10.4|selben 10.48 10.72|Tag 10.8 10.96|raus. 11.04 11.68",
6: "Beides 0.0 0.48|wirkt, 0.56 1.2|denn 1.28 1.36|es 1.44 1.52|spricht 1.6 1.84|sich 1.893 2.0|rum. 2.16 2.8|Wer 2.88 2.96|einen 3.0 3.2|positiven 3.28 3.84|Brief 3.92 4.16|bekommt, 4.28 4.8|ist 4.92 5.04|einer 5.08 5.28|der 5.36 5.44|Auserwählten. 5.52 6.56",
7: "Die 0.0 0.16|Schüler 0.2 0.48|kommen 0.56 0.72|dann 0.8 0.96|freudig: 1.08 1.6|Meine 2.0 2.16|Mama 2.24 2.48|hat 2.56 2.64|mir 2.68 2.72|den 2.8 2.88|Brief 3.0 3.12|gezeigt. 3.2 3.84|Ich 4.0 4.08|hatte 4.16 4.32|erst 4.4 4.64|Angst, 4.76 5.36|dann 5.4 5.6|stand 5.72 5.84|was 5.96 6.08|Tolles 6.16 6.48|drin. 6.56 7.12",
8: "Welche 0.0 0.32|Briefe 0.4 0.72|schreibst 0.76 1.12|du 1.2 1.28|an 1.36 1.44|Eltern? 1.52 2.32|Schreib 2.36 2.56|es 2.64 2.72|in 2.76 2.8|die 2.84 2.88|Kommentare. 2.96 3.84"}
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
