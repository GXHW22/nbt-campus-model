"""South precinct. The new apartment occupies the former pool parcel.

The adjacent C-shaped building is the Ningbo research facility, OSM way
1016180370. Upper floor counts and elevation details are estimates.
"""
from kit import *
import math

CREAM='ede8df'
GLASS='587994'
RUSSET='8c4335'
SASH='293845'
AMBER='de8b43'
STONE='b9aea0'


def panel(x,y,ax):
    """Return a function for boxes along a façade with its normal facing out."""
    c=math.cos(math.radians(ax))
    s=math.sin(math.radians(ax))
    def b(u,n,z,w,d,h,col):
        box(x+c*u+s*n,y+s*u-c*n,z,w,d,h,col,ax)
    return b


def bays(x,y,a,count,span,ends=()):
    # Four-room, two-storey frames with separate transoms and dark spandrels.
    b=panel(x,y,a)
    unit=span/count
    for j in range(count):
        u=(j-(count-1)/2)*unit
        for row in range(6):
            z=4.85+6.48*row
            if j in ends:
                b(u,.04,z+3.24,unit-.36,.25,6.02,'543e36')
                for k in (0,1):
                    f=z+k*3.24
                    b(u,.59,f+.016,unit,1.31,.29,CREAM)
                    b(u,1.13,f+.71,unit,.09,1.17,'85999b')
                    b(u,1.13,f+1.32,unit,.095,.072,SASH)
                    for m in (-1,0,1):
                        b(u+m*unit*.46,1.13,f+.68,.06,.07,1.34,SASH)
                if (row+j)%2==0:
                    b(u,1.32,z+3.21,unit-.11,.18,6.1,'b66333')
                    for m in range(13):
                        b(u+(m-6)*(unit-.2)/12,1.44,z+3.23,.065,.12,6.2,AMBER)
                    for m in range(5):
                        b(u,1.44,z+.16+m*1.53,unit,.11,.08,'eaa768')
                continue
            w=unit-.69
            b(u,.09,z+3.24,w,.2,5.88,SASH)
            for t in (-1,1):
                b(u+t*w/2,.22,z+3.24,.146,.5,6.02,RUSSET)
                b(u,.22,z+3.24+t*2.96,w,.5,.125,RUSSET)
            for k in (0,1):
                f=z+1.98+k*3.07
                b(u,.205,f,w-.19,.09,1.99,GLASS if (row+k+j)%3 else '7c98ad')
                for m in range(1,6):
                    b(u+w*(m/6-.5),.285,f,.063,.078,2.02,SASH)
                b(u,.281,f-1.04,w-.12,.21,.095,'b0bec3')
                b(u,.25,f-1.38,w-.22,.12,.43,'35444b')
                if (j+row+k)%3==1:
                    edge=u-w*.41
                    b(edge,.366,f,.99,.14,1.95,'41535f')
                    b(edge,.448,f,.86,.04,1.82,'638395')


