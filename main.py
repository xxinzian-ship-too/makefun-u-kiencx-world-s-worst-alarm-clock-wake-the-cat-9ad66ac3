#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat - 1024x1024 PNG, stdlib only.
A frantic little alarm clock rings, trumpets and clashes cymbals at an
impossibly sleepy orange cat that does not move. No text anywhere."""
import os, struct, zlib, math, random
from pathlib import Path
W=H=1024
px=bytearray(W*H*3)
def setp(x,y,c):
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3; px[i:i+3]=bytes(c)
def rect(x0,y0,x1,y1,c):
    for y in range(max(0,y0),min(H,y1)):
        row=bytes(c)*max(0,min(W,x1)-max(0,x0))
        i=y*W*3+max(0,x0)*3; px[i:i+len(row)]=row
def ellipse(cx,cy,rx,ry,c):
    for y in range(int(cy-ry),int(cy+ry)+1):
        for x in range(int(cx-rx),int(cx+rx)+1):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1: setp(x,y,c)
def poly(pts,c):
    ys=[p[1] for p in pts]
    for y in range(min(ys),max(ys)+1):
        nodes=[]
        for (x1,y1),(x2,y2) in zip(pts,pts[1:]+pts[:1]):
            if (y1<=y<y2) or (y2<=y<y1):
                nodes.append(x1+(y-y1)*(x2-x1)/(y2-y1))
        nodes.sort()
        for a,b in zip(nodes[::2],nodes[1::2]):
            for x in range(int(a),int(b)+1): setp(x,y,c)
def line(x0,y0,x1,y1,c,w=5):
    n=max(int(abs(x1-x0)),int(abs(y1-y0)),1)
    for i in range(n+1):
        ellipse(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n,w,w,c)
def ring(cx,cy,r,w,c):
    for y in range(int(cy-r-w),int(cy+r+w)+1):
        for x in range(int(cx-r-w),int(cx+r+w)+1):
            if r-w<=math.hypot(x-cx,y-cy)<=r+w: setp(x,y,c)
def save():
    raw=b"".join(b"\x00"+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(tag,data):
        return struct.pack(">I",len(data))+tag+data+struct.pack(">I",zlib.crc32(tag+data)&0xffffffff)
    png=(b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))
         +chunk(b"IDAT",zlib.compress(raw,6))+chunk(b"IEND",b""))
    out=Path(os.environ.get("MAKEFUN_OUTPUT_DIR","/output")); out.mkdir(parents=True,exist_ok=True)
    p=out/"entry.png"; p.write_bytes(png); p.chmod(0o644)
    print(f"wrote {p} ({len(png)} bytes)")

INK=(46,40,52); ORANGE=(244,150,60); DARKOR=(214,110,36); CREAM=(255,240,214)
def main():
    rect(0,0,W,760,(196,222,240))            # morning wall
    rect(0,760,W,H,(150,110,80))             # floor
    ellipse(880,150,80,80,(252,214,90))      # sun
    for a in range(0,360,45):
        line(880+100*math.cos(math.radians(a)),150+100*math.sin(math.radians(a)),
             880+140*math.cos(math.radians(a)),150+140*math.sin(math.radians(a)),(252,190,70),9)
    rect(80,110,340,400,(120,90,64)); rect(100,130,320,380,(220,240,248))  # window
    line(210,130,210,380,(120,90,64),10); line(100,255,320,255,(120,90,64),10)
    ellipse(512,860,430,110,(120,170,200))   # rug
    ellipse(512,860,350,84,(150,196,222))
    # sleepy orange cat, sprawled on the rug (right side)
    ellipse(690,800,250,105,ORANGE)          # body
    ellipse(905,735,105,95,ORANGE)           # head
    poly([(830,665),(845,585),(895,650)],ORANGE)   # ears
    poly([(925,650),(975,580),(985,670)],ORANGE)
    poly([(845,650),(852,605),(880,645)],(250,190,170))
    poly([(940,640),(965,600),(972,650)],(250,190,170))
    for sx in (560,640,720):                 # stripes
        line(sx,715,sx-14,790,DARKOR,13)
    line(470,760,380,700,ORANGE,34); line(380,700,345,640,DARKOR,30)  # tail
    line(845,745,885,745,INK,7); line(925,745,965,745,INK,7)          # shut eyes
    poly([(898,775),(918,775),(908,792)],(230,120,130))               # nose
    ellipse(700,880,120,34,CREAM); ellipse(880,855,90,30,CREAM)       # paws
    for zz,(zx,zy,zs) in enumerate([(960,540,26),(990,470,34),(1005,390,42)]):
        line(zx-zs,zy,zx+zs,zy,(90,120,180),10)                       # sleep zigzags (no letters)
        line(zx+zs,zy,zx-zs,zy+zs*1.4,(90,120,180),10)
        line(zx-zs,zy+zs*1.4,zx+zs,zy+zs*1.4,(90,120,180),10)
    # frantic alarm clock (left side)
    line(215,760,165,860,INK,16); line(345,760,395,860,INK,16)         # legs
    ellipse(280,560,185,185,(226,70,70))                              # body
    ellipse(280,560,152,152,(255,250,238))                            # face
    ellipse(150,385,62,40,(250,196,60)); ellipse(410,385,62,40,(250,196,60))  # bells
    line(190,430,150,390,INK,12); line(370,430,410,390,INK,12)
    for a in range(0,360,30):                                         # tick marks
        line(280+128*math.cos(math.radians(a)),560+128*math.sin(math.radians(a)),
             280+142*math.cos(math.radians(a)),560+142*math.sin(math.radians(a)),INK,6)
    line(280,560,280,450,INK,13); line(280,560,375,600,INK,10)        # hands
    ellipse(280,560,18,18,(226,70,70))
    ellipse(225,520,17,24,INK); ellipse(335,520,17,24,INK)            # wide eyes
    ellipse(280,640,34,44,(120,40,40))                                # shouting mouth
    line(120,600,40,520,(226,70,70),26); ellipse(48,512,44,44,(250,196,60))   # cymbal arm
    line(440,610,540,540,(226,70,70),26)                              # trumpet arm
    poly([(540,540),(660,485),(660,600)],(250,196,60))                # trumpet cone
    ellipse(662,542,20,60,(232,168,40))
    for r in (70,115,160):                                            # sound arcs
        for a in range(-50,55,6):
            x=690+r*math.cos(math.radians(a)); y=542+r*math.sin(math.radians(a))
            ellipse(x,y,9,9,(240,140,50))
    save()
if __name__=="__main__":
    main()


# --- handwritten dec18: pure colour/geometry helpers (unused by main) ---
def _clamp_channel(value):
    return max(0, min(255, int(round(value))))


def blend_colour(first, second, ratio):
    ratio = max(0.0, min(1.0, ratio))
    return tuple(
        _clamp_channel(a + (b - a) * ratio) for a, b in zip(first, second)
    )


def lighten(colour, amount):
    return blend_colour(colour, (255, 255, 255), amount)


def darken(colour, amount):
    return blend_colour(colour, (0, 0, 0), amount)


def polar_point(cx, cy, radius, degrees):
    radians = math.radians(degrees)
    return (cx + radius * math.cos(radians), cy + radius * math.sin(radians))


def arc_points(cx, cy, radius, start, stop, step=6):
    return [polar_point(cx, cy, radius, a) for a in range(start, stop, step)]


def distance_between(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def ring_radius(base, index, gap=45):
    return base + index * gap
