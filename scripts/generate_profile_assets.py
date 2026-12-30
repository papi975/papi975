"""Generate the original animated project cards for the GitHub profile.
Usage (from repo root): python -m pip install Pillow; python scripts/generate_profile_assets.py
Animations are illustrative, not live telemetry. No web services or credentials required.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math
import os

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)
W, S = 900, 2
BG = "#0D1420"
PANEL = "#111D2A"
LINE = "#26384B"
TEXT = "#F2F6FB"
MUTED = "#A5BACB"
CYAN = "#53D9E7"
VIOLET = "#B8A0FF"
GREEN = "#65E4AC"
mono = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
fonts = {
    "regular": ["/usr/share/fonts/truetype/artifacts/inter/Inter_400Regular.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "DejaVuSans.ttf"],
    "bold": ["/usr/share/fonts/truetype/artifacts/inter/Inter_700Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "DejaVuSans-Bold.ttf"],
    "mono": [mono, "DejaVuSansMono.ttf"],
}
cache = {}
def font(size, kind="regular"):
    key=(size,kind)
    if key not in cache:
        for path in fonts[kind]:
            try:
                cache[key]=ImageFont.truetype(path, size*S)
                break
            except OSError:
                continue
        else: raise RuntimeError("Install a DejaVu or Inter font.")
    return cache[key]
def coord(values): return tuple(round(v*S) for v in values)
class Canvas:
    def __init__(self,h):
        self.h=h
        self.img=Image.new("RGB",(W*S,h*S),BG)
        self.d=ImageDraw.Draw(self.img)
    def rect(self,b,fill,outline=None,r=0,w=1):
        self.d.rounded_rectangle(coord(b),radius=r*S,fill=fill,outline=outline,width=w*S)
    def ellipse(self,b,fill,outline=None,w=1):
        self.d.ellipse(coord(b),fill=fill,outline=outline,width=w*S)
    def line(self,pts,fill,width=1):
        self.d.line([coord(p) for p in pts],fill=fill,width=width*S,joint="curve")
    def text(self,x,y,t,size=15,color=TEXT,kind="regular",anchor="lt"):
        self.d.text(coord((x,y)),t,font=font(size,kind),fill=color,anchor=anchor)
    def chip(self,x,y,t,color,fill="#182938",size=13):
        f=font(size,"mono")
        width=math.ceil(self.d.textlength(t,font=f)/S)+20
        self.rect((x,y,x+width,y+28),fill,r=7)
        self.text(x+10,y+7,t,size,color,"mono")
        return width
    def output(self): return self.img.resize((W,self.h),Image.Resampling.LANCZOS)
def grid(c,x0,y0,x1,y1):
    for x in range(x0,x1,20):
        for y in range(y0,y1,20): c.ellipse((x,y,x+1.4,y+1.4),"#22384A")
def hero():
    c=Canvas(202)
    c.rect((1,1,899,201),BG,LINE,r=17)
    grid(c,645,16,884,187)
    c.rect((22,20,28,182),CYAN,r=3)
    c.text(48,21,"CYBERSECURITY  /  PORTFOLIO",13,CYAN,"mono")
    c.text(48,48,"Pape Mamadou Cissé",41,TEXT,"bold")
    c.text(49,104,"Étudiant en informatique • ULCO",20,MUTED)
    c.chip(49,145,"ALTERNANCE SOC JUNIOR 2027",GREEN,fill="#14352E",size=14)
    # A symbolic shield with a waveform, not a vendor logo.
    c.rect((694,25,850,177),"#101F2B",LINE,r=15)
    pts=[(772,43),(824,64),(814,116),(772,149),(730,116),(720,64),(772,43)]
    c.line(pts,CYAN,3)
    c.line([(738,96),(755,96),(765,79),(777,111),(789,90),(804,90)],GREEN,3)
    c.text(772,160,"BLUE TEAM",11,MUTED,"mono","mt")
    return c.output()

def base(index,title,sub,body,tags,color):
    c=Canvas(228)
    c.rect((1,1,899,227),BG,LINE,r=16)
    c.rect((18,18,24,210),color,r=3)
    c.text(42,19,index,13,color,"mono")
    c.text(42,44,title,29,TEXT,"bold")
    c.text(43,83,sub,16,color,"bold")
    for i, t in enumerate(body): c.text(43,111+i*21,t,15,MUTED)
    x=43
    for t in tags: x+=c.chip(x,187,t,color,size=12)+7
    c.rect((539,18,880,210),PANEL,LINE,r=12)
    return c
def node(c,x,y,w,label,detail,color,active=False):
    c.rect((x,y,x+w,y+57),"#122735" if not active else "#163B40",color if active else LINE,r=8,w=1)
    c.text(x+w/2,y+12,label,11,color,"mono","mt")
    c.text(x+w/2,y+29,detail,15,TEXT,"bold","mt")
def wazuh(t):
    c=base("01  /  DETECTION ENGINEERING","Home Lab SIEM","Wazuh • Windows + Linux",
           ["Deux règles personnalisées, FIM et dashboards.","Tests documentés et limites du NAT WSL2."],
           ["WAZUH","SYSMON","MITRE ATT&CK"],CYAN)
    c.text(556,33,"DETECTION FLOW",12,CYAN,"mono")
    c.text(864,33,"LAB",11,MUTED,"mono","rt")
    c.line([(584,95),(829,95)],LINE,2)
    stage=int(t*3)%3
    for i,(x,lab,det) in enumerate([(552,"EVENT","4722"),(665,"RULE","100100"),(778,"ALERT","L12")]):
        node(c,x,63,91,lab,det,CYAN,active=(i==stage))
    for x in (647,760): c.line([(x,91),(x+11,91),(x+7,87)],CYAN,2)
    c.text(556,135,"SID cible  …-501",13,MUTED,"mono")
    c.rect((552,171,867,190),"#172A36",r=8)
    width=38+int(277*t)
    c.rect((552,171,552+width,190),"#2A6976",r=8)
    c.text(709,175,"VALIDATION EN LABORATOIRE",10,TEXT,"mono","mt")
    return c.output()
def investigation(t):
    c=base("02  /  INVESTIGATION","Enquêtes SOC","Hack The Box • CyberDefenders",
           ["LogJammer : chronologie Windows EVTX.","PCAP, images disque et mémoire."],
           ["WIRESHARK","FTK IMAGER","VOLATILITY 3"],VIOLET)
    c.text(556,33,"LOGJAMMER  /  EVTX",12,VIOLET,"mono")
    c.text(864,33,"LAB",11,MUTED,"mono","rt")
    y=94
    c.line([(567,y),(850,y)],LINE,3)
    labels=[("4624","Connexion"),("4719","Audit"),("4698","Tâche"),("104","Journal")]
    for i,(eid,label) in enumerate(labels):
        x=578+i*88
        active=i<=min(3,int(t*4))
        c.ellipse((x-6,y-6,x+6,y+6),VIOLET if active else "#516275")
        c.text(x,70,eid,12,VIOLET if active else MUTED,"mono","mt")
        c.text(x,111,label,12,TEXT,"regular","mt")
    c.rect((552,150,867,192),"#1B2B3C",r=8)
    c.text(565,158,"CHRONOLOGIE",11,VIOLET,"mono")
    c.text(565,174,"Preuves  →  recommandations",12,TEXT)
    return c.output()
def network(t):
    c=base("03  /  NETWORK SECURITY","Sécurité réseau L2","Ethernet • ARP • ICMP",
           ["Topologie, commutation et captures de trames.","Étude défensive des anomalies ARP."],
           ["DEBIAN","TSHARK","SCAPY"],GREEN)
    c.text(556,33,"RÉSEAU LOCAL  /  TP",12,GREEN,"mono")
    c.text(864,33,"L2",11,MUTED,"mono","rt")
    # Three endpoints and a simple schematic packet path.
    c.line([(589,104),(702,104),(818,104)],"#416858",2)
    c.line([(702,104),(702,151)],"#416858",2)
    c.rect((557,75,620,130),"#162F35",LINE,r=8)
    c.rect((677,79,727,129),"#183B34",GREEN,r=8)
    c.rect((789,75,852,130),"#162F35",LINE,r=8)
    c.rect((677,150,727,180),"#162F35",LINE,r=6)
    c.text(589,90,"HÔTE A",10,TEXT,"mono","mt")
    c.text(589,108,"PC",13,GREEN,"bold","mt")
    c.text(702,89,"SW",14,GREEN,"bold","mt")
    c.text(702,111,"L2",10,MUTED,"mono","mt")
    c.text(821,90,"HÔTE B",10,TEXT,"mono","mt")
    c.text(821,108,"PC",13,GREEN,"bold","mt")
    c.text(702,159,"PC",11,MUTED,"mono","mt")
    phase=(t*2)%1
    xx=(620+50*phase) if t<.5 else (729+59*phase)
    c.ellipse((xx-5,99,xx+5,109),GREEN)
    c.text(556,191,"ARP  •  ICMP  •  ETHERNET",10,MUTED,"mono")
    return c.output()
def save_gif(name,draw):
    frames=[draw(i/31) for i in range(32)]
    # Fixed adaptive palette keeps text and colors stable across frames.
    palette=frames[0].quantize(colors=128)
    converted=[f.quantize(palette=palette,dither=Image.Dither.NONE) for f in frames]
    converted[0].save(OUT/name,save_all=True,append_images=converted[1:],
        loop=0,duration=110,optimize=True,disposal=1)
    return frames[20]
if __name__=="__main__":
    h=hero()
    h.save(OUT/"hero.png",optimize=True)
    stills=[save_gif("wazuh.gif",wazuh),save_gif("investigations.gif",investigation),save_gif("network.gif",network)]
    if os.getenv("PROFILE_PREVIEW"):
        preview=Image.new("RGB",(960,1010),"#0A1019")
        y=24
        for im in [h,*stills]:
            preview.paste(im,(30,y)); y+=im.height+18
        preview.crop((0,0,960,y+8)).save(ROOT/"Apercu_profil_SOC.png",optimize=True)
