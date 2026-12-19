from kit import *
import random
from sitework import G
from math import sqrt
rng=random.Random(6518);rnd=rng.uniform;pick=rng.choice
a=(1+sqrt(5))/2
coords=[(-1,a,0),(1,a,0),(-1,-a,0),(1,-a,0),(0,-1,a),(0,1,a),(0,-1,-a),(0,1,-a),(a,0,-1),(a,0,1),(-a,0,-1),(-a,0,1)]
tri=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
def crown(x,y,z,w,d,h,c):
    add([(x+u*.56*w*rnd(.85,1.15),y+v*.56*d*rnd(.85,1.15),z+r*.56*h*rnd(.85,1.15)) for u,v,r in coords],tri,c)
greens=[('486c49','678c4d','709d55'),('326853','558450','619c61'),('508552','829f4a','91b952'),('43795a','649967','80ac5c'),('57793e','759641','9ab958'),('396950','4b8357','65905a')]
count=0
def tree(x,y,h,kind='dec'):
    global count
    count+=1
    r=h*rnd(.29,.45)
    cyl(x,y,h*.29,h*.026,h*.58,'685342',7,h*.012)
    if kind=='pine':
        for j in range(3):cyl(x,y,h*(.46+.15*j),h*(.19-.037*j),.5*h,['2e634f','40785b','578955'][j],9,.09)
        return
    pal=pick(greens)
    if kind=='flower':pal=pick([('b96f6e','e2a09b','f5c5c2'),('ce9190','e8b6b4','f2d9ca'),('ebbbb0','ffddd0','fff1df')])
    if kind=='willow':pal=('75964e','9fb84b','9cc867')
    if kind=='gold':pal=('c7903f','e0a947','eec44e')
    crown(x,y,h*.73,r*.92,r*.9,h*.32,pal[1])
    t=rnd(0,pi)
    for i in range(4):
        a=i*pi/2+t;dx=r*.5*cos(a);dy=r*.5*sin(a)
        z=h*rnd(.51,.77)
        beam((x,y,h*.32),(x+dx,y+dy,z),h*.011,'715442',5)
        crown(x+dx,y+dy,z,r*.63,r*.63,h*.213,pal[i%3])
        if kind=='willow':
            for j in [-.38,0,.38]:
                u=x+r*cos(a+j)*.89;v=y+r*sin(a+j)*.89
                crown(u,v,h*.42,r*.34,r*.32,h*.32,pal[1 if j else 2])
def greenspace():
    import kit
    # Conservative footprints keep planting off buildings and out of the playing fields.
    bounds=[]
    for o in kit.objects:
        if o.get('分区','')[:2] not in ('02','03','04','05','07','08','09'):continue
        b=[o.matrix_world @ Vector(v) for v in o.bound_box]
        x0,y0,z0=map(min,zip(*b));x1,y1,z1=map(max,zip(*b))
        if z1<2 or (x1-x0)*(y1-y0)>8500:continue
        bounds.append((x0-2,y0-2,x1+2,y1+2))
    fields=[(1242,841,1452,1219),(1199,1077,1241,1196),(1467,895,1566,1068),(1452,1032,1596,1265),(1397,1168,1441,1253),(1102,1439,1246,1519),(1171,1512,1243,1583),(1256,1503,1423,1639)]
    zones=[[] for i in range(6)]
    for x,y in G['plants']:
        if abs(y)<43 and -575<x<298:continue
        if abs(x+46)<9 and abs(y-93)<9 or abs(x+36)<9 and abs(y+112)<9:continue
        if any(l<x<r and b<y<t for l,b,r,t in bounds):continue
        u=1090+(x*.563+y*.157)/.341618;v=1299+(x*.157-y*.563)/.341618
        if any(l<u<r and b<v<t for l,b,r,t in fields):continue
        if -272<x<-154 and -231<y<-93 or -210<x<-118 and 92<y<130:continue
        if x<-343:k=0
        elif x>276:k=5
        elif y>278:k=1
        elif x>23:k=4
        elif y>0:k=2
        else:k=3
        zones[k].append((x,y))
    for j,(name,v) in enumerate([('西侧公园',(-435,60,0,1100,-63,45)),('北岸绿带',(-23,328,4,892,-12,44)),('竺园与北教',(-152,162,4,562,-26,43)),('随园与南教',(-145,-148,3,524,-36,48)),('运动区与河畔',(147,92,3,890,-39,41)),('宿舍庭院',(331,46,3,1000,-64,43))]):
        step(name+' · 按影像绿地分布种植乔木',*v)
        for i,(x,y) in enumerate(zones[j]):
            if i%72==0:group(name+' · 林带 '+str(1+i//72))
            kind='dec'
            if 245<x<288 or 270<y<323 and x>0:kind='willow'
            elif rnd(0,1)<.18:kind='pine'
            elif rnd(0,1)<.043:kind='gold'
            tree(x,y,rnd(5.9,11.9) if j!=5 else rnd(4.6,7.3),kind)
    step('南教庭院 · 樱花树阵与花篱',-215,-163,7,217,-39,39)
    for y in [-202,-214,-226]:
        group('南教 · 花径 '+str(y))
        for x in range(-260,-159,10):
            if y==-202 and x>-185:continue
            tree(x,y,5.6+rnd(-.6,.8),'flower')
            box(x,y,.46,8.4,3.6,.79,pick(['9fae55','a6503d','abbe60']))
    for y in [-110,-123,-136,-152,-169,-186]:
        for x in [-260,-249]:
            tree(x,y,rnd(4.6,6.7),'flower')
    step('北教中庭 · 几何花坛与绿篱',-168,112,5,142,-12,50)
    for j in range(4):
        for i in range(5):
            x=-199+i*16;y=97+j*5
            if y>119-i*3.5:continue
            box(x,y,.33,14,4,.6,'9a573d' if i%2==j%2 else '75a141')
            for k in range(7):crown(x-6+k*2,y,.68,1.24,1.56,.75,'638e39' if (i+j)%2 else 'a2583c')
    step('紫金港路和玉泉路 · 香樟行道树',-14,1,4,743,-14,35)
    for s in [-1,1]:
        group('中轴 · 香樟林带')
        for x in range(-254,270,8):
            if -52<x<42 or abs(x+130)<6 or abs(x+220)<7:continue
            tree(x,40*s,rnd(7.6,11))
            if x<158 and (x<-70 or x>72):tree(x,25*s,rnd(6,8))
    step('西门入口 · 环路树列与绿化隔离带',-328,0,7,218,-65,32)
    for s in [-1,1]:
        for x in range(-559,-348,9):
            tree(x,11*s,rnd(6.3,9))
            box(x,11*s,.56,9,2.84,.83,'658d45')
        for y in range(48,264,8):
            tree(-324,y*s,rnd(7,12),'pine' if y%3 else 'dec')
    step('湖滨路 · 垂柳、花灌木和岸线细节',261,64,1,346,-43,38)
    for i in range(16):
        x=267 if i<7 else 263-i*.88
        y=45-i*14
        if any(abs(y-a)<8 for a in [58,32,-31,-60]):continue
        if y<0:x=265+(y+30)*.117-4
        tree(x,y,rnd(5.6,9),'willow')
        for k in range(6):
            crown(x,y-5+2*k,.6,1.3,1.3,1.04,pick(['80ae55','668e4c','86ad38']))
    sc['乔木数量']=count

