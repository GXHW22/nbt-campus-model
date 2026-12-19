"""东区生活区。楼号按学校2026平面图，朝向、长宽、退台从卫星底图量取。
楼高及未能核实的表皮为估值。二期按2026年10月主体封顶状态表示。
"""
from kit import *
import math

IV='ede4cc'
LIM='d5c9b3'
BR='b96950'
TA='d28b69'
GL='355263'
DK='33444a'
GY='858788'
WH='f4f0e8'
PANE=('325162','436777','527a87','304c59','446979')
PV='345268'

class Frame:
    """Local axes along the ridge and across the front."""
    def __init__(self,x,y,a):
        self.x=x
        self.y=y
        self.a=a
        self.c=math.cos(math.radians(a))
        self.s=math.sin(math.radians(a))

    def p(self,x,y,z):
        return (self.x+x*self.c-y*self.s,self.y+x*self.s+y*self.c,z)

    def b(self,x,y,z,w,d,h,col):
        box(*self.p(x,y,z),w,d,h,col,self.a)

    def sheet(self,x,y,z,w,h,col,back=False):
        if back:w=-w
        face([self.p(x+i*w*.5,y,z+j*h*.5) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))],col)

    def roof(self,x,y,z,w,d,up,col):
        face([self.p(x+i*w*.5,y+j*d*.5,z+j*up*.5) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))],col)

    def label(self,text,x,y,z,size,col,rot=0):
        sign(text,*self.p(x,y,z),size,col,self.a+rot)

    def cap(self,w,d,z,c=IV,base=GY):
        self.b(0,0,z+.12,w+.5,d+.5,.24,c)
        self.b(0,0,z+.27,w-.08,d-.08,.12,base)
        for s in (-1,1):
            self.b(0,s*(d/2+.06),z+.56,w+.36,.24,.76,c)
            self.b(s*(w/2+.06),0,z+.56,.24,d+.09,.76,c)

    def pv(self,x,y,z,n,rows=2):
        for j in range(rows):
            yy=y+j*2.8
            for k in range(n):
                xx=x+2.05*(k-(n-1)*.5)
                self.roof(xx,yy,z,2.01,2.4,.55,PV)
                for dy in (-.6,0,.6):
                    self.roof(xx,yy+dy,z+dy*.55/2.4+.03,2.01,.026,0,'9ab1b2')
                self.sheet(xx,yy+1.2,z-.1,1.98,.71,'73878a',True)
            self.b(x,yy-1,z-.34,n*2.05,.13,.34,'869090')

def _porch(f,y,z=3.42,w=8.4,txt=''):
    b=f.b
    for j in range(3):
        b(0,y-1.8,.18+j*.11,w+.9-j*.3,4.6-j*.7,.15,LIM)
    b(0,y-.09,1.76,w*.72,.2,2.8,GL)
    for i in range(-2,3):b(w*.179*i,y-.2,1.76,.1,.16,2.8,WH)
    b(0,y-1.62,z,w,3.6,.37,IV)
    b(0,y-3.44,z,w,.11,.42,DK)
    for i in (-1,1):b((w/2-.46)*i,y-2.94,z*.5,.36,.36,z,LIM)
    if txt:
        b(0,y-3.5,z+.38,w,.25,1.27,BR)
        f.label(txt,0,y-3.68,z+.38,1.12,WH)

