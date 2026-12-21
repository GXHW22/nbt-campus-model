import {createModel, asset, outline} from './model.js'
import {places} from './places.js'

const rad=Math.PI/180, clamp=(x,min,max)=>Math.max(min,Math.min(x,max))
const $=s=>document.querySelector(s)
export const presets={
  all:[-46,53,0,1350,-31,39],
  teach:[-158,8,6,746,-59,45],
  live:[336,23,6,755,65,46],
  sport:[138,204,8,516,-30,48]
}
const backups=[[ -41,32,4,1485,-37,40],[-47,81,0,1385,0,90]]
const sorted=places.slice().sort((a,b)=>area(a.bounds)-area(b.bounds))
function area([x,y,u,v]){return (u-x)*(v-y)}
function world(dx,dy,v){
  const x=dx/v.scale, y=-dy/v.scale/Math.sin(v.e)
  return [x*Math.cos(v.a)-y*Math.sin(v.a),x*Math.sin(v.a)+y*Math.cos(v.a)]
}
function project(x,y,z,v){
  const dx=x-v.x,dy=y-v.y
  return [v.cx+(dx*Math.cos(v.a)+dy*Math.sin(v.a))*v.scale,
    v.cy-((-dx*Math.sin(v.a)+dy*Math.cos(v.a))*Math.sin(v.e)+(z-v.z)*Math.cos(v.e))*v.scale]
}

