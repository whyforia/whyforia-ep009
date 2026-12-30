"""Whyforia ep. 009 (ALMOST): every shot. Story of Dan, 24, and an invented betting app. House rules: hands rest
unless the scene needs them, objects are really held, every screen shows something, nothing floats, heads never
cut, every cut is a new drawing, no shot over 5 s."""
import math
from lucky import *
from lucky import P, K, TAU, hx, line, circle, ellipse, outline
from scenes_ep008 import _STAMPS
SHOTS={}
def shot(lid,part=0):
    def deco(fn):
        def run(ctx,t,d):
            del _STAMPS[:]; z=1+(0 if lid=='end' else .022*clamp(t/max(.1,d))); ctx.save(); ctx.translate(960,540); ctx.scale(z,z); ctx.translate(-960,-540); fn(ctx,t,d); ctx.restore()
            for a in _STAMPS: chapter(ctx,*a)
            del _STAMPS[:]
        SHOTS[(lid,part)]=run; return fn
    return deco
S7=lambda n,last: ["w"]*n+[last]
def flat(ctx,t,sky="night",sofa_x=None,pic=True):
    """Dan and Maya's living room"""
    wall(ctx,hexc("4C5C7A"),hexc("55668A")); floor(ctx,hexc("9A7252")); window(ctx,t,1390,190,340,300,sky=sky,curtains=.25)
    line(ctx,250,860,250,430,INK,12); ctx.new_path(); ctx.move_to(170,430); ctx.line_to(330,430); ctx.line_to(290,310); ctx.line_to(210,310); ctx.close_path(); fillstroke(ctx,hexc("FFD98A"),7); glowc(ctx,250,430,420,AMBER,.30)
    ellipse(ctx,250,866,70,14,WOOD2,INK,6)
    if pic: rrect(ctx,620,210,240,180,6); fillstroke(ctx,WOOD,7); rrect(ctx,640,230,200,140,2); fillstroke(ctx,hexc("9FD8C8"),4); ctx.new_path(); ctx.move_to(642,368); ctx.line_to(700,290); ctx.line_to(740,330); ctx.line_to(790,270); ctx.line_to(838,368); ctx.close_path(); rgba(ctx,hexc("3E7C6A")); ctx.fill()
def counter(ctx,t,sky="day",jar_x=520,**kw): kitchen(ctx,t,window_sky=sky); jar(ctx,jar_x,582,.62,**kw)
def dcount(v0,v1,t,d,a=.1,b=.8): k=ease_in_out(clamp((t-d*a)/(d*(b-a)))); return int(round(v0+(v1-v0)*k))
def money(v): return f"${v:,}"

# ------------------------------------------------------------------------------------------------ a
@shot("a0")
def _(c,t,d): flat(c,t); sofa(c,900,700); tv_glow(c,t,900,470,600,.25); seated(c,"dan24",900,700,.62,pose="phone",mood="oh",look=(.05,.55),t=t); date_card(c,t,"SUNDAY 11:42 PM")
@shot("a0",1)
def _(c,t,d): darkroom(c,t); bigphone(c,"dan24",lambda x,y,w,h: legs(c,t,x,y,w,h,["w"]*6+["?"],.1,.16,"$10","$340"),t=t)
@shot("a1")
def _(c,t,d): kick(c,t,d)
@shot("a2")
def _(c,t,d): flat(c,t,pic=False); sofa(c,960,700,900); tv_glow(c,t,960,440,700,.3); seated(c,"dan24",760,700,.62,pose="phone",mood="oh",look=(.1,0),t=t); seated(c,"sam24",1170,700,.62,mood="grin",look=(-.7,0),t=t,talk=t<d*.8)
@shot("a3")
def _(c,t,d): darkroom(c,t,"2A2347",960,900,LUCK2,.35); person(c,"dan24",960,1500,1.18,mood="grin",look=(0,.05),t=t,talk=t<d*.75); [line(c,960+math.cos(a)*620,480+math.sin(a)*430,960+math.cos(a)*(760+40*math.sin(t*9+i)),480+math.sin(a)*(560),LUCK2,10,.6) for i,a in enumerate([k*TAU/12 for k in range(12)])]
@shot("a4")
def _(c,t,d): darkroom(c,t,"1B1A33",960,560,LUCK2,.3); bigphone(c,"dan24",lambda x,y,w,h: balance(c,x,y,w,h,"-$10",LOSE,"TONIGHT","BET AGAIN"),t=t)
@shot("a4",1)
def _(c,t,d):
    grad(c,hexc("3A1240"),hexc("120A24"),0,H); s=1+.10*abs(math.sin(t*5.2)); glowc(c,960,520,620*s,CORAL,.4); heart(c,960,500,4.6*s,CORAL); xs=[(i*48,900-(170 if (i-int(t*22))%14==0 else -60 if (i-int(t*22))%14==1 else 0)) for i in range(42)]; K.line(c,xs,10,WHITE,.85)
@shot("a5")
def _(c,t,d): grad(c,hexc("15142B"),hexc("2A2250"),0,H); glowc(c,960,520,760,LUCK2,.22); big(c,t,"ALMOST",960,640,430,LUCK2,at=.75)
@shot("a5",1)
def _(c,t,d): grad(c,hexc("15142B"),hexc("2A2250"),0,H); c.save(); c.translate(960,520); c.rotate(-.06+.02*math.sin(t*2)); rrect(c,-560,-190,1120,380,40); fillstroke(c,PAPER,10); circle(c,-470,0,34,hexc("2A2250"),INK,8); T(c,"ALMOST",60,60,250,INK,face="Bebas Neue",bold=False); T(c,"price: everything",60,140,58,CORAL,a=clamp((t-.7)/.3)); c.restore()
@shot("a6")
def _(c,t,d): grad(c,hexc("2A2250"),hexc("4B3A7A"),0,820); table(c,820,hexc("7A5A8E")); jar(c,960,850,1.5,.75*(1-ease_in_out(clamp((t-.8)/(d-.8)))),t=t,front=None)
@shot("a6",1)
def _(c,t,d): street(c,t,"dusk"); u=ease_in_out(clamp(t/d)); car_back(c,960,950-90*u,1.25-.55*u,packed=False); 
@shot("a6",2)
def _(c,t,d): grad(c,hexc("F48C6B"),hexc("FFD49A"),0,860); rrect(c,0,860,W,220,0); fillstroke(c,hexc("6BAF6E"),7); house_front(c,960,880,900,560,hexc("F2E3C6")); rrect(c,890,660,140,220,8); fillstroke(c,DOOR,7); circle(c,1008,780,9,LUCK2,INK,4); a=.55*clamp((t-.7)/(d-.7)); c.rectangle(0,0,W,H); rgba(c,hexc("14121E"),a); c.fill()
@shot("a7")
def _(c,t,d): darkroom(c,t,"0F2A22",960,500,LUCK,.3); bigphone(c,"dan24",lambda x,y,w,h:(appbg(c,x,y,w,h),T(c,"SO CLOSE!",x+w/2,y+h*.40,92,LUCK2,face="Bebas Neue",bold=False),T(c,"6 of 7",x+w/2,y+h*.50,60,WHITE),rrect(c,x+w*.12,y+h*.62,w*.76,100,50),fillstroke(c,LUCK,6),T(c,"GO AGAIN",x+w/2,y+h*.62+68,54)),t=t); confetti(c,t,70)
@shot("a7",1)
def _(c,t,d): darkroom(c,t,"1B1A33",960,820,LUCK,.4); person(c,"dan24",960,1420,1.1,pose="phone",mood="grin",look=(0,.6),t=t); confetti(c,t,26,5)
# ------------------------------------------------------------------------------------------------ b
@shot("b0")
def _(c,t,d): flat(c,t,"day"); person(c,"dan24",960,1010,.80,pose="phone",mood="smile",look=(.05,.6),t=t); chap(t,d,1,"THE GIFT",LUCK2)
@shot("b0",1)
def _(c,t,d):
    darkroom(c,t,"10352A",960,520,LUCK2,.3)
    def f(x,y,w,h): appbg(c,x,y,w,h); k=pop(t,.2,.5); c.save(); c.translate(x+w/2,y+h*.46); c.scale(k,k); rrect(c,-130,-70,260,190,14); fillstroke(c,LUCK,8); rrect(c,-150,-120,300,66,12); fillstroke(c,mix(LUCK,WHITE,.2),8); rrect(c,-24,-120,48,240,4); fillstroke(c,LUCK2,6); ellipse(c,-44,-142,46,26,LUCK2,INK,7); ellipse(c,44,-142,46,26,LUCK2,INK,7); c.restore(); T(c,"$10 FREE",x+w/2,y+h*.72,84,LUCK2,face="Bebas Neue",bold=False); T(c,"welcome, Dan!",x+w/2,y+h*.80,38,WHITE)
    bigphone(c,"dan24",f,t=t)
@shot("b1")
def _(c,t,d):
    wall(c,hexc("6F8FA6"),hexc("7A9AB0")); floor(c,hexc("6E7480")); window(c,t,760,170,400,280,"day")
    for i,(k,x) in enumerate((("sam24",430),("guest1",790),("guest2",1130),("dan24",1490))): person(c,k,x,1000,.68,pose="phone",mood="smile" if i%2 else "grin",look=(.05,.6),t=t+i)
@shot("b1",1)
def _(c,t,d):
    flat(c,t); tv_=(520,150,880,500); rrect(c,498,128,924,544,18); fillstroke(c,hexc("15161F"),8); c.save(); c.rectangle(*tv_); c.clip(); q=int(t/.62)%4; grad(c,(LUCK,hexc("FF7A3D"),hexc("4D7CFE"),hexc("C13FD6"))[q],INK,150,900); clover(c,960,330,70,WHITE if q else LUCK2); T(c,("BET NOW!","FREE BET!","DON'T MISS IT!","BET NOW!")[q],960,560,120,WHITE,face="Bebas Neue",bold=False); c.restore(); rrect(c,560,690,800,40,8); fillstroke(c,WOOD2,7); rrect(c,600,730,40,130,4); fillstroke(c,WOOD2,6); rrect(c,1280,730,40,130,4); fillstroke(c,WOOD2,6)
@shot("b2")
def _(c,t,d): flat(c,t,"day"); person(c,"maya24",640,1010,.80,mood="flat",look=(.7,0),t=t); person(c,"dan24",1230,1010,.80,pose="hand_up_small",mood="smile",look=(-.6,0),t=t,talk=t<d*.85)
@shot("b3")
def _(c,t,d):
    grad(c,hexc("14213D"),hexc("2A3E6E"),0,H); rnd=random.Random(5); ps=[(330+rnd.random()*1260,170+rnd.random()*330) for _ in range(9)]
    for i in range(8): k=clamp((t-.2-i*.22)/.3); a,b=ps[i],ps[i+1]; line(c,a[0],a[1],a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,LUCK2,6,.8)
    for i,(x,y) in enumerate(ps): (cross if i%2 else (lambda cc,xx,yy,s,col: circle(cc,xx,yy,s*.42,NIGHT,col,7)))(c,x,y,56,WHITE)
    person(c,"dan24",960,1560,1.0,mood="smile",look=(.2,-.6),t=t)
