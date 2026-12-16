W_ = {
 1: "Referendariat 0.0 0.96|in 1.04 1.12|Baden-Württemberg 1.2 1.92|fertig? 2.0 2.76|Vor 3.04 3.2|dieser 3.24 3.44|Entscheidung 3.52 4.08|solltest 4.12 4.4|du 4.44 4.48|dir 4.56 4.64|Gedanken 4.72 5.12|machen: 5.2 5.92|Beamter 6.08 6.56|oder 6.72 6.88|angestellt? 6.96 7.84",
 2: "Hier 0.0 0.24|in 0.32 0.4|Baden-Württemberg 0.48 1.36|bekommen 1.44 1.84|Angestellte 1.96 2.48|bei 2.56 2.72|gleicher 2.8 3.12|Arbeit 3.2 3.68|oft 3.84 4.0|mehrere 4.04 4.48|hundert 4.64 4.96|Euro 5.04 5.36|netto 5.44 5.76|weniger. 5.84 6.56|Den 6.8 6.96|Familienzuschlag 7.0 8.0|gibt 8.08 8.24|es 8.32 8.48|nur 8.56 8.72|für 8.8 8.88|Beamte. 9.04 9.76",
 3: "Bist 0.0 0.16|du 0.24 0.32|krank, 0.4 0.96|brauchst 1.04 1.28|du 1.32 1.36|als 1.44 1.52|Beamter 1.6 2.0|ein 2.08 2.16|Attest 2.24 2.64|erst 2.72 2.88|nach 2.92 3.12|fünf 3.2 3.44|Arbeitstagen. 3.52 4.32|Als 4.8 4.96|Angestellter 5.04 5.68|schon, 5.76 6.08|wenn 6.107 6.16|es 6.24 6.32|länger 6.4 6.64|als 6.72 6.8|drei 6.88 7.12|Kalendertage 7.2 7.92|dauert. 7.96 8.56",
 4: "Versetzt 0.0 0.64|oder 0.8 1.04|abgeordnet 1.2 1.76|werden 1.84 2.08|können 2.16 2.4|beide. 2.48 2.88|Wer 3.28 3.44|als 3.52 3.6|Angestellter 3.68 4.24|gehen 4.32 4.56|will, 4.64 5.04|kündigt 5.12 5.52|mit 5.6 5.68|Frist. 5.76 6.4",
 5: "Angestellte 0.0 0.72|dürfen 0.8 1.12|streiken. 1.24 1.96|Beamte 2.16 2.64|nicht. 2.747 3.28",
 6: "Dafür 0.0 0.32|sind 0.36 0.56|Beamte 0.68 0.96|auf 1.04 1.12|Lebenszeit 1.2 1.84|praktisch 1.92 2.4|unkündbar 2.56 3.2|und 3.44 3.6|bekommen 3.68 4.0|Beihilfe 4.08 4.64|zu 4.72 4.8|den 4.88 4.96|Krankheitskosten. 5.04 6.16",
 7: "Eine 0.0 0.24|pauschal 0.32 0.8|bessere 0.96 1.36|Wahl 1.44 1.68|gibt 1.72 1.92|es 2.0 2.08|nicht. 2.16 2.8|Entscheidend 2.88 3.52|ist 3.6 3.68|deine 3.72 3.92|Lebenssituation. 4.0 5.28",
 8: "Beamter 0.0 0.56|oder 0.64 0.8|angestellt: 0.88 1.72|Was 1.92 2.08|würdest 2.107 2.32|du 2.4 2.48|wählen? 2.56 3.08|Schreib 3.28 3.52|es 3.56 3.6|in 3.68 3.72|die 3.76 3.84|Kommentare. 3.92 4.8",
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
