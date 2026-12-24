#!/usr/bin/env python3
"""Draws the three sheets for the stop-at-80 charger build.
Run: python3 drawings.py   ->  ../../site/stop-at-80/img/*.svg
Terminal order is copied from the module's own cover label."""
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../site/stop-at-80/img")
NAVY,RED,BLK,INK,GRID="#1f4b7f","#c8321f","#1b1b1b","#222","#b9c5d6"
W=1200
def T(x,y,s,size=16,w=400,a="start",c=INK,it=False):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" text-anchor="{a}" fill="{c}"{" font-style=%sitalic%s"%(chr(34),chr(34)) if it else ""}>{s}</text>'
def L(p,c=INK,w=1.5,d=None): return f'<path d="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{f" stroke-dasharray={chr(34)}{d}{chr(34)}" if d else ""}/>'
def R(x,y,w,h,f="#fff",s=INK,sw=1.5,r=4): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
def C(x,y,r,f="#fff",s=INK,sw=1.5): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
def screw(x,y,on=True):
    return C(x,y,12,"#fff" if on else "#eee",INK if on else "#999")+L(f"M{x-7} {y+7} L{x+7} {y-7}",INK if on else "#999",2)
def tag(x,y,l,s): return C(x+13,y-6,13,NAVY,NAVY)+T(x+13,y,l,16,700,"middle","#fff")+T(x+36,y,s,18,700)
def sheet(name,title,sub,n,H,body,desc):
    s=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Helvetica Neue, Helvetica, Arial, sans-serif" role="img">'
       f'<title>{title}</title><desc>{desc}</desc><rect width="{W}" height="{H}" fill="#fff"/>'
       +T(40,38,"BUILDS.RATHAN.ME",13,700,c=NAVY)+T(W-40,38,f"STOP AT 80 · SHEET {n} OF 3",13,700,"end",NAVY)+L(f"M40 50 H{W-40}",NAVY,2)
       +T(40,90,title,28,700)+T(40,116,sub,16,c="#444")+body+L(f"M40 {H-36} H{W-40}",GRID,1)
       +T(40,H-14,"For a 13S pack and a 54.6 V charger. Meter every wire: colours can differ.",13,c="#555")+T(W-40,H-14,"CC BY-NC 4.0",13,a="end",c="#555")+'</svg>')
    open(os.path.join(OUT,name),"w").write(s)

