import {places} from './places.js'
import {makeDemo} from './demo.js'
import {createScene,presets} from './scene.js'
import {$,find,num,icon,navs,zones,placeIcon,placeColor,modeName,clock,renderPanel,filteredAlerts,about} from './ui.js'

const phone=()=>innerWidth<=760
const saved='twin-ack-v1'
let handled=new Set()
try {handled=new Set(JSON.parse(localStorage.getItem(saved)||'[]'))}catch{}
const state={
  tab:'overview',detail:null,zone:'all',data:makeDemo(places),handled,alertFilter:'new',
  listFilter:'全部',labels:true,alarms:false,allLabels:false,disconnected:false,tint:true
}
const $panel=$('#panel'),$q=$('#query'),$results=$('#results'),$layers=$('#layers')
const primary=['library','stadium','north','south','dorm-east','gym','gate','research','hall','clock','dorm-south','theater','admin','waterfront']
const route=['gate','clock','north','hall','gym','stadium','dorm-east','research','south','library']
const nodes=new Map()
let tour=-1,tourTimer,tourPaused=false,toastTimer,scene,searchIndex=-1
function toast(text){
  clearTimeout(toastTimer)
  $('#toast').textContent=text
  $('#toast').hidden=false
  toastTimer=setTimeout(()=>$('#toast').hidden=true,2800)
}
function mapMetrics(){
  const {tab,listFilter,data}=state
  if(!['energy','devices','people'].includes(tab))return null
  const ratio=tab==='devices'
  const rows=places.filter(p=>listFilter==='全部'||p.category===listFilter).map(p=>{
    const v=data.places[p.id]
    const value=ratio?(1-v.online/v.devices)*100:tab==='energy'?v.kw:v.people
    const [x,y,u,w]=p.bounds
    return {id:p.id,bounds:p.bounds,value,area:(u-x)*(w-y)}
  }).sort((a,b)=>b.area-a.area)
  const max=Math.max(...rows.map(r=>r.value))
  const gradient=[[76,148,244],[23,195,176],[255,193,68],[246,98,53]]
  for(const row of rows){
    const t=max?row.value/max*3:0
    const i=Math.min(Math.floor(t),2),k=t-i
    row.color='rgb('+gradient[i].map((c,j)=>Math.round(c*(1-k)+gradient[i+1][j]*k)).join(',')+')'
  }
  return {rows,max,unit:ratio?'%':tab==='energy'?' kW':' 人',name:ratio?'离线率':tab==='energy'?'功率':'人数'}
}
function refreshMarkers(){
  const metric=mapMetrics()
  const showTint=metric&&state.tint&&!state.detail&&tour<0
  scene?.setMetrics(showTint?metric.rows:null)
  const legend=$('#legend')
  if(legend&&metric){
    legend.setAttribute('aria-checked',String(state.tint))
    legend.innerHTML=`<span>${metric.name}着色</span><small>0</small><i></i><small>${num(metric.max)}${metric.unit}</small>`+icon(state.tint?'CheckCircle2':'CircleDot',16)
  }
  const shown=filteredAlerts(state,state.tab==='alerts'?state.alertFilter:'new')
  const ids=new Set(shown.map(a=>a.placeId))
  const pending=new Set(shown.filter(a=>!handled.has(a.id)).map(a=>a.placeId))
  for(const p of places){
    let node=nodes.get(p.id)
    if(!node){
      node=document.createElement('button')
      node.dataset.place=p.id
      node.setAttribute('aria-label','定位'+p.name)
      $('#markers').append(node)
      nodes.set(p.id,node)
    }
    const sel=state.detail===p.id||route[tour]===p.id
    const marked=ids.has(p.id)&&(state.alarms||state.tab==='alerts')
    const danger=marked&&pending.has(p.id)
    const color=danger?'red':marked?'teal':placeColor(p)
    const v=state.data.places[p.id]
    const value=state.tab==='energy'?num(v.kw)+' kW':state.tab==='devices'?v.online+'/'+v.devices:state.tab==='people'?num(v.people)+' 人':''
    node.className='marker '+color+(sel?' chosen':'')+(p.id==='library'?' main-pin':'')
    node.style.removeProperty('--tone')
    if(showTint&&!marked){
      const row=metric.rows.find(item=>item.id===p.id)
      if(row)node.style.setProperty('--tone',row.color)
    }
    node.innerHTML=`<span>${icon(danger?'CircleAlert':marked?'CheckCircle2':placeIcon(p),15,2.2)}${p.name}${value?'<b>'+value+'</b>':''}</span><i></i>`
    node.dataset.alarm=String(marked)
    node.style.display=''
  }
  for(const node of nodes.values()){
    node.dataset.size=node.offsetWidth
  }
  scene?.invalidate()
}
function overlay(v,project){
  const selected=state.detail||route[tour]
  const phoneView=v.w<=760
  const rects=[
    [v.w-(phoneView?206:300),0,v.w,phoneView?60:77],
    [v.w-(phoneView?65:90),v.h-360,v.w,v.h-18],
    [v.cx-(phoneView?v.w:315),v.h-(tour>=0?155:87),v.cx+315,v.h],
    [0,0,phoneView?v.w-180:345,86]
  ]
  const priority=[selected,...[...nodes].filter(([,n])=>n.dataset.alarm==='true').map(([id])=>id),...primary,...nodes.keys()]
  for(const id of new Set(priority)){
    if(!id)continue
    const node=nodes.get(id),p=find(id),emphasis=selected===id||node.dataset.alarm==='true'
    const index=primary.indexOf(id)
    const isMajor=index>=0 && index<(v.w<=760?6:9)
    const [x,y]=project(p.x,p.y,p.z)
    const length=+node.dataset.size/2 || 48
    const height= v.w<=760 ? 39 : 52
    const rect=[x-length-5,y-height-6,x+length+5,y+5]
    const show=(
      (emphasis||state.labels&&(state.allLabels||isMajor||v.span<680||index>=0&&v.span<1050))&&
      (state.tab!=='alerts'||emphasis)&&
      (state.listFilter==='全部'||p.category===state.listFilter||emphasis)&&
      (tour<0||id===selected)&&
      rect[0]>v.panel && rect[2]<v.w-2 && rect[1]>0 && rect[3]<v.h-14 &&
      (id===selected||!rects.some(r=>r[0]<rect[2]&&r[2]>rect[0]&&r[1]<rect[3]&&r[3]>rect[1]))
    )
    node.style.display=show?'':'none'
    if(show){
      node.style.transform='translate3d(calc('+Math.round(x)+'px - 50%),'+Math.round(y)+'px,0)'
      rects.push(rect)
    }
  }
}
function renderDock(){
  $('#dock').innerHTML=zones.map(([id,sym,label])=>`<button data-zone="${id}" class="${state.zone===id?'active':''}">${icon(sym)}${label}</button>`).join('')+
    `<i></i><button class="tour ${tour>=0?'active':''}" data-action="tour">${icon(tour>=0?'X':'Route')}${tour>=0?'结束巡游':'自动巡游'}</button>`
  $('#tourStatus').hidden=tour<0
  if(tour>=0)$('#tourStatus').innerHTML=`<button data-action="prev" title="上一站">${icon('ChevronLeft')}</button>
    <span>${tour+1} / ${route.length}</span><b>${find(route[tour]).name}</b>
    <button data-action="pause" title="${tourPaused?'继续':'暂停'}">${icon(tourPaused?'Play':'Pause')}</button>
    <button data-action="next" title="下一站">${icon('ChevronRight')}</button>`
}
function render(refresh=false){
  const count=state.data.alerts.filter(a=>!handled.has(a.id)).length
  const navTab=state.tab==='people'?'overview':state.tab
  $('#nav').innerHTML=navs.map(([id,sym,name])=>`<button data-action="${id}" class="${navTab===id?'active':''}">${icon(sym,18)}${name}${id==='alerts'&&count?'<sup>'+count+'</sup>':''}</button>`).join('')
  const status=$('#dataStatus')
  status.innerHTML='<i></i>'+(state.disconnected?'离线模拟':modeName[state.data.mode])
  status.classList.toggle('offline',state.disconnected)
  const top=refresh?$panel.scrollTop:0, rows=refresh?$('.rows')?.scrollTop:0
  if(document.activeElement?.id!=='listFilter'||!refresh){
    $panel.innerHTML=renderPanel(state)
    $panel.scrollTop=top
    if($('.rows'))$('.rows').scrollTop=rows||0
  }
  renderDock()
  refreshMarkers()
}
function setCollapsed(value){
  document.body.classList.toggle('collapsed',value)
  scene?.invalidate()
}
function leaveTour(){
  if(tour<0)return
  clearTimeout(tourTimer)
  tour=-1
  tourPaused=false
  renderDock()
  refreshMarkers()
}
function goZone(zone){
  leaveTour()
  state.zone=zone
  state.detail=null
  if(phone())setCollapsed(true)
  render()
  scene.go(presets[zone])
}
function tab(name){
  state.tab=name
  state.alertFilter='new'
  state.listFilter='全部'
  goZone('all')
  setCollapsed(phone()&&name==='overview')
}
function showPlace(id){
  if(!find(id))return
  leaveTour()
  state.detail=id
  state.zone=''
  setCollapsed(false)
  closeSearch()
  render()
  scene.focus(find(id))
}
function stepTour(next){
  clearTimeout(tourTimer)
  if(next>=route.length){
    goZone('all')
    toast('巡游结束，已返回校园全景')
    return
  }
  tour=(next+route.length)%route.length
  state.detail=null
  state.zone=''
  setCollapsed(true)
  render()
  scene.focus(find(route[tour]),1550)
  if(!tourPaused)tourTimer=setTimeout(()=>stepTour(tour+1),5400)
}
function closeSearch(){
  $results.hidden=true
  searchIndex=-1
  $q.value=''
  $q.blur()
}
function search(){
  const term=$q.value.trim().toLowerCase()
  searchIndex=-1
  const list=places.filter(p=>!term||[p.name,p.category,p.id,p.description].some(s=>s.toLowerCase().includes(term)))
  list.sort((a,b)=>Number(b.name.includes(term))-Number(a.name.includes(term)))
  $results.hidden=false
  $results.innerHTML='<div class="result-title">'+(term?'匹配到 '+list.length+' 个地点':'全部地点 · '+list.length)+'</div>'+
    (list.length?list.map(p=>`<button data-place="${p.id}"><span class="${placeColor(p)}">${icon(placeIcon(p),16)}</span>${p.name}<small>${p.category}</small></button>`).join(''):'<div class="empty">试试“教学”或“体育馆”</div>')
  $results.scrollTop=0
}
$q.onfocus=$q.oninput=search
$q.onkeydown=e=>{
  const opts=[...$results.querySelectorAll('button')]
  if(e.key==='Enter'){
    e.preventDefault()
    opts[Math.max(0,searchIndex)]?.click()
  } else if(['ArrowUp','ArrowDown'].includes(e.key)&&opts.length){
    e.preventDefault()
    searchIndex=(searchIndex+(e.key==='ArrowUp'?-1:1)+opts.length)%opts.length
    opts.forEach((b,i)=>b.classList.toggle('highlight',i===searchIndex))
    opts[searchIndex].scrollIntoView({block:'nearest'})
  }
}
function layers(open){
  $layers.hidden=!open
  $('#layersBtn').setAttribute('aria-expanded',String(open))
  if(!open)return
  const toggles=[['labels','地点标记','MapPin',state.labels],['allLabels','更多地点','MapPinned',state.allLabels],['alarms','告警提示','Bell',state.alarms]]
  if(!scene.degraded)toggles.push(['trees','校园植被','Trees',scene.trees])
  $layers.innerHTML=toggles.map(([key,title,sym,value])=>`<button data-layer="${key}" role="switch" aria-checked="${value}">${icon(sym,17)}${title}<i></i></button>`).join('')
}
function exportData(){
  const csv=[['地点','功能','当前人数','容量','当前功率 kW','今日用电 kWh','温度 ℃','湿度 %','在线设备','设备合计','来源','快照时间（北京时间）'],...places.filter(p=>state.listFilter==='全部'||p.category===state.listFilter).map(p=>{
    const v=state.data.places[p.id]
    return [p.name,p.category,v.people,v.capacity,v.kw,v.kwh,v.temp,v.humidity,v.online,v.devices,modeName[v.source],new Date(state.data.time).toLocaleString('zh-CN',{timeZone:'Asia/Shanghai'})]
  })].map(r=>r.join(',')).join('\r\n')
  const a=document.createElement('a')
  a.href=URL.createObjectURL(new Blob(['\ufeff'+csv],{type:'text/csv;charset=utf-8;'}))
  a.download='校园运行数据-'+state.data.time+'.csv'
  a.click()
  setTimeout(()=>URL.revokeObjectURL(a.href),1000)
}
function toggleNight(){
  scene.setNight(!scene.night)
  document.body.classList.toggle('night',scene.night)
  const el=$('#lightBtn')
  el.innerHTML=icon(scene.night?'Moon':'Sun',20)
  el.title=scene.night?'切换日景':'切换夜景'
  el.setAttribute('aria-label',el.title)
}
function set2d(value){
  leaveTour()
  scene.toggle2d(value)
  for(const b of document.querySelectorAll('.switch button'))b.classList.toggle('active',b.dataset.action===(value?'2d':'3d'))
}
const actions={
  plus:()=>scene.zoom(.73),minus:()=>scene.zoom(1.37),home:()=>goZone('all'),
  back:()=>state.detail?goZone('all'):tab('overview'),
  collapse:()=>setCollapsed(true),expand:()=>{leaveTour();setCollapsed(false)},
  search:()=>{$q.focus();search()},layers:()=>layers($layers.hidden),
  '3d':()=>set2d(false),'2d':()=>set2d(true),north:()=>scene.north(),
  light:toggleNight,focus:()=>{scene.focus(find(state.detail));if(phone())setCollapsed(true)},
  tint:()=>{state.tint=!state.tint;refreshMarkers()},
  csv:exportData,
  about:()=>{$('#modal').innerHTML=about(scene.degraded);$('#modal').showModal()},
  closeModal:()=>$('#modal').close(),
  fullscreen:async()=>{try{await (document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen())}catch{toast('浏览器暂不支持全屏，请使用 F11')}},
  tour:()=>{if(tour>=0){goZone('all');setCollapsed(phone())}else stepTour(0)},
  next:()=>stepTour(tour+1),prev:()=>stepTour(tour-1),
  pause:()=>{
    tourPaused=!tourPaused
    clearTimeout(tourTimer)
    if(!tourPaused)tourTimer=setTimeout(()=>stepTour(tour+1),3400)
    renderDock()
  }
}
document.addEventListener('pointerdown',e=>{
  if(!e.target.closest('#searchWrap')&&!$results.hidden)closeSearch()
  if(!e.target.closest('#layers,#layersBtn'))layers(false)
})
document.addEventListener('click',event=>{
  const button=event.target.closest('button')
  if(!button)return
  const d=button.dataset
  if(d.action){
    const a=d.action
    if(['overview','people','energy','devices','alerts'].includes(a))tab(a)
    else actions[a]?.()
  }
  if(d.place)showPlace(d.place)
  if(d.zone)goZone(d.zone)
  if(d.alert)showPlace(state.data.alerts.find(a=>a.id===d.alert)?.placeId)
  if(d.filter){state.alertFilter=d.filter;render()}
  if(d.handle){
    if(handled.has(d.handle))handled.delete(d.handle)
    else handled.add(d.handle)
    try{localStorage.setItem(saved,JSON.stringify([...handled]))}catch{toast('确认状态仅对本次访问有效')}
    render()
  }
  if(d.layer){
    const k=d.layer
    if(k==='trees')scene.setTrees(!scene.trees)
    else state[k]=!state[k]
    if(k==='allLabels'&&state[k])state.labels=true
    if(k==='labels'&&!state[k])state.allLabels=false
    layers(true)
    refreshMarkers()
  }
})
document.addEventListener('change',e=>{
  if(e.target.id==='listFilter'){state.listFilter=e.target.value;render()}
})
document.addEventListener('keydown',e=>{
  if($('#modal').open)return
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();$q.focus();$q.select()}
  if(e.key==='Escape'){
    if(!$results.hidden)closeSearch()
    else if(!$layers.hidden)layers(false)
    else if(tour>=0)actions.tour()
    else if(state.detail)actions.back()
    else if(phone())setCollapsed(true)
    else tab('overview')
  }
})
document.onfullscreenchange=()=>{
  const b=$('#fullscreen')
  b.innerHTML=icon(document.fullscreenElement?'Minimize':'Maximize',19)
  b.title=document.fullscreenElement?'退出全屏':'全屏显示'
  b.setAttribute('aria-label',b.title)
}
function tick(){
  $('#time').textContent=clock(Date.now(),true)
  $('#date').textContent=new Date().toLocaleDateString('sv-SE',{timeZone:'Asia/Shanghai'})
}
async function poll(){
  try{
    if(window.BUNDLED)state.data=makeDemo(places)
    else{
      const res=await fetch('./api/snapshot',{cache:'no-store',signal:AbortSignal.timeout(5000)})
      if(!res.ok)throw Error('请求失败')
      const snap=await res.json()
      if(!places.every(p=>snap.places[p.id]))throw Error('地点缺失')
      state.data=snap
    }
    state.disconnected=false
  }catch{
    state.disconnected=true
    state.data=makeDemo(places)
  }
  render(true)
  setTimeout(poll,10000)
}
document.querySelectorAll('[data-icon]').forEach(el=>el.innerHTML=icon(el.dataset.icon))
$('#lightBtn').innerHTML=icon('Sun',20)
document.onfullscreenchange()
tick()
setInterval(tick,1000)
setCollapsed(phone())
matchMedia('(max-width: 760px)').addEventListener('change',()=>{setCollapsed(phone());refreshMarkers()})
render()
scene=createScene({
  overlay,
  onPick:p=>{if(p)showPlace(p.id);else if(state.detail||tour>=0)goZone('all')},
  onManual:()=>{leaveTour();if(state.zone){state.zone='';renderDock()}},
  onError:()=>{
    $('#mapMode').textContent='预渲染视图'
    $('[data-action="3d"]').textContent='鸟瞰'
    $('#compass').disabled=true
    toast('已启用预渲染地图，支持缩放、平移和地点查询')
  },
  onReady:()=>{$('#loading').hidden=true;document.body.classList.add('ready')}
})
poll()
