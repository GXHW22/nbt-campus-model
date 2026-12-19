"""Package the captured Blender window steps and verified scene views as chaptered H.264."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys,os,json,subprocess,hashlib,time
r=Path(__file__).resolve().parents[1]
work=r/'encode';work.mkdir(exist_ok=True)
out=r/'交付'/'浙大宁波理工学院_从零建模记录.mp4'
ff=next((r/'toolkit/imageio_ffmpeg/binaries').glob('ffmpeg*.exe'))
D=r/'capture'
events=[json.loads(l) for l in (D/'shots.jsonl').read_text(encoding='utf8').splitlines()]
assert set(e['step'] for e in events if e['duration']>1)==set(range(167))
assert len(events)==len(set(hashlib.md5((D/e['file']).read_bytes()).digest() for e in events))
def font(size,b=False):return ImageFont.truetype('C:/Windows/Fonts/'+('msyhbd.ttc' if b else 'msyh.ttc'),size)
b32=font(32,True);b29=font(29,True);f21=font(21);f23=font(23);f18=font(18);f35=font(35,True);f44=font(44,True)
dark='#10292f';teal='#70dbc5';cream='#f7f5ec';muted='#aabec1';gold='#f7c373'
manifest=['ffconcat version 1.0'];chapters=[];frames=0
def save(img,chap,t):
    global frames
    if not chapters or chapters[-1][1]!=chap:chapters.append((frames,chap))
    name=f'f{len(manifest):05d}.png'
    img.save(work/name,compress_level=1)
    n=round(t*24)
    manifest.extend(['file '+name,'option framerate 24',f'duration {n/24:.9f}'])
    frames+=n
def caption(e):
    with Image.open(D/e['file']) as image:im=image.convert('RGB')
    assert im.size==(1920,1080)
    draw=ImageDraw.Draw(im)
    st=e['step'];title=e['title']
    draw.rectangle((0,973,1919,1079),fill=dark)
    draw.rectangle((0,973,1919,976),fill='#385057')
    draw.rectangle((0,973,round(1919*st/166),976),fill=teal)
    draw.text((34,988),'浙大宁波理工学院',font=b29,fill=cream)
    draw.text((35,1031),'BLENDER    /    过程记录',font=f21,fill=teal)
    draw.line((315,997,315,1058),fill='#426066',width=2)
    draw.text((351,988),e['chapter'],font=f21,fill=gold)
    draw.text((349,1018),title,font=b32,fill=cream)
    draw.text((1882,988),f"步骤  {st:03d}  /  166",font=f23,fill=teal,anchor='ra')
    draw.text((1882,1027),f"{e['objects']:,}  个网格对象     {e['faces']:,}  个面",font=f21,fill=muted,anchor='ra')
    return im
for i,e in enumerate(events):
    if i%75==0:print('frame',i,flush=True)
    if i==0:e.update(title='从默认场景开始  ·  校园建筑与景观复原',duration=3.4)
    if i==1:e.update(title='清空场景  ·  按米建模，逐步记录脚本执行过程',duration=2.7)
    if e['step']==0:e['chapter']='00  建模准备'
    save(caption(e),e['chapter'],e['duration'])
tour=[(5,'西大门','门楣与校名'),(6,'钟楼','钟面与外露楼梯'),(3,'图书馆','立面与屋顶采光窗'),(2,'教学园区','中轴线与庭院'),(9,'可珍讲堂','金属挑檐和石麟大楼'),(4,'北运动区','田径场与体育馆'),(8,'府溪河','河岸与生活园区'),(10,'南教学园区','院落与连廊'),(7,'校区平面','沿校园主轴排列'),(1,'校园鸟瞰','浙大宁波理工学院')]
for j,(i,label,desc) in enumerate(tour):
    p=r/'renders'/f'{i}.png'
    for k in range(250):
        try:
            pic=Image.open(p)
            if pic.width==2880:pic.load();break
        except OSError:pass
        time.sleep(1)
    assert pic.width==2880
    bg=Image.new('RGB',(1920,1080),dark);bg.paste(pic.resize((1600,1000),Image.Resampling.LANCZOS),(0,0))
    draw=ImageDraw.Draw(bg)
    draw.text((1640,47),'浙大宁波理工学院',font=f23,fill=cream)
    draw.line((1640,105,1878,105),fill='#426068',width=2)
    draw.text((1640,376),f'视角   {j+1:02}   /   10',font=f23,fill=teal)
    draw.text((1637,426),label,font=f35,fill=cream)
    draw.text((1640,497),desc,font=f21,fill=muted)
    draw.text((1640,909),'BLENDER   /   CYCLES',font=f18,fill=teal)
    draw.text((1640,947),'校园室外模型',font=f21,fill=cream)
    draw.text((30,1025),'地图数据 © OpenStreetMap contributors  ·  ODbL  /  OpenFreeMap      影像参考 Esri World Imagery      校园平面及建筑参考 浙大宁波理工学院官网',font=f18,fill=muted)
    save(bg,'13  成品渲染',3.2 if i!=1 else 5.3)
manifest.extend([manifest[-3],'option framerate 24'])
(work/'list.txt').write_text('\n'.join(manifest)+'\n',encoding='ascii')
meta=[';FFMETADATA1','title=浙大宁波理工学院 · Blender 从零建模记录','comment=脚本分步建模与 Blender 窗口采集。建筑外观与校园景观为近似复原。地图数据 © OpenStreetMap contributors via OpenFreeMap (ODbL) https://www.openstreetmap.org/copyright']
for i,(n,title) in enumerate(chapters):
    start=round(n/24*1000);end=round((chapters[i+1][0] if i<len(chapters)-1 else frames)/24*1000)
    meta.extend(['[CHAPTER]','TIMEBASE=1/1000',f'START={start}',f'END={end}','title='+title])
(work/'info.txt').write_text('\n'.join(meta)+'\n',encoding='utf8')
print('encoding',frames,frames/24,chapters,flush=True)
subprocess.run([str(ff),'-hide_banner','-loglevel','warning','-y','-f','concat','-safe','0','-i','list.txt','-f','ffmetadata','-i','info.txt','-map','0:v','-map_metadata','1','-map_chapters','1','-vf','fps=24,format=yuv420p','-frames:v',str(frames),'-c:v','libx264','-preset','veryfast','-threads','12','-crf','16','-movflags','+faststart',str(out)],check=True,cwd=work)
print('done',out.stat().st_size,flush=True)

