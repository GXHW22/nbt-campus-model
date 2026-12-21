// 所有参数均为演示设定，不代表学校实际人数、设备配置或用电量。
const HOUR = 3_600_000
const round = n => Math.round(n * 10) / 10

// 北京时间 0–23 时的参考使用率，整点之间做线性插值。
const schedules = {
  day:   [2, 1, 1, 1, 1, 2, 3, 18, 61, 76, 72, 62, 22, 33, 68, 72, 65, 41, 23, 37, 33, 22, 9, 3],
  dorm:  [94, 96, 97, 97, 97, 96, 91, 64, 27, 22, 22, 24, 51, 60, 31, 25, 24, 28, 41, 52, 61, 76, 86, 91],
  food:  [1, 1, 1, 1, 2, 5, 12, 49, 38, 12, 15, 54, 86, 30, 13, 14, 24, 60, 78, 43, 19, 9, 4, 1],
  sport: [1, 1, 1, 1, 1, 2, 18, 41, 23, 14, 29, 22, 10, 9, 17, 28, 42, 65, 56, 64, 55, 39, 12, 3],
  study: [1, 1, 1, 1, 1, 1, 3, 13, 39, 55, 60, 52, 34, 48, 64, 73, 68, 51, 47, 71, 79, 58, 13, 3]
}

// [容量，峰值功率 kW，联网设备数，使用曲线]
const profiles = {
  教学: [1050, 142, 54, 'day'],
  行政: [320, 76, 36, 'day'],
  场馆: [580, 90, 38, 'day'],
  运动: [180, 16, 12, 'sport'],
  景观: [230, 8, 10, 'sport'],
  生活: [1250, 152, 48, 'dorm'],
  library: [2200, 286, 80, 'study'],
  gym: [900, 172, 56, 'sport'],
  hall: [760, 110, 42, 'day'],
  stadium: [1500, 54, 34, 'sport'],
  gate: [160, 12, 16, 'day'],
  clock: [65, 5, 8, 'day'],
  north: [2100, 322, 136, 'day'],
  south: [2200, 334, 143, 'day'],
  theater: [360, 15, 14, 'sport'],
  'dorm-phase-two': [60, 23, 14, 'day'],
  'basketball-west': [62, 6, 6, 'sport'],
  volleyball: [60, 7, 6, 'sport'],
  futsal: [50, 6, 8, 'sport']
}

function profile({ id, category, name }) {
  // 用地点 ID 确定微小差异，刷新或重排列表时不改变楼栋配置。
  const seed = [...id].reduce((n, c) => (n * 31 + c.charCodeAt(0)) % 997, 0)
  const scale = profiles[id] ? 1 : .8 + (seed % 41) / 100
  let preset = profiles[id] || profiles[category] || profiles.场馆
  if (id.startsWith('gate-')) preset = [84, 8, 12, 'day']
  if (/餐厅|食堂/.test(name)) preset = [840, 190, 40, 'food']
  if (/医务/.test(name)) preset = [88, 31, 18, 'day']
  const [capacity, power, devices, schedule] = preset
  return {
    seed, curve: schedules[schedule], power: power * scale,
    capacity: Math.round(capacity * scale), devices: Math.round(devices * scale)
  }
}

function simulate(id, config, time) {
  const { seed, curve, capacity, power, devices } = config
  const hour = ((time + 8 * HOUR) % (24 * HOUR)) / HOUR
  const i = Math.floor(hour)
  const t = hour - i
  const wave = Math.sin(seed + time / 49000)
  const occupancy = (curve[i] + t * (curve[(i + 1) % 24] - curve[i])) / 100
  // 功率保留一部分基础负载。按梯形积分计算当天电量，零点重置。
  let area = t * (curve[i] / 100 + occupancy) / 2
  for (let j = 0; j < i; j++) area += (curve[j] + curve[j + 1]) / 200
  // 每个地点的短暂离线按小时分别变化，同一小时内保持稳定。
  const signal = Math.sin(seed * 13.37 + Math.floor(time / HOUR) * 7.61) * 173.9
  const offline = id === 'library' ? 9 : Number(devices >= 15 && signal - Math.floor(signal) < .2)
  return {
    people: Math.round(capacity * occupancy * (1 + wave * .027)),
    capacity,
    kw: round(power * (.23 + .77 * occupancy) * (1 + wave * .012)),
    kwh: round(power * (.23 * hour + .77 * area)),
    temp: round((id === 'gym' ? 31.5 : 20 + seed % 4 + 2 * occupancy) + wave * .3),
    humidity: Math.round((id === 'hall' ? 76 : 46 + seed % 14) + wave * 2),
    devices,
    online: devices - offline,
    source: 'demo'
  }
}

const events = [
  ['library', 'critical', '设备离线', '9 台设备未正常上报，请检查网关和供电状态。', 3],
  ['gym', 'warning', '室温偏高', '室内温度超过 30 ℃，请检查空调运行状态。', 17],
  ['hall', 'warning', '湿度偏高', '相对湿度超过 70%，请检查通风和除湿设备。', 36]
]
const sessionStart = Date.now()

export function makeDemo(places, now = Date.now()) {
  return makeSnapshot(places, now)
}

// 传感器读数按地点和时间覆盖模拟值，趋势图和当前统计共用同一份数据。
export function makeSnapshot(places, now, readSensor) {
  const configs = places.map(profile)
  const current = {}
  const history = { people: [], kw: [], kwh: [], online: [] }
  const historyModes = []
  const keys = Object.keys(history)
  for (let offset = 23; offset >= 0; offset--) {
    const time = offset ? (Math.floor(now / HOUR) - offset) * HOUR : now
    const totals = { people: 0, kw: 0, kwh: 0, online: 0 }
    let live = 0
    for (const [index, place] of places.entries()) {
      const row = readSensor?.(place.id, time) ?? simulate(place.id, configs[index], time)
      if (row.source === 'live') live++
      if (!offset) current[place.id] = row
      for (const key of keys) totals[key] += row[key]
    }
    for (const key of keys) history[key].push(round(totals[key]))
    historyModes.push(!live ? 'demo' : live === places.length ? 'live' : 'mixed')
  }
  const alerts = events
    .filter(([id]) => current[id]?.source === 'demo')
    .map(([placeId, level, title, description, minutes]) => ({
      id: 'demo-' + placeId, placeId, level, title, description,
      time: Math.min(now, sessionStart) - minutes * 60000
    }))
  return { time: now, mode: historyModes.at(-1), places: current, alerts, history, historyModes }
}
