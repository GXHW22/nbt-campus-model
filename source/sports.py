"""Campus athletics and outdoor courts. The stadium is north-aligned in the aerial image."""
import math
from kit import *

WHITE = 'fdfbf0'
TRACK = 'c35446'
SLATE = '466575'
STEEL = 'abc0c4'
FENCE = '245c59'
SILVER = 'e0e5de'
RED = 'ee5d28'
ANGLE = math.degrees(math.atan2(.157, .563))


class Ground:
    def __init__(self,u,v,a=ANGLE):
        self.x,self.y=P(u,v)
        self.a=a
        self.c=math.cos(math.radians(a))
        self.s=math.sin(math.radians(a))

    def p(self,x,y,*z):
        return (self.x+self.c*x-self.s*y,self.y+self.s*x+self.c*y,*z)

    def b(self,x,y,z,w,d,h,col):
        box(*self.p(x,y,z),w,d,h,col,self.a)

    def outline(self,x,y,w,d,z=.22,t=.13,col=WHITE):
        for s in (-1,1):
            self.b(x+s*w/2,y,z,t,d+t,.01,col)
            self.b(x,y+s*d/2,z,w,t,.01,col)

    def path(self,pts,z,h,col):
        poly([self.p(*pt) for pt in pts],z,h,col)

    def arc(self,x,y,r,lo,hi,z,t=.13,col=WHITE,n=32):
        prev=None
        for j in range(n+1):
            a=math.radians(lo+(hi-lo)*j/n)
            pts=[self.p(x+rad*math.cos(a),y+rad*math.sin(a),z)
                 for rad in (r-t/2,r+t/2)]
            if prev:
                face([*prev,*reversed(pts)],col)
            prev=pts

    def rod(self,a,b,r=.043,col=STEEL,n=6):
        beam(self.p(*a),self.p(*b),r,col,n)

    def shot(self,name,x,y,z,w,az,el):
        step(name,*self.p(x,y,z),w,self.a+az,el)

    def screen(self,x,y,x1,y1,h=3.8):
        # Welded-wire backstops with horizontal straining wires and kick boards.
        n=math.ceil(math.hypot(x1-x,y1-y)/2.9)
        for i in range(n+1):
            xx=x+(x1-x)*i/n
            yy=y+(y1-y)*i/n
            self.b(xx,yy,h/2+.2,.081,.081,h,FENCE)
        for level in range(11):
            zz=.2+h*level/10
            bar(self.p(x,y,zz),self.p(x1,y1,zz),.055,
                .17 if not level else (.09 if level==10 else .022),FENCE)
        for i in range(n):
            xx=x+(x1-x)*(i+.5)/n
            yy=y+(y1-y)*(i+.5)/n
            self.b(xx,yy,h/2+.2,.031,.031,h,FENCE)


