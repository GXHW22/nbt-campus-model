import bpy,sys
from pathlib import Path
r=Path(__file__).resolve().parents[1];d=r/'renders';d.mkdir(exist_ok=True)
s=bpy.context.scene
p=bpy.context.preferences.addons['cycles'].preferences
p.compute_device_type='OPTIX';p.get_devices()
for dev in p.devices:
    dev.use=(dev.type=='OPTIX')
    print('RENDER DEVICE',dev.name,dev.use)
s.cycles.device='GPU' if any(t.use for t in p.devices) else 'CPU'
s.cycles.use_denoising=True
params=sys.argv[sys.argv.index('--')+1:]
s.render.resolution_percentage=int(params[0]);s.cycles.samples=int(params[1])
print('CHECK',len(s.objects),s.get('乔木数量'),s.get('建模步骤'),len(s.timeline_markers),sum(len(o.data.polygons) for o in s.objects if o.type=='MESH'),[im.filepath for im in bpy.data.images if im.source=='FILE' and im.filepath])
for i in params[2:]:
    s.frame_set(int(i))
    print('CAMERA',s.camera.name,flush=True)
    s.render.filepath=str(d/(i+'.png'))
    bpy.ops.render.render(write_still=True)