# ── sheet 1: wiring ───────────────────────────────────────────
b=[]
b+=[tag(40,164,"A","Charger"),tag(330,164,"B","Lever connectors"),tag(600,164,"C","Voltage relay module"),tag(980,164,"D","Scooter")]
# wires first
yP,yV,yC,yG,yS=260,340,420,560,640
b+=[L(f"M200 {yV} H400",RED,6),L(f"M200 {yG+40} H400",BLK,6)]
b+=[L(f"M470 {y} H630",RED,6) for y in (yP,yV,yC)]
b+=[L(f"M470 {yG} H630",BLK,6),L(f"M470 {yS} H1000",BLK,6),L(f"M910 {yC} H1000",RED,6)]
b+=[R(40,200,160,480,"#f3f5f8"),T(120,236,"54.6 V DC",20,700,"middle"),T(120,260,"1.5 A",18,400,"middle"),T(182,yV+7,"+",26,700,"end",RED),T(182,yG+47,"−",26,700,"end"),T(120,440,"stock charger,",15,a="middle"),T(120,460,"output cord cut",15,a="middle"),T(120,480,"to make a gap",15,a="middle")]
b+=[R(400,220,70,240,"#e6e6e4"),R(400,520,70,160,"#e6e6e4")]
for y in (yP,yV,yC,yG,yS): b.append(R(446,y-11,18,22,"#e8762c","#9a4a14",1,3))
for y in (yV,yG+40): b.append(R(406,y-11,18,22,"#e8762c","#9a4a14",1,3))
b+=[T(435,212,"+ &#160;1 in, 3 out",15,700,"middle"),T(435,512,"− &#160;1 in, 2 out",15,700,"middle")]
b+=[R(300-28,yV-13,56,26,"#fff",NAVY,1.5,13),L(f"M282 {yV} H318",NAVY,2),T(300,yV-24,"optional fuse",14,700,"middle",NAVY),T(300,yV+34,"2–3 A, 60 V DC+",14,400,"middle",NAVY)]
b+=[R(600,200,330,400,"#fbfbfa",INK,2,8)]
for y,l in((yP,"Power+"),(yV,"Volt+"),(yC,"COM"),(yG,"GND")): b+=[screw(630,y),T(652,y+6,l,17,700)]
b+=[screw(900,yC),T(880,yC-20,"NC",17,700,"middle"),screw(900,500,False),T(880,532,"NO",17,700,"middle","#888"),T(880,554,"leave empty",14,a="middle",c="#777")]
b+=[L(f"M704 {yC} H770",INK,2.5),L(f"M770 {yC} L838 {yC}",INK,3.5),L(f"M838 {yC} H888",INK,2.5),C(770,yC,5,INK),C(838,yC,5,"#fff"),L("M838 500 H888","#999",2),C(838,500,5,"#fff","#999")]
b+=[T(800,yC-14,"closed at rest",14,a="middle",it=True,c="#444"),R(730,240,120,120,"#fff",NAVY,1.5),T(790,280,"reads Volt+",15,a="middle"),T(790,302,"opens NC",15,a="middle"),T(790,324,"above 52.4 V",15,700,"middle",NAVY),L(f"M790 360 V{yC-32}",NAVY,1.5,"5 4"),L(f"M716 {yP} H730 M710 {yV} H730",NAVY,1.5)]
b+=[R(1000,200,160,480,"#f3f5f8"),T(1080,236,"charge port",18,700,"middle"),T(1018,yC+8,"+",26,700,c=RED),T(1018,yS+8,"−",26,700),T(1080,300,"13S lithium pack",15,a="middle"),T(1080,320,"46.8 V nominal",15,a="middle")]
b+=[L(f"M40 710 H{W-40}",GRID,1)]
for i,(h,l1,l2) in enumerate((("Break only the + line.","The − line runs straight through,","with a tap to the module's GND."),("Keep Volt+ on the charger side.","After cutoff it reads the idle charger,","so the relay holds until you unplug."),("If the module loses power,","NC closes and the scooter charges","to 100%, as it would without it."))):
    x=40+i*385; b+=[T(x,742,h,17,700,c=NAVY),T(x,766,l1,16),T(x,787,l2,16)]
sheet("sheet-1-wiring.svg","Wiring","One relay in the charger's + line. Everything else is there to tell it when to open.",1,850,"".join(b),"Charger plus goes through a three-way lever connector to Power+, Volt+ and COM on the module. NC goes to scooter plus. Charger minus goes to module GND and straight through to scooter minus. NO is empty.")