export function createScene({overlay,onPick,onManual,onError,onReady}){
  const wrap=$('#map'),canvas=$('#terrain'),backup=$('#backup')
  let pose=presets.all.slice(),model=null,flat=false,fallback=false,frame,anim,last,trees=true,night=false
  let savedAngles=pose.slice(4),flatAz=0,regions=null
  const pointerMap=new Map()
  const projectTo=(x,y,z)=>project(x,y,z,last)
  function dimensions(){
    const w=wrap.clientWidth,h=wrap.clientHeight
    const phone=innerWidth<=760
    const expanded=!document.body.classList.contains('collapsed')
    const panel=(!phone&&expanded)?$('#left').getBoundingClientRect().right:0
    const sheet=phone&&expanded?$('#panel').clientHeight:0
    const left=phone?0:panel,right=phone?0:54
    const aw=w-left-right,ah=h-(phone?155+sheet:104)
    const [x,y,z,span,az,el]=pose
    let a=az*rad,e=el*rad
    if(fallback){a=backups[+flat][4]*rad;e=backups[+flat][5]*rad}
    const scale=Math.min(aw,Math.max(150,ah)*(flat?1.38:1.72))/span
    return {cx:left+aw*.5,cy:(h-sheet)*.5-(phone?6:8),x,y,z,scale,w,h,a,e,span,night,trees,panel}
  }
  function showBackup(v){
    const [x,y,z,width]=backups[+flat]
    const [cx,cy]=project(x,y,z,v)
    const w=width*v.scale,h=w*.625
    if(backup.dataset.id!==String(+flat)){
      backup.dataset.id=+flat
      backup.src=asset(flat?'view7.webp':'view1.webp')
    }
    backup.style.cssText='left:'+ (cx-w/2)+'px;top:'+(cy-h/2)+'px;width:'+w+'px;height:'+h+'px;clip-path:polygon('+
    outline.map(([x,y])=>{
      const [u,d]=project(x,y,-3,v)
      return (u-cx+w/2)+'px '+(d-cy+h/2)+'px'
    }).join(',')+')'
  }
  function draw(){
    frame=null
    const v=last=dimensions()
    if(fallback)showBackup(v)
    else if(model)model.render(v)
    $('#foot').setAttribute('points',outline.map(([x,y])=>project(x,y,-15,v).join(',')).join(' '))
    $('#needle').style.transform='rotate('+((v.a/rad)-15.6)+'deg)'
    const distance=[1,2,5,10,20,50,100,200,500].filter(d=>d*v.scale<=105).at(-1)||1
    $('#ruler').style.width=Math.round(distance*v.scale)+'px'
    $('#ruler').textContent=distance+' m'
    overlay(v,projectTo)
  }
  function invalidate(){
    if(!frame)frame=requestAnimationFrame(draw)
  }
  function stop(){cancelAnimationFrame(anim);anim=null}
  function manual(){
    stop()
    if(flat){
      pose[2]=0
      pose[4]=flatAz
      pose[5]=90
    }
    onManual()
  }
  function go(destination,duration=850){
    stop()
    const start=pose.slice(),end=destination.slice()
    if(flat){
      savedAngles=end.slice(4)
      if(destination===presets.all)flatAz=0
      end.splice(4,2,flatAz,90)
      end[2]=0
      if(destination===presets.all) end.splice(0,4,-47,81,0,1180)
    }
    end[4]=start[4]+((end[4]-start[4])%360+540)%360-180
    if(matchMedia('(prefers-reduced-motion: reduce)').matches)duration=0
    const begin=performance.now()
    function tween(now){
      const t=duration?clamp((now-begin)/duration,0,1):1
      const p=t*t*(3-2*t)
      pose=start.map((a,i)=>a*(1-p)+end[i]*p)
      pose[3]=Math.exp(Math.log(start[3])*(1-p)+Math.log(end[3])*p)
      invalidate()
      if(t<1)anim=requestAnimationFrame(tween)
      else anim=null
    }
    anim=requestAnimationFrame(tween)
  }
  function focus(place,duration){
    const {x,y,z,width,id}=place
    const [az,el]=({library:[-62,25],clock:[-64,22],gate:[-75,19],gym:[33,32],
      hall:[40,30],stadium:[-25,47],admin:[-58,27],zhuyuan:[-25,27],suiyuan:[-30,28]})[id]||[-33,38]
    go([x,y,z*.43,Math.max(width*1.33,z*3.8),az,el],duration)
  }
  function toggle2d(value){
    if(flat===value)return
    const all=pose[3]>1090
    flat=value
    if(!flat)go(all?presets.all:[pose[0],pose[1],6,pose[3],...savedAngles],550)
    else {
      flatAz=0
      go(all?presets.all:pose,550)
    }
  }
  function shift(dx,dy){
    const [x,y]=world(dx,dy,dimensions())
    pose[0]=clamp(pose[0]-x,-615,510)
    pose[1]=clamp(pose[1]-y,-320,496)
  }
  function zoom(factor,x,y){
    manual()
    const old=dimensions()
    pose[3]=clamp(pose[3]*factor,35,2300)
    if(x!=null){
      const q=dimensions().scale/old.scale-1
      shift((old.cx-x)*q,(old.cy-y)*q)
    }
    invalidate()
  }
  function hit(x,y){
    const v=last
    if(!v)return
    for(const p of sorted){
      const [l,b,r,t]=p.bounds
      for(const z of [p.z*.5,p.z*.91,0]){
        const [u,w]=world(x-v.cx,y-v.cy+(z-v.z)*Math.cos(v.e)*v.scale,v)
        if(u+v.x>=l && u+v.x<=r && w+v.y>=b && w+v.y<=t)return p
      }
    }
  }
  function pos(ev){
    const r=wrap.getBoundingClientRect()
    return [ev.clientX-r.left,ev.clientY-r.top]
  }
  function pair(){
    const [[x,y],[u,v]]=[...pointerMap.values()]
    return [(x+u)*.5,(y+v)*.5,Math.max(5,Math.hypot(x-u,y-v))]
  }
  let down,moved
  wrap.oncontextmenu=e=>e.preventDefault()
  wrap.addEventListener('wheel',e=>{
    e.preventDefault()
    zoom(Math.exp(clamp(e.deltaY*(e.deltaMode ? .04 : .0016),-.6,.6)),...pos(e))
  },{passive:false})
  wrap.onpointerdown=e=>{
    if(e.target.closest('button'))return
    wrap.setPointerCapture(e.pointerId)
    down=pos(e)
    pointerMap.set(e.pointerId,down)
    moved=pointerMap.size>1
    wrap.classList.add('grabbing')
  }
  wrap.onpointermove=e=>{
    const at=pos(e),prev=pointerMap.get(e.pointerId)
    if(!prev){
      wrap.classList.toggle('over',!!hit(...at))
      return
    }
    if(!moved&&Math.hypot(at[0]-down[0],at[1]-down[1])<4)return
    if(!moved)manual()
    moved=true
    const multi=pointerMap.size>1
    const before=multi?pair():prev
    pointerMap.set(e.pointerId,at)
    const after=multi?pair():at
    const dx=after[0]-before[0],dy=after[1]-before[1]
    if(multi)zoom(before[2]/after[2],before[0],before[1])
    if(flat||fallback||multi||e.shiftKey||e.buttons===2||e.buttons===4)shift(dx,dy)
    else {
      pose[4]-=dx*.28
      pose[5]=clamp(pose[5]+dy*.24,10,88)
    }
    invalidate()
  }
  wrap.onpointerup=wrap.onpointercancel=e=>{
    if(!pointerMap.has(e.pointerId))return
    pointerMap.delete(e.pointerId)
    if(!pointerMap.size)wrap.classList.remove('grabbing')
    if(!moved&&e.type==='pointerup'&&e.button===0)onPick(hit(...pos(e)))
  }
  function degraded(error){
    if(fallback)return
    fallback=true
    console.warn('使用预渲染视图',error.message)
    document.body.classList.add('fallback')
    onError()
    invalidate()
    onReady()
  }
  canvas.addEventListener('webglcontextlost',()=>degraded(Error('图形设备连接中断')))
  createModel(canvas).then(result=>{
    if(fallback)return
    model=result
    model.setMetrics(regions)
    draw()
    onReady()
  }).catch(degraded)
  const resize=new ResizeObserver(invalidate)
  resize.observe(wrap)
  resize.observe($('#panel'))
  return {
    go,focus,toggle2d,zoom,invalidate,stop,
    setMetrics(data){
      regions=data
      model?.setMetrics(data)
      invalidate()
    },
    get degraded(){return fallback},
    get flat(){return flat},
    get trees(){return trees},
    get night(){return night},
    setTrees(value){trees=value;invalidate()},
    setNight(value){night=value;invalidate()},
    north(){
      if(fallback)return
      manual()
      if(flat)flatAz=15.6
      const span=flat&&pose[3]>1090?1390:pose[3]
      go([...pose.slice(0,3),span,...(flat?savedAngles:[15.6,pose[5]])],500)
    }
  }
}
