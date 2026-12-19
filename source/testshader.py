from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent))
import kit as k
for m in list(k.bpy.data.materials):
    if m.name.startswith('材质 · '):m.user_remap(k.mat(m.name.split(' ')[-1]))
import render