def pitch(g):
    g.shot('北田径场 · 直道与双圆心弯道',-4,0,0,308,61,55)
    # 84.39 m straights, 36.50 m inner radius. The 100 m lanes continue at the west.
    half=42.195
    def oval(r):
        return [(r*math.cos(math.pi*j/90),s*half+r*math.sin(math.pi*j/90))
                for s,start in ((1,0),(-1,90)) for j in range(start,start+91)]
    g.path(oval(48),0,.15,'659f9c')
    g.path([(-67,-117),(-28,-128),(12,-92),(28,-78),(-14,-43),(-67,-43)],0,.14,'519f9c')
    g.path(oval(47.25),.15,.028,TRACK)
    g.b(-41.55,0,.169,11.2,146,.024,TRACK)
    g.b(-55,0,.13,15,147,.05,'aebabe')
    g.b(50,0,.075,5.2,69,.15,'ac9b86')
    g.b(50,0,.16,1.4,54,.03,TRACK)
    for k in (-1,1):
        g.b(50,29*k,.163,3.2,7.3,.04,'e8cf9b')
        g.b(50,23*k,.189,1.45,.25,.02,WHITE)
        g.b(-16+12*k,-107,.17,7,3.5,.06,'d7b992')
    g.shot('八条分道线 · 起跑和接力标记',-3,0,0,270,75,61)
    for j in range(9):
        r=36.5+1.22*j
        wt=.19 if j in (0,8) else .126
        for k in (-1,1):
            g.b(k*r,0,.206,wt,half*2 if k==1 else 144,.012,WHITE)
        g.arc(0,half,r,0,180,.212,wt,WHITE,96)
        g.arc(0,-half,r,180,360,.212,wt,WHITE,96)
        if j==8: continue
        # Winding starts, short exchange-zone ticks, painted starting numbers.
        rr=r+.61
        for angle in (6,37,65,117,142,177,180+10*j):
            t=math.radians(angle)
            sy=1 if angle<180 else -1
            for a,b in [(r,r+1.22)] if angle>=180 else [(r,r+.32),(r+.90,r+1.22)]:
                bar(g.p(a*math.cos(t),sy*half+a*math.sin(t),.214),
                    g.p(b*math.cos(t),sy*half+b*math.sin(t),.214),.128,.01,
                    WHITE if angle>=180 else 'f0ca6b')
        segments=('bc','abged','abgcd','fgbc','afgcd','afgcde','abc','abcdefg')[j]
        for letter,x,y,w,d in [('a',0,1,.62,.11),('b',.29,.5,.11,1),('c',.29,-.5,.11,1),
                                ('d',0,-1,.62,.11),('e',-.29,-.5,.11,1),('f',-.29,.5,.11,1),
                                ('g',0,0,.62,.11)]:
            if letter in segments:g.b(-rr+x,44.2+y,.221,w,d,.012,WHITE)
    for y in (-57.805,half,half+.4):g.b(-41.38,y,.216,9.78,.13,.01,WHITE)
    for y in (-44,-11,13,22):
        for i in range(8):g.b(-37.1-1.22*i,y,.215,.37,.14,.01,'77d5cf')

    g.shot('足球场 · 深浅相间的草皮',0,0,0,228,81,60)
    g.b(0,0,.204,70.3,107.5,.036,'4b853e')
    for i in range(20):
        g.b(0,(i-9.5)*5.25,.227,68,5.25,.018,'73ad51' if i%2 else '548f43')
    g.shot('足球场 · 中圈、禁区与球门',0,0,0,206,86,56)
    g.outline(0,0,68,105,.251,.17)
    g.b(0,0,.251,68,.16,.01,WHITE)
    g.arc(0,0,9.15,0,360,.262,.17,WHITE,64)
    cyl(*g.p(0,0,.253),.24,.024,WHITE,16)
    for s in (-1,1):
        for w,d in ((40.32,16.5),(18.32,5.5)):
            g.b(0,s*(52.5-d),.252,w,.17,.01,WHITE)
            for t in (-1,1):g.b(w*t/2,s*(52.5-d/2),.252,.17,d,.01,WHITE)
        cyl(*g.p(0,s*41.5,.249),.22,.02,WHITE,12)
        a=270 if s==1 else 90
        g.arc(0,s*41.5,9.15,a-53,a+53,.261,.17)
        group('北操场 · '+('北端' if s>0 else '南端')+'球门与角旗')
        for t in (-1,1):
            x=t*3.66
            g.rod((x,s*52.5,.25),(x,s*52.5,2.69),.085,WHITE)
            g.rod((x,s*54.7,.25),(x,s*53.8,2.69),.054,WHITE)
            g.rod((x,s*52.5,2.69),(x,s*53.8,2.69),.054,WHITE)
            g.rod((34*t,52.5*s,.25),(34*t,52.5*s,1.82),.033,WHITE)
            face([g.p(34*t,52.5*s,1.82),g.p(34*t+.58,52.5*s+.18,1.62),
                  g.p(34*t,52.5*s,1.38)],RED)
        g.rod((-3.66,s*52.5,2.69),(3.66,s*52.5,2.69),.082,WHITE)
        for i in range(25):
            x=i*.305-3.66
            g.rod((x,s*54.7,.25),(x,s*53.8,2.69),.017,SILVER,4)
        for i in range(9):
            y=s*(54.7-.1125*i)
            g.rod((-3.66,y,.25+.305*i),(3.66,y,.25+.305*i),.018,SILVER,4)


