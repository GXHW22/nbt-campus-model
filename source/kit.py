"""Metric modelling primitives, material library, and live Blender build recorder."""
import bpy, math, time, json, sys
from math import sin,cos,pi,radians
from mathutils import Vector, Euler
from pathlib import Path
root=Path(__file__).resolve().parents[1]
recdir=root/'capture'
sc=bpy.context.scene
V=[]; F=[]; C=[]; mats={}; fonts={}; events=[]; stepdata=None; section=''; coll=None
n=0; polygons=0; pending=[]; lastview=None; objects=[]; timestamp=time.time()
record=not bpy.app.background
def P(u,v):
    return (u-1090)*.563+(v-1299)*.157,(u-1090)*.157-(v-1299)*.563
def lin(c):
    c=c.lstrip('#')
    if len(c)==3:c=''.join(ch*2 for ch in c)
    return tuple(((int(c[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4))
def mat(c):
    if c in mats:return mats[c]
    m=bpy.data.materials.new('材质 · '+c)
    m.diffuse_color=(*lin(c),1)
    r,g,b=lin(c)
    m.roughness=0.28 if b>r*1.48 and b>.055 else .76
    if c in ('59a9ac','60b1b2','499b9e'):m.roughness=.19
    m.use_nodes=True
    bs=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    bs.inputs['Base Color'].default_value=m.diffuse_color
    bs.inputs['Roughness'].default_value=m.roughness
    if m.roughness<.35:bs.inputs['Metallic'].default_value=.28
    if c in ('96b773','7da269','59a9ac','499b9e','929696','68777a','d6cbb7','8f9999'):
        tree=m.node_tree
        tex=tree.nodes.new('ShaderNodeTexNoise');tex.location=(-630,120)
        coord=tree.nodes.new('ShaderNodeTexCoord');coord.location=(-865,100)
        tree.links.new(coord.outputs['Object'],tex.inputs['Vector'])
        tex.inputs['Scale'].default_value=.086 if c in ('96b773','7da269') else .46
        tex.inputs['Detail'].default_value=4
        ramp=tree.nodes.new('ShaderNodeValToRGB');ramp.location=(-335,140)
        ramp.color_ramp.elements[0].color=(r*.51,g*.54,b*.65,1)
        ramp.color_ramp.elements[1].color=(r*1.24,g*1.2,b*1.14,1)
        tree.links.new(tex.outputs['Fac'],ramp.inputs['Fac'])
        tree.links.new(ramp.outputs['Color'],bs.inputs['Base Color'])
        if m.roughness<.22:
            bump=tree.nodes.new('ShaderNodeBump');bump.location=(-300,-140)
            bump.inputs['Strength'].default_value=.22
            tree.links.new(tex.outputs['Fac'],bump.inputs['Height'])
            tree.links.new(bump.outputs['Normal'],bs.inputs['Normal'])
    mats[c]=m
    return m
def attach(o):
    global polygons
    coll.objects.link(o)
    o['步骤']=stepdata[0];o['分区']=section
    polygons+=len(o.data.polygons)
    objects.append(o)
def flush():
    if not V:return
    m=bpy.data.meshes.new(label)
    lookup={c:i for i,c in enumerate(dict.fromkeys(C))}
    for c in lookup:m.materials.append(mat(c))
    x=[p[0] for p in V];y=[p[1] for p in V];z=[p[2] for p in V]
    origin=((min(x)+max(x))*.5,(min(y)+max(y))*.5,min(z))
    a,b,d=origin
    m.from_pydata([(p[0]-a,p[1]-b,p[2]-d) for p in V],[],F)
    m.polygons.foreach_set('material_index',[lookup[c] for c in C])
    m.update()
    o=bpy.data.objects.new(label,m)
    o.location=origin
    attach(o)
    V.clear();F.clear();C.clear()
def group(name):
    global label
    flush()
    label=str(name)
def add(vs,fs,c):
    s=len(V);V.extend(vs)
    for f in fs:F.append(tuple(s+i for i in f));C.append(c)
def face(pts,c):
    s=len(V);V.extend(pts);F.append(tuple(range(s,len(V))));C.append(c)
cube=((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))
def box(x,y,z,w,d,h,c,a=0):
    u=radians(a);l=cos(u);s=sin(u)
    xx=l*w*.5;xy=s*w*.5;yx=-s*d*.5;yy=l*d*.5
    q=((x-xx-yx,y-xy-yy),(x+xx-yx,y+xy-yy),(x+xx+yx,y+xy+yy),(x-xx+yx,y-xy+yy))
    add([(i,j,k) for k in (z-h*.5,z+h*.5) for i,j in q],cube,c)
def poly(pts,z,h,c):
    pts=list(pts)
    if pts[0]==pts[-1]:pts.pop()
    N=len(pts)
    if sum(pts[i-1][0]*pts[i][1]-pts[i-1][1]*pts[i][0] for i in range(N))<0:pts.reverse()
    if h==0:face([(x,y,z) for x,y in pts],c);return
    add([(x,y,k) for k in (z,z+h) for x,y in pts],[tuple(reversed(range(N))),tuple(range(N,2*N))]+[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)],c)
def cylinder_vs(vs,n,c):
    add(vs,[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],c)
def cyl(x,y,z,r,h,c,n=24,rt=None):
    if rt is None:rt=r
    cylinder_vs([(x+rad*cos(2*pi*i/n),y+rad*sin(2*pi*i/n),k) for rad,k in ((r,z-h*.5),(rt,z+h*.5)) for i in range(n)],n,c)
def axes(p,q):
    v=Vector(q)-Vector(p)
    v.normalize()
    a=Vector((-v.y,v.x,0)).normalized() if abs(v.z)<.99999 else Vector((1,0,0))
    return a,v.cross(a).normalized()
def beam(p,q,r,c,n=8):
    a,b=axes(p,q)
    vs=[a*(r*cos(2*pi*i/n))+b*(r*sin(2*pi*i/n)) for i in range(n)]
    cylinder_vs([tuple(Vector(t)+m) for t in (p,q) for m in vs],n,c)
def bar(p,q,w,h,c):
    a,b=axes(p,q);a*=w*.5;b*=h*.5
    add([tuple(Vector(t)+m) for t in (p,q) for m in (-a-b,a-b,a+b,-a+b)],cube,c)
def sign(txt,x,y,z,size,c,a=0,font='simhei'):
    if font not in fonts:
        path=Path('C:/Windows/Fonts')/(font+'.ttf')
        if not path.exists():path=Path('C:/Windows/Fonts/simhei.ttf')
        fonts[font]=bpy.data.fonts.load(str(path))
    f=bpy.data.curves.new('字模','FONT')
    f.body=txt;f.align_x='CENTER';f.align_y='CENTER';f.size=size;f.extrude=min(.04,size*.045);f.resolution_u=4
    f.font=fonts[font]
    t=bpy.data.objects.new('标识',f)
    sc.collection.objects.link(t)
    dg=bpy.context.evaluated_depsgraph_get()
    m=bpy.data.meshes.new_from_object(t.evaluated_get(dg),depsgraph=dg)
    bpy.data.objects.remove(t,do_unlink=True);bpy.data.curves.remove(f)
    o=bpy.data.objects.new('铭牌 · '+txt,m);o.location=(x,y,z);o.rotation_euler=(pi/2,0,radians(a))
    m.materials.append(mat(c));attach(o)
def orient(az,el):
    return Euler((radians(90-el),0,radians(az)),'XYZ').to_quaternion()
def look(view):
    x,y,z,w,az,el=view
    rv=space.region_3d
    rv.view_perspective='ORTHO';rv.view_rotation=orient(az,el);rv.view_location=(x,y,z)
    rv.view_distance=w*space.lens/72
    area.tag_redraw()
def shot(title,view,duration,special=False):
    if not record:return
    if view:look(view)
    bpy.context.view_layer.update()
    bpy.ops.wm.redraw_timer(type='DRAW_WIN_SWAP',iterations=2 if duration>.4 else 1)
    f='%05d.png'%len(events)
    bpy.ops.screen.screenshot(filepath=str(recdir/f))
    row=dict(file=f,chapter=section,step=n,title=title,objects=len(objects),faces=polygons,duration=duration,view=view,time=time.time()-timestamp)
    events.append(row)
    with (recdir/'shots.jsonl').open('a',encoding='utf8') as stream:stream.write(json.dumps(row,ensure_ascii=False)+'\n')
def finish():
    global lastview,stepdata
    if stepdata:
        flush()
        title,view=stepdata
        if objects:
            bpy.context.view_layer.objects.active=objects[-1]
        shot(title,view,1.26)
        print(f'MODEL {n:03} | {section} | {title} | {len(objects)} / {polygons}',flush=True)
        lastview=view;stepdata=None
def chapter(s):
    global section,coll
    finish()
    section=s
    coll=bpy.data.collections.new(s);sc.collection.children.link(coll)
def step(name,x,y,z,width,az,el):
    global stepdata,n,label
    finish()
    view=(x,y,z,width,az,el)
    n+=1
    stepdata=(name,view);label=name
    if record and lastview:
        d=math.dist(lastview[:3],view[:3])/max(width,lastview[3])
        delta=(az-lastview[4]+180)%360-180
        if .08<d<.68 and abs(delta)<60 and .45<width/lastview[3]<2.2:
            for i in range(1,6):
                t=i/5
                v=tuple(a+(b-a)*t for a,b in zip(lastview,view))
                shot(name,(*v[:4],lastview[4]+delta*t,v[5]),.08334)
        elif d>=.14 or abs(delta)>18:shot(name,view,.32)
def style(sh):
    sh.light='STUDIO';sh.studio_light='paint.sl';sh.color_type='MATERIAL'
    sh.show_object_outline=False;sh.show_specular_highlight=False
    sh.show_cavity=True;sh.cavity_type='BOTH'
    sh.curvature_ridge_factor=.4;sh.curvature_valley_factor=1.2
    sh.cavity_ridge_factor=.28;sh.cavity_valley_factor=1.5
    sh.show_shadows=True;sh.shadow_intensity=.38
    sh.background_type='WORLD'
def begin():
    global area,space,section,n
    recdir.mkdir(exist_ok=True)
    if record:(recdir/'shots.jsonl').write_text('',encoding='utf8')
    area=next(a for a in bpy.context.screen.areas if a.type=='VIEW_3D')
    space=area.spaces.active
    section='00  建模准备'
    shot('载入 Blender 默认场景',None,1.8)
    for o in list(bpy.data.objects):bpy.data.objects.remove(o,do_unlink=True)
    for c in list(bpy.data.collections):bpy.data.collections.remove(c)
    for f in bpy.data.fonts:
        if f.users==0:bpy.data.fonts.remove(f)
    sc.unit_settings.system='METRIC';sc.unit_settings.scale_length=1
    space.clip_end=15000;space.clip_start=.12;space.lens=50
    space.overlay.show_floor=True;space.overlay.show_cursor=False
    space.overlay.show_text=False;space.overlay.show_extras=False;space.overlay.show_relationship_lines=False
    sc.world.color=lin('c8d9dd')
    sc.display.light_direction=(.45,.58,-.7)
    sc.display.matcap_ssao_distance=2.5
    sc.display.viewport_aa='FXAA'
    style(space.shading);style(sc.display.shading)
    shot('清空场景  ·  将建模单位设为米',(40,75,0,1450,-22,51),2.1)
    space.overlay.show_overlays=False
    bpy.context.preferences.filepaths.save_version=0
    bpy.context.preferences.filepaths.use_file_compression=True