def _dorm(num,x,y,w,d=16.5,a=0,n=6,solar=False,split=False,az=-23,wing=False):
    """Dorm envelope, each balcony division, recess, back corridor, AC and rooftop plant."""
    f=Frame(x,y,a)
    b=f.b
    name=str(num)+'号楼'+(' · 附翼' if wing else '')
    old=num>=24
    if not wing:
        step('学生公寓 · '+name+('主体' if split else ''),x,y,n*1.7,max(94,w*1.55),az,33 if not old else 40)
    z0=.38
    fh=3.12 if not old else 3.08
    H=z0+n*fh
    j=-d/2+1.47
    r=d/2
    color=(TA,'c98569','d49270','cf8869')[num%4] if not old else ('b3725d','b98269','ae7056')[num%3]
    wall='efe2c4' if not old else 'e1d7bf'
    top=wall if not old else 'cbad90'
    rail='68787a' if not old else '7d6b62'
    mid='9e5941' if old else BR
    group(name+' · 砖墙与山墙')
    b(0,0,.26,w+.85,d+.76,.52,'b7aa9a')
    b(0,.735,(H-fh)/2,w,d-1.47,H-fh,color)
    b(0,.735,H-fh/2,w,d-1.47,fh,top)
    b(0,.735,.76,w+.09,d-1.38,.87,'91877b')
    for sx in (-1,1):
        b(sx*(w/2-.22),0,H/2,.47,d,H,color)
        b(sx*(w/2-.19),0,H-1.03,.51,d+.08,fh+1.2,top)
        b(sx*(w/2+.09),.34,H/2+.23,.3,3.25,H+.46,wall)
        for k in range(n):
            b(sx*(w/2+.26),.34,k*fh+2.12,.12,1.54,1.95,GL)
            b(sx*(w/2+.34),.34,k*fh+2.12,.08,.09,1.98,LIM)
    if not wing:
        sx=1 if az>0 else -1
        b(sx*(w/2+.05),-r*.57,H*.73,.14,3.02,2.65,'a13d2b')
        f.label(str(num),sx*(w/2+.15),-r*.57,H*.73,2.16,WH,sx*90)
    if split:
        step(name+' · 分户阳台与走廊',x,y,H*.55,81,-17,20)
    group(name+' · 阳台板及分户墙')
    bays=max(4,round((w-1)/3.65))
    bw=(w-1)/bays
    for i in range(1,bays):
        xx=-w*.5+.5+i*bw
        b(xx,j-.77,(H-fh)/2,.23,1.77,H-fh,mid)
        b(xx,j-.77,H-fh/2+.4,.23,1.77,fh+.8,wall)
    for k in range(n+1):
        z=z0+k*fh
        b(0,j-.7,z,w,1.83,.2,IV)
        b(0,r+.2,z,w,.57,.18,LIM)
        if k<n:
            b(0,j-1.46,z+1.17,w,.12,.1,DK)
            b(0,j-1.43,z+.5,w,.095,.82,rail)
            b(0,j-1.55,z+.94,w,.07,.05,'c9d5d1')
    group(name+' · 窗框、空调与栏杆')
    for k in range(n):
        z=z0+k*fh
        for i in range(bays):
            xx=(i-(bays-1)/2)*bw
            glass=PANE[(i*7+k*3+num)%len(PANE)]
            f.sheet(xx,j-.066,z+1.49,bw-.37,2.61,DK)
            f.sheet(xx-.49,j-.087,z+1.56,bw*.47,2.19,glass)
            f.sheet(xx+.79,j-.088,z+1.67,bw*.23,1.89,GL)
            f.sheet(xx,j-.12,z+2.19,bw-.4,.07,LIM)
            f.sheet(xx+.41,j-.13,z+1.49,.07,2.42,LIM)
            for m in (-1,0,1):
                f.sheet(xx+m*bw*.24,j-1.54,z+.63,.048,1.05,DK)
            if not old or (i+k)%2==0:
                b(xx-bw*.27,j-1.57,z+.55,.82,.44,.57,'e6dfd1')
                f.sheet(xx-bw*.27,j-1.81,z+.55,.53,.4,'9b9e96')
                for m in (-1,1):f.sheet(xx-bw*.27,j-1.83,z+.55+.08*m,.53,.04,'cdc8be')
            f.sheet(xx,r+.047,z+1.68,2.36,1.78,'c5c5b9',True)
            f.sheet(xx,r+.071,z+1.68,2.17,1.57,glass,True)
            f.sheet(xx,r+.095,z+1.68,.095,1.58,WH,True)
            f.sheet(xx,r+.098,z+2.07,2.17,.07,WH,True)
    if not wing:_porch(f,j-1.62,z0+fh+.18,min(w*.45,8.35))
    if split:
        step(name+' · 屋面机房和女儿墙',x,y,H*.67,104,-12,52)
    group(name+' · 屋面与楼梯间')
    f.cap(w,d,H,wall,'a39787' if old else 'c7beab')
    for sx in (-1,1):
        xx=sx*w*.32
        b(xx,r-2.2,H+1.15,4.32,3.9,1.95,wall)
        b(xx,r-2.2,H+2.2,4.64,4.23,.2,'b4afa3')
        b(xx,r-4.15,H+1.23,2,.11,.64,GL)
        b(xx,r+.45,H*.5,4.28,1.04,H,color)
        for k in range(n):
            b(xx,r+1.02,k*fh+2.14,2.57,.09,1.68,DK)
        b(xx,r+.4,H+.29,4.46,1.45,.63,wall)
    if old:
        # Shallow tiled roof with coping and louvred gables.
        for side in (-1,1):
            f.roof(0,side*d*.25,H+1.43,w-.27,d*.5,-side*1.25,'885143' if side==1 else '9b6152')
            edge=[f.p(side*(w/2-.14),yy,zz) for yy,zz in ((-r,H+.8),(r,H+.8),(0,H+2.06))]
            face(edge if side>0 else edge[::-1],LIM)
        b(0,0,H+2.04,w,.31,.23,'7e4538')
        for i in range(1,int(w/6)):
            xx=-w*.5+i*6
            for sy in (-1,1):bar(f.p(xx,0,H+2.07),f.p(xx,sy*r,H+.84),.09,.09,'b27760')
    elif solar:
        f.pv(2,-r+2.5,H+1.04,max(4,int(w*.35)),3)
    else:
        for i in range(1,int(w/5)):
            b(-w/2+i*5,0,H+.6,.9,1.45,.62,'dfd7c8')
            b(-w/2+i*5,0,H+.98,1,1.54,.15,GY)

