"""Export the supplied Blender campus, without mutating the source file.
Run inside Blender in background mode. Layout is documented in src/scene.js.
"""
import bpy, numpy as np, time, gzip, json, struct
from pathlib import Path

out = Path(__file__).resolve().parents[1] / "public"
out.mkdir(exist_ok=True)
start = time.perf_counter()
parts = []
chunks = []
stats = [0, 0]

def read(collection, key, width, typ=np.int32):
    data = np.empty((len(collection), width), dtype=typ)
    collection.foreach_get(key, data.ravel())
    return data

def mesh_chunk(o):
    mesh = o.data
    vertices = read(mesh.vertices, "co", 3, np.float32)
    transform = np.array(o.matrix_world, dtype=np.float64)
    positions = (vertices @ transform[:3,:3].T + transform[:3,3])
    tris = read(mesh.loop_triangles, "vertices", 3)
    mats = read(mesh.loop_triangles, "material_index", 1)
    # Split shared vertices only where a face has a different material.
    palette = np.array([list(m.diffuse_color[:3]) if m else [.5]*3 for m in mesh.materials])
    palette = np.clip(np.rint((np.maximum(palette, 0)**(1/2.4)*1.055-.055)*255), 0, 255).astype(np.uint8)
    colors = np.zeros(len(positions), np.int32)
    colors[tris.ravel()] = np.repeat(mats, 3)
    if np.any(colors[tris] != mats):
        pairs, indices = np.unique((tris + len(vertices)*mats).ravel(), return_inverse=True)
        colors = pairs // len(vertices)
        positions = positions[pairs % len(vertices)]
        tris = indices.reshape(-1,3)
    # Millimetre precision. Store deltas for better compression of repeated structures.
    xyz = np.rint(positions * 1000).astype('<i4')
    delta = np.diff(xyz, axis=0, prepend=np.zeros((1,3), '<i4'))
    deltatris = np.diff(tris.ravel().astype('<i4'), prepend=np.zeros(1, '<i4'))
    section = int(o.get('分区', '00')[:2])
    group = 'site' if section==1 else ('trees' if section==11 and ('树' in o.get('步骤','') or '林带' in o.name or '湖滨路' in o.get('步骤','') or '绿篱' in o.get('步骤','') or '绿化隔离' in o.get('步骤','')) else 'assets' if section in (10,11) else 'buildings')
    parts.append([len(xyz), tris.size, group, o.name])
    chunks.extend((delta.T.copy().tobytes(), palette[colors].T.copy().tobytes(), deltatris.tobytes()))
    stats[0] += len(xyz)
    stats[1] += len(tris)

for o in sorted(bpy.context.scene.objects, key=lambda ob: ob.name):
    if o.type!='MESH' or o.name=='渲染底衬' or not len(o.data.polygons):continue
    mesh_chunk(o)
header = json.dumps(parts, ensure_ascii=False, separators=(',',':')).encode()
path = out/'campus.bin.gz'
with gzip.open(path,'wb',compresslevel=6) as target:
    target.write(struct.pack('<I',len(header)))
    target.write(header)
    for data in chunks:target.write(data)
print('Exported', len(parts), 'parts',stats,'vertices/triangles', path.stat().st_size, 'bytes', time.perf_counter()-start, flush=True)
# Web-optimized backup views keep navigation available without a graphics context.
for i in [1,7]:
    source = out.parents[1]/'renders'/f'{i}.png'
    im = bpy.data.images.load(str(source))
    assert im.size[0] > 0 and im.has_data, source
    im.file_format='WEBP'
    im.filepath_raw=str(out / f'view{i}.webp')
    im.save()