def grandstand(g):
    g.shot('西看台 · 混凝土阶梯和疏散通道',-59,0,3,185,77,36)
    g.b(-59.35,0,.98,15.7,143,1.96,'c6c8be')
    for i in range(16):
        x=-52.5-.9*i
        z=2.04+.36*i
        g.b(x,0,(1.86+z)*.5,.9,142,z-1.86,'b3bec1')
        for y in (-71.5,71.5):
            g.b(x,y,(z+.48)/2,.91,.95,z+.48,WHITE)
    g.b(-66.9,0,4.07,.55,143,8.14,SILVER)
    for y in (-57,-38,-19,0,19,38,57):
        g.b(-67.24,y,2.03,.16,5.3,3.87,SLATE)
        g.b(-67.7,y,4.11,1.18,6,.22,SILVER)
    for y in (-14,14):
        g.b(-51.43,y,1.03,.24,2.9,2.03,'263639')
        g.b(-51,y,2.12,1.25,3.6,.22,SILVER)

    g.shot('蓝色分区坐席与主席台',-57,0,4,166,91,27)
    for j,y in enumerate((-61.5,-44,-26.5,-9,9,26.5,44,61.5)):
        group('看台座席 · %02d'%(j+1))
        for i in range(16):
            x=-52.5-.9*i
            z=2.04+.36*i
            # Long strips with visible breaks at each seating bay.
            for k in range(4):
                yy=y+(k-1.5)*4
                if abs(yy)<4.2 and i>=9:continue
                if abs(abs(yy)-38)<2.3 and i>=9:continue
                g.b(x,yy,z+.113,.51,3.93,.225,'70b9d2' if i%4 else '539dc7')
                g.b(x-.24,yy,z+.34,.072,3.93,.34,'599ec1')
    group('看台栏杆与出入口')
    g.b(-51.55,0,1.56,2.5,24,3.12,'a7bdc6')
    for y in (-38,0,38):
        g.b(-61,y,6.85,.58,3.5,2.2,'365560')
        g.b(-61,y,8.1,1,4.3,.34,WHITE)
    for x,z,l in ((-67,7.8,141),(-51.43,2.01,141),(-50.41,3.12,24)):
        for h in (.5,1.01):g.rod((x,-l/2,z+h),(x,l/2,z+h),.055,SILVER)
        for i in range(-int(l/4),int(l/4)+1):g.b(x,i*2,z+.51,.08,.08,1.02,SILVER)
    g.shot('主席台 · 双柱和分叉钢桁架',-58,0,7,66,102,25)
    for y in (-9.7,9.7):
        for x in (-64,-58,-52):
            g.rod((x,y,.6),(x,y,12.2),.218,SILVER,10)
            for s in (-1,1):
                g.rod((x,y,9.5),(x+1.2*s,y+2.2*s,12.65),.108,SILVER)
        g.rod((-66,y,12.2),(-49,y,12.2),.18,SLATE)
    g.shot('三联波浪形雨棚',-58,0,8,77,72,19)
    # Three staggered corrugated roof leaves, each supported by a steel wave truss.
    for k in range(3):
        group('主席台 · 雨棚第%d跨'%(k+1))
        x=-67.2+6.1*k
        def wave(y):
            return 13.25+.95*k+.62*math.cos(2*math.pi*y/10)
        for j in range(60):
            y=-15+.5*j
            y1=y+.5
            z,z1=wave(y),wave(y1)
            bar(g.p(x+3.16,y,z),g.p(x+3.16,y1,z1),6.32,.21,'eff1ec')
            for xx in (x,x+6.32):
                bar(g.p(xx,y,z-.13),g.p(xx,y1,z1-.13),.14,.43,WHITE)
                g.rod((xx,y,z-.69),(xx,y1,z1-.69),.044,SLATE)
                g.rod((xx,y,z-.17),(xx,y1,z1-.69),.038,SLATE)
            if j%6==0:g.rod((x,y,z-.48),(x+6.32,y,z-.48),.085,SLATE)
        for s in (-1,1):
            g.rod((x+3.16,s*9.7,12.1),(x+3.16,s*9.7,wave(s*9.7)-.13),.16,SLATE)
    g.shot('场边照明灯塔与球门后挡网',-34,0,6,211,77,31)
    for s in (-1,1):
        y=72*s
        cyl(*g.p(-52,y,10.65),.32,21.3,STEEL,12,.179)
        g.b(-52,y,21.46,.34,4.4,2.5,SLATE)
        for i in range(5):
            for j in range(3):
                g.b(-51.65,y+(i-2)*.85,21.46+.82*(j-1),.49,.72,.72,'819599')
                g.b(-51.39,y+(i-2)*.85,21.46+.82*(j-1),.06,.58,.58,'ffefca')
    for side in (-1,1):
        g.screen(-13,side*56,13,side*56,4)