@shot("b3b")
def _(c,t,d): wall(c,hexc("3E6E8E"),hexc("487A9C")); floor(c,hexc("8E6E4E")); window(c,t,790,190,340,300,"day"); person(c,"sam24",560,980,.72,mood="flat",look=(.7,0),t=t); person(c,"dan24",1330,980,.72,pose="hand_up_small",mood="grin",look=(-.6,0),t=t,talk=True); 
@shot("b3b",1)
def _(c,t,d):
    street(c,t,"grey",rain=True,houses=False); skyline(c,t,860,9,hexc("5A6474"),.3); line(c,960,860,960,300,INK,14); k=math.sin(t*3)*14; c.new_path(); c.move_to(966,310); c.curve_to(1120,290+k,1240,340-k,1420,330+k); c.line_to(1420,390+k); c.curve_to(1240,430-k,1120,400+k,966,430); c.close_path(); fillstroke(c,CORAL,8); [line(c,966+j*150,306+j*8,966+j*150,424-j*6,WHITE,16) for j in(1,2)]
@shot("b4")
def _(c,t,d): darkroom(c,t,"10352A",960,520,LUCK2,.3); v=dcount(0,60,t,d,.05,.45); bigphone(c,"dan24",lambda x,y,w,h: balance(c,x,y,w,h,f"+${v}",LUCK2,"WEEK 1","NICE!"),t=t); confetti(c,t,40)
@shot("b4",1)
def _(c,t,d): street(c,t,"dusk"); walker(c,"dan24",t,d,420,1180,1010,.74,pose="hold",mood="smile",look=(.5,0)) if False else None; person(c,"dan24",960,1020,.80,pose="hold",mood="smile",look=(.1,.2),t=t); flowers(c,960,1020-600*.8,1.0,t=t); fists(c,"dan24",960,1020,.80)
@shot("b5")
def _(c,t,d): counter(c,t,"day",300); person(c,"maya24",960,1090,.92,pose="hold",mood="smile",look=(.6,-.1),t=t,talk=t<d*.7); flowers(c,960,1090-530*.92,1.05,t=t); fists(c,"maya24",960,1090,.92)
@shot("b6")
def _(c,t,d): counter(c,t,"day",300); person(c,"dan24",1010,1120,.94,mood="grin",look=(-.6,.05),t=t,talk=t<d*.7)
@shot("b7")
def _(c,t,d): counter(c,t,"day",480); flowers(c,740,560,.85,vase=True,t=t); person(c,"maya24",1330,1010,.80,mood="grin",look=(-.7,.1),t=t)
@shot("b8")
def _(c,t,d): grad(c,hexc("F2D9A8"),hexc("FFEFD0"),0,800); table(c); jar(c,900,860,1.55,.72,t=t); flowers(c,1480,850,1.15,vase=True,t=t)
@shot("b8",1)
def _(c,t,d): grad(c,hexc("CFE9F5"),hexc("9CCBE0"),0,H); z=1+.10*t/d; drawing(c,960,540,1000*z,-.02)
@shot("b8",2)
def _(c,t,d): counter(c,t,"dawn",960-380,fill=.45+.3*clamp(t/d)); person(c,"maya24",1180,1010,.76,mood="smile",look=(-.7,.2),t=t); person(c,"dan24",1580,1010,.76,mood="smile",look=(-.7,.2),t=t)
@shot("b9")
def _(c,t,d): darkroom(c,t,"2A1220",960,520,LOSE,.25); bigphone(c,"dan24",lambda x,y,w,h: balance(c,x,y,w,h,f"-${dcount(0,80,t,d,.05,.5)}",LOSE,"WEEK 2","BET AGAIN"),t=t)
@shot("b9",1)
def _(c,t,d): darkroom(c,t); bigphone(c,"dan24",lambda x,y,w,h: legs(c,t,x,y,w,h,["w","w","l","w","w"],.1,.45,"4 OF 5","SO CLOSE"),t=t)
@shot("b9b")
def _(c,t,d): grad(c,hexc("2A1220"),hexc("14121E"),0,H); glowc(c,960,540,560,LOSE,.35); z=1+.08*t/d; circle(c,960,540,250*z,LOSE,INK,12); cross(c,960,540,250*z)
@shot("b9b",1)
def _(c,t,d): flat(c,t); sofa(c,960,700,900); seated(c,"maya24",1200,700,.62,mood="sad",look=(-.7,.05),t=t); tv_glow(c,t,730,560,260,.3); seated(c,"dan24",730,700,.62,pose="phone",mood="flat",look=(.05,.6),t=t)
@shot("b10")
def _(c,t,d): darkroom(c,t,"1B1A33",960,900,GLOW,.4); person(c,"dan24",960,1440,1.12,pose="phone",mood="flat",look=(0,.6),t=t,talk=t<d*.75)
@shot("b11")
def _(c,t,d):
    grad(c,hexc("1B1436"),hexc("3A2A6E"),0,H); 
    for x,s,at in((560,"YES",.4),(1360,"ALMOST",1.3)):
        k=clamp((t-at)/.4); circle(c,x,420,210,hexc("F3A6B8"),INK,10); [c.new_path() or c.arc(x+dx,420+dy,r,a0,a0+3.6) or outline(c,9,.55) for dx,dy,r,a0 in((-90,-60,70,2.),(50,-90,70,3.4),(-50,70,80,1.),(90,50,66,0.),(0,0,50,2.6))]; glowc(c,x-30,400,210+20*math.sin(t*6),LUCK2,.85*k); T(c,s,x,770,150,WHITE,face="Bebas Neue",bold=False)
    T(c,"≈" if False else "~",960,470,240,LUCK2,a=clamp((t-1.9)/.3))
