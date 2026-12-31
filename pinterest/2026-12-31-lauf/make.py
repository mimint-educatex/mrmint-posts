"""Raetsel-Pins fuer 01. und 02.01.2027 (Layouts G I H J im Wechsel)."""
import os,sys,math,random
HIER=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(HIER,'..','..','tools'))
import pin_raetsel as R
from pin_raetsel import L,po,mo,text as T,S,W,H,Y,D,P
from PIL import Image,ImageDraw,ImageFilter
F=os.path.join(HIER,'src','');O=os.path.join(HIER,'out','')
def ln(d,p,c,w):d.line([(x*S,y*S) for x,y in p],fill=c,width=int(w*S),joint='curve')
def el(d,x,y,r,**k):
    if 'width' in k:k['width']*=S
    d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],**k)
def pfeil(d,p,q,c,w,k=26):
    a=math.atan2(q[1]-p[1],q[0]-p[0]);ln(d,[p,(q[0]-k*.6*math.cos(a),q[1]-k*.6*math.sin(a))],c,w)
    d.polygon([(q[0]*S,q[1]*S)]+[((q[0]-k*math.cos(a+s))*S,(q[1]-k*math.sin(a+s))*S) for s in(.5,-.5)],fill=c)
def punkt(d,x,y,t,f=Y,c='#0A1730'):
    el(d,x,y,27,fill=f);T(d,x,y,t,po(34),c)
def licht(im,d):
    d.rectangle([0,650*S,W,955*S],fill='#1F6FB5');ln(d,[(0,650),(1000,650)],'#8FD0FF',6)
    for y in range(395,935,34):ln(d,[(270,y),(270,y+18)],'white',4)
    pfeil(d,(80,420),(180,541),Y,11);ln(d,[(170,529),(270,650)],Y,11)
    for (x,y),t in(((372,880),'A'),((456,875),'B'),((512,780),'C')):
        pfeil(d,(270,650),(x-(x-270)*.12,y-(y-650)*.12),'white',7);punkt(d,x,y+8,t)
    T(d,40,615,"Luft",po(36),'white','lm');T(d,40,695,"Wasser",po(36),'white','lm');T(d,284,408,"Lot",po(34),'white','lm')
def tuer(im,d):
    R.rr(d,(60,378,520,940),10,fill='#5B2E12');R.rr(d,(96,412,484,940),4,fill='#C98A4B')
    random.seed(3)
    for i in range(1,5):ln(d,[(96+i*77.6,412),(96+i*77.6,940)],'#8E5626',5)
    for i in range(26):
        x=110+random.random()*355;y=430+random.random()*430;h=40+random.random()*90
        ln(d,[(x,y),(x+4,y+h/2),(x,y+h)],'#A86C33',3)
    el(d,440,690,17,fill='#F3D36B');ln(d,[(440,690),(375,690)],'#F3D36B',16)
    for y in(500,600,790,880):
        for x,s in((78,-1),(502,1)):ln(d,[(x+s*2,y-22),(x+s*26,y-34)],Y,8);ln(d,[(x+s*6,y),(x+s*34,y)],Y,8);ln(d,[(x+s*2,y+22),(x+s*26,y+34)],Y,8)
def parallel(im,d):
    c=D;ln(d,[(90,600),(90,450),(458,450),(458,860),(90,860),(90,690)],c,9);ln(d,[(278,450),(278,860)],c,9)
    ln(d,[(38,625),(142,625)],c,9);ln(d,[(64,668),(116,668)],c,20);ln(d,[(90,600),(90,625)],c,9);ln(d,[(90,668),(90,692)],c,9)
    T(d,150,600,"+",po(44),c)
    for x,t in((278,'R1'),(458,'R2')):
        R.rr(d,(x-36,570,x+36,740),6,fill='white',outline=c,width=9);T(d,x,655,t,po(36),c)
    for x,y in((278,450),(278,860)):el(d,x,y,13,fill=c)
def bruch(im,d):
    for x,n,k in((160,2,1),(412,3,1)):
        el(d,x+6,575+10,110,fill='#8E2E18');el(d,x,575,110,fill='#FFF3DE');d.pieslice([(x-110)*S,465*S,(x+110)*S,685*S],-90,-90+360/n*k,fill='#FFC83D')
        for i in range(n):
            a=math.radians(-90+360/n*i);ln(d,[(x,575),(x+110*math.cos(a),575+110*math.sin(a))],'#3B1208',7)
        el(d,x,575,110,outline='#3B1208',width=8)
        T(d,x,772,"1",mo(84),'white');ln(d,[(x-42,822),(x+42,822)],'white',9);T(d,x,874,str(n),mo(84),'white')
    T(d,286,575,"+",mo(80),'white');T(d,286,822,"+",mo(80),'white')
