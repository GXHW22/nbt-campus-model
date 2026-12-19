from kit import *
import random
rng=random.Random(1972)
white='f2eee0';blue='538294';dark='365466';cream='dec5a5';stone='b2aaa0';cap='a5a39a';frame='e8e3d7';roof='929696'
class Wing:
 def __init__(self,x,y,ang=0):
    self.x=x;self.y=y;self.a=ang;self.co=cos(radians(ang));self.si=sin(radians(ang))
 def p(self,u,v):return self.x+u*self.co-v*self.si,self.y+u*self.si+v*self.co
 def b(self,u,v,z,w,d,h,c):box(*self.p(u,v),z,w,d,h,c,self.a)
def block(name,x,y,w,d,f=4,a=0,kind='N',story=4.3):
    group(name+' · 体量')
    m=Wing(x,y,a);b=m.b;H=f*story+.38
    gym=kind=='S';std=kind in ['N','S']
    b(0,0,.27,w+.8,d+.8,.49,stone)
    b(0,0,H/2,w,d,H,{'N':'c5cccb','S':'ccd2d2','K':cream,'L':'d7c6a8','T':'b4b2a8'}[kind])
    b(0,0,H+.15,w+.9,d+.9,.38,white);b(0,0,H+.39,w-.53,d-.46,.22,roof)
    for i in [-1,1]:
        b(0,i*d*.5,H+.62,w+.5,.32,.73,frame);b(i*w*.5,0,H+.62,.32,d+.2,.73,frame)
    count=round(w/(7.6 if std else 5.6));W=w/count
    group(name+' · 横梁与窗带')
    for side in [-1,1]:
        for j in range(f):
            z=.4+j*story
            b(0,(d*.5+.015)*side,z+story*.52,w-.69,.12,story*(.69 if std else .54),dark)
            b(0,(d*.5+.29)*side,z+.22,w+.78,.87,.52,white)
            if std:b(0,(d*.5+.35)*side,z+1.02,w+.5,.14,.11,white)
            for k in range(count):
                u=-w/2+W*(k+.5)
                b(u,side*(d*.5+.11),z+story*.54,W-.37,.13,story*(.595 if std else .486),rng.choice(['5d8594','6c919b','527887','7c9fa7']))
                b(u,side*(d*.5+.195),z+story*.686,W-.3,.09,.092,dark)
                if std:
                    for v in [-1,0,1]:b(u+v*W/4,side*(d*.5+.22),z+story*.52,.085,.12,story*.685,dark)
                    if not gym or (k+j)%3==1:
                        off=1 if (k//3)%2==0 else -1
                        b(u+off*W*.282,side*(d*.5+.28),z+story*.5,W*.37,.24,story-.51,('e5a568' if (j+k)%4 else 'b1b7b9') if kind=='N' else 'd5ad78')
                    if (k+j+side)%3==0:
                        b(u-.84,side*(d*.5+.54),z+.76,.89,.62,.62,'ebe8dc')
                        b(u-.84,side*(d*.5+.879),z+.76,.52,.03,.42,'7c8580')
                else:
                    b(u,side*(d*.5+.22),z+story*.52,.12,.12,story*.55,dark)
        for k in range(count+1):
            b(-w*.5+k*W,side*(d*.5+.33),H*.5,.41,.62,H,white)
        for j in range(f):
            for k in [-1,1]:
                b(side*(w/2+.05),k*d*.245,.4+story*(j+.55),.19,d*.27,story*.54,blue)
                b(side*(w/2+.17),k*d*.245,.4+story*(j+.55),.12,.13,story*.54,dark)
    group(name+' · 屋顶与交通核')
    if w>35:
        for s in [-1,1]:
            u=(w*.5-5)*s
            b(u,0,H+1.2,6,4,2,'cccbc3');b(u,0,H+2.26,6.5,4.4,.23,white)
            for i in range(3):
                b(u+1.8*i-1.8,3.5,H+.9,1.58,1.31,1,'cecfc6')
                cyl(*m.p(u+1.8*i-1.8,3.5),H+1.45,.53,.12,'657577',12)
    if std:
        u=-w*.5+3.55
        b(u,-d*.5-.78,H*.5+1.7,5.9,2.4,H+3.23,blue)
        for i in range(5):b(u-2.86+1.43*i,-d*.5-2.04,H*.5+1.7,.12,.16,H+3.3,dark)
        for j in range(2*f+2):b(u,-d*.5-2.09,j*story*.5+.45,6,.11,.14,dark)
        b(u,-d*.5-.78,H+3.48,7.8,4.2,.45,cream)
        b(0,-d*.5-2,4.07,10,4.2,.29,white)
        for i in range(5):b(-3.18+i*1.59,-d*.5-.5,1.99,1.47,.2,3.4,dark)
        for t in [-4.5,4.5]:b(t,-d*.5-3.48,2.06,.32,.35,4.01,white)
        sign(name[:2],*m.p(u,-d*.5-2.28),H+1.9,2.3,white,a,'arial')
def link(name,x,y,w,d,a,n=3):
    group(name+' · 架空廊')
    m=Wing(x,y,a);b=m.b
    for i in range(n+1):
        z=.32+i*4.3
        b(0,0,z,w,d+.48,.35,white)
        if i<n:
            for s in [-1,1]:
                for k in range(3):b(0,s*d*.5,z+.45+k*.37,w,.115,.087,'586f72')
                for j in range(int(w/1.65)+1):b(w*.5-j*1.65,s*d*.5,z+.64,.085,.11,1.22,dark)
    for j in range(round(w/6)+1):
        for s in [-1,1]:b(-w*.5+j*w/round(w/6),s*(d*.5-.12),n*2.15,.51,.62,n*4.3+.25,frame)
def north():
    step('NA  西侧教学楼与玻璃楼梯间',-251,153,9,313,-37,40)
    block('NA 北教西翼',-283,165,116,17,4,90)
    step('ND  北侧长翼与转角',-205,177,10,325,-32,44)
    block('ND 北教北翼',-199,219,150,18)
    block('ND 东端',-107,211,36,17,4,90)
    link('ND 连接体',-120,219,11,10,0,4)
    step('NC  南北向主楼与入口',-201,149,8,360,-24,39)
    block('NC 北教中楼',-218,148,177,20,4,90)
    block('NC 门厅',-218,56,22,17,2,0,'L')
    link('NC 轴线连廊',-251,148,45,6,0)
    step('NB  南翼、连桥与架空入口',-204,106,10,326,-18,34)
    block('NB 北教南翼',-158,82,101,18)
    block('NB 东端',-106,100,48,15,4,90)
    link('NB 西段',-249,82,39,9,0,4)
    step('NE  按庭院角度接入斜翼',-176,156,12,311,-25,48)
    block('NE 北教东北翼',-160,176,103,15,3,15.5)
    step('NF  围合内院、补上扇形报告厅',-176,149,9,312,-30,51)
    block('NF 北教东南翼',-161,125,106,16,3,-15)
    for i in range(7):
        t=radians(i*7-12)
        bar((-159,133,13.3),(-159+23*sin(t),133+19*cos(t),14.6),.45,.61,white)
    poly([(-159,132),(-167,150),(-151,154),(-140,146)],.1,12.91,'bda482')
    step('通用实验楼屋顶布置光伏板',-211,264,9,306,-26,43)
    block('通用实验楼西段',-238,282,97,18,5,0,'L')
    block('通用实验楼东段',-163,289,49,18,5,15,'L')
    link('实验楼跨路连廊',-218,251,30,7,90,3)
    for x,y,w,a in [(-238,282,91,0),(-163,289,42,15)]:
        m=Wing(x,y,a)
        for i in range(int(w/2.25)):
            for j in range(5):m.b(-w/2+i*2.25+1,-6+3*j,24.47,2.12,2.7,.19,'475e72')
def south():
    step('SA  南教西翼与北端连廊',-235,-143,8,370,-34,35)
    for i in range(3):
        block('SA 南教西翼'+str(i+1),-289,-95-i*60,46,19,3,90,'S')
        if i:link('SA 西翼连廊',-289,-65-i*60,15,13,90,3)
    step('SB  长窗立面与入口雨篷',-200,-120,8,346,-32,35)
    block('SB 南教北楼',-213,-82,132,17,3,0,'S')
    link('SB 入口',-132,-64,24,12,90,2)
    step('SC  东翼与玻璃中庭',-188,-145,9,376,-28,42)
    for i in range(3):
        block('SC 南教东翼'+str(i+1),-134,-99-i*60,46,20,3,90,'S')
        if i:link('SC 东翼连廊',-134,-69-i*60,15,13,90,3)
    block('SC 东厅',-103,-99,34,14,3,90,'S')
    for y in [-86,-113]:link('SC 东厅连廊',-118,y,17,6,0,3)
    step('SD  南侧组团与天台构架',-210,-174,8,350,-20,46)
    for j in range(3):
        block('SD 南教南楼'+str(j+1),-254+48*j,-248,35,16,3,0,'S')
    link('SD 南廊',-213,-239,137,4,0,2)
    step('SE、SF  斜向实验楼与两层内街',-207,-151,8,350,-16,54)
    block('SE 南教内翼',-187,-185,93,16,2,-15,'S')
    block('SF 南教内翼',-194,-135,108,16,2,15,'S')
    link('内街',-229,-159,22,6,90,2)
    step('实习工场、设备用房与锯齿屋顶',-54,-209,5,234,-24,36)
    block('实习工场',-70,-195,52,42,2,-14,'L',5)
    m=Wing(-70,-195,-14)
    group('实习工场 · 高窗屋顶')
    for i in range(7):
        y=-20+i*5.65
        face([(*m.p(p,q),h) for p,q,h in [(-25,y,11.3),(25,y,11.3),(25,y+5.3,13.7),(-25,y+5.3,13.7)]],'d6c2ae')
        m.b(0,y+5.25,12.1,50,.23,2.9,'759497')
    block('实习工场东配楼',-20,-198,36,24,2,-14,'L')
    block('实习工场南配楼',-59,-241,77,23,3,0,'L')
    block('工场设备用房',-106,-243,14,23,2,0,'L')