def _phase2():
    # October 2026 topping-out. The two long wings follow the angled northeastern edge.
    wings=((356,338,-8.0,103,17.3,8),(347,296,-8.5,89,17.8,8))
    step('学生宿舍二期 · 北翼框架',356,333,14,171,-28,37)
    for idx,(x,y,a,w,d,n) in enumerate(wings):
        if idx:step('学生宿舍二期 · 南翼与楼梯核心筒',354,304,14,166,-19,35)
        prefix='二期'+('南翼' if idx else '北翼')
        group(prefix+' · 结构柱网')
        f=Frame(x,y,a)
        b=f.b
        h=3.34
        H=n*h
        b(0,0,.37,w+1.4,d+1.3,.74,'c8c0ad')
        b(0,0,H*.5,w-1.3,d-3.6,H,'8f9291')
        M=round(w/3.75)
        dx=(w-.58)/M
        for side in (-1,1):
            for j in range(M+1):
                xx=(j-M/2)*dx
                b(xx,side*(d/2-.52),H/2,.42,1.1,H,'d6d3c9')
            for k in range(n):
                z=k*h
                b(0,side*(d/2+.04),z+1.06,w,.105,.82,'6b9891')
                b(0,side*(d/2+.14),z+1.53,w,.08,.1,'607773')
                for j in range(M):
                    xx=(j-(M-1)*.5)*dx
                    f.sheet(xx,side*(d/2-1.75),z+1.87,dx-.47,2.35,'4c595d',side>0)
                    if (k*13+j)%11==1:
                        b(xx,side*(d/2-.59),z+1.43,dx-.38,.26,2.3,'b8b7b0')
            xx=side*w*.36
            b(xx,0,H*.5+1.1,5.55,d+.68,H+2.2,'d0cdc5')
            b(xx,0,H+2.3,6.1,d+1.19,.33,IV)
            for k in range(n):
                for sy in (-1,1):
                    b(xx,sy*(d/2+.43),k*h+1.74,3.57,.18,1.92,'55666b')
        group(prefix+' · 分层楼板')
        for k in range(1,n+1):
            b(0,0,k*h,w+.23,d+.66,.33,'dddcd5')
        f.cap(w,d,H+.18,'ddd9d0','b3b2ae')
        for j in range(3):
            b(-w*.21+j*6,0,H+.87,2.8,4.5,.82,'cdc9bb')
    step('学生宿舍二期 · 连廊与食堂附楼',390,304,13,163,-10,46)
    group('学生宿舍二期 · 开敞连廊')
    for x,y in ((312,318.9),(389,306.8)):
        f=Frame(x,y,-8.5)
        for i in range(1,9):
            f.b(0,0,i*3.34,4.6,27,.34,'d9d6ca')
            for side in (-1,1):
                f.b(side*2.24,0,i*3.34+.75,.1,26.95,1.2,'719790')
        for side in (-1,1):
            for j in range(-2,3):f.b(side*2.09,j*5.75,13.36,.34,.44,26.72,'cccac2')
    shape=[(400,303),(411,321),(426,313),(445,287),(445,278),(401,278)]
    poly(shape,.2,8.45,'a7a79f')
    for k in (0,1,2):
        poly(shape,.4+k*4.18,.35,'e0dfd9')
    for i,p in enumerate(shape):
        q=shape[(i+1)%len(shape)]
        ll=math.dist(p,q)
        f=Frame((p[0]+q[0])*.5,(p[1]+q[1])*.5,math.degrees(math.atan2(q[1]-p[1],q[0]-p[0])))
        for k in (0,1): f.b(0,.04,2.54+k*4.18,ll-.6,.14,2.6,'5f7176')
        for j in range(round(ll/4)+1): f.b(ll*(j/round(ll/4)-.5),.14,4.57,.37,.46,8.45,IV)
        f.b(0,0,9.28,ll,.26,.84,IV)
    Frame(420,296,-12).pv(0,-5,9.79,9,3)

