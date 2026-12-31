"""Beispiele fuer die 4 Raetsel-Layouts (Vorlage fuer neue Laeufe). Quell-PDFs in src/ (gitignored):
fin.pdf = 1764819, code.pdf = 1761341, kurz.pdf = 2105056, bauteile.pdf = 2105053. finsternis, trapez und ei zeigen, wie ein Motiv gezeichnet wird."""
import os,sys,math,random
HIER=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(HIER,'..','..','tools'))
import pin_raetsel as R
from pin_raetsel import L,po,mo,text as ce,S,W,H,Y,D,P
from PIL import Image,ImageDraw,ImageFilter
F=os.path.join(HIER,'src','');O=os.path.join(HIER,'out','')
def finsternis(im,d):
    random.seed(4)
    for _ in range(170):
        x,y,r=random.randint(0,W),random.randint(350*S,950*S),random.choice([2,2,3,5])
        if x<430*S and (740*S<y<830*S or y>900*S) or 380*S<x<560*S and 700*S<y<830*S:continue
        d.ellipse([x-r,y-r,x+r,y+r],fill=(255,255,255,random.randint(90,220)))
    cy=640
    g=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(g).ellipse([-480*S,(cy-320)*S,160*S,(cy+320)*S],fill=(255,170,30,210));im.alpha_composite(g.filter(ImageFilter.GaussianBlur(45*S)))
    d=ImageDraw.Draw(im);d.ellipse([-450*S,(cy-285)*S,120*S,(cy+285)*S],fill='#FFB81C');d.ellipse([-435*S,(cy-270)*S,105*S,(cy+270)*S],fill=Y)
    ex,er=275,95
    t=Image.new('RGBA',im.size,(0,0,0,0));td=ImageDraw.Draw(t)
    td.polygon([(ex*S,(cy-er)*S),(1000*S,(cy-330)*S),(1000*S,(cy+330)*S),(ex*S,(cy+er)*S)],fill=(120,150,210,60))
    td.polygon([(ex*S,(cy-er)*S),(1000*S,(cy-20)*S),(1000*S,(cy+20)*S),(ex*S,(cy+er)*S)],fill=(0,0,0,200))
    im.alpha_composite(t)
    e=Image.new('RGBA',(300*S,300*S),'#2F86E0');ed=ImageDraw.Draw(e)
    for p in ([(40,60),(80,34),(110,30),(150,70),(138,95),(120,120),(140,170),(118,205),(95,235),(80,200),(70,170),(35,120)],[(180,40),(250,70),(270,130),(215,150),(230,210),(190,230),(170,160),(190,110)]):
        ed.polygon([(a*S,b*S) for a,b in p],fill='#3FB565')
    sh=Image.new('L',e.size,0);ImageDraw.Draw(sh).rectangle([150*S,0,300*S,300*S],fill=215);e.paste(Image.new('RGBA',e.size,'#050B18'),(0,0),sh.filter(ImageFilter.GaussianBlur(20*S)))
    e=e.resize((2*er*S,2*er*S),Image.LANCZOS);m=Image.new('L',e.size,0);ImageDraw.Draw(m).ellipse([0,0,e.width-1,e.height-1],fill=255);im.paste(e,((ex-er)*S,(cy-er)*S),m)
    mr=40;k=Image.new('RGBA',(2*mr*S,2*mr*S),'#C25A33');kd=ImageDraw.Draw(k)
    for x,y,r in((22,26,8),(50,20,6),(56,50,10),(28,56,6)):kd.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill='#8E3D21')
    m=Image.new('L',k.size,0);ImageDraw.Draw(m).ellipse([0,0,k.width-1,k.height-1],fill=255);im.paste(k,((455-mr)*S,(cy-mr)*S),m)
    d=ImageDraw.Draw(im)
    ce(d,54,cy,"Sonne",po(31),'#5A3A00');ce(d,ex,cy+er+36,"Erde",po(40),'white');ce(d,455,cy+er+36,"Mond",po(40),'white')
    ce(d,170,935,"nicht maßstäblich",po(26,'Medium'),'#A9B8D6','lm')
