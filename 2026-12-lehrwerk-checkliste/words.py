W_ = {
 1: "Referendare, 0 1.12|ihr 1.16 1.28|müsst 1.32 1.6|nicht 1.68 1.92|alles 2 2.24|selbst 2.32 2.56|erstellen. 2.64 3.36",
 2: "Viele 0 0.32|im 0.4 0.48|Vorbereitungsdienst 0.56 1.6|haben 1.68 1.84|das 1.92 2|Gefühl, 2.08 2.72|jedes 2.8 3.2|Blatt 3.28 3.52|müsse 3.6 3.92|selbstgemacht 4 4.64|sein. 4.8 5.2",
 3: "Das 0 0.16|Buch 0.24 0.4|zu 0.48 0.56|nutzen 0.64 0.96|ist 1.04 1.2|nicht 1.28 1.44|verpönt, 1.56 2.4|auch 2.44 2.64|nicht 2.693 2.8|im 2.88 2.96|Unterrichtsbesuch, 3.04 4.24|es 4.32 4.4|muss 4.48 4.64|nur 4.72 4.88|zur 4.96 5.12|Stunde 5.2 5.6|und 5.68 5.76|zur 5.84 5.92|Klasse 6 6.32|passen. 6.4 6.96",
 4: "Im 0 0.16|Idealfall 0.28 0.88|ist 0.96 1.12|das 1.2 1.28|Lehrwerk 1.36 1.76|für 1.88 2|diese 2.08 2.24|Klassenstufe, 2.32 3.28|dieses 3.36 3.6|Bundesland 3.76 4.4|und 4.56 4.8|den 4.88 5.04|Bildungsplan 5.12 5.76|gemacht. 5.84 6.48",
 5: "In 0 0.16|Baden-Württemberg 0.24 1.04|werden 1.12 1.44|viele 1.52 1.76|Schulbücher 1.84 2.4|vom 2.44 2.56|Land 2.64 2.88|zugelassen, 3 3.84|mit 3.92 4|dem 4.08 4.16|Bildungsplan 4.24 4.96|als 5.08 5.2|Maßstab. 5.28 6.08",
 6: "Eigene 0 0.4|Arbeitsblätter 0.48 1.12|lohnen 1.2 1.52|sich, 1.6 2|wenn 2.04 2.16|das 2.24 2.32|Buch 2.4 2.56|an 2.64 2.8|Grenzen 2.84 3.28|kommt, 3.36 3.92|etwa 4 4.32|bei 4.4 4.56|zu 4.64 4.72|wenig 4.8 5.04|Übungsaufgaben 5.12 6.08|oder 6.24 6.48|zu 6.56 6.72|großen 6.84 7.12|Schritten. 7.2 7.84",
 7: "Gekauftes 0 0.56|Material 0.64 1.2|kann 1.28 1.44|sich 1.48 1.68|lohnen, 1.76 2.24|wenn 2.267 2.32|es 2.4 2.48|erprobt 2.6 3.04|ist, 3.12 3.76|aber 3.92 4.08|schaut 4.24 4.48|es 4.56 4.72|vorher 4.8 5.04|genau 5.2 5.52|an. 5.6 6.08",
 8: "Meine 0 0.24|Checkliste: 0.4 1.04|Passt 1.52 1.76|es 1.84 1.92|zur 1.96 2.08|Klassenstufe, 2.16 3.12|und 3.24 3.36|deckt 3.52 3.76|es 3.88 4|Thema 4.08 4.4|und 4.48 4.64|Lernziele 4.72 5.2|der 5.28 5.36|Stunde 5.44 5.76|ab? 5.84 6.32",
 9: "Sind 0 0.24|Lösungen 0.32 0.72|dabei, 0.76 1.36|und 1.48 1.6|könnt 1.76 1.92|ihr 1.96 2.053|es 2.107 2.16|sofort 2.28 2.64|einsetzen, 2.72 3.52|ohne 3.6 3.84|selbst 3.92 4.16|noch 4.24 4.32|daran 4.4 4.56|zu 4.64 4.72|arbeiten? 4.8 5.52",
 10: "Nutzt 0 0.32|ihr 0.347 0.4|das 0.48 0.56|Buch 0.64 0.8|im 0.88 0.96|Unterricht, 1.04 1.92|oder 2.08 2.24|erstellt 2.4 2.72|ihr 2.76 2.84|lieber 2.88 3.12|alles 3.24 3.36|selbst? 3.44 4.16",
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