# ------------------------------------------------------------------------------------------------ c
@shot("c0")
def _(c,t,d): flat(c,t,pic=False); chap(t,d,2,"THE LIST",CORAL); rrect(c,560,140,800,440,18); fillstroke(c,hexc("15161F"),8); c.save(); c.rectangle(580,160,760,400); c.clip(); c.translate(580,160); c.scale(.396,.372); kick(c,t,d); c.restore(); sofa(c,960,790,760); seated(c,"dan24",960,790,.58,pose="phone",mood="flat",look=(.05,.65),t=t)
@shot("c1")
def _(c,t,d): wall(c,hexc("5B4B8A"),hexc("67579A")); floor(c,hexc("A97C52")); person(c,"dan24",1300,1010,.8,mood="flat",look=(-.6,.1),t=t); c.save(); c.translate(600,330); c.rotate(-.05); c.new_path(); [c.line_to(*q) for q in((-150,-150),(-60,-170),(0,-140),(60,-170),(150,-150),(230,-60),(165,-10),(150,-30),(150,220),(-150,220),(-150,-30),(-165,-10),(-230,-60))]; c.close_path(); fillstroke(c,BLUE,9); T(c,"12",0,120,190,WHITE,face="Bebas Neue",bold=False); c.restore(); line(c,600,130,600,190,INK,8)
@shot("c1",1)
def _(c,t,d):
    darkroom(c,t)
    def f(x,y,w,h):
        appbg(c,x,y,w,h); off=(t*150)%116; c.save(); c.rectangle(x,y+h*.13,w,h*.85); c.clip()
        for i in range(9): yy=y+h*.13+i*116-off; rrect(c,x+26,yy,w-52,100,16); fillstroke(c,hexc("17352B"),4); circle(c,x+78,yy+50,30,hexc("5C8C7C")); circle(c,x+78,yy+42,12,hexc("CFE9DD")); c.new_path(); c.arc(x+78,yy+74,20,math.pi,TAU); rgba(c,hexc("CFE9DD")); c.fill(); rrect(c,x+124,yy+26,150+(int(i+(t*150)//116)*53%90),18,6); rgba(c,hexc("9FC7B8")); c.fill(); rrect(c,x+124,yy+58,90,14,5); rgba(c,hexc("36584D")); c.fill(); circle(c,x+w-70,yy+50,20,LUCKD,LUCK2,5)
        c.restore()
    bigphone(c,"dan24",f,t=t)
@shot("c2")
def _(c,t,d): wall(c,hexc("8AB17D"),hexc("94BB87")); floor(c,hexc("6E7480")); kitchen_table(c,960,780,900,150) if False else None; chair_front(c,960,720); seated(c,"dan24",960,720,.68,pose="phone",mood="flat",look=(.05,.6),t=t); kitchen_table(c,960,800,1000,190); rrect(c,560,776,180,24,8); fillstroke(c,WHITE,5); c.new_path(); c.move_to(570,776); c.curve_to(590,700,710,700,730,776); c.close_path(); fillstroke(c,hexc("E9C48A"),6); rrect(c,1240,720,60,80,8); fillstroke(c,hexc("BFE6FF"),6)
@shot("c2",1)
def _(c,t,d):
    wall(c,hexc("BFE0E6"),None,H,False); [line(c,0,i*108,W,i*108,hexc("9CC8D2"),4) for i in range(11)]; [line(c,i*108,0,i*108,H,hexc("9CC8D2"),4) for i in range(19)]
    person(c,"dansh",960,1560,1.15,pose="phone",mood="flat",look=(0,.6),t=t); rnd=random.Random(6)
    [line(c,x,(y+t*1500)%H,x-3,(y+t*1500)%H+60,WHITE,5,.6) for x,y in[(420+rnd.random()*1080,rnd.random()*H) for _ in range(60)]]; rrect(c,1430,0,46,H,0); fillstroke(c,hexc("E8743B"),7); rrect(c,0,0,430,H,0); fillstroke(c,hexc("E8743B"),7); [line(c,60+i*90,0,60+i*90,H,hexc("C65A28"),6) for i in range(5)]; circle(c,960,20,0,WHITE); rrect(c,1476,0,450,H,0); rgba(c,hexc("FFFFFF"),.25); c.fill()
@shot("c2",2)
def _(c,t,d): grad(c,NIGHT,NIGHT2,0,H); wall(c,hexc("23244A"),hexc("282952"),860); floor(c,hexc("2E2A44")); window(c,t,1360,170,340,280,"night"); bed(c,900,780,1000,hexc("3E4A8E"),sleeper="maya24",sleeper_x=1065); rrect(c,170,560,150,60,10); fillstroke(c,INK,5); T(c,"04:00",245,606,48,CORAL,face="Space Mono"); rrect(c,120,620,250,240,8); fillstroke(c,WOOD2,7); ellipse(c,640,712,150,60,WHITE,INK,6); c.save(); c.translate(640,672); c.scale(.42,.42); P.head(c,P.CAST["dan24"],mood="flat",look=(.35,.5),t=t); c.restore(); c.new_path(); c.move_to(400,770); c.curve_to(520,742,580,738,640,742); c.curve_to(740,738,800,748,900,764); c.line_to(900,800); c.line_to(400,800); c.close_path(); rgba(c,hexc("3E4A8E")); c.fill(); K.line(c,[(400,762),(520,746),(640,742),(760,746),(900,762)],7); glowc(c,800,650,230,GLOW,.45); c.save(); c.translate(792,672); c.rotate(.12); rrect(c,-40,-66,80,132,12); fillstroke(c,INK,5); rrect(c,-31,-56,62,112,6); rgba(c,LUCKD); c.fill(); clover(c,0,-24,12); T(c,"BET",0,26,24,LUCK2); c.restore(); rrect(c,772,722,64,54,24); fillstroke(c,SKIN["dan24"],6)
@shot("c2b")
def _(c,t,d): darkroom(c,t,"10352A",960,500,LUCK,.35); bigphone(c,"dan24",lambda x,y,w,h:(appbg(c,x,y,w,h),clover(c,x+w/2,y+h*.36,84),T(c,"GOOD LUCK,",x+w/2,y+h*.60,86,WHITE,face="Bebas Neue",bold=False),T(c,"DAN!",x+w/2,y+h*.71,120,LUCK2,face="Bebas Neue",bold=False)),t=t); confetti(c,t,90)
@shot("c2b",1)
def _(c,t,d): flat(c,t); person(c,"dan24",960,1010,.80,pose="phone",mood="sad",look=(.05,.6),t=t); confetti(c,t,16,9)
def party(c,t):
    wall(c,hexc("6A3F5E"),hexc("744868")); floor(c,hexc("B07A4E")); [(line(c,i*150,60+34*math.sin(i*1.05)**2,(i+1)*150,60+34*math.sin((i+1)*1.05)**2,INK,4),circle(c,i*150+75,84+20*math.sin(i*1.05+.5)**2,13,hexc("FFE9A8")),glowc(c,i*150+75,90,80,hexc("FFD98A"),.4*(.8+.2*math.sin(t*4+i)))) for i in range(13)]
@shot("c3")
def _(c,t,d): party(c,t); person(c,"suitdan",620,1010,.80,pose="phone",mood="flat",look=(.05,.6),t=t); person(c,"sams",1240,1010,.80,mood="worried",look=(-.7,0),t=t,talk=t<d*.85)
@shot("c4")
def _(c,t,d): party(c,t); person(c,"suitdan",960,1420,1.10,pose="phone",mood="worried",look=(0,.6),t=t,talk=t<d*.8)
@shot("c5")
def _(c,t,d): party(c,t); [person(c,k,x,890,.56,mood="grin",look=(q,0),t=t) for k,x,q in(("guest1",240,.6),("guest2",500,.6),("maya24",1420,-.6),("dad",1690,-.6))]; k=6*math.sin(t*2); hug(c,"bride","sams",870+k,1060+k,1010,.72,t=t)
@shot("c5",1)
def _(c,t,d): party(c,t); chair_front(c,1240,800); person(c,"suitdan",860,1010,.82,pose="phone",mood="oh",look=(.05,.6),t=t); None
@shot("c6")
def _(c,t,d): kick(c,t,d,s=1.5,x=820,y=780,hit=.42)
@shot("c6b")
def _(c,t,d): party(c,t); person(c,"sams",960,1420,1.08,mood="sad",look=(-.3,.05),t=t,talk=t<d*.85)
@shot("c6c")
def _(c,t,d): party(c,t); person(c,"sams",560,1010,.80,mood="sad",look=(.6,0),t=t); person(c,"suitdan",1330,1010,.80,pose="phone",mood="smile",look=(-.4,.3),t=t); k=pop(t,.5,.35); c.save(); c.translate(1560,190); c.scale(k,k); circle(c,-110,140,16,WHITE,INK,5); circle(c,-70,96,24,WHITE,INK,6); ellipse(c,40,0,190,100,WHITE,INK,7); line(c,40,50,40,10,LUCK2,10); K.line(c,[(0,-50),(0,10),(80,10),(80,-50)],10,hexc("E0A81E")); c.restore()
@shot("c7")
def _(c,t,d):
    grad(c,hexc("7A5A48"),hexc("4E3A30"),0,H)
    def f(cc,w,h):
        grad(cc,hexc("FFD9A0"),hexc("C97A5A"),0,h); s=h/1330
        for i,(k,m,l,p_) in enumerate((("guest1","grin",(0,0),"stand"),("sams","grin",(0,0),"stand"),("bride","grin",(0,0),"stand"),("maya24","smile",(0,0),"stand"),("suitdan","flat",(0,.7),"phone"))): P.person(cc,k,w*(i+.75)/5.5,h*1.06,s,pose=p_,mood=m,look=l,t=0)
    z=1+.08*t/d; c.save(); c.translate(960,520); c.scale(z,z); c.translate(-960,-520); photo(c,960,500,1360,700,-.03,f); c.restore()
@shot("c8")
def _(c,t,d): darkroom(c,t,"22304E"); bigphone(c,"dan26",lambda x,y,w,h: phone_list(c,t,x,y,w,h),t=t)
def phone_list(c,t,x,y,w,h):
    rrect(c,x-18,y-18,w+36,h+36,56); fillstroke(c,hexc("111318"),8); rrect(c,x,y,w,h,42); rgba(c,WHITE); c.fill(); T(c,"Sam",x+w/2,y+96,56,INK)
    for i,(a,b) in enumerate((("Nov","12 calls"),("Dec","7 calls"),("Jan","4 calls"),("Feb","1 call"),("Mar","0"),("Apr","0"),("May","0"),("Jun","0"))):
        if t>.1+i*.24: yy=y+180+i*86; T(c,a,x+40,yy,42,GREY,"left",bold=False); T(c,b,x+w-40,yy,42,CORAL if b=="0" else INK,"right"); line(c,x+30,yy+26,x+w-30,yy+26,hexc("DDE3F0"),3)
# ------------------------------------------------------------------------------------------------ d
def office(c,t):
    wall(c,hexc("24305A"),hexc("2A3868")); floor(c,hexc("3A3F55")); [ (rrect(c,120+i*420,150,300,190,10),fillstroke(c,hexc("15161F"),7),[line(c,140+i*420+j*32,320-abs(math.sin(i+j*.8+t*.6))*130,140+i*420+j*32,320,(LUCK,LUCK2,CORAL)[(i+j)%3],18) for j in range(9)]) for i in range(4)]
@shot("d0")
def _(c,t,d): darkroom(c,t); chap(t,d,3,"THE VIP",LUCK2); bigphone(c,"dan26",lambda x,y,w,h: phone_screen(c,t,x,y,w,h,[("k","Dan, my man!",.5),("k","It's Kyle. From LuckyLine.",1.4)],"Kyle · VIP"),t=t)
@shot("d1")
def _(c,t,d): office(c,t); person(c,"kyle",960,1130,.95,pose="hand_up_small",mood="grin",look=(0,.02),t=t,talk=t<d*.9)
@shot("d2")
def _(c,t,d): darkroom(c,t,"3A2A10",960,520,LUCK2,.45); person(c,"dan26",960,1420,1.08,mood="smile",look=(0,-.05),t=t); k=pop(t,.5,.4); c.save(); c.translate(960,-0+80); c.scale(k,k); K.line(c,[(-110,40),(-130,-40),(-60,0),(0,-64),(60,0),(130,-40),(110,40)],10,INK) if False else None; c.restore(); T(c,"VIP",420,560,240*k,LUCK2,face="Bebas Neue",bold=False); T(c,"VIP",1500,560,240*k,LUCK2,face="Bebas Neue",bold=False)
@shot("d3")
def _(c,t,d): darkroom(c,t); bigphone(c,"dan26",lambda x,y,w,h: phone_screen(c,t,x,y,w,h,[("k","Happy birthday, champ!",.1),("me","Ha, thanks man",1.1),("k","How's your dad's back?",1.9)],"Kyle · VIP"),t=t)
@shot("d3",1)
def _(c,t,d): flat(c,t,"day"); person(c,"dan26",960,1010,.80,pose="hold",mood="grin",look=(0,.4),t=t); c.new_path(); [c.line_to(960+q,1010-665*.8+r) for q,r in((-60,-14),(-112,30),(-92,58),(-70,40),(-70,190),(70,190),(70,40),(92,58),(112,30),(60,-14))]; c.close_path(); fillstroke(c,LUCK,8); line(c,960,470,960,668,INK,5); clover(c,1000,560,20); fists(c,"dan26",960,1010,.80)
@shot("d4")
def _(c,t,d): office(c,t); person(c,"kyle",960,1420,1.1,mood="smile",look=(-.2,.0),t=t)
@shot("d4",1)
def _(c,t,d):
    grad(c,hexc("1B1A33"),hexc("0E1030"),0,H); [ (rrect(c,300+i*230,860-(i+1)*90,232,(i+1)*90,0),fillstroke(c,mix(LUCK2,INK,.12*(i%2)),7)) for i in range(6)]; T(c,"VIP",1565,290,130,WHITE,face="Bebas Neue",bold=False); u=ease_in_out(clamp(t/d))*4.9; i=int(u); person(c,"dan26",420+i*230,860-(i+1)*90,.30,mood="flat",look=(.4,-.3),t=t); T(c,"-$",420+i*230,860-(i+1)*90-380,80,LOSE); c.rectangle(0,860,W,220); rgba(c,hexc("0B0C22")); c.fill()
@shot("d4b")
def _(c,t,d):
    office(c,t); rrect(c,420,190,1080,560,20); fillstroke(c,hexc("15161F"),9); rrect(c,446,216,1028,508,8); rgba(c,WHITE); c.fill(); T(c,"DAN",500,330,90,INK,"left"); T(c,"26 · VIP",500,400,50,GREY,"left",bold=False); T(c,"LIFETIME LOSS",500,520,52,GREY,"left"); v=dcount(3200,7480,t,d,.2,.9); T(c,money(v),500,670,170,LOSE,"left",face="Bebas Neue",bold=False); K.line(c,[(980,650),(1060,600),(1140,610),(1220,500),(1300,470),(1420,300)],14,LOSE); rrect(c,900,750,120,120,0); fillstroke(c,hexc("2A2E3A"),7); rrect(c,0,870,W,210,0); fillstroke(c,hexc("5A4A6E"),8)
@shot("d4b",1)
def _(c,t,d): office(c,t); k=clamp(t/d); person(c,"kyle",960,1130+290*k,.95+.17*k,pose="hand_up_small" if k>.4 else "stand",mood="grin" if k>.35 else "smile",look=(0,0),t=t)
@shot("d5")
def _(c,t,d):
    wall(c,hexc("E9DCC6"),hexc("E2D3BA")); floor(c,hexc("A97C52")); rrect(c,560,130,800,620,14); fillstroke(c,WHITE,8); rrect(c,560,130,800,110,14); fillstroke(c,CORAL,8); T(c,"MAY",960,212,80,WHITE,face="Bebas Neue",bold=False)
    for i in range(15):
        x,y=630+(i%5)*165,330+(i//5)*150; T(c,str(i+3),x,y,52,GREY if i>8 else INK); 
        if i<9 and t>.2+i*.3: tick(c,x+20,y+20,60,LUCK)
@shot("d5",1)
def _(c,t,d): flat(c,t,"dawn"); sofa(c,960,700); seated(c,"dan26",960,700,.62,mood="flat",look=(-.6,.4),t=t); rrect(c,360,740,300,30,8); fillstroke(c,WOOD,7); [ (rrect(c,380+i*230,770,26,90,4),fillstroke(c,WOOD2,6)) for i in(0,1)]; rrect(c,450,724,120,18,6); fillstroke(c,INK,4)
@shot("d6")
def _(c,t,d): grad(c,NIGHT,NIGHT2,0,560); table(c,560,hexc("6B4A34")); on=clamp((t-.7)/.25); glowc(c,960,760,700,LUCK,.55*on*(.85+.15*math.sin(t*6))); c.save(); c.translate(960,800); c.scale(1,.55); c.rotate(-.12+.012*math.sin(t*60)*on*(t<1.6)); rrect(c,-190,-350,380,700,44); fillstroke(c,hexc("111318"),9); rrect(c,-168,-328,336,656,30); rgba(c,mix(hexc("0A0B10"),LUCKD,on)); c.fill(); on>.5 and (clover(c,0,-90,70),T(c,"1 new message",0,150,46,WHITE)); c.restore()
@shot("d7")
def _(c,t,d):
    darkroom(c,t,"10352A",960,520,LUCK2,.35)
    def f(x,y,w,h): appbg(c,x,y,w,h); T(c,"WE MISS YOU!",x+w/2,y+h*.25,82,WHITE,face="Bebas Neue",bold=False); k=pop(t,.8,.4); T(c,"$200",x+w/2,y+h*.47,190*k,LUCK2,face="Bebas Neue",bold=False); T(c,"FREE PLAY",x+w/2,y+h*.55,60,WHITE); rem=3*3600+59*60+59-int(t*1); T(c,f"expires 0{rem//3600}:{rem//60%60:02d}:{rem%60:02d}",x+w/2,y+h*.65,40,LOSE,face="Space Mono"); rrect(c,x+w*.12,y+h*.74,w*.76,104,52); fillstroke(c,LUCK,6); T(c,"CLAIM",x+w/2,y+h*.74+72,60)
    bigphone(c,"dan26",f,t=t)
@shot("d7",1)
def _(c,t,d): office(c,t); person(c,"kyle",960,1090,.90,pose="call",mood="grin",look=(.3,0),t=t,talk=True)
@shot("d8")
def _(c,t,d): darkroom(c,t,"14121E",960,900,LUCK,.35); person(c,"dan26",960,1400,1.08,pose="phone",mood="worried",look=(0,.6),t=t)
@shot("d9")
def _(c,t,d): grad(c,LUCKD,INK,0,H); rrect(c,510,300,900,250,125); fillstroke(c,LUCK,12); T(c,"CLAIM",960,476,170,WHITE,face="Bebas Neue",bold=False); u=ease_in_out(clamp(t/d)); finger(c,1110+18*math.sin(t*5),690-90*u+12*math.sin(t*11),1.0,"dan26")
@shot("d10")
def _(c,t,d): darkroom(c,t,"10352A",960,520,LUCK2,.3); bigphone(c,"dan26",lambda x,y,w,h: (phone_screen(c,t,x,y,w,h,[("me","ok I'm back",0)],"Kyle · VIP"),thumb(c,x+w*.40,y+h*.52,pop(t,.35,.4)*1.5)),t=t)
def thumb(c,x,y,s):
    if s<.02: return
    c.save(); c.translate(x,y); c.scale(s,s); sk=LUCK2; rrect(c,-24,-104,50,120,24); fillstroke(c,sk,8); rrect(c,-46,-34,136,120,30); fillstroke(c,sk,8); [line(c,34,-4+i*28,86,-4+i*28,INK,5) for i in range(3)]; rrect(c,-96,-26,52,120,8); fillstroke(c,BLUE,8); c.restore()
# second drawings for the longer lines
@shot("d1",1)
def _(c,t,d): darkroom(c,t); bigphone(c,"dan26",lambda x,y,w,h:(rrect(c,x-18,y-18,w+36,h+36,56),fillstroke(c,hexc("111318"),8),rrect(c,x,y,w,h,42),rgba(c,hexc("131A33")),c.fill(),circle(c,x+w/2,y+h*.26,92,hexc("2A3868"),LUCK2,8),K.line(c,[(x+w/2-44,y+h*.29),(x+w/2-54,y+h*.225),(x+w/2-22,y+h*.25),(x+w/2,y+h*.215),(x+w/2+22,y+h*.25),(x+w/2+54,y+h*.225),(x+w/2+44,y+h*.29),(x+w/2-44,y+h*.29)],8,LUCK2),T(c,"VIP HOST",x+w/2,y+h*.45,92,WHITE,face="Bebas Neue",bold=False),T(c,"Kyle",x+w/2,y+h*.52,54,LUCK2),[ (rrect(c,x+w*.14,y+h*(.60+i*.11),w*.72,78,39),fillstroke(c,hexc("24305A"),5),T(c,q,x+w/2,y+h*(.60+i*.11)+54,42)) for i,q in enumerate(("day","night","always")) if t>.2+i*.4]),t=t)
# ------------------------------------------------------------------------------------------------ e
@shot("e0")
def _(c,t,d): counter(c,t,"night",620,fill=.7); chap(t,d,4,"THE JAR",hexc("6FB7D6")); person(c,"dan26",1130,1010,.80,mood="worried",look=(-.7,.1),t=t)
@shot("e0",1)
def _(c,t,d): table(c,0); c.save(); c.translate(860,500); c.rotate(-.04); c.rectangle(-420,-300,840,600); fillstroke(c,hexc("FFF6D8"),9); [line(c,-380,-160+i*100,380,-160+i*100,hexc("CFE0EE"),4) for i in range(4)]; s1,s2="$300","Back by Friday"; n=int(clamp((t-.1)/1.3)*len(s1+s2)); T(c,s1[:n],-360,-70,170,INK,"left"); T(c,s2[:max(0,n-len(s1))],-360,110,100,BLUE,"left"); c.restore(); u=clamp((t-.1)/1.3); px,py=560+640*u if u<1 else 1240,640; finger(c,px+80,py+20,.85,"dan26"); line(c,px-10,py-20,px+130,py+130,hexc("E0A81E"),20)
@shot("e1")
def _(c,t,d): grad(c,hexc("1E2140"),hexc("34386A"),0,820); table(c,820); jar(c,860,880,1.5,.42,t=t); u=ease_in_out(clamp(t/d)); rrect(c,860+250*u,150-0*u,70,0,0) if False else None; c.save(); c.translate(1000+420*u,250-60*math.sin(math.pi*u)+120*u); c.rotate(.25); [ (c.rectangle(-120,-55-i*9,240,110),fillstroke(c,hexc("8FCB8B"),6)) for i in range(3)]; circle(c,0,-18,28,hexc("CDEBC8"),INK,4); c.restore(); finger(c,1080+420*u,300-60*math.sin(math.pi*u)+120*u,1.0,"dan26")
@shot("e2")
def _(c,t,d): grad(c,hexc("CDEBC8"),hexc("F2F7D8"),0,800); table(c); jar(c,960,870,1.7,0,paper=True,front=None,t=t)
@shot("e2",1)
def _(c,t,d): grad(c,hexc("CDEBC8"),hexc("F2F7D8"),0,800); table(c); u=ease_in_out(clamp(t/(d*.6))); jar(c,960,870,1.7,0,paper=True,front=None); x=1400-440*u; drawing(c,x,547,400,.14*(1-u)); [ (rrect(c,x+150,470+k*56,90,48,22),fillstroke(c,SKIN["dan26"],7)) for k in range(4)] if u<.98 else None; u<.98 and (rrect(c,x+220,450,900,250,60),fillstroke(c,hx(P.CAST["dan26"]["shirt"]),8))
@shot("e3")
def _(c,t,d): street(c,t,"grey"); person(c,"guest2",560,1010,.76,mood="smile",look=(.6,0),t=t); person(c,"dan26",1300,1010,.76,pose="hold",mood="sad",look=(-.6,.1),t=t); guitar(c,1300,590,.95); fists(c,"dan26",1300,1010,.76)
def guitar(c,x,y,s): c.save(); c.translate(x,y); c.rotate(-1.05); c.scale(s,s); rrect(c,-14,-360,28,300,4); fillstroke(c,WOOD2,6); rrect(c,-22,-420,44,72,8); fillstroke(c,INK,5); circle(c,0,-30,74,hexc("D98A3D"),INK,8); circle(c,0,80,104,hexc("D98A3D"),INK,8); circle(c,0,20,60,hexc("D98A3D")); circle(c,0,24,30,INK); [line(c,q,-350,q,110,WHITE,2) for q in(-6,0,6)]; rrect(c,-34,110,68,16,4); fillstroke(c,INK,4); c.restore()
@shot("e3",1)
def _(c,t,d): kitchen(c,t,window_sky="grey"); person(c,"maya26",640,1010,.80,mood="worried",look=(.7,0),t=t); person(c,"dan26",1280,1010,.80,mood="flat",look=(.6,.3),t=t,talk=t<d*.8)
@shot("e3b")
def _(c,t,d): darkroom(c,t,"22304E"); k=clamp(t/(d*.8)); bigphone(c,"dan26",lambda x,y,w,h:(rrect(c,x-18,y-18,w+36,h+36,56),fillstroke(c,hexc("111318"),8),rrect(c,x,y,w,h,42),rgba(c,WHITE),c.fill(),T(c,"QuickCash loan",x+w/2,y+110,48,INK),circle(c,x+w/2,y+h*.45,130,WHITE,hexc("DDE3F0"),26),c.new_path(),c.arc(x+w/2,y+h*.45,130,-math.pi/2,-math.pi/2+TAU*k),outline(c,26,1.,BLUE),T(c,f"{min(4,int(k*4.99))} min",x+w/2,y+h*.45+22,64,INK),T(c,"APPROVED" if k>=1 else "checking…",x+w/2,y+h*.75,60,LUCK if k>=1 else GREY)),t=t)
@shot("e3b",1)
def _(c,t,d): grad(c,hexc("22304E"),hexc("14121E"),0,H); a=t*.9; [ (c.save(),c.translate(960+math.cos(a+q)*330,520+math.sin(a+q)*230),rrect(c,-170,-90,340,180,18),fillstroke(c,col,8),T(c,s,0,26,78,WHITE,face="Bebas Neue",bold=False),c.restore()) for q,s,col in((0,"LOAN 2",BLUE),(math.pi,"LOAN 1",CORAL))]; c.new_path(); c.arc(960,520,150,a+.5,a+2.5); outline(c,16,1.,WHITE); c.new_path(); c.arc(960,520,150,a+.5+math.pi,a+2.5+math.pi); outline(c,16,1.,WHITE)
@shot("e4")
def _(c,t,d): kitchen(c,t,window_sky="dawn"); person(c,"maya26",960,1160,.95,mood="worried",look=(.5,0),t=t,talk=t<d*.85)
@shot("e5")
def _(c,t,d): kitchen(c,t,window_sky="dawn"); person(c,"dan26",1000,1160,.95,mood="smile",look=(-.5,.25),t=t,talk=t<d*.8)
@shot("e6")
def _(c,t,d): darkroom(c,t,"2A1220",960,520,LOSE,.3); bigphone(c,"dan26",lambda x,y,w,h: balance(c,x,y,w,h,"-"+money(dcount(9200,11000,t,d,.2,.7)),LOSE,"ALL TIME","DEPOSIT"),t=t)
@shot("e6",1)
def _(c,t,d): wall(c,hexc("3A3F6A"),hexc("424878")); floor(c,hexc("8E6E4E")); circle(c,960,380,250,WHITE,INK,14); [line(c,960+math.sin(i*TAU/12)*215,380-math.cos(i*TAU/12)*215,960+math.sin(i*TAU/12)*235,380-math.cos(i*TAU/12)*235,INK,9) for i in range(12)]; m=20*TAU/60+t*.1; line(c,960,380,960+math.sin(m)*185,380-math.cos(m)*185,INK,14); line(c,960,380,960+math.sin(5.6)*125,380-math.cos(5.6)*125,INK,20); line(c,960,380,960+math.sin(t*TAU/3)*195,380-math.cos(t*TAU/3)*195,CORAL,6); circle(c,960,380,16,INK); T(c,"game in 40 min",960,780,96,LUCK2)
@shot("e6b")
def _(c,t,d): grad(c,hexc("0B0C22"),hexc("1B1A33"),0,H); off=(t*90)%80; [ (c.rectangle(560,-80+i*80+off,800,18),rgba(c,hexc("6E6A8E")),c.fill()) for i in range(16)]; rrect(c,500,-20,60,1120,0); fillstroke(c,hexc("3A3766"),7); rrect(c,1360,-20,60,1120,0); fillstroke(c,hexc("3A3766"),7); T(c,"START",960,120,100,LUCK2,face="Bebas Neue",bold=False); person(c,"dan26",960,990,.62,pose="stand_walk",mood="worried",look=(0,-.7),t=t*1.3)
@shot("e6b",1)
def _(c,t,d): grad(c,hexc("0B0C22"),hexc("1B1A33"),0,H); T(c,"START",330,560,120,LUCK2,face="Bebas Neue",bold=False); line(c,200,620,1760,620,WHITE,10); line(c,330,585,330,655,LUCK2,14); u=ease_in_out(clamp(t/d)); x=1180+430*u; circle(c,x,620,34,LOSE,INK,8); [T(c,"-$",x-10+i*4,540-i*0,70,LOSE) for i in range(1)]; [K.line(c,[(700+i*150,600),(660+i*150,620),(700+i*150,640)],8,LUCK2,.35+.4*((t*2+i*.3)%1)) for i in range(4) if 700+i*150<x-60]; T(c,"DAN",x,720,64,WHITE)
@shot("e7")
def _(c,t,d): flat(c,t,"day"); sofa(c,960,700); seated(c,"dan26",960,700,.62,mood="sad",look=(.6,.5),t=t); rrect(c,1280,740,320,30,8); fillstroke(c,WOOD,7); [ (rrect(c,1300+i*250,770,26,90,4),fillstroke(c,WOOD2,6)) for i in(0,1)]; b=4*math.sin(t*70); rrect(c,1370+b,716,140,24,6); fillstroke(c,INK,4); glowc(c,1440,700,130,LUCK2,.5); [ (c.new_path(),c.arc(1440,700,50+k*34+(t*40)%34,-2.4,-.7),outline(c,6,.7,WHITE)) for k in(0,1)]; T(c,"DAD",1440,560,64,WHITE)
@shot("e8")
def _(c,t,d): kitchen(c,t,window_sky="day"); person(c,"dad",960,1090,.92,pose="call",mood="smile",look=(-.2,.05),t=t,talk=t<d*.85)
@shot("e8",1)
def _(c,t,d): darkroom(c,t,"22304E"); bigphone(c,"dan26",lambda x,y,w,h:(rrect(c,x-18,y-18,w+36,h+36,56),fillstroke(c,hexc("111318"),8),rrect(c,x,y,w,h,42),rgba(c,WHITE),c.fill(),T(c,"Voicemail",x+w/2,y+100,46,GREY),T(c,"Dad",x+w/2,y+h*.30,110,INK),[ (rrect(c,x+46+i*25,y+h*.50-(14+58*abs(math.sin(i*1.7+t*5)))/2,13,14+58*abs(math.sin(i*1.7+t*5)),6),rgba(c,BLUE),c.fill()) for i in range(15)],T(c,"not played",x+w/2,y+h*.66,44,CORAL)),t=t)
@shot("e9")
def _(c,t,d):
    grad(c,hexc("22304E"),hexc("14121E"),0,H)
    for i in range(5): k=pop(t,.05+i*.22,.3); c.save(); c.translate(320+i*320,520); c.scale(k,k); rrect(c,-140,-170,280,340,20); fillstroke(c,WHITE,8); rrect(c,-140,-170,280,90,20); fillstroke(c,CORAL,8); T(c,"SUN",0,-104,62,WHITE,face="Bebas Neue",bold=False); football(c,0,50,1.2,-.4+.05*math.sin(t*3+i)); c.restore()
# ------------------------------------------------------------------------------------------------ f
@shot("f0")
def _(c,t,d): kitchen(c,t,window_sky="night"); chap(t,d,5,"SEVEN OUT OF SEVEN",LUCK); person(c,"dan26",1240,1010,.78,pose="phone",mood="oh",look=(.05,.55),t=t); None
@shot("f1")
def _(c,t,d): darkroom(c,t); bigphone(c,"dan26",lambda x,y,w,h: legs(c,t,x,y,w,h,["w"]*6+["?"],.1,d/7.4,"$250","$41,000"),t=t)
@shot("f1",1)
def _(c,t,d): darkroom(c,t,"14121E",960,900,LUCK,.45); person(c,"dan26",960,1440,1.12,pose="phone",mood="oh",look=(0,.6),t=t); [T(c,str(i+1),300+i*0 if i<0 else (330 if i%2==0 else 1590),300+(i//2)*270,180,LUCK if t>i*d/6.5 else hexc("2A3A34"),face="Bebas Neue",bold=False) for i in range(6)]
@shot("f2")
def _(c,t,d): stadium(c,t); posts(c,960,420,.62); u=1; football(c,960,930,1.5,-1.57); person(c,"guest2",420,1010,.01) if False else None; T(c,"51",330,980,170,WHITE,face="Bebas Neue",bold=False); T(c,"51",1590,980,170,WHITE,face="Bebas Neue",bold=False)
@shot("f2",1)
def _(c,t,d): stadium(c,t); z=1+.1*t/d; c.save(); c.translate(960,540); c.scale(z,z); c.translate(-960,-540); K.line(c,[(960,-40),(960,900)],150,INK); K.line(c,[(960,-40),(960,900)],124,hexc("FFD23F")); [line(c,922,y_,998,y_+16,hexc("8A6D1E"),7) for y_ in(300,322,340)]; c.restore()
@shot("f3")
def _(c,t,d): grad(c,hexc("0E1030"),hexc("2B2A5E"),0,H); stars(c,t,70,3,H); k=clamp(t/d); football(c,960+60*math.sin(k*3),980-760*ease_out(k),2.4-1.1*k,t*8)
@shot("f4")
def _(c,t,d): kick(c,t+d*.45,d*1.3,True,s=1.25,x=960,y=700,hit=.62)
@shot("f5")
def _(c,t,d): grad(c,hexc("0F3A2A"),hexc("0C1F1A"),0,H); glowc(c,960,520,900,LUCK2,.35); v=dcount(0,41000,t,d,0,.55); T(c,money(v),960,640,440,LUCK2,face="Bebas Neue",bold=False); confetti(c,t,120)
@shot("f6")
def _(c,t,d): kitchen(c,t,window_sky="night"); kneel(c,1010,985,.86,t)
def kneel(c,x,y,s,t):
    P_=P.CAST["dan26"]; Hh=P_["h"]; c.save(); c.rectangle(0,0,W,y); c.clip(); person(c,"dan26",x,y+Hh*.27*s,s,mood="grin",look=(0,-.5),t=t); c.restore(); [ (rrect(c,x+q*62*s-58*s,y-60*s,116*s,82*s,36*s),fillstroke(c,hx(P_["pants"]),8)) for q in(-1,1)]; ellipse(c,x,y+24*s,210*s,16*s,INK,a=.25)
@shot("f6",1)
def _(c,t,d): grad(c,hexc("0F3A2A"),hexc("0C1F1A"),0,H); glowc(c,960,520,800,LUCK2,.3); j=10*math.sin(t*22); person(c,"dan26",960,1450+j,1.14,mood="grin",look=(0,-.2),t=t); [ellipse(c,960+q*58,330+j+((t*170+q*60)%200),10,16,hexc("9FD8FF"),INK,4) for q in(-1,1)]
@shot("f7")
def _(c,t,d):
    grad(c,hexc("F2D9A8"),hexc("FFF3DC"),0,H); 
    if t>.15: jar(c,430,740,1.1*pop(t,.15,.4),.95)
    if t>d*.38: car_back(c,960,760,.75*pop(t,d*.38,.4),packed=False)
    if t>d*.60: k=pop(t,d*.60,.4); c.save(); c.translate(1500,740); c.scale(k,k); rrect(c,-120,-460,240,460,10); fillstroke(c,DOOR,10); circle(c,84,-220,15,LUCK2,INK,6); rrect(c,-80,-410,160,130,8); fillstroke(c,hexc("9FD8FF"),7); c.restore()
    line(c,120,760,1800,760,INK,8)
@shot("f7",1)
def _(c,t,d): grad(c,hexc("8FD3FF"),hexc("E8F7FF"),0,H); rrect(c,300,60,1320,1100,10); fillstroke(c,hexc("F7EBD0"),10); rrect(c,760,250,400,840,10); fillstroke(c,DOOR,12); rrect(c,830,330,260,210,10); fillstroke(c,hexc("FFE9A8"),9); line(c,960,330,960,540,INK,7); circle(c,1100,700,24,LUCK2,INK,8); T(c,"24",960,650,90,WHITE,face="Bebas Neue",bold=False); rrect(c,700,1050,520,60,8); fillstroke(c,hexc("C9A27A"),9)
@shot("f7b")
def _(c,t,d): grad(c,hexc("8FD3FF"),hexc("E8F7FF"),0,860); c.rectangle(0,860,W,220); rgba(c,hexc("6BAF6E")); c.fill(); house_front(c,960,880,1050,620,hexc("F7EBD0")); rrect(c,860,560,200,320,8); fillstroke(c,hexc("DADFE6"),8); c.save(); rrect(c,864,564,192,312,6); c.clip(); c.rectangle(860,560,200,320*clamp(t/(d*.9))); rgba(c,DOOR); c.fill(); c.restore(); circle(c,1034,730,12,LUCK2,INK,5); person(c,"dan26",1290,960,.50,pose="hand_up_small",mood="smile",look=(-.6,0),t=t); line(c,1290+105,960-355-20,1290+75,960-440,WOOD2,12)
@shot("f7b",1)
def _(c,t,d): grad(c,hexc("FFE3A8"),hexc("FFF3DC"),0,H); 
@shot("f7b",2)
def _(c,t,d): lake(c,t,520,.2,("8FD3FF","FFF1D6")); pier(c); person(c,"dadc",760,1010,.72,mood="smile",look=(.6,0),t=t); person(c,"danc",1180,1010,.72,pose="hand_up_small",mood="grin",look=(-.6,0),t=t,talk=True)
def _f7b1(c,t,d): street(c,t,"day"); hug(c,"dan26","sam30",840,1080,1010,.80,t=t)
SHOTS[("f7b",1)]=_f7b1
@shot("f8")
def _(c,t,d): darkroom(c,t,"10352A",960,520,LUCK,.35); bigphone(c,"dan26",lambda x,y,w,h: balance(c,x,y,w,h,"$41,000",WHITE,"BALANCE","WITHDRAW"),t=t); finger(c,1010+10*math.sin(t*3),760+14*math.sin(t*2),.8,"dan26")
@shot("f9")
def _(c,t,d): darkroom(c,t); bigphone(c,"dan26",lambda x,y,w,h:(appbg(c,x,y,w,h),circle(c,x+w/2,y+h*.40,100,LUCKD,LUCK2,12),line(c,x+w/2,y+h*.40,x+w/2+60*math.cos(t*2),y+h*.40+60*math.sin(t*2),LUCK2,12),T(c,"Withdrawal",x+w/2,y+h*.62,56),T(c,"2-5 business days",x+w/2,y+h*.70,42,hexc("9FC7B8"),bold=False)),t=t)
@shot("f9",1)
def _(c,t,d):
    darkroom(c,t,"3A2A10",960,520,CORAL,.35); s=9*60-int(t*1.5)
    bigphone(c,"dan26",lambda x,y,w,h:(appbg(c,x,y,w,h),T(c,"NEXT GAME",x+w/2,y+h*.32,76,WHITE,face="Bebas Neue",bold=False),T(c,f"{s//60:02d}:{s%60:02d}",x+w/2,y+h*.50,124,LUCK2,face="Space Mono"),rrect(c,x+w*.12,y+h*.64,w*.76,110,55),fillstroke(c,mix(LUCK,WHITE,.18+.18*math.sin(t*6)),6),T(c,"BET $41,000",x+w/2,y+h*.64+74,50)),t=t)
@shot("f10")
def _(c,t,d): darkroom(c,t,"1B1A33",960,900,LUCK,.4); person(c,"dan26",960,1430,1.12,pose="phone",mood="worried",look=(0,.35),t=t,talk=t<d*.85)
@shot("f10",1)
def _(c,t,d): grad(c,LUCKD,INK,0,H); [ (rrect(c,500,y,920,230,115),fillstroke(c,col,12),T(c,q,960,y+160,z,WHITE,face="Bebas Neue",bold=False)) for y,col,q,z in((170,hexc("22483A"),"WITHDRAW",140),(560,mix(LUCK,WHITE,.12+.12*math.sin(t*6)),"ONE MORE",170))]; u=ease_in_out(clamp(t/(d*.75))); finger(c,1130,400+350*u,1.0,"dan26")
# ------------------------------------------------------------------------------------------------ g
def slide(c,t,d,v0,v1,key="dan26",clock="00:00",bgc="2A1220"): darkroom(c,t,bgc,960,520,LOSE,.3); bigphone(c,key,lambda x,y,w,h:(balance(c,x,y,w,h,money(dcount(v0,v1,t,d,.1,.75)),WHITE,"BALANCE","BET"),T(c,clock,x+w/2,y+h*.80,60,hexc("9FC7B8"),face="Space Mono")),t=t)
@shot("g0")
def _(c,t,d): slide(c,t,d,41000,30000,clock="00:00"); chap(t,d,6,"ONE NIGHT",LOSE)
@shot("g1")
def _(c,t,d): kitchen(c,t,window_sky="night"); chair_front(c,1000,700); seated(c,"dan26",1000,700,.66,pose="phone",mood="flat",look=(.05,.6),t=t); kitchen_table(c,1000,810,760,180); tv_glow(c,t,1030,560,260,.35); date_card(c,t,"02:00 · $12,000")
@shot("g1",1)
def _(c,t,d): grad(c,LUCKD,INK,0,H); q=t*3.2; p=abs(math.sin(q*math.pi/2)); rrect(c,560-0,300,800,260,130); fillstroke(c,mix(LUCK,INK,.3*p),12); T(c,"BET",960,490,210,WHITE,face="Bebas Neue",bold=False); [ (c.new_path(),c.arc(960,430,60+((q*.5+k/3)%1)*420,0,TAU),outline(c,6,.4*(1-((q*.5+k/3)%1)),LUCK2)) for k in range(3)]; finger(c,1010,520+70*(1-p),1.05,"dan26",p)
@shot("g1b")
def _(c,t,d): darkroom(c,t,"10352A",960,520,LUCK,.3); bigphone(c,"dan26",lambda x,y,w,h: legs(c,t,x,y,w,h,["l","l","w","l","l","l"],0,.22),t=t)
@shot("g1b",1)
def _(c,t,d): grad(c,hexc("0F3A2A"),LUCKD,0,H); clover(c,960,300,120); T(c,"GOOD LUCK, DAN!",960,740,240,WHITE,face="Bebas Neue",bold=False); confetti(c,t,110,3)
@shot("g2")
def _(c,t,d):
    grad(c,hexc("2F7E9E"),hexc("23607A"),0,H); c.rectangle(0,520,W,560); rgba(c,hexc("C8693E")); c.fill(); line(c,0,520,W,520,WHITE,8); line(c,960,520,960,H,WHITE,8); [line(c,x,420,x,620,hexc("E8ECF2"),3,.6) for x in range(0,W,34)]; [line(c,0,y,W,y,hexc("E8ECF2"),3,.6) for y in range(440,620,30)]; line(c,0,420,W,420,WHITE,16); u=clamp(t/(d*.7)); x,y=(200+980*u,760-300*math.sin(u*2.0)) if u<1 else (1180-120*(t-d*.7),487+(t-d*.7)**2*600); circle(c,x,min(y,930),26,hexc("D7F25A"),INK,6); date_card(c,t,"04:50 AM")
@shot("g2",1)
def _(c,t,d): grad(c,hexc("0B1226"),hexc("14213D"),0,H); glowc(c,960,540,640,SKYB,.25); circle(c,960,540,390,hexc("2F6E9E"),INK,12); c.save(); c.new_path(); c.arc(960,540,384,0,TAU); c.clip(); [ellipse(c,960+((k*340+t*90)%1300)-650,540+dy,rx,ry,hexc("6BAF6E"),INK,5) for k,dy,rx,ry in((0,-150,170,90),(1,90,130,120),(2,-40,190,70),(3,190,150,60))]; c.restore(); T(c,"?",960,650,330,WHITE)
@shot("g3")
def _(c,t,d): c.rectangle(0,0,W,H); rgba(c,hexc("0A0A10")); c.fill(); glowc(c,960,540,700,LOSE,.18); T(c,"$0",960,700,520,WHITE,face="Bebas Neue",bold=False)
@shot("g3b")
def _(c,t,d): darkroom(c,t,"14121E",960,520,GLOW,.25); a=t*5; bigphone(c,"dan26",lambda x,y,w,h:(balance(c,x,y,w,h,"$0",WHITE,"BALANCE",None),c.new_path(),c.arc(x+w/2,y+h*.66,54,a,a+4.6),outline(c,14,1.,LUCK2)),t=t)
@shot("g3b",1)
def _(c,t,d): darkroom(c,t,"14121E",960,900,GLOW,.35); person(c,"dan26",960,1400,1.08,pose="phone",mood="oh",look=(0,.6),t=t)
@shot("g4")
def _(c,t,d): u=clamp(t/d); kitchen(c,t,window_sky="dawn"); chair_front(c,1000,700); seated(c,"dan26",1000,700,.66,mood="sad",look=(0,.6),t=t); kitchen_table(c,1000,810,760,180); rrect(c,1130,792,130,18,6); fillstroke(c,INK,4); glowc(c,1530,340,500+300*u,hexc("FFC27A"),.25+.3*u)
@shot("g5")
def _(c,t,d): wall(c,hexc("F2E3C6"),hexc("EBDAB8")); floor(c,hexc("B89A72")); doorway(c,960,860,380,740); person(c,"maya26",960,890,.62,mood="sad",look=(-.7,.2),t=t)
@shot("g5",1)
def _(c,t,d): grad(c,hexc("F7C08A"),hexc("FFE9C8"),0,800); table(c); jar(c,960,870,1.6*(1+.06*t/d),0,paper=True,front=None); drawing(c,1440,765,300,.2)
@shot("g6")
def _(c,t,d): kitchen(c,t,window_sky="dawn"); person(c,"maya26",960,1330,1.05,mood="sad",look=(.15,0),t=t,talk=t<d*.8)
@shot("g7")
def _(c,t,d): kitchen(c,t,window_sky="dawn"); person(c,"dan26",960,1010,.78,mood="sad",look=(0,.5),t=t); [T(c,s,x,y,46,INK,a=.8*(1-clamp((t-.4-i*.35)/.5)),bold=False) for i,(s,x,y) in enumerate((("the car needed repairs",420,330),("work's crazy",1530,560),("back by Friday",470,520),("I actually know football",1490,700)))]
@shot("g8")
def _(c,t,d): kitchen(c,t,window_sky="dawn"); person(c,"dan26",960,1430,1.10,mood="sad",look=(0,.1),t=t,talk=t<d*.75)
@shot("g9")
def _(c,t,d): grad(c,hexc("15142B"),hexc("2A2250"),0,H); person(c,"dan26",960,1430,1.10,mood="oh",look=(0,0),t=t); [ (c.new_path(),c.arc(960,460,280+k*150+(t*60)%150,-.5+math.pi*q,.5+math.pi*q),outline(c,9,.5-.12*k,LUCK2)) for k in range(3) for q in(0,1)]; T(c,"almost",300,220,90,LUCK2,a=.7); T(c,"almost",1620,860,70,LUCK2,a=.45)
# ------------------------------------------------------------------------------------------------ h
@shot("h0")
def _(c,t,d): grad(c,hexc("1B1436"),hexc("3A2A6E"),0,H); chap(t,d,7,"THE MACHINE",LUCK2); circle(c,960,460,280,hexc("F3A6B8"),INK,12); [ (c.new_path(),c.arc(960+dx,460+dy,r,a0,a0+3.6),outline(c,11,.5)) for dx,dy,r,a0 in((-130,-90,96,2.),(70,-130,96,3.4),(-70,100,110,1.),(130,70,90,0.),(0,0,70,2.6),(-190,20,60,1.4))]; [glowc(c,960+dx,460+dy,130+14*math.sin(t*5+i),LUCK2,.85*clamp((t-.8-i*.4)/.4)) for i,(dx,dy) in enumerate(((-90,-60),(110,-40),(10,100)))]; T(c,"NEAR MISS",960,900,130,WHITE,face="Bebas Neue",bold=False)
@shot("h0",1)
def _(c,t,d): darkroom(c,t,"1B1A33",960,520,LUCK,.3); bigphone(c,"dan26",lambda x,y,w,h: legs(c,t,x,y,w,h,["w","w","w","w","w","w","l"],0,.12,"6 OF 7","AGAIN?"),t=t)
@shot("h1")
def _(c,t,d):
    grad(c,hexc("22304E"),hexc("14121E"),0,H); rrect(c,430,240,1060,430,40); fillstroke(c,LUCK,12); clover(c,660,440,72); T(c,"ALMOST-O-MATIC",1010,480,96,WHITE,face="Bebas Neue",bold=False); [ (circle(c,x,770,70,hexc("6E7480"),INK,9),[line(c,x+math.cos(t*2+k)*18,770+math.sin(t*2+k)*18,x+math.cos(t*2+k)*58,770+math.sin(t*2+k)*58,INK,9) for k in(0,TAU/3,2*TAU/3)]) for x in range(330,1920,205)]; rrect(c,240,690,1800,24,10); fillstroke(c,hexc("3A3F55"),8)
    for i in range(5): x=300+((i*340+t*240)%1700); 
    for i in range(4):
        x=1500+((i*230+t*170)%920)-440
        if x>1490: c.save(); c.translate(x,640); rrect(c,-92,-46,184,92,14); fillstroke(c,PAPER,7); T(c,"ALMOST",0,18,50,INK,face="Bebas Neue",bold=False); c.restore()
@shot("h1",1)
def _(c,t,d): grad(c,hexc("22304E"),hexc("14121E"),0,H); [ (c.save(),c.translate(250+(i%5)*355,170+(i//5)*190),c.rotate(.08*math.sin(i*2.1)),rrect(c,-150,-66,300,132,18),fillstroke(c,PAPER,7),T(c,"ALMOST",0,28,82,INK,face="Bebas Neue",bold=False),c.restore()) for i in range(25) if t>i*.11]
@shot("h2")
def _(c,t,d): office(c,t); person(c,"guest1",700,1010,.78,mood="worried",look=(.3,.4),t=t) ; rrect(c,1264,620,32,300,4); fillstroke(c,hexc("8A8F98"),7); rrect(c,1180,905,200,26,10); fillstroke(c,hexc("8A8F98"),7); rrect(c,1000,330,560,300,24); fillstroke(c,WHITE,9); T(c,"MAX BET",1280,430,76,GREY); T(c,"$2",1280,590,170,LOSE,face="Bebas Neue",bold=False)
@shot("h2",1)
def _(c,t,d): office(c,t); person(c,"dan26",660,1010,.78,mood="sad",look=(.6,0),t=t); person(c,"kyle",1220,1010,.78,pose="hand_up_small",mood="grin",look=(-.6,0),t=t)
@shot("h3")
def _(c,t,d): grad(c,hexc("0E1030"),hexc("2B2A5E"),0,H); k=clamp((t-.7)/.6); football(c,960,500,4.4,-.35); line(c,520,860,520+880*k,860-720*k,LOSE,34)
@shot("h3",1)
def _(c,t,d): wall(c,hexc("3E6E8E"),hexc("487A9C")); floor(c,hexc("8E6E4E")); person(c,"dan26",960,1010,.8,mood="flat",look=(0,-.3),t=t); [ (c.save(),c.translate(x,y),c.scale(pop(t,.5+i*.4,.3),pop(t,.5+i*.4,.3)),rrect(c,-190,-46,380,92,40),fillstroke(c,WHITE,7),T(c,s,0,17,46,INK),c.restore()) for i,(s,x,y) in enumerate((("the wind",430,250),("his injury",1490,250),("my system",400,480),("it's due",1520,480)))]
@shot("h3b")
def _(c,t,d): wall(c,hexc("3A3F6A"),hexc("424878")); floor(c,hexc("8E6E4E")); rrect(c,430,130,1060,600,20); fillstroke(c,hexc("15161F"),9); rrect(c,456,156,1008,548,6); rgba(c,WHITE); c.fill(); [ (c.rectangle(456+i*168,156+j*61,168,61),outline(c,2.5,1.,hexc("C9D1DC"))) for i in range(6) for j in range(9)]; [T(c,s,540+i*168,200,38,INK) for i,s in enumerate(("TEAM","WIND","INJ","FORM","GUT","P/L"))]; [ (T(c,"-"+str(37*(j+3)*(j%3+2)),1380,200+j*61,38,LOSE),[ (rrect(c,480+i*168,182+j*61,60+(i*j*29%50),14,5),rgba(c,hexc("8EA0B8")),c.fill()) for i in range(5)]) for j in range(1,9) if t>j*.18]; rrect(c,890,730,140,60,0); fillstroke(c,hexc("2A2E3A"),7); rrect(c,560,790,800,40,8); fillstroke(c,WOOD,8); [ (rrect(c,600+i*690,830,34,120,4),fillstroke(c,WOOD2,6)) for i in(0,1)]
@shot("h4")
def _(c,t,d): flat(c,t,"grey"); person(c,"maya26",800,1010,.80,mood="sad",look=(.3,.6),t=t); rrect(c,980,760,360,210,20); fillstroke(c,hexc("8E6BBF"),9); rrect(c,1100,722,120,46,18); outline(c,12); line(c,980,850,1340,850,INK,5); circle(c,1160,850,12,LUCK2,INK,4)
@shot("h4",1)
def _(c,t,d): grad(c,hexc("9AA7B8"),hexc("D5DCE4"),0,800); table(c); jar(c,820,870,1.6,0,paper=True,front=None); u=ease_in_out(clamp(t/d)); x,y=820+420*u,560-90*u; drawing(c,x,y,370,.12*u); [ (rrect(c,x+140,y-70+k*52,84,46,20),fillstroke(c,SKIN["maya26"],7)) for k in range(4)]; rrect(c,x+206,y-90,900,240,60); fillstroke(c,hx(P.CAST["maya26"]["coat"]),8)
@shot("h4",2)
def _(c,t,d): street(c,t,"grey",rain=True); walker(c,"maya26",t,d,520,1240,1010,.74,pose="stand",mood="sad",look=(.6,.1))
@shot("h5")
def _(c,t,d): wall(c,hexc("4C5C7A"),hexc("55668A")); floor(c,hexc("9A7252")); doorway(c,1180,860,360,740); person(c,"dan26",470,1010,.80,mood="sad",look=(.7,0),t=t); person(c,"maya26",1180,900,.70,mood="sad",look=(-.7,0),t=t)
@shot("h6")
def _(c,t,d): grad(c,hexc("FFE0A8"),hexc("E8B878"),0,H); glowc(c,960,480,760,WHITE,.35); person(c,"maya26",960,1330,1.06,mood="sad",look=(-.15,0),t=t,talk=t<d*.88)
# ------------------------------------------------------------------------------------------------ i
def yh(h):
    """the hands of someone 0.48 tall sitting with the hips on y=850"""
    return 850-.48*(h*.56-485)
@shot("h6",1)
def _(c,t,d): flat(c,t,"grey"); sofa(c,960,700,900); person(c,"dan26",330,1010,.01) if False else None; T(c,"",0,0); c.save(); c.set_dash([26,20]); rrect(c,1060,420,260,290,40); outline(c,8,.7,WHITE); c.set_dash([]); c.restore(); seated(c,"maya26",730,700,.62,mood="sad",look=(.7,.1),t=t)
@shot("i0")
def _(c,t,d): grad(c,hexc("22304E"),hexc("3E5478"),0,H); chap(t,d,8,"FOUR MINUTES",MINT); [ (rrect(c,430,230+i*190,1060,150,24),fillstroke(c,WHITE,8),circle(c,520,305+i*190,38,WHITE,INK,7),T(c,s,600,326+i*190,62,INK,"left")) for i,s in enumerate(("lock the apps","give Dad the card","tell him everything"))]
@shot("i0",1)
def _(c,t,d): flat(c,t,"grey"); sofa(c,960,700); seated(c,"dan26",960,700,.62,pose="phone",mood="worried",look=(.05,.6),t=t)
@shot("i1")
def _(c,t,d): grad(c,LUCKD,INK,0,H); T(c,"DEPOSIT",960,400,300,LUCK,face="Bebas Neue",bold=False,a=.5); rrect(c,860,690,200,46,23); fillstroke(c,hexc("3A4A44"),4); T(c,"self-exclusion",960,721,24,WHITE,bold=False); u=ease_in_out(clamp(t/(d*.7))); finger(c,985,900-165*u,.62,"dan26")
@shot("i1",1)
def _(c,t,d): darkroom(c,t,"22304E",960,520,MINT,.3); k=pop(t,.4,.4); bigphone(c,"dan26",lambda x,y,w,h:(rrect(c,x-18,y-18,w+36,h+36,56),fillstroke(c,hexc("111318"),8),rrect(c,x,y,w,h,42),rgba(c,hexc("20304A")),c.fill(),c.save(),c.translate(x+w/2,y+h*.42),c.scale(max(.01,k),max(.01,k)),c.new_path(),c.arc(0,-50,62,math.pi,TAU),outline(c,26,1.,GREY),rrect(c,-100,-50,200,160,22),fillstroke(c,MINT,9),circle(c,0,20,20,INK),c.restore(),T(c,"LOCKED",x+w/2,y+h*.68,100,WHITE,face="Bebas Neue",bold=False),T(c,"5 years",x+w/2,y+h*.75,46,MINT)),t=t)
@shot("i1b")
def _(c,t,d): darkroom(c,t,"22304E"); bigphone(c,"dan26",lambda x,y,w,h: phone_screen(c,t,x,y,w,h,[("k","Buddy? Got something special for you",.1)],"Kyle"),t=t)
@shot("i1b",1)
def _(c,t,d): office(c,t); person(c,"kyle",960,1090,.90,pose="phone",mood="flat",look=(.05,.6),t=t)
@shot("i2")
def _(c,t,d): kitchen(c,t,window_sky="grey"); person(c,"dan26",600,1010,.78,pose="hold",mood="sad",look=(.6,.1),t=t); person(c,"dad",1300,1010,.78,mood="worried",look=(-.6,.1),t=t); hh=hy("dan26",1010,.78); rrect(c,528,hh-62,144,92,10); fillstroke(c,BLUE,7); c.rectangle(530,hh-44,140,18); rgba(c,INK); c.fill(); fists(c,"dan26",600,1010,.78,76)
@shot("i3")
def _(c,t,d): kitchen(c,t,window_sky="grey"); person(c,"dad",960,1330,1.06,mood="flat",look=(-.1,.45 if t<d*.5 else .05),t=t)
@shot("i4")
def _(c,t,d): kitchen(c,t,window_sky="grey"); person(c,"dad",980,1130,.95,mood="smile",look=(-.5,0),t=t,talk=t<d*.85)
@shot("i4",1)
def _(c,t,d): wall(c,hexc("8A9A6E"),hexc("93A377")); floor(c,hexc("7A5A3C")); line(c,560,220,1360,220,INK,18); line(c,560,220,1360,220,WOOD,10); c.new_path(); [c.line_to(*q) for q in((700,250),(860,250),(930,360),(900,470),(870,440),(870,800),(690,800),(690,440),(660,470),(630,360))]; c.close_path(); fillstroke(c,hexc("4F6B4A"),10); line(c,780,250,780,800,INK,6); [circle(c,800,340+i*90,9,LUCK2,INK,4) for i in range(5)]; K.line(c,[(1150,225),(1150,860)],14,hexc("C98B45")); K.line(c,[(1230,225),(1230,860)],14,hexc("A86F30")); circle(c,1150,640,26,hexc("8A8F98"),INK,6); circle(c,1230,640,26,hexc("8A8F98"),INK,6); T(c,"SUNDAY 6:00",960,985,84,WHITE)
@shot("i5")
def _(c,t,d): lake(c,t); pier(c,900); [ (rrect(c,x-90,846,180,28,8),fillstroke(c,WOOD2,6),rrect(c,x-76,872,18,110,3),fillstroke(c,WOOD2,5),rrect(c,x+58,872,18,110,3),fillstroke(c,WOOD2,5)) for x in(720,1120)]; seated(c,"dadc",720,850,.48,mood="flat",look=(.3,0),t=t,pose="hold"); seated(c,"danc",1120,850,.48,mood="flat",look=(-.3,0),t=t,pose="hold"); yy=850-(1150*.70-485+(.44-.30)*0)*.48-0; rod(c,722,yh(1110),400,430,320,690,t); rod(c,1122,yh(1150),1450,430,1540,700,t); [circle(c,x+q*22,yh(h_),12,SKIN["danc"],INK,4) for x,h_ in((720,1110),(1120,1150)) for q in(-1,1)]
@shot("i5",1)
def _(c,t,d): lake(c,t,360,.8); b=8*math.sin(t*1.6); circle(c,960,650+b,60,hexc("FF4D4D"),INK,10); c.save(); c.rectangle(860,590+b,200,60); c.clip(); circle(c,960,650+b,60,WHITE,INK,10); c.restore(); line(c,960,592+b,1010,-20,WHITE,4,.8); [ (c.save(),c.translate(960,690),c.scale(1,.24),c.new_path(),c.arc(0,0,90+((t*60+k*80)%240),0,TAU),c.restore(),outline(c,5,.5*(1-((t*60+k*80)%240)/240),WHITE)) for k in range(3)]; c.rectangle(0,690,0,0)
@shot("i6")
def _(c,t,d): lake(c,t); pier(c); person(c,"danc",960,1240,.98,pose="hold",mood="flat",look=(-.6,.5),t=t); rod(c,960,hy("danc",1240,.98),1560,260,1730,640,t); fists(c,"danc",960,1240,.98)
@shot("i6b")
def _(c,t,d): lake(c,t); pier(c); person(c,"danc",760,1010,.78,mood="worried",look=(.6,.6),t=t); rrect(c,1200,790,330,130,16); fillstroke(c,hexc("4F6B4A"),8); rrect(c,1240,750,250,46,12); fillstroke(c,hexc("6E8F5A"),7); line(c,1365,790,1365,920,INK,5)
@shot("i6b",1)
def _(c,t,d): grad(c,hexc("7A5230"),hexc("5E3E24"),0,H); c.new_path(); c.move_to(520,300); c.line_to(1400,300); c.line_to(1360,900); c.curve_to(1200,980,720,980,560,900); c.close_path(); fillstroke(c,hexc("8C6038"),12); K.line(c,[(556,340),(1364,340),(1330,880),(960,945),(590,880),(556,340)],5,hexc("E8C08A"),.8); rrect(c,840,170,250,170,24); fillstroke(c,INK,8); rrect(c,520,296,880,70,10); fillstroke(c,hexc("7A5230"),10); u=.5+.5*math.sin(t*1.8); finger(c,1130,330-70*u,.95,"danc")
@shot("i7")
def _(c,t,d): lake(c,t); pier(c); b=.4+.6*abs(math.sin(t*8)); person(c,"danc",860,1080,.86,pose="hold",mood="oh",look=(.6,-.1),t=t); rod(c,860,hy("danc",1080,.86),1390,280+60*b,1500,660+20*b,t,b); fists(c,"danc",860,1080,.86)
@shot("i7",1)
def _(c,t,d):
    lake(c,t,420,.4); u=clamp(t/(d*.72)); x=700+620*u; y=820-560*math.sin(math.pi*u); vis=u<1
    if vis: c.save(); c.translate(x,y); c.rotate(-.9+1.8*u); ellipse(c,0,0,150,58,hexc("8FB7A8"),INK,9); c.new_path(); c.move_to(-130,0); c.line_to(-220,-58); c.line_to(-206,58); c.close_path(); fillstroke(c,hexc("6E9A8A"),8); circle(c,96,-12,11,WHITE,INK,5); [line(c,-40+k*34,-34,-52+k*34,34,INK,4,.4) for k in range(4)]; c.restore()
    for cx,st in((700,0),(1320,d*.72)):
        q=t-st
        if 0<q<1: [circle(c,cx+math.cos(a)*170*q,820+math.sin(a)*230*q+330*q*q,13*(1-q)+3,WHITE,INK,4) for a in[-2.7+k*.3 for k in range(8)]]
        if q>0: ellipse(c,cx,835,60+170*q,14+30*q,WHITE,a=max(0,.5-.4*q))
@shot("i8")
def _(c,t,d): lake(c,t); pier(c); person(c,"dadc",960,1100,.92,pose="hand_up_small",mood="grin",look=(-.5,0),t=t,talk=t<d*.85)
@shot("i9")
def _(c,t,d): lake(c,t); pier(c); person(c,"danc",960,1400,1.08,mood="grin" if t<d*.55 else "sad",look=(0,.1 if t<d*.55 else .5),t=t); t>d*.55 and [ellipse(c,960+q*62,430+((t*90)%150),9,14,hexc("9FD8FF"),INK,4) for q in(-1,1)]
@shot("i9",1)
def _(c,t,d): lake(c,t); pier(c); hug(c,"danc","dadc",860,1070,1010,.80,t=t,mood_a="sad",mood_b="flat")
@shot("i10")
def _(c,t,d): wall(c,hexc("E9DCC6"),hexc("E2D3BA")); floor(c,hexc("A97C52")); receipt(c,960,480,760,680,[]); T(c,"I OWE",960,230,90,INK,face="Bebas Neue",bold=False); [ (T(c,a,640,330+i*100,60,INK,"left"),T(c,b,1280,330+i*100,60,INK,"right",bold=False),i<3 and t>.4+i*.45 and line(c,630,310+i*100,630+650*clamp((t-.4-i*.45)/.3),310+i*100,LUCK,10)) for i,(a,b) in enumerate((("Dad","$2,400"),("the bank","$6,100"),("Sam","$700"),("Maya","")))]
@shot("i10",1)
def _(c,t,d): street(c,t,"dusk"); person(c,"dan30",600,1010,.80,mood="sad",look=(.6,0),t=t,talk=t<d*.6); person(c,"sam30",1300,1010,.80,mood="flat" if t<d*.6 else "smile",look=(-.6,0),t=t)
@shot("i11")
def _(c,t,d): flat(c,t,"dawn"); person(c,"dan30",960,1010,.80,pose="phone",mood="oh",look=(.05,.55),t=t); None
@shot("i11",1)
def _(c,t,d): darkroom(c,t,"2A3E6E",960,520,LUCK2,.3); bigphone(c,"dan30",lambda x,y,w,h: (phone_screen(c,t,x,y,w,h,[],"Maya"),t>.5 and (rrect(c,x+34,y+180,w-150,300,26),fillstroke(c,hexc("DDE3F0"),6),T(c,"photo",x+34+(w-150)/2,y+350,46,GREY))),t=t)
@shot("i12")
def _(c,t,d):
    darkroom(c,t,"2A3E6E",960,520,LUCK2,.3)
    def f(x,y,w,h): rrect(c,x-18,y-18,w+36,h+36,56); fillstroke(c,hexc("111318"),8); c.save(); rrect(c,x,y,w,h,42); c.clip(); grad(c,hexc("F2D9A8"),hexc("FFF3DC"),y,y+h); c.rectangle(x,y+h*.72,w,h*.3); rgba(c,hexc("A9744A")); c.fill(); line(c,x,y+h*.72,x+w,y+h*.72,INK,6); jar(c,x+w*.44,y+h*.76,.92,0); ellipse(c,x+w*.84,y+h*.755,34,20,LUCK2,INK,6); T(c,"Maya",x+w/2,y+90,50,INK); c.restore()
    bigphone(c,"dan30",f,t=t)
@shot("i12",1)
def _(c,t,d): grad(c,hexc("F2D9A8"),hexc("FFF3DC"),0,760); table(c,760); z=1+.05*t/d; jar(c,800,850,1.55*z,0); glowc(c,1330,810,240,LUCK2,.4); ellipse(c,1330,832,92,52,hexc("D9942A"),INK,9); ellipse(c,1330,816,92,52,LUCK2,INK,9); T(c,"1",1330,844,76,hexc("9A6418"),face="Bebas Neue",bold=False)
@shot("i13")
def _(c,t,d): grad(c,hexc("22305E"),hexc("0B1226"),0,H); stars(c,t,50,4,400); rrect(c,160,120,1600,1000,10); fillstroke(c,hexc("1A2546"),9); [ (rrect(c,240+i*300,200+(j*170),190,110,10),fillstroke(c,hexc("22304E") if (i*3+j*5)%4 else hexc("FFE1A0"),6)) for i in range(5) for j in range(4)]; person(c,"guest1",960,1010,.01) if False else None
@shot("i13",1)
def _(c,t,d): helpcard(c,t)
@shot("i14")
def _(c,t,d): lake(c,t,520,.3,("FFC9A0","FFF1D6")); circle(c,1430,420,80,hexc("FFE3A8")); pier(c); person(c,"dadc",700,1010,.78,mood="smile",look=(.5,0),t=t); person(c,"danc",1130,1010,.78,mood="smile",look=(-.4,0),t=t)
@shot("i14",1)
def _(c,t,d): grad(c,hexc("15142B"),hexc("2A2250"),0,H); glowc(c,960,520,760,LUCK2,.22); k=clamp((t-d*.45)/.35); T(c,"ALMOST",960,640,430,LUCK2,face="Bebas Neue",bold=False,a=1-.55*k); line(c,440,560,440+1040*k,480,CORAL,30)
@shot("end")
def _(c,t,d):
    grad(c,hexc("22304E"),hexc("14213D"),0,H); T(c,"WATCH THIS ONE NEXT",960,190,110,WHITE,face="Bebas Neue",bold=False); rrect(c,560,560,800,450,20); fillstroke(c,hexc("1B2338"),8); T(c,"SUBSCRIBE",300,850,64,LUCK2) ; circle(c,300,640,130,hexc("1B2338"),INK,8); b=10*math.sin(t*4); K.line(c,[(960,260+b),(960,470+b)],26,LUCK2); K.line(c,[(890,400+b),(960,480+b),(1030,400+b)],26,LUCK2)
