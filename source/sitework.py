from kit import *
import random
G=json.loads((root/'source/plan.json').read_text())
def line(pts,w,z,h,c):
    for p,q in zip(pts,pts[1:]):
        if math.dist(p,q)>.03:bar((*p,z),(*q,z),w,h,c)
def roadmark(paths):
    for pts in paths:
        for (x,y),(u,v) in zip(pts,pts[1:]):
            L=math.hypot(u-x,v-y)
            for i in range(int(L//9)):
                t=(9*i+4.5)/L
                box(x+(u-x)*t,y+(v-y)*t,.181,4,.18,.02,'f8f1d9',math.degrees(math.atan2(v-y,u-x)))
def build():
    step('按校园轮廓制作分层底座',-45,80,0,1610,-14,52)
    edge=G['outline']
    poly(edge,-14,9.5,'304e53');poly(edge,-4.5,1.25,'d9ae69');poly(edge,-3.25,3.1,'517373')
    step('划定校区与西门外的公园绿地',-45,80,0,1550,-12,54)
    poly(edge,-.15,.12,'7da269')
    poly(G['boundary'],-.03,.03,'96b773')
    for j,w in enumerate(G['lakes']):
        if len(w)<3:continue
        if j==0:step('沿河岸线铺设府溪河与西侧水系',-45,80,0,1550,-10,55)
        group('水面 %02d'%(j+1))
        poly(w,.005,.026,'59a9ac' if j%2 else '499b9e')
        line(w+[w[0]],1.35,.09,.13,'bec6a3')
    for i,(paths,kerb,tri) in enumerate(G['roads']):
        names=['校区边界公路与车道线','西溪路、华家池路和湖滨路','紫金港路与玉泉路','园路、步道与宿舍支路']
        step(names[i],-32,80,0,1490,-8+i*4,56)
        group(names[i]+' · 路缘')
        z=[.16,.14,.121,.092][i]
        for p in kerb:face([(*v,z-.01) for v in p],'d3d0bc')
        group(names[i]+' · 路面')
        for p in tri:face([(*v,z) for v in p],['68777a','8f9999','b1afa4','d9cfb4'][i])
        if i==0:roadmark(paths)
    step('府溪河桥面与石栏杆',262,116,1,570,-32,46)
    for j,(x,y,w,a) in enumerate([(278,58,29,0),(277,32,25,0),(278,-31,28,0),(278,-60,32,0),(272,256,38,-55),(24,379,27,90),(381,184,37,90),(268,-226,26,0)]):
        group('跨河桥 %02d'%(j+1))
        def loc(u,v,z):return (x+u*cos(radians(a))-v*sin(radians(a)),y+u*sin(radians(a))+v*cos(radians(a)),z)
        box(x,y,.24,w,8,.35,'c3bdad',a)
        box(x,y,.427,w,6.7,.04,'979f9d',a)
        for b in [-3.76,3.76]:
            for z in [.58,1.02,1.56]:bar(loc(-w/2,b,z),loc(w/2,b,z),.26,.18,'eae1ca')
            for k in range(15):box(*loc(w*(k/14-.5),b,1.08),.28,.36,1.36,'d4d4be',a)
    step('西门广场与迎宾草坪',-147,0,0,408,-10,55)
    box(-150,0,.043,228,54,.075,'c6bea9')
    box(-302,0,.049,76,55,.08,'d7d1bd')
    for x in range(-330,-265,4):box(x,0,.098,.09,55,.016,'a5a595')
    for x in range(-255,-44,16):
        for s in (-1,1):
            if -185<x<-145 or x>-135:continue
            box(x,16*s,.11,11,21,.11,'87ae5d')
    for x in range(-157,-60,15):
        for s in (-1,1):
            box(x,16*s,.09,6,21,.016,'e1d8c7')
    box(-151,0,.108,224,10,.045,'a7a496')
    for y in [-5,5]:box(-151,y,.147,224,.65,.05,'f7edce')
    box(-61,0,.165,31,17,.09,'e5dcc5');box(-61,0,.22,29,15,.04,'9a9c8c')
    box(-64,0,.254,5,5,.06,'c5c6af',45)
    for j in range(15):box(-285+j*1.1,0,.145,.5,12,.05,'f1e8d5')
    step('图书馆台基与东广场铺装',34,0,1,402,-14,43)
    box(-8,0,.058,71,55,.08,'e2d8c7')
    box(144,0,.04,221,54,.075,'cbc1ac')
    for x in range(56,174,15):box(x,0,.085,8,54,.012,'efe5d3' if x>120 else '8cac62')
    for i in range(12):box(39+i,0,.098,.13,54,.03,'9d9e96')
    box(236,0,.094,21,52,.018,'84a861')
    step('露天广场扇形阶梯与舞台',203,0,2,150,-39,39)
    cx=213
    for s in (-1,1):
        for j in range(9):
            r=15+j*1.13
            pts=[(cx-r*cos(t*.056),s*r*sin(t*.056)) for t in range(22)]
            line(pts,1.27,.1+.155*(j+1),.31*(j+1),'d2cbba' if j%2 else 'e6decb')
        for a in [.54,1.12]:
            bar((cx-15*cos(a),s*15*sin(a),.9),(cx-25*cos(a),s*25*sin(a),3.69),.46,.8,'acada3')
    box(cx+10,0,.7,8,26,1.3,'997758')
    for i in range(6):box(cx+5+i*.43,0,.17+i*.1,.51,26,.24+.2*i,'ece2cc')
    for y in [-13,13]:box(cx+12,y,3,2,1.2,6,'617579')
    bar((225,-13,6),(225,13,6),1,.5,'819498')
    step('北门、南门与东门值班亭',104,65,0,1250,8,49)
    for x,y,a in [(14,410,0),(253,-268,0),(446,10,90)]:
        group('门卫室')
        box(x,y,1.85,9,5,3.6,'dfd4be',a);box(x,y,2.21,9.15,5.18,1.62,'486976',a)
        for i in range(-4,5):
            box(x+i*cos(radians(a)),y+i*sin(radians(a)),2.2,.12,5.29,1.75,'d9d4c7',a)
        box(x,y,3.9,11,7,.48,'fcf3dc',a)
    step('教学楼前庭与广场基面',-163,83,0,865,-29,48)
    for x,y,w,d,a in [(-218,62,60,42,0),(-282,78,56,63,0),(-129,-59,55,39,0),(-208,286,169,45,0),(-87,325,113,69,15),(-47,291,43,43,15),(-245,350,91,36,-12),(217,340,101,74,-11),(182,-205,102,104,0),(87,-207,88,99,0),(-64,-212,109,90,0)]:
        box(x,y,.03,w,d,.055,'d6cbb7',a)
    # Breaks in the perimeter hedge keep each entrance open
    step('围墙、石柱与通透围栏',-66,77,0,1470,-12,52)
    for x,y,u,v in [(-330,33,-330,304),(-330,-263,-330,-34),(-330,-271,249,-271),(277,-271,412,-271),(416,-265,440,-24),(447,23,464,236),(-126,436,11,413),(35,410,342,361)]:
        group('周界 · 矮墙')
        bar((x,y,.38),(u,v,.38),.54,.74,'a18f74')
        bar((x,y,1.85),(u,v,1.85),.15,.12,'394e4c')
        L=int(math.hypot(u-x,v-y)/.72)
        for i in range(L+1):
            a=i/L;X=x+(u-x)*a;Y=y+(v-y)*a
            if i%8==0:
                box(X,Y,1.06,.66,.66,2.12,'c7bfab');box(X,Y,2.14,.85,.85,.16,'dad5bd')
            else:box(X,Y,1.38,.065,.065,1.4,'486261')