# ── sheet 2: terminals and settings ───────────────────────────
b=[tag(40,164,"A","Terminals, as printed on the cover"),tag(640,164,"B","Settings")]
b+=[R(60,190,500,420,"#202020","#111",2,12),R(84,214,452,372,"#ece8e1","#999",1,10)]
cells=[("Volt+","charger +",RED),("GND","charger −",BLK),("Power+","charger +",RED),("NC","scooter +",RED),("COM","charger +",RED),("NO","empty","#8a8a8a")]
for i,(n,d,c) in enumerate(cells):
    x=112+(i%3)*132; y=238+(i//3)*100
    b+=[R(x,y,132,100,"#fff" if n!="NO" else "#efefef",NAVY,1.8,0),T(x+66,y+36,n,21,700,"middle",INK if n!="NO" else "#888"),R(x+10,y+54,112,30,c,c,1,15),T(x+66,y+75,d,16,700,"middle","#fff")]
b+=[L("M178 438 V462 H262 M442 438 V462 H358 M310 438 V446 L268 462",INK,2),C(264,462,5),C(356,462,5),T(310,492,"at rest, COM touches NC",15,a="middle",it=True)]
b+=[R(236,508,148,56,"#2a0f0c","#111",1.5,4),T(310,548,"52.4",34,700,"middle","#ff4a33"),T(168,545,"SET",17,700,"middle"),T(452,545,"ENTER",17,700,"middle")]
rows=[("Upper limit","52.4 V","stops charging here"),("Lower limit","45.0 V","not reached after cutoff"),("Correction","meter − display","up to ±0.5 V"),("Display off","d-0","always on; d-9 = off after 9 min"),("Mode","ON H","relay turns on when voltage is high")]
b+=[R(640,190,520,38,NAVY,NAVY,1,0)]+[T(x,215,s,15,700,c="#fff") for x,s in((654,"Screen"),(784,"Set to"),(930,"What it does"))]
for i,(a_,v,d) in enumerate(rows):
    y=228+i*44; b+=[R(640,y,520,44,"#fff" if i%2 else "#f5f7fa",GRID,1,0),T(654,y+28,a_,16),T(784,y+28,v,17,700,c=NAVY),T(930,y+28,d,14.5)]
b+=[T(640,482,"Set the upper limit first. Short SET: next digit. ENTER: change digit.",15,c="#444")]
b+=[tag(640,530,"C","Every charge")]
for i,(h,s,f) in enumerate((("To start","1  Scooter  →  2  Wall","#e8f1ea"),("To stop","1  Wall  →  2  Scooter","#f6ece6"))):
    y=550+i*44; b+=[R(640,y,520,38,f,GRID,1,6),T(656,y+25,h,16,700),T(770,y+25,s.replace("  ","&#160;&#160;"),17,700,c=NAVY)]
sheet("sheet-2-terminals-and-settings.svg","Terminals and settings","The label below is drawn the way it reads with SET at the bottom left.",2,690,"".join(b),"Volt+, Power+ and COM connect to charger plus. GND connects to charger minus. NC connects to scooter plus. NO is empty. Upper limit 52.4 volts, lower limit 45.0 volts, mode ON H.")

# ── sheet 3: how it holds ─────────────────────────────────────
b=[tag(40,164,"A","What the display shows during one charge")]
X=lambda t:110+t*7.6; Y=lambda v:560-(v-44)*30
b+=[R(110,Y(56),760,Y(44)-Y(56),"#fbfcfe",GRID,1,0),R(X(62),Y(56),X(100)-X(62),Y(44)-Y(56),"#f6ece6","none",0,0)]
for v in range(44,57,2): b+=[L(f"M110 {Y(v)} H870",GRID,.7),T(100,Y(v)+5,f"{v}",14,a="end")]
b+=[T(62,Y(56)-12,"volts",14,it=True),L(f"M110 {Y(52.4)} H870",NAVY,2,"8 5"),T(122,Y(52.4)-8,"upper limit 52.4: relay turns on above this",15,700,c=NAVY),L(f"M110 {Y(45)} H870","#888",1.6,"8 5"),T(122,Y(45)-8,"lower limit 45.0: relay lets go below this",15,700,c="#666")]
b+=[L(f"M{X(0)} {Y(48.5)} C{X(15)} {Y(49.6)} {X(42)} {Y(50.4)} {X(62)} {Y(52.4)} V{Y(54.7)} H{X(100)}",RED,5),C(X(62),Y(52.4),7,"#fff",RED,3)]
b+=[T(X(84),Y(54.7)-11,"idle charger, about 54.7",15,700,"middle",RED),T(X(29),Y(48.4)+6,"battery, rising as it charges",15,700,"middle",RED)]
b+=[R(110,574,X(62)-110,36,"#e8f1ea",GRID,1,0),T((110+X(62))/2,598,"NC closed · charging",16,700,"middle"),R(X(62),574,X(100)-X(62),36,"#f0d9cc",GRID,1,0),T((X(62)+X(100))/2,598,"NC open · held off",16,700,"middle")]
b+=[T(110,634,"Sketch of the behaviour, not logged data.",14,it=True,c="#555")]
b+=[tag(910,164,"B","Why it stays off")]
for i,s in enumerate(("The module reads the","charger side. With the","scooter disconnected,","the charger drifts up to","its idle voltage. That is","above the limit, so the","relay keeps holding.","","It resets when the wall","plug comes out.")): b.append(T(910,204+i*24,s,16))
b+=[tag(910,480,"C","Why scooter first")]
for i,s in enumerate(("If the wall goes first,","the module sees the idle","charger, trips at once,","and never starts.")): b.append(T(910,516+i*24,s,16))
sheet("sheet-3-how-it-holds.svg","How it cuts off and stays off","The module has no latch. Where you put the sense wire gives it one.",3,700,"".join(b),"The reading rises from the battery's voltage to 52.4 volts, the relay opens, and the reading jumps to the idle charger's 54.7 volts and stays there until the wall plug is pulled.")