def basketball(g):
    g.b(0,0,.09,19.6,32.65,.18,'d88973')
    g.b(0,0,.181,15,28,.026,'5fa894')
    g.outline(0,0,15,28)
    g.b(0,0,.216,15,.115,.012,WHITE)
    cyl(*g.p(0,0,.205),1.8,.018,'d88973',36)
    g.arc(0,0,1.8,0,360,.232,.105)
    for s,a in ((1,270),(-1,90)):
        g.b(0,s*11.1,.204,4.9,5.8,.017,'ce765f')
        g.outline(0,s*11.1,4.9,5.8,.225,.105)
        g.arc(0,s*8.2,1.8,0,360,.23,.105)
        g.arc(0,s*12.425,6.75,a-77.85,a+77.85,.23,.12)
        g.arc(0,s*12.425,1.25,a-90,a+90,.23,.095)
        for t in (-1,1):
            g.b(t*6.6,s*12.5,.222,.12,3,.01,WHITE)
            for j in range(4):
                g.b(t*2.59,s*(9+j),.223,.32,.096,.01,WHITE)


def hoops(g):
    for s in (-1,1):
        g.b(0,15.25*s,.45,1.08,1.58,.5,'206a66')
        g.b(0,15*s,1.94,.27,.29,2.8,'21605f')
        g.b(0,13.9*s,3.33,.19,2.5,.23,'237366')
        g.rod((0,15*s,2.2),(0,13.05*s,3.34),.075,'237366')
        g.b(0,12.8*s,3.67,1.83,.1,1.08,'ddf3ea')
        for t in (-1,1):
            g.b(t*.305,12.738*s,3.49,.042,.03,.46,'a74438')
            g.b(0,12.738*s,3.49+t*.23,.66,.028,.042,'a74438')
        g.b(0,12.697*s,3.25,.16,.24,.065,RED)
        def hoop(i,z,r):
            return (r*math.sin(i*math.pi/8),12.425*s+r*math.cos(i*math.pi/8),z)
        for i in range(16):
            g.rod(hoop(i,3.25,.23),hoop(i+1,3.25,.23),.024,RED)
            if i%2==0:
                g.rod(hoop(i,3.24,.23),hoop(i+1,2.84,.14),.013,WHITE,4)
                g.rod(hoop(i,2.84,.14),hoop(i+2,2.84,.14),.013,WHITE,4)


def court_banks():
    banks=[
        ('看台西侧',[(1220,1109,2)],(1220,1137),123),
        ('体育馆南侧',[(1490,926,3),(1524,955,2)],(1508,981),164),
        ('湖滨路西侧',[(1574,1066,2),(1540,1122,3),(1506,1122,3),(1473,1173,2)],
         (1525,1157),228)]
    for i,(title,cols,center,span) in enumerate(banks):
        step(title+' · 篮球场面层与标线',*P(*center),0,span,55,58)
        courts=[]
        for u,v,n in cols:
            for k in range(n):
                g=Ground(u,v+56*k)
                courts.append(g)
                group('%s · 篮球场 %02d'%(title,len(courts)))
                basketball(g)
        if not i:
            courts[0].shot('篮架、篮板与篮网',0,-10,1.8,35,38,24)
        else:
            step(title+' · 篮架与端线护网',*P(*center),2,span*.88,63,38)
        for j,g in enumerate(courts):
            group('%s · 球架 %02d'%(title,j+1))
            hoops(g)
        for u,v,n in cols:
            g=Ground(u,v)
            g.screen(-9.34,16.14,9.34,16.14,3.3)
            g.screen(-9.34,16.53-n*32.73,9.34,16.53-n*32.73,3.3)
            for k in range(n-1):
                y=-16.34-k*32.73
                g.screen(-8.1,y,8.1,y,2.6)
    g=Ground(1420,1210)
    g.shot('五人制足球场与围网',0,0,1,77,53,47)
    g.b(0,0,.084,21.6,44,.168,'419766')
    for j in range(10):
        g.b(0,4*j-18,.18,19,4,.044,'569e52' if j%2 else '7bb954')
    g.outline(0,0,19,40)
    g.arc(0,0,3,0,360,.227,.115)
    g.b(0,0,.228,19,.12,.012,WHITE)
    for s in (-1,1):
        g.arc(0,20*s,6,90+90*s,270+90*s,.226,.11)
        g.screen(s*10.62,-21.8,s*10.62,21.8,4.2)
        g.screen(-10.62,21.8*s,10.62,21.8*s,4.2)
        for t in (-1,1):
            g.b(t*1.5,20*s,1.21,.119,.119,2.05,WHITE)
            g.rod((t*1.5,20*s,2.2),(t*1.5,21.5*s,.2),.054,WHITE)
        g.b(0,20*s,2.22,3.12,.12,.12,WHITE)


