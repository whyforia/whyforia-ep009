"""ep. 009 thumbnails: night, one light on the face, one number that explains the story. python3 thumbnails/make_ep009.py"""
import os,sys,math
H0=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H0+"/../graphics/motion",H0+"/../../whyforia-ep007/thumbnails"]
import make_ep007_v3_night as N, cairo, people08 as P
from face08 import INK,hx,fs,stroke
W,H=N.W,N.H
P.CAST["dan26"]=dict(P.CAST["dan24"],age=26,stubble=True,shirt="4B6B7C",hood="3A5563")
def big(c,s,x,y,z,col,al="l",strike=0,ol=26):
    c.select_font_face("Anton",0,0); c.set_font_size(z); e=c.text_extents(s); X=x-(e.x_advance if al=="r" else e.x_advance/2 if al=="c" else 0)
    c.move_to(X,y); c.text_path(s); c.set_line_join(1); c.set_source_rgb(0,0,0); c.set_line_width(ol); c.stroke_preserve(); c.set_source_rgb(*hx(col)); c.fill()
    if strike:
        for w,k in((44,"000000"),(26,"FF2E43")): c.set_line_cap(1); c.set_line_width(w); c.set_source_rgb(*hx(k)); c.move_to(X-20,y-z*.30); c.line_to(X+e.x_advance+20,y-z*.52); c.stroke()
def slip(c,x,y,w,h):
    N.rrect(c,x-22,y-22,w+44,h+44,60); fs(c,hx("0B0D12"),10); N.rrect(c,x,y,w,h,44); fs(c,hx("0C2A20"),4)
    n=7; rh=(h-60)/n
    for i in range(n):
        yy=y+30+i*rh; N.rrect(c,x+24,yy,w-48,rh*.82,18); fs(c,hx("17402F" if i<6 else "4A1420"),3); N.rrect(c,x+50,yy+rh*.32,w*(.30+.06*(i*37%4)),rh*.18,8); c.set_source_rgba(1,1,1,.45); c.fill()
        cx,cy=x+w-92,yy+rh*.41; c.new_path(); c.arc(cx,cy,rh*.33,0,7); fs(c,hx("19C37D" if i<6 else "FF2E43"),5); c.set_source_rgb(1,1,1); c.set_line_width(11); c.set_line_cap(1); r=rh*.16
        if i<6: c.move_to(cx-r,cy); c.line_to(cx-r*.2,cy+r*.8); c.line_to(cx+r,cy-r*.8)
        else: c.move_to(cx-r,cy-r); c.line_to(cx+r,cy+r); c.move_to(cx+r,cy-r); c.line_to(cx-r,cy+r)
        c.stroke()
def scream(c,x,y,s):
    c.save(); c.translate(x,y+88*s); c.scale(s,s); c.new_path(); c.move_to(-34,-14); c.curve_to(-20,-30,20,-30,34,-14); c.curve_to(42,26,22,50,0,50); c.curve_to(-22,50,-42,26,-34,-14); c.close_path(); c.set_source_rgb(*hx("5A1622")); c.fill_preserve(); c.save(); c.clip_preserve(); c.new_path(); c.rectangle(-40,-34,80,18); c.set_source_rgb(1,1,1); c.fill(); c.new_path(); c.arc(0,52,24,0,7); c.set_source_rgb(*hx("D9566A")); c.fill(); c.restore()
    c.new_path(); c.move_to(-34,-14); c.curve_to(-20,-30,20,-30,34,-14); c.curve_to(42,26,22,50,0,50); c.curve_to(-22,50,-42,26,-34,-14); c.close_path(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.restore()
def tear(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(0,-16); c.curve_to(12,4,12,18,0,18); c.curve_to(-12,18,-12,4,0,-16); c.close_path(); c.set_source_rgb(*hx("8FD8FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke(); c.restore()
def out(s,n):
    d=H0+"/ep009"; os.makedirs(d,exist_ok=True); s.write_to_png(f"{d}/{n}.png"); os.system(f"convert {d}/{n}.png -resize 1280x720 -quality 93 {d}/{n}.jpg; rm {d}/{n}.png")
def A():
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); N.night(c,"1A2350","05060D")
    N.GLOW=(1.,.80,.62); N.bust(c,"dan26",1420,600,2.45,mood="sad",look=(-.4,.45),tired=True); tear(c,1330,735,2.6); tear(c,1512,770,2.2)
    big(c,"$41,000",70,500,300,"FFC93C",strike=1); big(c,"$0",70,985,470,"FF2E43",ol=34); out(s,"A_41000")
def B():
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); N.night(c,"12402F","04080A")
    N.GLOW=(1.,.86,.66); N.bust(c,"dan26",1340,440,2.05,mood="oh",look=(-.7,.35),tired=True); scream(c,1340,446,1.62)
    slip(c,120,60,560,940); big(c,"SO CLOSE.",1330,1035,245,"FFFFFF","c",ol=34); out(s,"B_so_close")
A(); B()
