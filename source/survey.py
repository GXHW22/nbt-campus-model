# Project GIS paths and water outlines onto the campus axis. No scene geometry is authored here.
from pathlib import Path
import sys,math,json
root=Path(__file__).resolve().parents[1];sys.path.insert(0,str(root/'toolkit'))
from shapely import Polygon,LineString,Point,union_all,constrained_delaunay_triangles
from PIL import Image
import random
G=json.loads((root/'refs_geo/geo.json').read_text(encoding='utf8'))
def tr(p):
 x,y=p;return round(.964*x-.269*y+48,2),round(.269*x+.964*y+66,2)
g={k:[[tr(p) for p in r['pts']] for r in G[k]] for k in ['water','building','transportation']}
g['boundary']=[tr(p) for p in G['boundary']]
site=[(-588,-264),(-582,382),(-570,406),(-536,422),(-276,464),(-197,472),(-114,468),(358,393),(404,378),(443,354),(472,314),(488,271),(490,226),(439,-286),(431,-301),(-559,-302),(-578,-290)]
g['outline']=site
poly=Polygon(site)
W=[Polygon(g['water'][i]).buffer(0) for i in [0,1,2,4,5,7,9]]
W+= [Polygon([(-501,-29),(-494,24),(-465,66),(-443,154),(-431,196),(-404,236),(-405,300),(-416,341),(-385,387),(-350,403),(-325,410),(-293,410),(-285,425),(-362,421),(-416,390),(-481,392),(-538,360),(-545,338),(-564,317),(-554,302),(-548,263),(-523,237),(-523,209),(-490,182),(-480,139),(-501,88),(-519,55),(-514,14),(-522,-37)]).buffer(12).buffer(-13),Polygon([(-511,-17),(-477,-108),(-464,-167),(-454,-201),(-420,-227),(-389,-230),(-360,-252),(-437,-246),(-474,-213),(-484,-164),(-500,-116),(-530,-56)]).buffer(7).buffer(-6)]
water=union_all(W).intersection(poly.buffer(-.3))
g['lakes']=[]
for p in water.geoms if hasattr(water,'geoms') else [water]:
 if p.area>1:g['lakes'].append(list(p.exterior.coords)[:-1])
T=g['transportation']
streets=[T[i] for i in [108,109,110,111,112,115,116,127,128,129,137]]
streets+=[[(-576,-255),(-570,382),(-555,399),(-540,401),(-245,444)],[(-578,0),(-340,0)]]
drive=[T[i] for i in [3,10,36,38,39,40,41,43,44,45,52,53,55,57,58,59,63,102,106,118,119,121,123,126]]
drive+=[[(-306,283),(-307,334),(-293,353),(-245,340),(-224,328)],[(-287,251),(-152,251),(24,251),(24,423)], [(-265,250),(-264,-60),(-269,-139),(-269,-262),(245,-264)],[(28,251),(30,43),(30,-264)],[(24,346),(-17,347),(-58,252)],[(17,311),(-34,310)],[(25,390),(89,366),(161,335),(185,326)],[(270,356),(280,316),(258,279),(247,243)],[(-341,-10),(-265,-10)],[(-341,10),(-265,10)],[(-268,-57),(-143,-57)],[(290,-2),(454,-2)],[(288,209),(291,364)],[(295,240),(381,228),(396,211),(453,200)]]
walk=[T[i] for i in [7,8,9,13,16,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,64,65,66,67,68,69,70,72,75,76,77,78,79,80,81,82,83,84,85,87,88,89,95,96,97,98,100,117,122,124,125]]
walk+=[[(-363,-266),(-372,-122),(-417,-74),(-440,-51),(-476,-52),(-527,-113),(-547,-271)],[(-475,-263),(-465,-223),(-420,-178),(-428,-138),(-485,-97),(-521,-72),(-535,-30)],[(-370,32),(-420,65),(-479,61),(-559,35)],[(-521,28),(-479,113),(-486,170),(-523,204),(-560,300),(-547,354),(-476,395),(-358,410)], [(-427,80),(-412,158),(-382,224),(-395,323),(-380,371),(-338,408)], [(-348,299),(-391,270),(-420,173)], [(-247,330),(-240,293),(-238,251)], [(-219,85),(-219,27)], [(-130,-74),(-130,-29)],[(293,80),(440,80)],[(297,167),(404,165)],[(192,312),(247,257)]]
drive[-1]=[(295,240),(381,228),(396,229),(460,220)]
walk[-3:-1]=[[(293,86),(403,86)],[(295,126),(358,126)]]
axis=[[(-265,y),(299,y)] for y in (32,-32)]
roads=[]
for paths,w in [(streets,11),(drive,6.8),(axis,7),(walk,3.1)]:
 p=union_all([LineString(s).buffer(w/2,quad_segs=4) for s in paths if len(s)>1]).intersection(poly.buffer(-1))
 def tess(shape):return [[list(q) for q in t.exterior.coords[:-1]] for t in constrained_delaunay_triangles(shape.simplify(.09)).geoms]
 roads.append([paths,tess(p.buffer(.8,quad_segs=3)),tess(p)])
g['roads']=roads
avoid=union_all([LineString(s).buffer(w/2+1.85) for paths,w in [(streets,11),(drive,6.8),(axis,7),(walk,3.1)] for s in paths]+[water.buffer(.8)])
zone=poly.buffer(-4).difference(avoid)
random.seed(8838);pix=Image.open(root/'survey.jpg').convert('RGB').load()
def vegetation(x,y):
 u,v=round(1090+(x*.563+y*.157)/.341618),round(1299+(x*.157-y*.563)/.341618)
 if not(3<u<2396 and 3<v<2396):return x<-363 and random.random()<.38
 r,g,b=pix[u,v];return g>r*1.03 and g>b*1.12 and g>38 and g<161
g['plants']=[]
for i in range(-81,67):
 for j in range(-40,64):
  x=i*7.3+random.uniform(-2,2);y=j*7.3+random.uniform(-2,2)
  if vegetation(x,y) and zone.contains(Point(x,y)):g['plants'].append((round(x,1),round(y,1)))
print(len(g['plants']))
(root/'source/plan.json').write_text(json.dumps(g,separators=(',',':')),encoding='utf8')