def net(g,w,h):
    for s in (-1,1):
        cyl(*g.p(s*w,0,.24+h*.5),.084,h+.12,FENCE,8)
    for i in range(7):
        g.b(0,0,h+.19-i*.143,2*w,.038,.055 if i==0 else .025,WHITE if i==0 else SLATE)
    for i in range(45):
        g.b(w*(i/22-1),0,h-.246,.029,.032,.866,SLATE)


def tennis(g):
    g.b(0,0,.09,18.5,36,.18,'487ca5')
    g.b(0,0,.19,10.98,23.78,.025,'758bb8')
    g.outline(0,0,10.97,23.77,.228,.12)
    g.outline(0,0,8.23,23.77,.226,.111)
    for s in (-1,1):
        g.b(0,6.4*s,.228,8.23,.117,.012,WHITE)
        g.b(0,11.64*s,.228,.11,.49,.012,WHITE)
        g.screen(-9.21,17.87*s,9.21,17.87*s,4)
    g.b(0,0,.23,.11,12.8,.012,WHITE)
    net(g,6.4,1.01)


def volleyball(g,col):
    g.b(0,0,.19,9,18,.023,col)
    g.outline(0,0,9,18,.229,.12)
    for y in (-3,0,3):
        g.b(0,y,.23,9,.12,.012,WHITE)
    net(g,5.35,2.37)


def southern():
    for i,(u,v) in enumerate(((1141,1478),(1207,1546))):
        g=Ground(u,v)
        g.shot('南运动区 · '+('西' if not i else '东')+'侧网球双场',0,0,1,103,14,56)
        for s in (-1,1):
            group('网球场 %02d'%(2*i+(1 if s<0 else 2)))
            tennis(Ground(u+s*16,v))
            g.screen(s*18.46,-17.8,s*18.46,17.8,3.5)
    g=Ground(1220,1481)
    g.shot('南运动区 · 红土色排球场',0,0,1,101,12,49)
    g.b(0,0,.09,22.75,39,.18,'d99973')
    for s in (-1,1):
        t=Ground(1220,1481+s*16.7)
        volleyball(t,'c66f5d')
        g.screen(-11.24,19.38*s,11.24,19.38*s,3)
    g=Ground(1340,1584,1.2)
    g.shot('原南操场 · 北侧保留弯道',0,22,0,148,8,56)
    # The former straight track is occupied by the new dormitory.
    top=[(45*math.cos(math.radians(a)),45*math.sin(math.radians(a)))
         for a in range(24,157)]
    g.path(top,0,.15,'b09271')
    g.arc(0,0,40.3,24,156,.17,9.4,'994c43',90)
    for i in range(9):
        g.arc(0,0,35.6+i*1.17,24,156,.181,.088,'e0b6a2',76)
    g.shot('科研大楼北侧 · 五片蓝色球场',0,3,1,138,2,44)
    g.b(0,0,.084,90,32,.168,'659d87')
    for i in range(5):
        group('南侧多功能球场 %02d'%(i+1))
        t=Ground(1340+(i-2)*29.88,1584+(i-2)*7.65,1.2)
        t.b(0,0,.173,13.5,24,.018,'6c9dc6')
        volleyball(t,'7aa7cb')
    for s in (-1,1):
        g.screen(-44.7,15.76*s,44.7,15.76*s,3.25)
        g.screen(44.72*s,-15.76,44.72*s,15.76,3.25)


def build():
    field=Ground(1365,1001.5)
    pitch(field)
    grandstand(field)
    court_banks()
    southern()