def _hall(name,x,y,w,d,n,az=20,a=0):
    f=Frame(x,y,a)
    b=f.b
    fh=4.35
    H=n*fh+.4
    step(name+' · 柱网与就餐大厅',x,y,H*.5,1.92*max(w,d)+24,az,37)
    b(0,0,.23,w+1.44,d+1.44,.46,'b2aea5')
    b(0,0,H/2,w,d,H,'d6b387')
    for i in range(n):
        z=.4+fh*i
        b(0,0,z+fh-.25,w+.95,d+.95,.51,'e6d8bb')
        for sy in (-1,1):
            b(0,sy*(d*.5+.04),z+2.13,w-1.8,.18,2.82,GL)
            b(sy*(w*.5+.04),0,z+2.13,.18,d-1.5,2.82,GL)
            for h in (1.22,3.08):
                b(0,sy*(d*.5+.18),z+h,w-.92,.13,.08,'a9b3b1')
                b(sy*(w*.5+.18),0,z+h,.13,d-.92,.08,'a9b3b1')
    group(name+' · 立面百叶和线脚')
    for side in (-1,1):
        for axis,length in enumerate((w,d)):
            count=round(length/1.94)
            for j in range(count+1):
                xx=(j/count-.5)*(length-.8)
                big=j%3==0 or j==count
                c=IV if big else '9badaf'
                r=.62 if big else .105
                if axis:
                    b(side*(w/2+.27),xx,H*.5+.17,r,r,H+.15,c)
                else:
                    b(xx,side*(d/2+.27),H*.5+.17,r,r,H+.15,c)
        b(side*(w*.5-2.5),d*.5,H*.5+1.2,5,2.5,H+2.4,BR)
    f.cap(w,d,H,'ddd6c3','bbb8ad')
    _porch(f,-d/2-.14,4.22,min(14,w*.7),name)
    if name=='开物园餐厅':
        step(name+' · 采光顶与排风系统',x,y,H*.8,106,az+17,58)
    group(name+' · 排烟井与屋面设备')
    b(0,0,H+.78,w*.39,d*.68,.96,'9ca9a8')
    for sy in (-1,1):
        f.roof(sy*w*.098,0,H+1.32,w*.192,d*.66,.1,'c5d0cb')
    for j in range(-2,3):b(0,j*d*.126,H+1.44,w*.39,.17,.16,'edefeb')
    for j in range(4):
        b(-w*.33,j*3.23-4,H+1.13,3.5,2.5,1.65,'e8e5d7')
        cyl(*f.p(-w*.33,j*3.23-4,H+2.08),1,.21,'5e6667',16)
        cyl(*f.p(-w*.33,j*3.23-4,H+2.24),.31,.13,LIM,12)
    b(-w*.275,.2,H+.8,.83,d*.74,.92,'d6dae0')
    for sy in (-1,1):
        b(w*.28,sy*d*.26,H+1.08,1.62,d*.24,1.48,'c6c4ba')
        cyl(*f.p(w*.28,sy*d*.35,H+2.7),.66,3.7,'acb2af',12)
        cyl(*f.p(w*.28,sy*d*.35,H+4.48),.93,.24,DK,12)
    if name=='开物园餐厅':
        b(-3,d*.5+2.6,H/2,21,6,H,'cdbba4')
        b(-3,d*.5+2.6,H+.25,21.6,6.5,.5,IV)
        b(-3,d*.5+5.69,H*.56,18,.2,H*.58,GL)
        for i in range(-3,4):b(-3+i*3,d*.5+5.89,H*.51,.28,.5,H,IV)

