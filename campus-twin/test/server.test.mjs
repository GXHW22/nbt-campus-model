import test from 'node:test'
import assert from 'node:assert/strict'
import { once } from 'node:events'
import { join } from 'node:path'
import { createCampusServer } from '../server.mjs'
import { makeDemo } from '../src/demo.js'
import { places } from '../src/places.js'

const start = Date.parse('2026-12-19T14:59:00+08:00')
const sample = {
  placeId: 'library', people: 805, capacity: 1800, kw: 183.2, kwh: 1337.7,
  temp: 23.6, humidity: 51, devices: 80, online: 79
}

async function fixture(t, token = 'test-only') {
  let now = start
  const directory = join(import.meta.dirname, '..', 'public')
  const server = createCampusServer({ token, directory, clock: () => now })
  server.listen(0, '127.0.0.1')
  await once(server, 'listening')
  t.after(() => server.close())
  const request = (path, init) => fetch('http://127.0.0.1:' + server.address().port + path, init)
  return {
    request, setTime: time => { now = time },
    snapshot: async () => (await request('/api/snapshot')).json(),
    post: (row, auth = 'test-only') => request('/api/telemetry', {
      method: 'POST',
      headers: { Authorization: 'Bearer ' + auth, 'Content-Type': 'application/json' },
      body: JSON.stringify(row)
    })
  }
}

function checkHistory({ history, places }) {
  for (const [metric, values] of Object.entries(history)) {
    assert.equal(values.length, 24)
    assert.ok(values.every(n => Number.isFinite(n) && n >= 0))
    const total = Object.values(places).reduce((a, row) => a + row[metric], 0)
    assert.equal(values.at(-1), Math.round(total * 10) / 10)
  }
}

test('演示包含全部地点和三条固定告警，汇总匹配，电量按北京时间重置', () => {
  const data = makeDemo(places, start)
  assert.equal(data.mode, 'demo')
  assert.equal(Object.keys(data.places).length, places.length)
  assert.deepEqual(data.alerts.map(a => a.level), ['critical', 'warning', 'warning'])
  assert.equal(new Set(data.alerts.map(a => a.placeId)).size, 3)
  assert.deepEqual(data.alerts, makeDemo(places, start).alerts)
  for (const row of Object.values(data.places)) {
    assert.ok(row.people <= row.capacity && row.online <= row.devices)
  }
  checkHistory(data)
  const midnight = makeDemo(places, Date.parse('2026-12-20T00:00:00+08:00'))
  assert.equal(midnight.history.kwh.at(-1), 0)
  assert.ok(midnight.history.kwh.at(-2) > 0)
})

test('静态模型保留 gzip 字节，限制访问范围，默认禁止写入', async t => {
  const { request, post, snapshot } = await fixture(t, '')
  const file = await request('/campus.bin.gz?v=1', { method: 'HEAD' })
  assert.equal(file.status, 200)
  assert.equal(file.headers.get('Content-Type'), 'application/gzip')
  assert.equal(file.headers.get('Content-Encoding'), null)
  assert.equal((await request('/%2E%2E%2Fserver.mjs')).status, 404)
  assert.equal((await request('/%ff')).status, 400)
  assert.equal((await post(sample)).status, 403)
  assert.deepEqual(await snapshot(), makeDemo(places, start))
})

test('未授权和无效上报不会改变快照', async t => {
  const { post, request, snapshot } = await fixture(t)
  assert.equal((await post(sample, 'invalid')).status, 401)
  assert.equal((await request('/api/telemetry')).status, 405)
  assert.equal((await post('x'.repeat(4096))).status, 413)
  for (const bad of [{ placeId: 'none' }, { people: 1.2 }, { online: 81 },
    { temp: '22' }, { humidity: 101 }, { kwh: -3 }, { kw: null }, { extra: 1 }]) {
    assert.equal((await post({ ...sample, ...bad })).status, 400)
  }
  assert.equal((await snapshot()).mode, 'demo')
})

test('实测替换演示，异常持续期间告警 ID 不变，恢复后解除', async t => {
  const { post, snapshot, setTime } = await fixture(t)
  assert.equal((await post({ ...sample, online: 62 })).status, 200)
  const mixed = await snapshot()
  assert.equal(mixed.mode, 'mixed')
  assert.equal(mixed.places.library.people, sample.people)
  assert.equal(mixed.places.library.source, 'live')
  assert.equal(mixed.alerts.length, 3)
  assert.ok(mixed.alerts[0].id.startsWith('live-library-'))
  checkHistory(mixed)
  setTime(start + 60000)
  await post({ ...sample, online: 59 })
  assert.equal((await snapshot()).alerts[0].id, mixed.alerts[0].id)
  await post(sample)
  assert.equal((await snapshot()).alerts.length, 2)
  for (const place of places) await post({ ...sample, placeId: place.id })
  const live = await snapshot()
  assert.equal(live.mode, 'live')
  assert.equal(live.alerts.length, 0)
  checkHistory(live)
})

test('5 分钟后恢复模拟，过去整点仍保留原实测，跨日立即过期', async t => {
  const { post, snapshot, setTime } = await fixture(t)
  await post(sample)
  setTime(start + 301000)
  assert.equal((await snapshot()).mode, 'demo')
  setTime(start + 3660000)
  const later = await snapshot()
  assert.equal(later.historyModes.at(-2), 'mixed')
  const simulated = makeDemo(places, start + 60000)
  const expected = simulated.history.people.at(-1) - simulated.places.library.people + sample.people
  assert.equal(later.history.people.at(-2), expected)
  const midnight = Date.parse('2026-12-20T00:00:00+08:00')
  setTime(midnight - 10000)
  await post(sample)
  setTime(midnight)
  assert.equal((await snapshot()).mode, 'demo')
})