def apartment():
    # U opens to the east. The northern gap is retained below the tennis courts.
    step('新学生公寓 · 架空层与院落',82,-210,3,201,38,44)
    box(83,-211,.111,89,92,.12,'c9bbaa')
    box(91,-211,.18,61,42,.05,'e1d2bd')
    for x,y,w,d in ((82,-180,80,20),(82,-242,80,20),(52,-211,20,42)):
        box(x,y,4.48,w,d,.84,CREAM)
        box(x,y,2.09,w-7,d-7,4.18,GLASS)
        box(x,y,.39,w-6,d-6,.72,'a69b87')
        for t in (-1,1):
            for i in range(round((w-4)/6)+1):
                box(x-w/2+2+(w-4)*i/round((w-4)/6),y+t*(d/2-1),2.25,.8,.8,4.5,CREAM)
            for i in range(1,round((d-4)/6)):
                box(x+t*(w/2-2),y-d/2+2+(d-4)*i/round((d-4)/6),2.25,.8,.8,4.5,CREAM)
    step('内院 · 环形景观连廊',91,-211,3,108,64,52)
    # The ring and three radial passages link the dormitory wings at the first level.
    cx,cy=88,-211
    for i in range(72):
        a=i*5
        t=math.radians(a)
        x,y=cx+13*math.cos(t),cy+13*math.sin(t)
        box(x,y,3.86,3.72,1.33,.41,'d6c8ad',a)
        for r in (11.18,14.82):
            box(cx+r*math.cos(t),cy+r*math.sin(t),4.47,.14,1.31,1.29,'9c4c2d',a)
        if i%6==0:
            cyl(x,y,1.93,.187,3.86,'5d544b',10)
    for x,y,w,d in ((69,-211,14,3.56),(88,-194,3.56,8),(88,-228,3.56,8)):
        box(x,y,3.85,w,d,.38,'d6c8ad')
        for t in (-1,1):
            if w>d:box(x,y+t*1.75,4.46,w,.14,1.27,'9c4c2d')
            else:box(x+t*1.75,y,4.46,.14,d,1.27,'9c4c2d')
    cyl(cx,cy,.22,8.55,.12,'e7d9c5',40)
    cyl(cx,cy,.42,5.35,.43,'ba8774',32)
    cyl(cx,cy,.69,5.08,.17,'90ab57',32)
    for y in (-201,-221):
        box(111,y,.43,15,6,.45,'b89e84')
        box(111,y,.78,14.54,5.63,.34,'819d53')
    step('新学生公寓 · 三面围合的宿舍楼',82,-210,21,234,56,31)
    for x,y,w,d in ((82,-180,80,20),(82,-242,80,20),(52,-211,20,42)):
        box(x,y,24.26,w,d,38.96,CREAM)
        box(x,y,43.84,w+.42,d+.42,.36,'f5f0e6')
        box(x,y,44.04,w-1,d-1,.09,'aaada7')
    step('新学生公寓 · 双层窗框与横向玻璃带',83,-216,22,177,21,24)
    bays(82,-252,0,11,79,(0,10))
    group('新公寓 · 北翼外立面')
    bays(82,-170,180,11,79,(0,10))
    group('新公寓 · 沿华家池路立面')
    bays(42,-211,-90,11,81,(2,8))
    step('新学生公寓 · 内庭橙色遮阳格栅',82,-211,24,169,77,31)
    bays(62,-211,90,6,41,(0,5))
    for y in (-180,-242):
        group('新公寓 · 东面山墙')
        bays(122,y,90,3,19.5,(1,))
    group('新公寓 · 南北内庭')
    bays(92,-232,180,8,59,(0,7))
    bays(92,-190,0,8,59,(0,7))
    step('新学生公寓 · 绿化屋顶与设备平台',83,-211,34,190,58,53)
    for y in (-180,-242):
        box(84,y,44.22,41,9,.33,'88a566')
        for t in (-1,1):
            box(82,y+t*9.82,44.51,80,.32,1.01,CREAM)
            box(82+t*39.81,y,44.51,.33,19.5,1.01,CREAM)
            box(82+t*29,y,45.6,9.7,8.2,3.23,'dbd8cb')
            box(82+t*29,y,47.32,10.2,8.65,.32,CREAM)
        for i in range(9):
            x=67+i*4
            box(x,y+6,44.54,3.7,2.1,.87,'dadcda')
            for off in (-.76,.76):
                cyl(x+off,y+6,45,.64,.1,'485963',12)
    for x in (42.18,61.82):box(x,-211,44.51,.33,42,1.02,CREAM)
    for y in (-196,-226):
        box(52,y,45.34,8,6.3,2.87,STONE)
        box(52,y,46.87,8.7,7,.27,CREAM)
    for i in range(8):
        box(52,-220+i*2.5,44.57,10,2.33,.28,'465d71')


