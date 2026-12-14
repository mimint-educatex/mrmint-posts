W_ = {
1: "Mache 0 .32|nicht .4 .64|diese .68 .88|Fehler 1.04 1.36|vor 1.44 1.68|deiner 1.72 1.92|Lehrprobe. 2 2.96",
2: "Fehler 0 .32|eins: .4 .8|Du 1.2 1.28|arbeitest 1.36 1.76|am 1.84 1.92|Abend 2 2.32|vorher 2.4 2.8|bis 2.92 3.04|spät 3.12 3.44|in 3.48 3.52|die 3.6 3.68|Nacht. 3.787 4.4|Leg 4.56 4.72|alles 4.88 5.04|weg, 5.16 5.52|mach 5.64 5.76|früh 5.8 6|Schluss 6.08 6.48|und 6.56 6.64|schlaf 6.68 6.96|gut. 7.04 7.68|Lieber 7.72 8|morgens 8.04 8.4|früher 8.48 8.72|aufstehen. 8.84 9.52",
3: "Fehler 0 .32|zwei: .4 .88|Du 1.28 1.36|willst 1.44 1.6|dir 1.72 1.84|alles 1.92 2.24|merken. 2.32 2.8|Bereite 3.36 3.76|dein 3.787 3.84|Material 3.92 4.4|früh 4.56 4.8|vor 4.88 5.12|und 5.28 5.44|schreib 5.48 5.68|dir 5.76 5.84|eine 5.88 6.08|To-do-Liste 6.12 6.72|für 6.8 6.88|den 6.92 6.96|nächsten 7.04 7.36|Tag. 7.44 7.76|Was 8.16 8.4|aufgeschrieben 8.52 9.04|ist, 9.12 9.52|musst 9.56 9.68|du 9.72 9.76|dir 9.84 9.92|nicht 9.973 10.08|merken. 10.16 10.8",
4: "Fehler 0 .32|drei: .4 .8|Du 1.28 1.36|misstraust 1.44 2|deinen 2.04 2.24|Schülern. 2.32 3|Mit 3.28 3.36|guter 3.44 3.68|Bindung 3.76 4.16|tun 4.24 4.4|sie 4.48 4.72|alles, 4.92 5.173|damit 5.227 5.36|es 5.44 5.52|klappt. 5.6 6.2|Und 6.4 6.48|die 6.52 6.56|Prüfer 6.64 7.04|sind 7.08 7.28|auch 7.32 7.44|nur 7.52 7.6|Menschen. 7.64 8.32",
5: "Fehler 0 .32|vier: .4 .8|Du 1.28 1.36|hast 1.44 1.6|Angst 1.68 1.92|vor 2 2.08|dem 2.16 2.24|Anfang. 2.32 3.08|Schlimm 3.36 3.6|sind 3.68 3.92|nur 4 4.16|die 4.2 4.24|Sekunden 4.32 4.72|davor. 4.8 5.48|Danach 5.68 6.16|bist 6.24 6.4|du 6.44 6.48|im 6.56 6.64|Flow, 6.72 7.28|und 7.32 7.36|die 7.44 7.52|Zeit 7.6 7.84|vergeht 7.92 8.16|schnell. 8.24 8.88",
6: "Gib 0 .24|dein .28 .48|Bestes. .64 1.12|Nicht 1.52 1.76|alles 1.92 2.08|kannst 2.133 2.32|du 2.36 2.4|beeinflussen, 2.48 3.36|und 3.44 3.52|am 3.6 3.68|Ende 3.76 4|ist 4.12 4.24|wichtig, 4.28 4.88|dass 4.933 5.04|du 5.08 5.12|bestehst. 5.2 6.08",
7: "Welcher 0 .4|Tipp .44 .64|hat .72 .8|dir .92 1.04|vor 1.16 1.28|deiner 1.32 1.52|Lehrprobe 1.56 2|geholfen? 2.12 2.96|Schreib 3 3.2|es 3.28 3.36|in 3.4 3.44|die 3.48 3.52|Kommentare. 3.6 4.48"}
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