def schatten(im,d):
    A,B,(cx,cy,r)=(62,590),(62,720),(235,655,68);X=1000
    def rand(q):
        dx,dy=cx-q[0],cy-q[1];e=math.hypot(dx,dy);b=math.atan2(dy,dx);a=math.asin(r/e);o=[]
        for s in(-1,1):
            w=b+s*a;l=e*math.cos(a);o.append(((q[0]+l*math.cos(w),q[1]+l*math.sin(w)),(X,q[1]+(X-q[0])*math.tan(w))))
        return o
    m=[]
    for q in(A,B):
        (p1,q1),(p2,q2)=rand(q);k=Image.new('L',im.size,0);ImageDraw.Draw(k).polygon([(x*S,y*S) for x,y in(p1,q1,q2,p2)],fill=255);m.append(k)
    from PIL import ImageChops as I
    boden=Image.new('L',im.size,0);ImageDraw.Draw(boden).rectangle([0,372*S,W,950*S],fill=255)
    im.paste('#F6E7A8',(0,0),boden)
    h=I.multiply(I.lighter(*m),boden);im.paste('#A39A78',(0,0),h);im.paste('#2B2A2E',(0,0),I.multiply(I.darker(*m),boden))
    d=ImageDraw.Draw(im);el(d,cx,cy,r,fill='#C0452B',outline='#5E1D10',width=5)
    for x,y in(A,B):el(d,x,y,34,fill='#FFB81C',outline='#0A1730',width=5);el(d,x,y,18,fill='white')
    for x,y,t in((440,815,'A'),(440,655,'B'),(385,425,'C')):punkt(d,x,y,t,'white')
V=(17,20,578,822)
if __name__=='__main__':
    AB="Zum Arbeitsblatt mit Lösung";MP="Zum Materialpaket mit Lösungen"
    R.geteilt("PHYSIK · ARBEITSBLATT",["Lichtbrechung:","Welcher Strahl?"],["Strahl A","Strahl B","Strahl C"],(F+'licht.pdf',1,(28,12,568,828),[]),licht,AB,"Text, 6 Fragen und Abbildungen, 3 Seiten",O+'lichtbrechung_g.jpg','nacht')
    R.stimmts("MATHE · ARBEITSBLATT",["Erste binomische","Formel"],["„(a + b)² ist das Gleiche","wie a² + b².“"],(F+'binom1.pdf',1,V,[((40,120,558,192),["Merkkasten"])]),AB,"Vom Lückenfüllen zum freien Rechnen",O+'binom1_i.jpg','koralle')
    R.grossmotiv("TECHNIK · ARBEITSBLATT",["Werkstoff Holz:","Warum klemmt die Tür?"],["Quellen","Schwinden","Reißen"],(F+'holz.pdf',1,V,[]),tuer,AB,"Sachtext mit 6 Fragen, Klasse 7",O+'holz_h.jpg','petrol')
    R.lupe("MATHE · ARBEITSBLATT",["Vierecke erkennen:","Welches ist das?"],["Trapez","Raute","Drachen"],(F+'vierecke.pdf',3,(18,12,578,655),[]),(413,385,523,460),AB,"Erkennen, benennen, zeichnen, 5 Seiten",O+'vierecke_j.jpg','violett')
    R.geteilt("TECHNIK · ARBEITSBLATT",["Reihen- oder","Parallelschaltung?"],["Reihe","Parallel"],(F+'reihe.pdf',1,(24,12,572,640),[]),parallel,AB,"Erkennen und berechnen, 4 Seiten",O+'reihe_parallel_g.jpg','sonne')
    R.stimmts("INFORMATIK · ARBEITSBLATT",["KI im Alltag","verstehen"],["„Auch ein Taschenrechner","ist Künstliche Intelligenz.“"],(F+'ki.pdf',1,V,[]),AB,"4 Aufgaben in 3 Niveaustufen",O+'ki_alltag_i.jpg','petrol')
    R.grossmotiv("MATHE · MATERIALPAKET",["Bruchrechnung:","Was kommt raus?"],["2/5","5/6","1/6"],(F+'bruch.pdf',1,V,[((31,453,566,631),["Merkkasten","mit Beispiel"])]),bruch,MP,"4 Arbeitsblätter zur Wiederholung",O+'bruchrechnung_h.jpg','koralle')
    R.lupe("TECHNIK · MATERIALPAKET",["Transistortechnik:","Wo ist die Basis?"],["Anschluss 1","Anschluss 2","Anschluss 3"],(F+'transistor.pdf',1,(26,14,572,828),[]),(95,458,215,578),MP,"3 Materialien zu Transistorschaltungen",O+'transistortechnik_j.jpg','violett')
    R.geteilt("PHYSIK · ARBEITSBLATT",["Schatten: Wo ist","der Kernschatten?"],["Punkt A","Punkt B","Punkt C"],(F+'schatten.pdf',1,V,[]),schatten,AB,"Kernschatten und Halbschatten, 2 Seiten",O+'schatten_g.jpg','nacht')
    R.stimmts("INFORMATIK · ARBEITSBLATT",["Binärsystem:","Stimmt das?"],["„1011 im Binärsystem","ist unsere Zahl 11.“"],(F+'binaer.pdf',1,(17,82,578,822),[]),AB,"Zahlen umwandeln in beide Richtungen",O+'binaersystem_i.jpg','petrol')
