from kit import *
import kit
def build():
    k=kit
    # Store camera bookmarks on the timeline. The campus itself remains static and editable.
    sc.render.engine='CYCLES';sc.cycles.samples=24
    sc.cycles.use_denoising=True;sc.cycles.max_bounces=4;sc.cycles.diffuse_bounces=2
    sc.render.resolution_x=2880;sc.render.resolution_y=1800;sc.render.resolution_percentage=100
    sc.render.image_settings.file_format='PNG'
    sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
    sc.view_settings.exposure=-.12
    sc.world.use_nodes=True;bg=next(n for n in sc.world.node_tree.nodes if n.type=='BACKGROUND')
    bg.inputs[0].default_value=(.65,.81,1,1);bg.inputs[1].default_value=.82
    light=bpy.data.lights.new('西南日照','SUN');light.energy=3.35;light.angle=.105;light.color=(1,.862,.715)
    sun=bpy.data.objects.new('日照 · 午后',light);k.coll.objects.link(sun);sun.location=(0,0,538);sun.rotation_euler=orient(-57,47).to_euler()
    # Invisible only in the working viewport, the large plane receives the model's contact shadows.
    data=bpy.data.meshes.new('背景');data.from_pydata([(-6000,-6000,-14.04),(6000,-6000,-14.04),(6000,6000,-14.04),(-6000,6000,-14.04)],[],[(0,1,2,3)])
    o=bpy.data.objects.new('渲染底衬',data);k.coll.objects.link(o);data.materials.append(mat('cbd6d7'));o.hide_set(True)
    views=[('校园鸟瞰',-41,69,4,1545,-37,40),('南北教学楼与中轴线',-121,39,9,614,-48,32),('图书馆',-6,0,22,153,-66,19),('北操场与体育馆',141,237,4,448,-23,41),('正门',-313,0,5,66,-86,10),('钟楼',-291,-64,28,100,-67,19),('总平面',-47,81,0,1310,0,90),('府溪河与公寓',289,146,9,528,-31,42),('可珍讲堂',-95,329,15,213,41,31),('南部庭院',-181,-167,4,356,-24,48)]
    views[0]=('校园鸟瞰',-41,32,4,1485,-37,40)
    views[6]=('总平面',-47,81,0,1385,0,90)
    cams=[]
    for i,(name,x,y,z,w,az,el) in enumerate(views,1):
        d=bpy.data.cameras.new(name)
        d.type='ORTHO';d.ortho_scale=w;d.clip_end=5000;d.clip_start=.1
        c=bpy.data.objects.new('%02d · '%i+name,d);k.coll.objects.link(c)
        c.rotation_euler=orient(az,el).to_euler()
        c.location=Vector((x,y,z)) + orient(az,el) @ Vector((0,0,1600))
        sc.timeline_markers.new(name,frame=i).camera=c
        cams.append(c)
    sc.camera=cams[0];sc.frame_start=1;sc.frame_end=len(cams);sc.frame_set(1)
    txt=bpy.data.texts.new('00 使用说明与资料来源')
    txt.write("""浙大宁波理工学院  |  校园建筑与景观
采用米制，图书馆位于原点，X 沿主轴向东，Y 朝校园北门，地图正北近似为 (-0.269, 0.964)。
按数字小键盘 0 进入相机视图。时间线第 1 至 10 帧可切换不同机位。
各区按集合分类，建筑部位已独立命名，标识文字均为网格，可直接编辑。室外建筑与景观示意，未核实立面、层数、绿化、更新工程和场地细节均按参考估算。无室内全图，不能用于测量或施工。
平面与影像参考
https://zsw.nbt.edu.cn/info/1029/3541.htm
https://zsw.nbt.edu.cn/info/1029/3348.htm
https://www.nbt.edu.cn/xysh/nlsj/lgjz.htm
https://lib.nbt.edu.cn/shownew/showdetail.php?id=2312
https://www.nbt.edu.cn/info/1025/105792.htm
https://www.nit.zju.edu.cn/info/1024/106912.htm
Esri World Imagery / Maxar 等影像提供者，仅用于辨识场地与建筑。
地图数据 © OpenStreetMap contributors (ODbL) via OpenFreeMap
https://www.openstreetmap.org/copyright   https://openfreemap.org/
""")
    sc['参考范围']='2026 年校园总平面与航片的室外近似复原'
    sc['地图数据']='© OpenStreetMap contributors · ODbL via OpenFreeMap'
    sc['建模步骤']=k.n
    for i in [6,1,2,3,7,0]:
        name,x,y,z,w,az,el=views[i]
        k.shot('视角检查  ·  '+name,(x,y,z,w*1.056,az,el),2.7)
    k.look((-40,75,4,1615,-35,40))
    sc.display.viewport_aa='8'
    bpy.context.view_layer.objects.active=None
    directory=root/'交付';directory.mkdir(exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(directory/'浙大宁波理工学院.blend'),compress=True,check_existing=False)
    k.shot('保存 Blender 工程',(-40,75,4,1615,-35,40),2.4)