def trapez(im,d):
    x0,x1,yt,yb=36,526,460,656;c=(x1-x0)*.6;l=x0+98
    d.polygon([(l*S,yt*S),((l+c)*S,yt*S),(x1*S,yb*S),(x0*S,yb*S)],fill=P,outline=D,width=9*S)
    hx=l+70
    d.line([(hx*S,(yt+5)*S),(hx*S,(yb-5)*S)],fill='white',width=7*S)
    d.arc([(hx-44)*S,(yb-48)*S,(hx+44)*S,(yb+40)*S],270,360,fill='white',width=5*S);d.ellipse([(hx+14)*S,(yb-27)*S,(hx+23)*S,(yb-18)*S],fill='white')
    ce(d,l+c/2,yt-34,"6 cm",po(50),D);ce(d,(x0+x1)/2,yb+42,"10 cm",po(50),D);ce(d,hx+24,(yt+yb)/2-12,"4 cm",po(50),'white','lm')
    ce(d,(x0+x1)/2,815,"? cm²",mo(120),D)
def ei(im,d):
    n=Image.new('RGBA',im.size,(0,0,0,0));e=ImageDraw.Draw(n);cx,cy=300,655
    p=[]
    for i in range(360):
        t=math.radians(i);y=-math.cos(t);p.append(((cx+215*math.sin(t)*(1+.13*y))*S,(cy+272*y)*S))
    sh=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(sh).polygon([(x+10*S,y+18*S) for x,y in p],fill=(0,0,0,120));im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16*S)))
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).polygon(p,fill=255)
    g=Image.new('RGBA',im.size,'#F3D9B5');gd=ImageDraw.Draw(g);gd.ellipse([120*S,400*S,420*S,760*S],fill='#FFF3DE');g=g.filter(ImageFilter.GaussianBlur(70*S));im.paste(g,(0,0),m)
    st=Image.new('RGBA',(440*S,200*S),(0,0,0,0));q=ImageDraw.Draw(st);q.text((220*S,62*S),"0-DE-09",font=R.po(84),fill='#B3202A',anchor='mm');q.text((220*S,142*S),"44221",font=R.po(66),fill='#B3202A',anchor='mm')
    st=st.rotate(8,expand=True,resample=Image.BICUBIC);im.alpha_composite(st,(int(cx*S-st.width/2),int(670*S-st.height/2)))
if __name__=='__main__':
    VOLL=(17,20,578,822)
    R.geteilt("PHYSIK · ARBEITSBLATT",["Sonnen- oder","Mondfinsternis?"],["Sonnenfinsternis","Mondfinsternis"],(F+'fin.pdf',1,VOLL,[]),finsternis,"Zum Arbeitsblatt mit Lösung","3 Fragen und Bildzuordnung, 2 Seiten",O+'G_geteilt.jpg',"nacht")
    R.grossmotiv("INFORMATIK · ARBEITSBLATT",["Codes im Alltag:","Woher ist das Ei?"],["Bayern","Hessen","Sachsen"],(F+'code.pdf',2,VOLL,[]),ei,"Zum Arbeitsblatt mit Lösung","Eiercode, Morsecode und Alltagscodes",O+'H_grossmotiv.jpg',"koralle")
    R.stimmts("TECHNIK · ARBEITSBLATT",["Stromkreis und","Kurzschluss"],["„Batterie und Kabel ohne Lampe:","Da kann nichts passieren.“"],(F+'kurz.pdf',1,(22,12,574,828),[]),"Zum Arbeitsblatt mit Lösung","Fragen, Schaltpläne und Zeichenaufgabe",O+'I_stimmts.jpg',"petrol")
    R.lupe("TECHNIK · ARBEITSBLATT",["Schaltzeichen:","Was ist das?"],["LDR","NTC","Poti"],(F+'bauteile.pdf',2,(26,30,570,556),[((37,71,171,540),["?"])]),(176,119,281,172),"Zum Arbeitsblatt mit Lösung","17 Bauteile mit Schaltzeichen, 5 Seiten",O+'J_lupe.jpg',"violett",sauber=True)
