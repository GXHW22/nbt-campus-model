import {
  LayoutDashboard, Zap, Cpu, Bell, PanelLeftClose, PanelLeftOpen, Search, ChevronDown,
  ChevronRight, ChevronLeft, Users, Cable, CircleHelp, Check, CheckCircle2, CircleAlert,
  Unplug, Droplets, Thermometer, Layers, Sun, Moon, Plus, Minus, Maximize, Minimize,
  Scan, MapPin, Map, GraduationCap, School, Dumbbell, BedDouble, Building2, BookOpen,
  LibraryBig, Trees, Landmark, Route, Pause, Play, X, RadioTower, ArrowLeft, Mouse,
  Clock3, MapPinned, ArrowUpRight, LocateFixed, DoorOpen, Volleyball, Utensils,
  CircleDot, TriangleAlert, ListFilter, Info, Gauge, ShieldCheck, Download, ChartSpline
} from 'lucide'
import {places} from './places.js'

const icons={LayoutDashboard, Zap, Cpu, Bell, PanelLeftClose, PanelLeftOpen, Search, ChevronDown,
  ChevronRight, ChevronLeft, Users, Cable, CircleHelp, Check, CheckCircle2, CircleAlert,
  Unplug, Droplets, Thermometer, Layers, Sun, Moon, Plus, Minus, Maximize, Minimize,
  Scan, MapPin, Map, GraduationCap, School, Dumbbell, BedDouble, Building2, BookOpen,
  LibraryBig, Trees, Landmark, Route, Pause, Play, X, RadioTower, ArrowLeft, Mouse,
  Clock3, MapPinned, ArrowUpRight, LocateFixed, DoorOpen, Volleyball, Utensils,
  CircleDot, TriangleAlert, ListFilter, Info, Gauge, ShieldCheck, Download, ChartSpline}
