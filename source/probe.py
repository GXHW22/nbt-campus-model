import bpy,time,sys,traceback
from pathlib import Path
root=Path(__file__).resolve().parents[1]
bpy.context.preferences.view.show_splash=False
def test():
    try:
        print('TEST',bpy.context.screen,flush=True)
        bpy.context.scene.render.image_settings.file_format='JPEG'
        bpy.context.scene.render.image_settings.quality=95
        a=next(a for a in bpy.context.screen.areas if a.type=='VIEW_3D')
        for i in range(4):
            a.spaces.active.region_3d.view_distance=15+i*4
            bpy.ops.wm.redraw_timer(type='DRAW_WIN_SWAP',iterations=2)
            t=time.time()
            bpy.ops.screen.screenshot(filepath=str(root/('probe%d.jpg'%i)))
            print('shot',time.time()-t,flush=True)
    except:traceback.print_exc()
    bpy.ops.wm.quit_blender()
bpy.app.timers.register(test,first_interval=1.3)
