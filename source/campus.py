"""Live creation and synchronized GUI capture. Run in a separate Blender process with factory settings."""
import bpy,sys,traceback,time,importlib
from pathlib import Path
src=Path(__file__).resolve().parent;sys.path.insert(0,str(src))
import kit as k
root=src.parent
bpy.context.preferences.view.show_splash=False
bpy.context.preferences.view.show_tooltips=False
if not bpy.app.background:bpy.context.preferences.view.language='zh_HANS'
jobs=[
 ('01  场地与道路','sitework','build'),
 ('02  西门与图书馆','icons','build'),
 ('03  北教学园区','academic','north'),
 ('04  学术交流区','hall','build'),
 ('05  南教学园区','academic','south'),
 ('06  运动场地','sports','build'),
 ('07  生活园区','dorms','build'),
 ('08  北岸与体育馆','gym','build'),
 ('09  新公寓与科研大楼','qixin','build'),
 ('10  竺园与随园','statues','build'),
 ('11  园林与街景','landscape','build'),
 ('12  全景检查','finish','build')]
def run():
    try:
        if not k.events:k.begin()
        while jobs:
            name,file,func=jobs[0]
            if not (src/(file+'.py')).exists():return 2
            jobs.pop(0)
            mod=importlib.import_module(file)
            k.chapter(name)
            getattr(mod,func)()
            k.finish()
        (k.recdir/'done.txt').write_text(f'{len(k.events)} {k.n} {len(k.objects)} {k.polygons}')
    except Exception:
        k.recdir.mkdir(exist_ok=True)
        (k.recdir/'error.txt').write_text(traceback.format_exc(),encoding='utf8')
        traceback.print_exc()
    bpy.ops.wm.quit_blender()
    return None
bpy.app.timers.register(run,first_interval=1.2)

