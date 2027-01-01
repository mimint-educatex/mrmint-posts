"""Raetsel-Pins fuer So 03.01.2027 (H J G I H). Quellen in src/ (gitignored)."""
import os,sys,math
HIER=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(HIER,'..','..','tools'))
import pin_raetsel as R
from pin_raetsel import L,po,mo,text as T,S,W,H,Y,D,P
from PIL import Image,ImageDraw
F=os.path.join(HIER,'src','');O=os.path.join(HIER,'out','')
def ln(d,p,c,w):d.line([(x*S,y*S) for x,y in p],fill=c,width=int(w*S),joint='curve')
def poly(d,p,**k):
    if 'width' in k:k['width']*=S
    d.polygon([(x*S,y*S) for x,y in p],**k)
def schraeg(im,d):
    x0,y0,x1,y1=90,660,330,850;dx,dy=86,-86
    poly(d,[(x0,y0),(x1,y0),(x1+dx,y0+dy),(x0+dx,y0+dy)],fill='#FFF3DE',outline='#3B1208',width=6)
    poly(d,[(x1,y0),(x1+dx,y0+dy),(x1+dx,y1+dy),(x1,y1)],fill='#F0B77E',outline='#3B1208',width=6)
    poly(d,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],fill='#FFFFFF',outline='#3B1208',width=8)
    for a,b in(((x0,y1),(x0+dx,y1+dy)),((x0+dx,y0+dy),(x0+dx,y1+dy)),((x0+dx,y1+dy),(x1+dx,y1+dy))):
        for t in range(0,10,2):
            p=(a[0]+(b[0]-a[0])*t/10,a[1]+(b[1]-a[1])*t/10);q=(a[0]+(b[0]-a[0])*(t+1)/10,a[1]+(b[1]-a[1])*(t+1)/10);ln(d,[p,q],'#3B1208',5)
    T(d,252,708,"Vorderfläche",po(21),'#3B1208')
    mx,my=x1+dx/2,y0+dy/2
    d.ellipse([(mx+6)*S,(my-62)*S,(mx+66)*S,(my-2)*S],fill=Y);T(d,mx+36,my-32,"?",po(44),'#3B1208')
    T(d,(x0+x1)/2,y1+50,"Tiefe 40 mm",po(42),'white')
def iso(ox,oy,u):
    c=u*math.cos(math.radians(30));s=u*math.sin(math.radians(30))
    return lambda x,y,z:(ox+(x-y)*c,oy+(x+y)*s-z*u)
def box(d,P_,x0,x1,y0,y1,z0,z1):
    poly(d,[P_(x0,y0,z1),P_(x1,y0,z1),P_(x1,y1,z1),P_(x0,y1,z1)],fill='#FFC46B',outline='#0A1730',width=5)
    poly(d,[P_(x0,y1,z1),P_(x1,y1,z1),P_(x1,y1,z0),P_(x0,y1,z0)],fill='#8EC5F2',outline='#0A1730',width=5)
    poly(d,[P_(x1,y0,z1),P_(x1,y1,z1),P_(x1,y1,z0),P_(x1,y0,z0)],fill='#8FD9A0',outline='#0A1730',width=5)
def klotz(im,d):
    P_=iso(290,650,78)
    box(d,P_,0,2,0,1.6,0,1);box(d,P_,0,1,0,1.6,1,2)
    a=P_(1,.8,2);ln(d,[(a[0],a[1]-100),(a[0],a[1]-16)],Y,9);poly(d,[(a[0]-22,a[1]-34),(a[0]+22,a[1]-34),(a[0],a[1]-4)],fill=Y)
    T(d,a[0]-18,a[1]-92,"Blick von oben",po(34),'white','rm')
    b=P_(.5,1.6,.5);ln(d,[(b[0]-110,b[1]+96),(b[0]-14,b[1]+14)],'white',8);poly(d,[(b[0]-30,b[1]+8),(b[0]-4,b[1]+30),(b[0]+2,b[1]-6)],fill='white')
    T(d,b[0]-150,b[1]+125,"Blick von vorn",po(34),'white','lm')
def karten(im,d):
    for x,y,z,w in((40,470,'3',-7),(215,560,'4',3),(390,470,'5',8)):
        k=Image.new('RGBA',(180*S,250*S),(0,0,0,0));kd=ImageDraw.Draw(k)
        kd.rounded_rectangle([0,0,180*S-1,250*S-1],26*S,fill='#FFFFFF',outline='#3B1208',width=6*S)
        kd.text((90*S,130*S),z,font=mo(170),fill='#3B1208',anchor='mm')
        k=k.rotate(w,expand=True,resample=Image.BICUBIC)
        sh=Image.new('RGBA',k.size,(0,0,0,0));sh.paste((0,0,0,90),(0,0),k.split()[3])
        im.alpha_composite(sh,(int(x*S+8*S),int(y*S+10*S)));im.alpha_composite(k,(int(x*S),int(y*S)))
V=(17,20,578,822)
if __name__=='__main__':
    AB="Zum Arbeitsblatt mit Lösung"
    R.grossmotiv("TECHNIK · ARBEITSBLATT",["Schrägbild zeichnen:","Tiefe 40 mm: wie lang?"],["10 mm","20 mm","40 mm"],(F+'schraeg.pdf',1,V,[]),schraeg,AB,"8 Schrägbilder, Klasse 7 bis 9",O+'schraegbild_h.jpg','koralle')
    R.lupe("MATHE · ARBEITSBLATT",["Zahlenstrahl zeichnen:","Welche Schrittweite?"],["2","5","10"],(F+'zahl.pdf',1,(30,30,565,665),[]),(186,572,286,594),AB,"Schrittweite und Startzahl, Klasse 5",O+'zahlenstrahl_j.jpg','violett')
    R.geteilt("TECHNIK · ARBEITSBLATT",["Dreitafelprojektion:","Wo liegt die Draufsicht?"],["Darüber","Darunter","Daneben"],(F+'drei.pdf',1,V,[]),klotz,AB,"Dreitafelbild zeichnen, Klasse 7 bis 9",O+'dreitafel_g.jpg','nacht')
    R.stimmts("MATHE · ARBEITSBLATT",["Terme","vereinfachen"],["„5 · (2t + 3) ist gleich","10t + 3.“"],(F+'terme.pdf',1,V,[]),AB,"4 Stufen, 36 Aufgaben, Klasse 7 bis 9",O+'terme_i.jpg','petrol')
    R.grossmotiv("MATHE · ARBEITSBLATT",["Endstellenregeln:","345 teilbar durch?"],["2","5","10"],(F+'teil.pdf',1,V,[]),karten,AB,"8 Aufgaben in 3 Niveaus, Klasse 5 und 6",O+'endstellenregeln_h.jpg','sonne')