def _small(name,x,y,w,d,n,a=0,clinic=False):
    f=Frame(x,y,a)
    b=f.b
    fh=3.37
    h=n*fh
    b(0,0,h*.5,w,d,h,'e8d7bb' if clinic else 'c4a78b')
    for k in range(n):
        z=k*fh
        b(0,0,z+.4,w+.23,d+.23,.43,'af9581')
        for s in (-1,1):
            for i in range(int(w/3)):
                xx=((i+.5)/int(w/3)-.5)*w
                b(xx,s*(d/2+.05),z+1.85,2.12,.11,1.64,GL)
                b(xx,s*(d/2+.12),z+1.85,.09,.1,1.7,IV)
            for i in range(int(d/3)):
                yy=((i+.5)/int(d/3)-.5)*d
                b(s*(w/2+.05),yy,z+1.85,.11,2.04,1.67,GL)
    f.cap(w,d,h,IV,'9f9282')
    _porch(f,-d*.5,3.34,min(8,w*.64),name)
    if clinic:
        b(0,-d/2,h+1.72,.85,.5,3.62,'cc433e')
        b(0,-d/2,h+1.72,3.62,.55,.85,'cc433e')
    else:
        b(0,d*.2,h+1.25,w*.36,3,2,IV)
        b(0,d*.2,h+2.38,w*.36+.49,3.6,.22,'928979')

def _bridge(x,y,w,a=0):
    f=Frame(x,y,a)
    for k in range(1,7):
        z=.38+k*3.08
        f.b(0,0,z,w,4.3,.23,'d3b99b')
        if k<6:
            for sy in (-1,1):
                f.b(0,sy*2,z+.59,w,.22,.99,'b7846b')
                f.b(0,sy*2,z+1.13,w,.18,.12,IV)
    for sy in (-1,1):
        for j in range(-1,2):f.b(j*(w*.34),sy*2,10.8,.3,.42,15.4,IV)

def build():
    _phase2()
    _dorm(9,329,261,63,18.3,-7,split=True)
    group('9号楼 · 生活配楼')
    _small('',377,258,13,19,3,-5)
    _dorm(16,425,246,57,18,-7,az=-11)
    _dorm(17,421,205,58,17,-7,az=4)
    _hall('开物园餐厅',328,161,44,46,3,23)
    _dorm(18,328,106,51,16,az=12)
    _dorm(19,328,66,51,16,az=-3)
    _dorm(20,420,112,51,17,-6,solar=True,az=-11)
    _dorm(21,415,70,51,16,-6,solar=True,az=-9)
    _dorm(22,330,28,53,20,az=-17)
    _dorm(23,411,28,53,20,solar=True,az=-8)
    _dorm(24,338,-22,76,11.8,az=8)
    _dorm(25,411,-20,42,11.8,az=21)
    _dorm(26,409,-52,40,12,-6,az=19)
    _dorm(27,356,-46,55,12,-6,az=11)
    group('26、27号楼 · 架空连廊')
    _bridge(386,-49,9,-6)
    _hall('弘毅园餐厅',309,-72,26,60,2,-13,-6)
    _dorm(28,355,-78,57,12.6,-6,az=-17)
    step('28号楼 · 南段附楼与空中走廊',377,-103,10,145,-9,33)
    _dorm(28,355,-103,57,12.6,-5,wing=True)
    _dorm(28,408,-108,36,12,-5,wing=True)
    _bridge(387,-106,10,-5)
    _dorm(29,332,-128,87,11.5,az=-9)
    _dorm(30,351,-154,59,12,-6,az=6)
    _dorm(30,404,-160,31,11.5,-6,wing=True)
    _bridge(385,-158,10,-6)
    step('生活区 · 东侧两组长廊',407,-111,6,145,18,43)
    for x,y in ((409,-80),(406,-135)):
        for side in (-1,1):
            _small('',x+side*8.2,y,7.2,28,2,-4)
    _dorm(31,329,-181,93,11.9,az=13)
    step('生活区 · 医务室及附属用房',401,-184,4.5,69,8,34)
    _small('医务室',402,-183,19,9.4,2,-5,True)
    _small('',406,-195,10.3,5.1,1,-5)
    _hall('明德园餐厅',296,-222,21,35,2,-20)
    _dorm(32,338,-213,53,12,-5,az=-22)
    step('32号楼 · 围院东翼和南翼',341,-234,9,139,-14,41)
    _dorm(32,340,-255,47,12,0,wing=True)
    _small('',362,-235,10,31,5)
    _dorm(33,394,-223,28.5,11.8,-4,az=-12)
    _dorm(34,393,-258,29,12,az=-2)
    _dorm(35,302,-257,22,12,az=17)
