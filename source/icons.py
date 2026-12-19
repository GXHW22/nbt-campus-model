"""West portal, administration block, clock stair and the library on the main axis."""
from kit import *
import math


def build():
    # The long axis is +X. A person entering the campus sees +Y on the left.
    black = '283c45'
    silver = 'c2ccca'
    stone = 'b6bebf'
    granite = '8e9a9e'
    white = 'e7e5db'
    glass = ['567886', '63818c', '486777', '77959b']
    bronze = '664e39'
    brick = 'b2523f'
    recess = '873d31'
    ochre = 'dfa366'
    pi = math.pi
    cos, sin = math.cos, math.sin

    # Local wall coordinates. Offset is measured outward, u runs to the
    # viewer's right and the other coordinate is the elevation.
    def wall(cx, cy, angle):
        a = math.radians(angle)
        cs, sn = round(cos(a)), round(sin(a))
        def panel(u, offset, z, width, depth, height, color):
            box(cx + cs*u + sn*offset, cy + sn*u - cs*offset,
                z, width, depth, height, color, angle)
        return panel

    # Four heavy supports with three vehicle portals, recessed relief panels,
    # raised gold lettering and two open pedestrian colonnades.
    x = -312.6
    step('西大门 · 三开间门柱与基座', x, 0, 3, 68, -56, 28)
    for y in (-9.6, -3.2, 3.2, 9.6):
        box(x, y, 2.8, 4.9, .95, 5.6, stone)
        box(x, y, .37, 5.06, 1.06, .74, granite)
        for j in range(1, 9):
            box(x, y, .7+j*.58, 4.92, .958, .017, '718690')
    for s in (-1, 1):
        box(x, s*13.8, 3.15, 4.52, 6.6, 6.3, stone)
        box(x, s*13.8, .53, 4.74, 6.74, 1.06, granite)
        box(x, s*13.8, 3.75, 4.67, 6.25, 5.48, '79868b')
        box(x, s*13.8, 3.75, 4.75, 6.02, 5.23, 'b7b6b2')
    step('西大门 · 石梁与通透侧廊', x, 0, 5, 96, -66, 22)
    box(x, 0, 5.99, 4.91, 21.02, 1.2, stone)
    box(x, 0, 8.25, 4.91, 34.2, 1.37, stone)
    box(x, 0, 8.985, 5.08, 34.34, .1, 'd2d8d7')
    for s in (-1, 1):
        box(x, s*13.34, 6.9, 4.92, 7.5, 1.54, stone)
        for y in (17.2, 22.1, 27.0, 31.9, 36.8, 41.7):
            for dx in (-1.66, 1.66):
                box(x+dx, y*s, 3.62, .43, .43, 7.24, white)
            box(x, y*s, 6.74, 3.62, .36, .48, white)
        box(x, s*29.4, 7.17, 4.02, 25.44, .45, white)
        box(x, s*29.4, 5.02, 3.74, 25.32, .44, stone)
    step('西大门 · 石材分缝与几何浮雕', x, 0, 4.5, 46, -73, 14)
    for z in (5.58, 6.08, 7.95, 8.48):
        box(x-2.461, 0, z, .023, 19.8 if z < 7 else 34, .022, granite)
    for j in range(-28, 29):
        box(x-2.462, j*.6, 8.24, .022, .017, 1.31, granite)
        if abs(j)<17:
            box(x-2.462, j*.6, 5.99, .022, .017, 1.18, granite)
    for s in (-1, 1):
        for j in range(5):
            for i in range(4):
                y = s*(11.46+1.17*j)
                z = 1.93+1.21*i
                d = ((i+j*3+(s+1)//2)%4)*pi/2
                for a,b in [((-.41,-.44),(-.41,.41)),((-.41,.41),(.42,.41)),
                            ((.42,.41),(.42,-.1)), ((.42,-.1),(.04,-.1))]:
                    start = (x-2.425, y + a[0]*cos(d)-a[1]*sin(d), z+a[0]*sin(d)+a[1]*cos(d))
                    end = (x-2.425, y + b[0]*cos(d)-b[1]*sin(d), z+b[0]*sin(d)+b[1]*cos(d))
                    bar(start, end, .14, .14, 'cfccc4')
    step('西大门 · 横匾与金色校名', x, 0, 5.2, 36, -88, 7)
    box(x, 0, 7.17, 4.98, 14.3, 1.85, '869298')
    box(x, 0, 7.17, 5.17, 14.17, 1.73, '9eaaaf')
    for j in range(-4, 5):
        box(x-2.591, j*1.64, 7.17, .022, .016, 1.71, granite)
    sign('浙 大 宁 波 理 工 学 院', x-2.65, 0, 7.17, 1.03, 'ffcf64', -90, 'STXINGKA')
    for y in (-7, 0, 7):
        box(x, y, 5.35, 1.12, .36, .12, 'f2e4bd')
        cyl(x+1.9,y,9.14,.1,.26,black,10)
    step('西大门 · 伸缩门与导向护栏', x, 0, 3.8, 40, -102, 13)
    for y in (-6.4, 0, 6.4):
        for k in range(5):
            ya = y+2.65-.365*k
            for a,b in ((.19,1.52),(1.52,.19)):
                beam((x-.1,ya,a),(x-.1,ya-.365,b),.029,'5f696f')
            cyl(x-.1, ya, .81, .038, 1.49, silver, 8)
        box(x-.1,y+.66,.84,.51,.36,1.47,black)
        box(x-.375,y+.66,1.04,.05,.31,.33,'aa4433')
    for y in (-9.6,-3.2,3.2,9.6):
        for k in range(12):
            cyl(x-3-k*.72, y, .68, .043, 1.09, silver, 8)
        for z in (.38,1.12):
            beam((x-2.98, y, z),(x-10.92, y, z),.04,white)
        box(x+.5,y-1, .81, .37,.37,1.34,'d4a644')

    # The administration block has a stepped glazed southwest corner and an
    # uninterrupted stone crown bridging both elevations above it.
    ax, ay = -283.2, 69.1
    step('行政楼 · 入口台基与楼梯核心筒', ax, ay, 15.5, 123, -44, 28)
    for i in range(6):
        box(ax,ay,.18+i*.15,34.5-.65*i,34.5-.65*i,.2,'a99f93')
    box(ax+10.8,ay,21,8.8,30.4,42,'8e8074')
    box(ax-4.4,ay+10.8,21,21.6,8.8,42,'8e8074')
    box(ax-2,ay-2,19.2,19.6,19.6,37.1,'766c64')
    step('行政楼 · 转角玻璃幕墙', ax, ay, 21, 114, -54, 21)
    for a in (-90,0):
        f = wall(ax,ay,a)
        mid = 4.53 if a==-90 else -4.53
        f(mid,13,19.26,20.46,3.25,36.85,'445d68')
        for j in range(7):
            f(mid,14.72,5.65+j*3.82,21.05,.7,.68,'a29889')
            f(mid,14.71,5.19+j*3.82,20.86,.57,.18,'494746')
            for i in range(15):
                u = mid+(i-7)*1.368
                f(u,14.67,7.41+j*3.82,1.35,.12,2.96,glass[(i*5+j*3)%4])
                f(u-.686,14.77,7.41+j*3.82,.081,.14,3.02,black)
            f(mid,14.784,7.96+j*3.82,20.7,.12,.09,black)
        f(mid,14.45,32.45,20.95,1.16,1.51,'928575')
        f(mid,14.45,33.25,20.95,1.16,.13,'635c57')
        for i in range(16):
            f(mid+(i-7.5)*1.368,14.75,3.03,.112,.26,4.37,black)
    step('行政楼 · 石墙条窗与转角挑窗', ax, ay, 21, 111, -63, 17)
    for a in (-90,0,90,180):
        f = wall(ax,ay,a)
        for k in range(10):
            z = 3.18+k*3.8
            for i in range(7):
                u = (i-3)*4.3
                if (a==-90 and i>=2 or a==0 and i<=4) and k<9:
                    if k==8:
                        f(u,14.69,z+.4,3.98,.19,1.34,'587079')
                    continue
                f(u,15.24,z,3.64,.45,1.65,'514c47')
                for j in range(4):
                    f(u+(j-1.5)*.84,15.493,z,.775,.12,1.35,glass[(k+i+j)%4])
                f(u,15.44,z-.88,3.76,.52,.14,'6e645e')
    step('行政楼 · 过梁、门厅与雨篷', ax, ay, 20, 112, -71, 14)
    box(ax,ay,36.92,30.36,30.36,1.39,'806f62')
    box(ax,ay,37.97,30.41,30.41,.91,'887c70')
    box(ax,ay,40.39,30.5,30.5,3.87,'9b9080')
    for a in (-90,0,90,180):
        f = wall(ax,ay,a)
        for j in range(19):
            f((j-9)*1.6,15.262,40.37,.024,.033,3.84,'786d63')
        for z in (38.67,39.94,41.17,42.28):
            f(0,15.258,z,30.54,.038,.04,'786d63')
    box(ax+2,ay-15.55,4.41,14,4.15,.42,'d3cebf')
    box(ax+2,ay-15.55,4.68,14.08,4.26,.13,'706f69')
    for i in range(5):
        box(ax+2+(i-2)*1.42,ay-14.9,2.55,1.31,.18,3.17,'345565')
    for dx in (-4.5,8.5):
        cyl(ax+dx,ay-17,2.52,.23,4.3,silver,16)
    sign('浙 大 宁 波 理 工 学 院', ax-15.33, ay, 40.5, 1.93, 'efe7d6', -90, 'STXINGKA')
    step('行政楼 · 屋顶机房与冷却单元', ax, ay, 32, 88, -54, 35)
    for a in (-90,0,90,180):
        f = wall(ax,ay,a)
        f(0,14.96,42.74,30.56,.62,.88,'9b9080')
        f(0,14.96,43.21,30.62,.68,.11,'d7cfc0')
    box(ax+6.1,ay+5.8,43.62,10.7,9.25,2.89,'a09a8e')
    box(ax+6.1,ay+5.8,45.13,11.1,9.76,.27,'d0cdc6')
    for dx in (-8,-2):
        for dy in (-7,-1):
            box(ax+dx,ay+dy,43.2,5.2,4.7,1.67,'837d79')
            cyl(ax+dx,ay+dy,44.36,1.9,1.30,'b6b3ac',20,1.65)
            cyl(ax+dx,ay+dy,45.04,1.36,.1,'474e4f')
            for i in range(6):
                box(ax+dx,ay+dy,45.13,2.62,.065,.09,silver,i*30)

    tx, ty = -292., -64.
    step('钟楼 · 砌筑石质塔身',tx,ty,22,125,-63,21)
    box(tx,ty,.46,11.4,11.4,.91,granite)
    box(tx+.4,ty,19.44,5.71,9.98,38.62,'84969b')
    for s in (-1,1):
        box(tx,ty+s*4.87,23.42,10.32,.66,46.84,'978876')
        for i in range(29):
            box(tx,ty+s*4.88,.88+i*1.62,10.34,.675,.038,'64584e')
        for j in range(6):
            box(tx-4.16+1.665*j,ty+s*5.211,23.42,.027,.022,46.84,'6a5d54')
    step('钟楼 · 折返楼梯与扶手', tx,ty,21,109,-70,13)
    for s in (-1,1):
        f = wall(tx,ty,-90 if s==-1 else 90)
        for j in range(9):
            z = .68 + j*4.19 + (2.095 if s==1 else 0)
            f(-3.45,3.77,z,2.26,2.68,.33,'cfcec6')
            f(3.45,3.77,z+2.095,2.26,2.68,.33,'cfcec6')
            for k in range(14):
                f(-2.36 + (k+.5)*4.72/14,4.07,z+k*2.095/14,.355,1.76,.22,'d9d9cd')
            for dz,w in ((-.15,.12),(.41,.048),(1.06,.061)):
                bar((tx+s*5.015,ty-s*2.46,z+dz),(tx+s*5.015,ty+s*2.46,z+2.095+dz),w,w*1.6,black)
                for r in (-1,1):
                    f(r*3.49,5.015,z+dz+(r+1)*1.0475,2.11,w,w,black)
            for i in range(7):
                f(-2.39+i*.79,5.01,z+.48+i*2.095/6,.046,.05,1.14,black)
    step('钟楼 · 竖梃与幕墙横档',tx,ty,20,105,-82,9)
    for a in (-90,90):
        f = wall(tx,ty,a)
        for j in range(9):
            f(-3.85+j*.96,3.25,19.43,.875,.08,38.2,glass[j%4])
        for j in range(9):
            f(-5.14+j*1.285,5.18,19.43,.128,.18,38.45,black)
        for j in range(28):
            f(0,5.18,.73+j*4.19/3,10.23,.15,.107,black)
    step('钟楼 · 悬挑檐板与四面钟座', tx,ty,38.7,52,-69,20)
    box(tx,ty,39.25,10.37,10.33,2.02,'8a7c70')
    box(tx,ty,43.26,6.91,9.15,6.37,'c5bfb3')
    box(tx,ty,46.94,11.26,10.57,1.07,'e1ddd4')
    box(tx,ty,47.52,11.52,10.66,.15,'aeb4ae')
    for a in (-90,0,90,180):
        f = wall(tx,ty,a)
        depth = 5.24 if a in (0,180) else 3.49
        f(0,depth,43.23,5.6,.28,6.02,'e6e4dd')
        if a in (0,180):
            f(0,depth,35.5,5.6,.33,9.6,'e6e4dd')
    step('钟楼 · 钟盘、刻度与指针',tx,ty,42.2,33,-56,13)
    for a in (-90,0,90,180):
        cs,sn = round(cos(math.radians(a))),round(sin(math.radians(a)))
        d0 = 5.24 if a in (0,180) else 3.49
        def dial(t,r,d):
            return (tx+sn*(d0+d)+cs*r*sin(t),ty-cs*(d0+d)+sn*r*sin(t),43.25+r*cos(t))
        beam(dial(0,0,.14),dial(0,0,.38),2.31,'514c49',48)
        beam(dial(0,0,.38),dial(0,0,.42),2.20,'fcfaf1',48)
        for i in range(60):
            t = i*pi/30
            major = i%5==0
            bar(dial(t,1.72 if major else 2,.48),dial(t,2.14,.48),
                .14 if major else .042,.14 if major else .042,'242c30')
        for t,r,w,d in ((-1,1.37,.16,.60),(pi/3,1.94,.11,.72)):
            bar(dial(t,-.34,d),dial(t,r,d),w,w,'18262c')
        beam(dial(0,0,.43),dial(0,0,.85),.15,bronze,18)

    step('西广场 · 升旗台与旗杆',-292,0,11,154,-49,24)
    fx,fy = -293.,0.
    for i in range(4):
        box(fx,fy,.21+.16*i,5.8-i*.58,8.1-i*.61,.2,'9c9691')
    cyl(fx,fy,11.74,.138,22.2,silver,16,.07)
    cyl(fx,fy,22.92,.115,.16,'e9c47a',16)
    # Cloth modelled as ripples in space. The stars lie on the same surface.
    def cloth(u,v,offset=0):
        return (fx + min(1,u/9)*.21*sin(.4*u-.064*v)+offset,fy-u*.174,
                22.68-.174*v-.19*(u/30)**1.35+.06*sin(u*.49)*u/30)
    for i in range(30):
        for j in range(5):
            face([cloth(i,j*4),cloth(i,(j+1)*4),cloth(i+1,(j+1)*4),cloth(i+1,j*4)],'d62223')
    for u,v,r in ((5,5,3),(10,2,1),(12,4,1),(12,7,1),(10,9,1)):
        t0 = -pi/2 if r==3 else math.atan2(5-v,5-u)
        for d in (-.022,.022):
            for j in range(10):
                pts = [cloth(u,v,d)]
                for k in (j,j+1):
                    t = t0+k*pi/5
                    rr = r*(.382 if k%2 else 1)
                    pts.append(cloth(u+rr*cos(t),v+rr*sin(t),d))
                face(pts,'ffdc39')

    # The raised library base, the wide flight with a level intermediate
    # terrace and the shallower plinth steps between the three access stairs.
    step('图书馆 · 抬升台基与两侧挡墙', -3,0,2,129,-53,36)
    box(-.8,0,1.97,51.1,51.1,3.94,'746e64')
    box(-.8,0,3.97,51.32,51.48,.20,'b9b6ae')
    for s in (-1,1):
        for i in range(14):
            box(-24.2+i*3.58,s*25.58,2.16,3.51,.19,3.32,'8e877b')
        for i in range(7):
            box(24.81,s*(1.86+i*3.49),1.87,.24,3.29,3.42,'787872')
    step('图书馆 · 西侧大台阶与休息平台', -18,0,2.2,94,-65,25)
    tread = .433
    x0 = -26.46-24*tread-1.68
    for run in range(2):
        start = x0+run*(12*tread+1.68)
        for u,w,count in ((-20.3,7.2,12),(-10.54,12.28,4),(0,8.72,12),
                          (10.54,12.28,4),(20.3,7.2,12)):
            stride = 12//count
            for j in range(count):
                length = stride*tread
                h = .17+.1625*(run*12+(j+1)*stride)
                xx = start+(j+.5)*length
                box(xx,u,h/2,length,w,h,'a9a79f' if count==4 else 'bebeb9')
                box(xx-length/2,u,h-.028,.048,w,.061,'d5d4ca')
                if j==1 and count==4:
                    box(xx,u,h+.051,.95,4.8,.11,'66625d')
                    box(xx,u,h+.158,.81,4.62,.17,'69844a')
        if run==0:
            box(start+12*tread+.84,0,1.06,1.68,47.88,2.12,'bdbab0')
        for s in (-1,1):
            for j in range(12):
                h = .95+.1625*(run*12+j)
                box(start+tread*(j+.5),s*24.2,h/2,tread,.61,h,'837f78')
            bar((start,s*24.2,.95+1.95*run),(start+12*tread,s*24.2,2.90+1.95*run),
                .67,.16,'cdc9bd')
            if run==0:
                box(start+12*tread+.84,s*24.2,1.46,1.69,.67,2.92,'9f9b93')
    step('图书馆 · 架空门厅的结构柱网',-10,0,5.3,92,-77,18)
    for x in (-22.15,-14.75,-7.4,0,7.4,14.75,22.15):
        for y in (-21.1,-14,-7,0,7,14,21.1):
            if abs(x)>21 and abs(y)<20:continue
            box(x,y,6.22,.92,.91,4.36,'a6a39a')
    box(0,0,8.31,48.78,47.9,.33,recess)
    step('图书馆 · 首层玻璃、入口门框与雨篷',-15,0,6,79,-84,10)
    box(0,0,6.22,40.62,34.21,4.38,'59717b')
    for angle in (-90,90,0,180):
        f = wall(0,0,angle)
        d = 20.31 if angle in (-90,90) else 17.1
        w = 34.21 if angle in (-90,90) else 40.62
        count = round(w/1.28)
        for i in range(count):
            f(-w/2+(i+.5)*w/count,d+.04,6.19,w/count-.07,.12,4.19,
              ('a6babd','bac8c6','8fa8b1','9db7bd')[i%4])
            f(-w/2+i*w/count,d+.12,6.19,.078,.18,4.19,black)
        for z in (4.21,5.33,7.03,8.14):
            f(0,d+.13,z,w,.17,.082,black)
    box(-21.14,8.43,6.2,2.4,8.7,4.2,'8a5443')
    for i in range(15):
        box(-22.373,4.57+i*.538,6.2,.081,.26,4.12,'9f6552')
    for i in range(6):
        y = (i-2.5)*1.16
        box(-21.12,y,5.38,1.64,1.16,2.64,black)
        box(-21.98,y,5.38,.11,1.04,2.47,'4e6d7a')
        box(-22.112,y+.4,5.36,.074,.055,.72,silver)
    box(-21.87,0,6.84,3.21,8.18,.21,'a6a49b')
    for i in range(4):
        box(-21.87,(i-1.5)*2.48,6.7,3.21,.094,.13,bronze)
    step('图书馆 · 阅览层体量与深窗底墙', 0,0,23,140,-60,21)
    zbase, pitch = 8.36, 5.33
    ztop = zbase+7*pitch+1.02
    box(0,0,(zbase+ztop)/2,44.61,44.16,ztop-zbase,ochre)
    for i in range(7):
        box(0,0,zbase+i*pitch+.08,44.92,44.49,.17,'a96548')
    # Red screens are segmented around the openings. Both the vertical slots
    # and the large reading-room recesses have genuine reveals, not decals.
    def screen(angle, openings, label):
        group(label)
        f = wall(0,0,angle)
        front = angle in (-90,90)
        out = 24.5 if front else 24
        back = 22.30 if front else 22.07
        half = 24 if front else 22.29
        pitch_u = 2.714 if front else 2.52
        for level in range(7):
            bottom = zbase+pitch*level
            top = bottom+pitch+(1.02 if level==6 else 0)
            z = bottom+.77
            # Longitude along the wall, base height and head height.
            gaps = []
            for ua,ub,lo,hi in openings.get(level,[]):
                gaps.append((ua,ub,bottom+lo,bottom+hi,True))
            for k in range(17 if level%2 else 16):
                u = pitch_u*(k-(8 if level%2 else 7.5))
                if any(a-.59<u<b+.59 for a,b,_,_,_ in gaps):
                    continue
                gaps.append((u-.505,u+.505,z,bottom+pitch+.01,False))
            gaps.sort()
            def fill(a,b,za,zb):
                if b-a>.001 and zb-za>.001:
                    f((a+b)/2,(out+back)/2,(za+zb)/2,b-a,out-back,zb-za,brick)
            last = -half
            for a,b,lo,hi,broad in gaps:
                fill(last,a,bottom,top)
                fill(a,b,bottom,lo)
                fill(a,b,min(top,hi),top)
                last = b
                mid = (a+b)/2
                if broad:
                    f(mid,back+.046,(lo+hi)/2,b-a,.092,hi-lo,ochre)
                    f(mid,(back+out)/2,lo+.038,b-a,out-back,.08,'ad7146')
                    count = max(1,round((b-a)/3.02))
                    offsets = [a+(k+.5)*(b-a)/count for k in range(count)]
                    depth = back+.154
                else:
                    f(mid,out-.41,(lo+hi)/2,b-a,.48,hi-lo,recess)
                    offsets = [mid]
                    depth = out-.132
                for u in offsets:
                    h = min(hi-lo-.12,3.27)
                    zc = lo+.06+h/2
                    f(u,depth,zc,.915,.083,h,'794b39' if broad else '703732')
                    tone = ('cbd6d4','e7d6b9','dbe0d9','d1d8da')[(level+int(u*5))%4]
                    f(u,depth+.05,zc,.805,.064,h-.085,tone)
                    for dz in (-h*.19,h*.19):
                        f(u,depth+.089,zc+dz,.84,.043,.046,'a6a7a1')
                    if (int(u*10)+level)%4==0:
                        f(u,depth+.092,zc-h*.354,.74,.042,h*.24,'69828b')
                    f(u,depth+.073,lo+.03,.967,.24,.076,'d4c7b2')
            fill(last,half,bottom,top)
    # The west facade, digitised by bay from the axial photo. Horizontal cuts
    # at the foot, shoulder and crown are characteristic of the building.
    west = {0:[(-12.24,12.24,1.84,4.55)],1:[(-24,-4.32,.14,3.17)],
            2:[(-12.24,-4.32,.71,3.85)],3:[(-12.24,-4.32,.67,3.73)],
            4:[(-12.24,-4.32,.77,5.33)],5:[(-12.24,-4.32,0,3.88)],
            6:[(-12.24,12.24,.83,4.36)]}
    step('图书馆 · 西立面错列竖窗与赭黄凹廊',0,0,23,119,-84,11)
    screen(-90,west,'图书馆 · 西立面红陶围护及窗套')
    step('图书馆 · 北立面采光窗与阅览室开口',0,0,23,134,-118,19)
    north = {0:[(-22.29,-9,1.35,4.58)],
             1:[(-22.29,-9,.14,3.17),(-2,12,.8,5.33)],
             2:[(-2,12,0,4.08)]}
    screen(180,north,'图书馆 · 北立面红陶围护及窗套')
    step('图书馆 · 东侧窗带与背立面',0,0,23,146,-188,26)
    east = {0:[(-10.94,10.94,1.8,4.41)],1:[(-6,7,.56,4.33)],
            4:[(-22.45,-5.15,.89,4.28)],6:[(-21,2,.48,4.25)]}
    screen(90,east,'图书馆 · 东立面红陶围护及窗套')
    step('图书馆 · 南侧书库与退台窗洞',0,0,23,136,21,23)
    south = {0:[(-15.48,8.5,1.46,4.53)],1:[(-15.48,-6.44,.51,5.33)],
             2:[(-15.48,-6.44,0,3.82)],4:[(5.58,22.29,.8,4.35)]}
    screen(0,south,'图书馆 · 南立面红陶围护及窗套')
    step('图书馆 · 屋面防水层与女儿墙',0,0,38,119,-26,43)
    box(0,0,ztop+.04,48.9,47.95,.142,'a59d91')
    for a in (-90,0,90,180):
        f = wall(0,0,a)
        d = 24.32 if a in (-90,90) else 23.82
        w = 47.99 if a in (-90,90) else 48.28
        f(0,d,ztop+.32,w,.36,.84,brick)
        f(0,d,ztop+.76,w,.39,.07,'ce8270')
        f(0,d-2.18,ztop+.16,w-4.44,.16,.11,'70655c')
    for j in range(-5,6):
        box(0,j*3.81,ztop+.119,43.3,.042,.028,'837b73')
        box(j*3.91,0,ztop+.119,.042,42.27,.028,'837b73')
    step('图书馆 · 屋面机房与空调百叶',0,0,43.5,97,-45,42)
    for i in range(4):
        x = -11+i*7.1
        box(x,17.74,ztop+1.32,6.45,4.39,2.4,'658087')
        box(x,17.74,ztop+2.54,6.68,4.61,.17,'d3d8d1')
        for j in range(6):
            box(x,17.74,ztop+.39+.36*j,6.49,4.48,.064,'93a7a4')
        for j in (-1,1):
            cyl(x+j*1.62,17.74,ztop+2.67,1.18,.16,'4d5b5c',20)
            for k in range(5):
                box(x+j*1.62,17.74,ztop+2.79,2.1,.069,.081,silver,k*36)
    for x,y,w,d in ((17.71,-7.15,5.88,13.25),(-16.74,9.82,5.48,6.77)):
        box(x,y,ztop+1.2,w,d,2.32,brick)
        box(x,y,ztop+2.44,w+.21,d+.19,.21,'ba8f7b')
    step('图书馆 · 五座锥形采光天窗',0,0,43,96,-64,36)
    lanterns = [(0,0,6.3,3.41,9.58,32)]
    lanterns += [(i*7.09,j*7.09,3.13,1.56,6.98,20) for i in (-1,1) for j in (-1,1)]
    for x,y,r,rt,h,n in lanterns:
        cyl(x,y,ztop+.38,r+.26,.53,'7e685b',n)
        cyl(x,y,ztop+.57+h/2,r,h,'c9c3ad',n,rt)
        cyl(x,y,ztop+.61+h,rt+.08,.17,'afa68f',n)
        cyl(x,y,ztop+.74+h,rt-.11,.12,'dbe0dc',n)
    step('图书馆 · 天窗径向金属肋与箍环',0,0,47.2,75,-92,28)
    for x,y,r,rt,h,n in lanterns:
        for i in range(n):
            t = i*2*pi/n
            beam((x+r*cos(t),y+r*sin(t),ztop+.56),
                 (x+rt*cos(t),y+rt*sin(t),ztop+h+.61),.075,'887e6d',6)
        for f in (.08,.45,.84):
            rr = r+(rt-r)*f
            cyl(x,y,ztop+.57+f*h,rr+.06,.096,'aaa18f',n)
    step('图书馆 · 入口馆名与台阶灯带',-18,0,7.75,64,-86,11)
    sign('图 书 馆',-24.572,0,9.24,1.19,'552f24',-90,'simkai')
    for y in (-23,23):
        for z,xx in ((.91,x0+1.73),(2.87,x0+8.61)):
            box(xx,y,z+.06,.67,.95,.155,'a6a198')
            box(xx-.35,y,z+.072,.044,.73,.093,'f1da9a')
    step('图书馆 · 收边与屋角避雷针',0,0,28,147,-113,15)
    for x in (-24.22,24.22):
        for y in (-23.67,23.67):
            cyl(x,y,ztop+1.34,.043,1.42,silver,8)
            cyl(x,y,ztop+2.12,.067,.15,white,8)