def labface(x,y,a,n,w):
    b=panel(x,y,a)
    for i in range(n):
        u=(i-(n-1)/2)*w/n
        pitch=w/n
        b(u,.093,12.17,pitch*.74,.24,15.9,'734437')
        for k in range(5):
            z=2.41+3.98*k
            b(u,.235,z,pitch*.68,.13,2.31,'3f5862')
            b(u,.31,z,.088,.1,2.31,'202f36')
            b(u,.31,z+.57,pitch*.68,.14,.11,'202f36')
            b(u,.35,z-1.21,pitch*.76,.27,.158,STONE)
        if i%3==0:b(u-pitch*.439,.216,12.15,.19,.44,15.95,'ca7853')


def lab():
    step('南门西侧 · 科研大楼基座',186,-207,3,214,17,46)
    wings=[(192,-174,76,20),(185.5,-237,89,25),(204.5,-204.25,36,40.5)]
    for x,y,w,d in wings:
        box(x,y,2.11,w,d,4.22,'d7d3c9')
        box(x,y,4.18,w+.43,d+.43,.32,CREAM)
    box(179,-205,.139,15,38,.13,'8ba471')
    box(160,-219,.126,26,6,.14,'c7b59d')
    step('科研大楼 · 红砖实验楼和连接体',186,-207,10,196,28,36)
    for x,y,w,d in wings:
        box(x,y,12.26,w,d,15.91,'a35236')
        box(x,y,20.39,w+.45,d+.45,.36,CREAM)
        box(x,y,20.64,w-1,d-1,.22,'ada99f')
    step('科研大楼 · 分格窗和竖向陶板',188,-206,11,210,34,28)
    for x,y,a,n,w in [(185.5,-249.5,0,24,87.8),(192,-164,180,20,74.8),
                       (230,-237,90,6,23.6),(230,-174,90,5,18.8),
                       (141,-237,-90,6,23.6),(154,-174,-90,5,18.8),
                       (222.5,-204.25,90,11,39),(186.5,-204.25,-90,11,39),
                       (163.7,-224.5,180,12,44),(170,-184,0,8,30)]:
        group('科研大楼 · 立面窗组')
        labface(x,y,a,n,w)
    step('科研大楼 · 西向门厅和入口雨棚',182,-205,7,119,-62,33)
    box(185,-201,7.74,3.6,16.7,15.48,'506c74')
    for i in range(10):
        box(183.14,-208.8+1.73*i,7.78,.16,.11,15.56,'adc0c2')
    for i in range(5):
        box(183.1,-201,.9+i*3.49,.21,16.8,.16,'adc0c2')
    box(180.62,-201,4.54,6.92,18,.43,CREAM)
    for y in (-209,-193):cyl(178,y,2.26,.26,4.52,'b1b3ae',12)
    for i in range(4):
        box(175+i*.62,-201,.18+i*.091,.64,17,.25+.182*i,'e8e2d1')
    step('科研大楼 · 天窗、机组与通风管',187,-206,18,187,-27,56)
    for x,y in ((203,-196),(203,-216),(174,-237),(216,-236)):
        box(x,y,22.5,13.4,9,3.54,'d6cfc6')
        box(x,y,24.34,13.95,9.57,.29,CREAM)
        for k in range(5):
            box(x-5+k*2.5,y,24.9,1.86,3.7,.89,'879396')
            cyl(x-5+k*2.5,y,25.39,.71,.16,'414c53',10)
    for j in range(11):
        x=165+j*5.6
        box(x,-174,21,5,6,.51,'566879')
        for off in (-1.75,0,1.75):
            box(x+off,-174,21.29,.089,6,.09,'acbdc5')
    for i in range(2):
        bar((201+i*4,-231,21.5),(201+i*4,-176,21.5),.87,.84,'aab8be')
        bar((172,-232+i*3,21.5),(205,-232+i*3,21.5),.84,.86,'aab8be')


def build():
    apartment()
    lab()
