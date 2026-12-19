"""北岸建筑。公寓层数及体量参照浙江省住建厅《带定位槽预制楼梯安装施工工法》图11-2。
体育馆按校园卫星图与未来网刊载的府溪沿岸实景还原，室内场线、看台为示意。
"""
from kit import *
from math import pi,sin,cos,atan2,degrees,radians,sqrt

BRICK='a5503e'
TILE='934839'
SNOW='eee9da'
MET='a7aaa6'
GLASS='335169'
FRAME='263d4b'
RIB='7f4035'
INK='263d48'

def _residence(num,x,y,a,W):
    tag='新公寓'+str(num)+'号楼'
    D=15.9
    H=48.6
    # 2 floors over the pedestrian arcade, 13 more above.
    c,s=cos(radians(a)),sin(radians(a))
    def p(u,v,z):
        return x+c*u-s*v,y+s*u+c*v,z
    def b(u,v,z,w,d,h,k):
        box(*p(u,v,z),w,d,h,k,a)
    def pane(u,v,z,w,h,k):
        if v>0:w=-w
        face([p(u+i*w*.5,v,z+j*h*.5) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))],k)
    step(tag+' · 十五层塔楼',x,y,24.5,161,-28+num*5,27)
    b(0,0,.33,W+1.6,D+1.4,.66,'baac9e')
    b(0,0,4.22,W+.68,D+1,8.44,'773f35')
    b(0,0,H*.5+4,W,D,H-8,BRICK)
    for u in (-1,1):
        b(u*(W*.5-.54),0,H/2,1.18,D+.25,H,'aa5443')
        b(u*(W*.5+.08),0,4.27,.19,D+.47,8.48,'81443a')
    group(tag+' · 商业裙房和沿河雨篷')
    for side in (-1,1):
        b(0,side*(D/2+.56),2.16,W,.17,3.82,GLASS)
        b(0,side*(D/2+.56),6.42,W,.18,2.74,GLASS)
        b(0,side*(D/2+1.45),4.22,W+1.7,2.23,.32,'52646a')
        for j in range(13):
            xx=(j/12-.5)*(W-.1)
            b(xx,side*(D/2+.76),4.23,.84,1.21,8.46,TILE)
            if j<12:
                for k in (1,2):
                    b(xx+k*(W-.1)/36,side*(D/2+.68),2.23,.085,.13,3.8,MET)
                b(xx+(W-.1)/24,side*(D/2+.68),6.42,.11,.15,2.74,MET)
        b(0,side*(D/2+.85),8.34,W+.94,1.64,.32,'b6664b')
    b(0,-D/2-2.44,4.36,12.5,1.6,.82,'744135')
    sign('新公寓 '+str(num)+' 号楼',*p(0,-D/2-3.32,4.35),.81,SNOW,a)
    step(tag+' · 红砖窗套与铝合金分格',x,y,H*.5,136,-20+num*9,20)
    group(tag+' · 立面开窗')
    fh=(H-8.5)/13
    for side in (-1,1):
        for j in range(20):
            if j==2 and num==1 or j==17 and num==2:continue
            xx=(j-9.5)*(W-3.69)/19
            for k in range(13):
                z=8.49+fh*(k+.49)
                col=('466273','315066','355365','3d606e','466676')[(j*5+k*3+j//3)%5]
                yy=side*(D/2+.06)
                pane(xx,yy,z,1.92,2.4,FRAME)
                pane(xx,yy+.047*side,z,1.68,2.17,col)
                pane(xx-.25,yy+.092*side,z,.07,2.22,INK)
                pane(xx,yy+.098*side,z+.65,1.73,.071,INK)
                b(xx,yy+.105*side,z-1.16,2.07,.34,.11,'c4836d')
        for j in range(20):
            xx=(j-9.5)*(W-3.69)/19
            b(xx+.99,side*(D/2+.045),H*.5+4.33,.13,.17,H-8.66,RIB)
        for j in range(1,13):
            b(0,side*(D/2+.035),8.5+j*fh,W-.97,.1,.095,'ae6652')
        for j in range(14):
            z=5.13+(j+.5)*fh
            for yy in (-5.28,5.28):
                b(side*(W/2+.16),yy,z,.17,1.04,1.89,FRAME)
                b(side*(W/2+.27),yy,z+.41,.09,1.04,.083,MET)
        b(side*(W/2+.19),.17,H*.58,.3,3.15,H*.84,'934b3d')
    step(tag+' · 屋面设备及隔栅',x,y,39,131,-9+num*7,42)
    b(0,0,H+.13,W+.24,D+.26,.26,'c3c2b7')
    for side in (-1,1):
        b(0,side*D/2,H+.64,W+.45,.32,1.22,BRICK)
        b(side*W/2,0,H+.64,.34,D+.31,1.22,BRICK)
        b(0,side*D/2,H+1.33,W+.45,.44,.19,'cc8770')
        b(side*.19*W,0,H+1.65,6.6,5.85,3,'e0ded2')
        b(side*.19*W,0,H+3.24,7,6.26,.25,'d5d3c5')
        b(side*.19*W,-2.99,H+1.57,3,.24,1.1,GLASS)
        for j in range(7):
            b(side*.19*W,-3.13,H+1.1+.15*j,3.12,.08,.072,'9ea9a9')
        for k in range(15):
            xx=side*(18+k*.79)
            b(xx,0,H+.41,.74,D-3,.12,'5d747d' if k%3 else '617c83')
            for j in (-1,0,1):b(xx,j*3.05,H+.5,.73,.068,.063,'adc0c3')
        b(side*.08*W,0,H+.72,2.45,3.25,.91,'e7e2d9')
        cyl(*p(side*.08*W,0,H+1.25),1,.24,'727e80',14)
        cyl(*p(side*.08*W,0,H+1.44),.33,.18,'bac2bf',12)

X,Y=224,338
RX,RY=37.35,29.32
N=128
DA=2*pi/N

def _e(t,z,offset=0):
    return X+(RX+offset)*cos(t),Y+(RY+offset)*sin(t),z

def _ellipse(z,off=0,count=N):
    return [_e(i*2*pi/count,z,off)[:2] for i in range(count)]

def _court():
    step('体育馆 · 椭圆场地与木地板',X,Y,2,150,9,49)
    poly(_ellipse(0,2.3),0,.48,'c5bbae')
    poly(_ellipse(0,.5),.48,.35,'dbd5c8')
    box(X,Y,.88,39,21,.1,'cd985f')
    for i in range(52):
        y=Y+(i-25.5)*.4
        box(X,y,.958,38.8,.395,.06,('d9ae77','e8bc87','e6b681','dfb67c')[i%4])
    group('体育馆 · 标准篮球场线和篮架')
    def mark(x,y,w,d):
        box(X+x,Y+y,1.019,w,d,.033,'fbf9eb')
    def arc(cx,cy,r,a0=0,a1=360):
        count=48
        for j in range(count):
            t=radians(a0+(a1-a0)*j/count)
            tt=radians(a0+(a1-a0)*(j+1)/count)
            bar((X+cx+r*cos(t),Y+cy+r*sin(t),1.023),(X+cx+r*cos(tt),Y+cy+r*sin(tt),1.023),.084,.036,'fbf9eb')
    mark(0,0,.076,15)
    arc(0,0,1.8)
    for side in (-1,1):
        box(X+side*11.1,Y,1,5.8,4.9,.015,'487c89')
        mark(0,7.5*side,28,.075)
        mark(14*side,0,.075,15)
        mark(8.2*side,0,.075,4.9)
        for u in (-1,1):mark(side*11.1,2.45*u,5.8,.075)
        arc(8.2*side,0,1.8)
        a=0 if side<0 else 180
        arc(side*12.42,0,6.75,a-80,a+80)
        for u in (-1,1):mark(side*13.21,6.65*u,1.58,.075)
        box(X+side*15.9,Y,1.48,2.5,1.31,.99,GLASS)
        bar((X+side*16.4,Y,1.87),(X+side*15.15,Y,4.54),.24,.26,GLASS)
        box(X+side*14.1,Y,4.47,2.52,.22,.2,MET)
        box(X+side*12.81,Y,4.45,.11,1.8,1.05,'bdcecd')
        for j in range(18):
            pts=[(X+side*12.43+.232*cos(2*pi*k/18),Y+.232*sin(2*pi*k/18),4.05)for k in (j,j+1)]
            beam(*pts,.033,'d84e32',5)
    step('体育馆 · 两侧阶梯看台',X,Y,3.6,114,24,42)
    for side in (-1,1):
        for i in range(9):
            h=i*.48+.85
            yy=Y+side*(12.1+i*.88)
            box(X,yy,.79+h*.5,39-i*.61,.94,h,'b2ada5')
            for j in range(-21,22):
                if abs(j) in (7,8,18,19) or j==0:continue
                xx=X+j*.76
                c='567e91' if (i//3+j//10)%2 else '46697a'
                box(xx,yy,h+1.04,.62,.55,.31,c)
                box(xx,yy+side*.23,h+1.33,.62,.13,.58,c)

def _walls():
    step('体育馆 · 环形钢柱与玻璃幕墙',X,Y,10,165,21,29)
    for i in range(N):
        t=i*DA
        u=t+DA
        for j in range(8):
            z=.84+j*2.22
            top=.84+(j+1)*2.22
            c=('35596b','3b5d71','41667c','4c7082','547c90')[(i//13+j//4)%5]
            face([_e(t,z),_e(u,z),_e(u,top),_e(t,top)],c)
            bar(_e(t,z,.035),_e(u,z,.035),.086,.095,INK)
        bar(_e(t,.71,.05),_e(t,18.65,.05),.115,.12,INK)
        if i%4==0:
            cyl(*_e(t,9.61,-.44),.39,17.67,'adb4b5',10)
            bar(_e(t,.8,.16),_e(t,18.64,.16),.16,.19,'54656a')
    step('体育馆 · 府溪侧弧形石墙',X,Y,9.5,144,12,16)
    group('体育馆 · 渐升式石材外墙')
    def height(t):return 10.06+7.84*cos(t-.06)
    stone=('858986','969894','898d8b','9b9c96','8a8d89','a4a49d','959995')
    for i in range(N):
        if i<8 or i>=N-12: continue
        t=i*DA
        u=t+DA
        ht=height(t)
        hu=height(u)
        face([_e(t,.76,.47),_e(u,.76,.47),_e(u,hu,.47),_e(t,ht,.47)],'6b7173')
        bar(_e(t,ht,.33),_e(u,hu,.33),.68,.19,'c1c1b8')
        for j in range(33):
            z=.79+j*.537
            if z>max(ht,hu)-.08:break
            for k in range(2):
                t0=t+k*DA*.5+.00044
                t1=t+(k+1)*DA*.5-.00044
                h0=min(z+.503,height(t0))
                h1=min(z+.503,height(t1))
                if min(h0,h1)<=z:continue
                off=.51+.018*((i*7+j*11+k)%3)
                face([_e(t0,z,off),_e(t1,z,off),_e(t1,h1,off),_e(t0,h0,off)],stone[(i*13+j*11+k*31+i*j)%7])
        if i in (12,17,23,96,101,106,111):
            for h in (3.55,8.72):
                if min(ht,hu)<h+.66:continue
                face([_e(t,h-.64,.64),_e(u,h-.64,.64),_e(u,h+.64,.64),_e(t,h+.64,.64)],FRAME)
                bar(_e(t,h-.64,.69),_e(u,h-.64,.69),.23,.12,SNOW)

def _entry():
    step('体育馆 · 东门台阶与扇形雨篷',256,328,8.6,111,54,29)
    for j in range(7):
        p=[_e(i*DA,0,12.2-j*.62)[:2]for i in range(-15,10)]
        p+=[_e(i*DA,0,.16)[:2]for i in range(9,-16,-1)]
        poly(p,.11+j*.141,.148,'d8d0c1')
    for off in (-14,-7,3,8):
        t=off*DA
        beam(_e(t,.96,12),_e(t,2.16,8.45),.067,MET)
        for k in range(4):cyl(*_e(t,1+k*.285,12-k*1.17),.063,1.12,MET,8)
    for i in range(-12,8):
        t=i*DA
        u=(i+1)*DA
        face([_e(t,1.09,.3),_e(u,1.09,.3),_e(u,5.39,.3),_e(t,5.39,.3)],'467484')
        bar(_e(t,1.09,.39),_e(t,5.4,.39),.11,.13,SNOW)
        bar(_e(t,3.94,.39),_e(u,3.94,.39),.11,.13,SNOW)
        if i%3==0:cyl(*_e(t,3.61,5.23),.22,5.04,MET,12)
        for k in (0,1):
            v=6+k*3.1
            face([_e(t,v,-.2),_e(t,v,6.4),_e(u,v,6.4),_e(u,v,-.2)],'bcc9c5' if k else '607d86')
            bar(_e(t,v,6.4),_e(u,v,6.4),.24,.53,'e0ddcf')
            bar(_e(t,v,-.2),_e(t,v,6.4),.18,.18,'ece4d7')
            if i%3==0 and k==0:cyl(*_e(t,7.5,5.23),.145,3.12,'b3b7b1',8)
    for i,letter in enumerate('体育馆'):
        t=(i-2)*.067
        angle=degrees(atan2(RX*sin(t),RY*cos(t)))
        sign(letter,*_e(t,10.73,1.2),2.29,SNOW,90+angle)

def _cover():
    step('体育馆 · 跨场屋架与内环桁架',X,Y,14,158,45,51)
    def tr(i,j):
        t=i*DA
        r=j/10
        return X+RX*r*cos(t),Y+RY*r*sin(t),20.76-2.55*r*r
    for i in range(0,N,4):
        for k in range(1,11):
            p,q=tr(i,k),tr(i,k-1)
            bar(p,q,.27,.42,'c4c0b7')
            if k>2:
                bar(p,tr(i+4,k),.18,.25,'bfc0b8')
                bar(p,tr(i+4,k-1),.11,.15,'b7b6ad')
    step('体育馆 · 铝板椭圆顶与檐边收口',X,Y,10.4,164,28,33)
    for i in range(N):
        t=i*DA
        u=t+DA
        def R(theta,r):
            return X+(RX+.94)*r*cos(theta),Y+(RY+.94)*r*sin(theta),21.35-2.52*r*r
        for radius in range(14):
            r=radius/14
            rr=(radius+1)/14
            quad=[R(t,r),R(t,rr),R(u,rr)]
            if radius:quad.append(R(u,r))
            face(quad,('cdc7bc','d2ccc0','d2cbbf','d5cec2')[(i//8+2)%4])
        face([_e(t,18.01,.94),_e(u,18.01,.94),R(u,1),R(t,1)],'dbd5c8')
        bar(_e(t,18,.96),_e(t,18.84,.96),.064,.056,'6c706f')
        bar(_e(t,17.98,.55),_e(u,17.98,.55),.86,.12,INK)
    group('体育馆 · 金属屋面直立锁边')
    for i in range(-35,36):
        dx=i*1.055
        m=(RY+.94)*sqrt(1-(dx/(RX+.94))**2)
        def q(j):
            dy=m*(j/6-1)
            return X+dx,Y+dy,21.376-2.52*((dx/(RX+.94))**2+(dy/(RY+.94))**2)
        for j in range(12):bar(q(j),q(j+1),.052,.085,'bbb6ad')

def build():
    _residence(1,84,384,-7.8,62)
    _residence(2,156,367,-9,62)
    step('新公寓 · 双塔之间的两层裙房',120,375,9,103,-10,24)
    box(120,375,4.18,20,16.5,8.28,BRICK,-9)
    box(120,375,8.43,20.5,17,.32,'b4b2ab',-9)
    for i in (-1,1):
        for j in range(-2,3):
            box(120+j*3.35+i*1.3,375-.53*j+i*8.21,3.95,3,.27,6.25,GLASS,-9)
    _court()
    _walls()
    _entry()
    _cover()