export const $=s=>document.querySelector(s)
export const find=id=>places.find(p=>p.id===id)
export const num=n=>n.toLocaleString('zh-CN',{maximumFractionDigits:1})
export function icon(name,size=18,weight=1.85){
  const els=icons[name].map(([tag,attrs])=>'<'+tag+' '+Object.entries(attrs).map(([k,v])=>k+'="'+v+'"').join(' ')+'/>').join('')
  return '<svg width="'+size+'" height="'+size+'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="'+weight+'" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+els+'</svg>'
}
export const navs=[['overview','LayoutDashboard','校园总览'],['energy','Zap','能源监测'],['devices','Cpu','设备监测'],['alerts','Bell','告警中心']]
export const zones=[['all','Map','校园全景'],['teach','GraduationCap','教学区'],['live','BedDouble','生活区'],['sport','Volleyball','运动区']]
const symbols={教学:'GraduationCap',场馆:'Landmark',行政:'Building2',运动:'Volleyball',生活:'BedDouble',景观:'Trees'}
const colors={教学:'blue',场馆:'teal',行政:'slate',运动:'amber',生活:'violet',景观:'teal'}
export function placeIcon(p){
  return ({library:'BookOpen',clock:'Clock3',gym:'Dumbbell',clinic:'Plus',research:'School'})[p.id]||
    (p.name.includes('餐厅')?'Utensils':p.id.startsWith('gate')?'DoorOpen':symbols[p.category])
}
export const placeColor=p=>colors[p.category]
export const modeName={demo:'模拟数据',mixed:'混合数据',live:'实测数据'}
const metrics=[
  ['people','在校人数','人','Users','teal'],
  ['kwh','今日用电','kWh','Zap','blue'],
  ['online','在线设备','台','Cpu','violet']
]
export const clock=(ts,seconds=false)=>new Date(ts).toLocaleTimeString('zh-CN',{timeZone:'Asia/Shanghai',hour12:false,hour:'2-digit',minute:'2-digit',...(seconds?{second:'2-digit'}:{})})
const action=(act,title,symbol)=>`<button data-action="${act}" title="${title}" aria-label="${title}" class="plain">${icon(symbol,17)}</button>`
const collapse=()=>action('collapse','收起面板','PanelLeftClose')
function heading(name,tail='',back=false){
  return `<div class="heading">${back?action('back','返回','ArrowLeft'):'<i></i>'}<h2>${name}</h2>${tail}</div>`
}
export const alertIcon=a=>a.title.includes('温')?'Thermometer':a.title.includes('湿')?'Droplets':a.title.includes('设备')?'Unplug':'TriangleAlert'
const badge=(symbol,color,size=20)=>`<span class="badge ${color}">${icon(symbol,size)}</span>`
export const total=(data,key)=>Object.values(data.places).reduce((s,p)=>s+p[key],0)
export function trend(data,key,color,large=false){
  const values=data.history[key],max=Math.max(...values),min=Math.min(...values)
  const width=large?258:84,height=large?88:32
  const pts=values.map((v,i)=>[i/(values.length-1)*width,(max-v)/(max-min||1)*(height-6)+3])
  const line=pts.map(([x,y],i)=>{
    if(!i)return 'M0 '+y
    const [a,b]=pts[i-1],d=(x-a)*.42
    return 'C'+(a+d)+','+b+' '+(x-d)+','+y+' '+x+','+y
  }).join('')
  const id='grad'+key+large
  const chart=`<svg class="spark ${color}" viewBox="0 0 ${width} ${height+3}" fill="none" aria-label="近24小时趋势">
   <defs><linearGradient id="${id}" x2="0" y2="1">
     <stop offset="0%" stop-color="currentColor" stop-opacity=".24"/><stop offset="100%" stop-color="currentColor" stop-opacity=".015"/>
   </linearGradient></defs>
   <path d="${line}V${height+3}H0Z" fill="url(#${id})"/>
   <path d="${line}" stroke="currentColor" stroke-width="${large?2.3:1.7}" stroke-linecap="round"/>
   ${large?pts.map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="4" fill="currentColor" fill-opacity="0"><title>${i===23?'当前':clock(Math.floor(data.time/3600000)*3600000-(23-i)*3600000)} · ${num(values[i])}</title></circle>`).join(''):''}
  </svg>`
  if(!large)return chart
  return `<div class="chart"><div>近 24 小时 · ${({online:'在线设备 / 台',kw:'功率 / kW',people:'人数 / 人'})[key]} <span>峰值 ${num(max)}</span></div>
    ${chart}<div class="ticks">${[0,6,12,18,23].map(i=>'<span>'+(i===23?'现在':clock(Math.floor(data.time/3600000)*3600000-(23-i)*3600000))+'</span>').join('')}</div>
    ${data.mode!=='demo'&&data.historyModes?.some(m=>m!=='live')?'<small>历史曲线含模拟值</small>':''}</div>`
}
export function filteredAlerts(state,filter=state.alertFilter){
  return state.data.alerts.filter(a=>filter==='all'||(filter==='done')===state.handled.has(a.id))
}
function alertRows(alerts,state,full=false){
  if(!alerts.length)return `<div class="empty">${icon('CheckCircle2',28)}暂无相关告警</div>`
  return alerts.map(a=>`<button class="alert-row" data-alert="${a.id}">
    ${state.handled.has(a.id)?badge('CheckCircle2','teal',18):badge(alertIcon(a),a.level==='critical'?'red':a.title.includes('湿')?'blue':'amber',18)}
    <span><b>${a.title}</b><small>${find(a.placeId).name}${state.data.mode==='mixed'?' · '+modeName[state.data.places[a.placeId].source]:''}</small></span>
    <time>${clock(a.time)}</time>${full?icon('ChevronRight',15):''}
  </button>`).join('')
}
export function renderPanel(state){
  const {tab,detail,data,handled,alertFilter,listFilter}=state
  const active=filteredAlerts(state,'new')
  if(detail){
    const p=find(detail),v=data.places[detail]
    const alerts=data.alerts.filter(a=>a.placeId===detail)
    return `<section class="paper details">
      ${heading(p.name,action('back','关闭详情','X'),true)}
      <div class="chips"><span class="${placeColor(p)}">${icon(placeIcon(p),15)}${p.category}</span><em>${modeName[v.source]}</em></div>
      <p>${p.description}</p>
      <div class="info-grid">
      ${[['当前人数',num(v.people),'人'],['今日用电',num(v.kwh),'kWh'],['环境温度',v.temp,'℃'],['相对湿度',v.humidity,'%'],['实时功率',v.kw,'kW'],['在线设备',v.online+' / '+v.devices,'台']].map(([title,value,unit])=>`<div><small>${title}</small><b>${value}</b> ${unit}</div>`).join('')}
      </div>
      ${alerts.map(a=>`<div class="event ${handled.has(a.id)?'done':a.level}">
        <b>${icon(handled.has(a.id)?'CheckCircle2':'CircleAlert',17)}${a.title}<time>${clock(a.time)}</time></b>
        <p>${a.description}</p>
        <button data-handle="${a.id}">${handled.has(a.id)?'已确认 · 撤销':'确认告警'}</button>
      </div>`).join('')}
      <button class="solid" data-action="focus">${icon('LocateFixed',17)}重新定位</button>
    </section>`
  }
  if(tab==='overview'){
    return `<section class="paper summary">
      ${heading('运行概览',collapse())}
      ${metrics.map(([key,name,unit,sym,color])=>`<button class="metric" data-action="${({online:'devices',people:'people',kwh:'energy'})[key]}">
        ${badge(sym,color,23)}
        <span class="metric-val"><small>${name}</small><b>${num(Math.round(total(data,key)))}</b> <em>${unit}</em></span>
        ${trend(data,key,color)}
      </button>`).join('')}
    </section>
    <section class="paper recent">
      ${heading('实时告警'+ (active.length?'<span class="count">'+active.length+'</span>':''),'<button class="link" data-action="alerts">查看全部'+icon('ChevronRight',14)+'</button>')}
      ${alertRows(active.slice(0,3),state)}
    </section>`
  }
  if(tab==='alerts'){
    const shown=filteredAlerts(state)
    return `<section class="paper list">
      ${heading('告警中心',collapse())}
      <div class="pills">${[['new','待确认'],['done','已确认'],['all','全部']].map(([id,name])=>`<button data-filter="${id}" class="${alertFilter===id?'active':''}">${name} ${id==='new'?active.length:id==='done'?data.alerts.length-active.length:data.alerts.length}</button>`).join('')}</div>
      ${alertRows(shown,state,true)}
      <p class="note">选择告警可定位到对应地点。确认状态仅保存在此浏览器中。</p>
    </section>`
  }
  const devices=tab==='devices',people=tab==='people'
  const key=devices?'online':people?'people':'kw'
  const sum=total(data,key)
  const all=total(data,people?'capacity':'devices')
  const title=devices?'设备监测':people?'在校人数':'能源监测'
  const unit=devices?'台':people?'人':'kW'
  const sortKey=v=>devices? (v.devices-v.online) : v[key]
  const sorted=places.filter(p=>listFilter==='全部'||p.category===listFilter).sort((a,b)=>sortKey(data.places[b.id])-sortKey(data.places[a.id]))
  return `<section class="paper list">
    ${heading(title,action('csv','导出当前数据 CSV','Download')+collapse(),people)}
    <div class="stats"><div><small>${devices?'在线设备':people?'当前人数':'实时功率'}</small><b>${num(Math.round(sum))}</b> ${unit}</div>
    <div><small>${devices?'设备在线率':people?'空间使用率':'今日用电'}</small><b>${people||devices?(all?(sum/all*100).toFixed(1):'—'):num(Math.round(total(data,'kwh')))}</b> ${people||devices?'%':'kWh'}</div></div>
    ${trend(data,key,devices?'violet':people?'teal':'blue',true)}
    <button data-action="tint" id="legend" role="switch" title="按当前筛选范围内的数值着色，点击切换地图原色"></button>
    <div class="rank"><b>${people?'人数排行':devices?'各地点在线情况':'用电功率排行'}</b>
    <select id="listFilter" aria-label="按类型筛选">${['全部','教学','场馆','运动','生活','行政','景观'].map(c=>`<option ${listFilter===c?'selected':''}>${c}</option>`).join('')}</select></div>
    <div class="rows">${sorted.map(p=>{
      const v=data.places[p.id]
      return `<button data-place="${p.id}">${icon(placeIcon(p),16)}${p.name}<span class="${devices&&v.online<v.devices?'warn':''}">${num(v[key])}${devices?' / '+v.devices:''} ${unit}</span>${icon('ChevronRight',14)}</button>`
    }).join('')}</div>
  </section>`
}
export function about(fallback){
  return `<div class="heading"><i></i><h2>操作与数据说明</h2>${action('closeModal','关闭','X')}</div>
    <h3>${icon('Mouse')} 地图操作</h3>
    <p>${fallback?'当前使用预渲染图，可拖动平移、滚轮缩放、切换鸟瞰和总平面。启用浏览器硬件加速后刷新可尝试恢复三维模式。':'在 3D 模式下按住左键拖动旋转，右键或按住 Shift 拖动平移。滚轮缩放。触屏可单指旋转、双指平移和缩放。点击指南针朝向正北。'}</p>
    <p>点击标记或建筑查看详情。按 Ctrl K 搜索地点，按 Esc 返回。底部可以切换区域视角，或按路线自动巡游。</p>
    <h3>${icon('RadioTower')} 运行数据</h3>
    <p>数据每 10 秒更新，时间采用北京时间。模拟数据按各地点的用途和时段生成。混合数据含已接入的实测值及未接入地点的模拟值，详情中逐项标注来源。告警确认只记录本机查看状态。</p>
    <p>人数、功率和设备视图可按地点着色，从蓝到橙表示数值从零到当前筛选范围内的最高值。设备视图颜色表示离线率，标记数字表示在线台数与设备总数。颜色覆盖范围按模型分区估算。</p>
    <h3>${icon('MapPinned')} 场景来源</h3>
    <p>本地浙大宁波理工学院 Blender 室外模型。建筑、地形与地点边界为近似复原，仅供展示。地图数据 © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap contributors</a>，ODbL · <a href="https://openfreemap.org/" target="_blank" rel="noopener">OpenFreeMap</a>。</p>`
}
