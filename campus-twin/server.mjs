import { createServer } from 'node:http'
import { createReadStream } from 'node:fs'
import { realpath, stat } from 'node:fs/promises'
import { resolve, extname, join, relative, isAbsolute } from 'node:path'
import { pipeline } from 'node:stream/promises'
import { places } from './src/places.js'
import { makeSnapshot } from './src/demo.js'

const HOUR = 3_600_000
const TTL = 300_000
const day = time => Math.floor((time + 8 * HOUR) / (24 * HOUR))
const placeIds = new Set(places.map(p => p.id))
const limits = {
  people: [0, 100000, true], capacity: [1, 100000, true],
  kw: [0, 100000], kwh: [0, 2400000],
  temp: [-50, 75], humidity: [0, 100],
  devices: [1, 100000, true], online: [0, 100000, true]
}

function validate(data) {
  if (!placeIds.has(data?.placeId)) return '地点编号无效'
  for (const [field, [min, max, integer]] of Object.entries(limits)) {
    const n = data[field]
    if (!Number.isFinite(n) || n < min || n > max || (integer && !Number.isInteger(n))) {
      return field + ' 缺失或超出允许范围'
    }
  }
  if (data.online > data.devices) return '在线设备数超过设备总数'
  if (Object.keys(data).length !== 9) return '上报内容含多余字段'
}

function triggered(id, row, now, previous) {
  const events = []
  function add(code, level, title, description) {
    const time = previous?.find(a => a.title === title)?.time ?? now
    events.push({ id: ['live', id, code, time].join('-'), placeId: id, level, title, description, time })
  }
  if (row.online < .9 * row.devices) add('online', 'critical', '设备离线', (row.devices - row.online) + ' 台设备离线，在线率低于 90%。')
  if (row.temp > 30) add('temp', 'warning', '温度偏高', '温度超过 30 ℃，请检查所在区域环境。')
  if (row.humidity > 70) add('humidity', 'warning', '湿度偏高', '相对湿度超过 70%，请检查所在区域环境。')
  if (row.people > row.capacity) add('people', 'warning', '人数超过容量', '当前人数超过设定容量，请核查人流。')
  return events
}

function telemetry() {
  const latest = new Map()
  const hourly = new Map()
  function current(id, time) {
    const item = latest.get(id)
    if (item && time >= item.time && time - item.time <= TTL && day(item.time) === day(time)) return item
  }

  function write({ placeId, ...values }, time) {
    const row = { ...values, source: 'live' }
    const alerts = triggered(placeId, row, time, current(placeId, time)?.alerts)
    latest.set(placeId, { row, time, alerts })
    // 只保留每个整点前 5 分钟内的末次上报。午夜不沿用前一天的累计电量。
    const next = Math.ceil(time / HOUR) * HOUR
    if (next - time <= TTL && day(time) === day(next)) {
      if (!hourly.has(next)) hourly.set(next, new Map())
      hourly.get(next).set(placeId, row)
    }
    for (const t of hourly.keys()) if (time - t >= 24 * HOUR) hourly.delete(t)
  }

  function snapshot(now) {
    const result = makeSnapshot(places, now, (id, t) =>
      t === now ? current(id, t)?.row : hourly.get(t)?.get(id)
    )
    for (const id of latest.keys()) {
      const active = current(id, now)
      if (active) result.alerts.push(...active.alerts)
    }
    result.alerts.sort((a, b) => b.time - a.time)
    return result
  }
  return { write, snapshot }
}

function json(res, status, data) {
  res.writeHead(status, { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' })
  res.end(JSON.stringify(data))
}

async function receive(req, res, token, store, clock) {
  if (!token) return json(res, 403, { error: '未启用写入' })
  if (req.headers.authorization !== 'Bearer ' + token) return json(res, 401, { error: '需要有效的访问令牌' })
  if (!/^application\/json(?:;|$)/i.test(req.headers['content-type'] || '')) {
    return json(res, 415, { error: '请使用 application/json' })
  }
  const chunks = []
  let size = 0
  for await (const chunk of req) {
    size += chunk.length
    if (size > 4096) return json(res, 413, { error: '请求体超过 4096 字节' })
    chunks.push(chunk)
  }
  let data
  try {
    data = JSON.parse(Buffer.concat(chunks).toString('utf8'))
  } catch {
    return json(res, 400, { error: 'JSON 格式错误' })
  }
  const error = validate(data)
  if (error) return json(res, 400, { error })
  const time = clock()
  store.write(data, time)
  json(res, 200, { placeId: data.placeId, time })
}

const types = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8',
  '.json': 'application/json', '.svg': 'image/svg+xml', '.ico': 'image/x-icon',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.avif': 'image/avif',
  '.woff2': 'font/woff2', '.woff': 'font/woff', '.wasm': 'application/wasm',
  '.glb': 'model/gltf-binary', '.gz': 'application/gzip', '.bin': 'application/octet-stream'
}

async function serveStatic(req, res, directory, path) {
  const missing = () => json(res, 404, { error: '未找到资源' })
  if (path === '/') path = '/index.html'
  if (/[\\:\0]/.test(path) || path.split('/').some(part => part.startsWith('.'))) return missing()
  const file = await realpath(join(directory, path))
  const rel = relative(directory, file)
  if (isAbsolute(rel) || rel.startsWith('..')) return missing()
  const info = await stat(file)
  if (!info.isFile()) return missing()
  res.writeHead(200, {
    'Content-Type': types[extname(file).toLowerCase()] || 'application/octet-stream',
    'Content-Length': info.size,
    'Cache-Control': 'no-cache'
  })
  if (req.method === 'HEAD') return res.end()
  await pipeline(createReadStream(file), res)
}

export function createCampusServer({
  directory = join(import.meta.dirname, 'dist'), token = process.env.CAMPUS_TOKEN, clock = Date.now
} = {}) {
  const store = telemetry()
  return createServer(async (req, res) => {
    res.setHeader('X-Content-Type-Options', 'nosniff')
    try {
      const path = decodeURIComponent(req.url.split('?')[0])
      if (path === '/api/telemetry') {
        if (req.method !== 'POST') return json(res, 405, { error: '仅支持 POST' })
        return await receive(req, res, token, store, clock)
      }
      if (!['GET', 'HEAD'].includes(req.method)) return json(res, 405, { error: '仅支持 GET 和 HEAD' })
      if (path === '/api/snapshot') return json(res, 200, store.snapshot(clock()))
      await serveStatic(req, res, resolve(directory), path)
    } catch (error) {
      if (res.headersSent || res.destroyed) return res.destroy()
      if (error instanceof URIError) return json(res, 400, { error: '路径编码错误' })
      if (['ENOENT', 'EISDIR', 'ENOTDIR', 'EACCES', 'ENAMETOOLONG'].includes(error.code)) {
        return json(res, 404, { error: '未找到资源' })
      }
      console.error(error)
      json(res, 500, { error: '服务异常' })
    }
  })
}

if (import.meta.main) {
  const server = createCampusServer()
  server.listen(Number(process.env.PORT || 4173), '127.0.0.1', () => {
    console.log('校园数字孪生  http://127.0.0.1:' + server.address().port)
  })
}
