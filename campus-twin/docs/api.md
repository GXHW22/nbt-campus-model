# 本地数据接口

服务端使用 Node.js 24.2 或更新版本，仅监听本机 `127.0.0.1`，默认端口为 `4173`。通过环境变量 `PORT` 可更换端口。独立 HTML 版使用演示数据，接入传感器时请使用服务版。

## 读取校园状态

在项目目录运行 `npm start`，再从另一个 PowerShell 窗口读取快照。

```powershell
$data = Invoke-RestMethod 'http://127.0.0.1:4173/api/snapshot'
$data.mode
$data.places.library
$data.alerts
```

`GET /api/snapshot` 返回 JSON。时间戳均为自 Unix 纪元起的毫秒数，小时和日期按北京时间划分。

| 字段 | 含义 |
| --- | --- |
| `time` | 生成快照的时间 |
| `mode` | 当前全部模拟为 `demo`，部分接入为 `mixed`，全部接入为 `live` |
| `places` | 按 [地点编号](../src/places.js) 索引。每个地点包含下表八项数值和来源 `source`，取值为 `demo` 或 `live` |
| `alerts` | 当前告警数组，每项含 `id`、`placeId`、`level`、`title`、`description`、`time` |
| `history` | 全校 `people`、`kw`、`kwh`、`online` 四个指标各 24 个值，从前 23 个小时的整点到当前值，按时间升序排列。在线值是设备台数 |
| `historyModes` | 与趋势点逐一对应的来源模式。当前全为实测时，较早时段仍可能含模拟数据 |

演示数据基于教学、餐饮、住宿等不同作息曲线生成。人数是各地点汇总，未对跨区域重复计数做校正。容量、设备数和告警阈值均为演示设定。

## 接入本机采集程序

默认禁止写入。如需验证接口，先停止已有服务，再用以下 PowerShell 命令启动服务并设置仅本次会话有效的随机令牌。同一会话中的采集程序可读取该环境变量。

```powershell
$env:CAMPUS_TOKEN = [Guid]::NewGuid().ToString('N')
$server = Start-Process -FilePath node -ArgumentList 'server.mjs' -WindowStyle Hidden -PassThru
```

调用 `POST /api/telemetry`，请求头需含 `Authorization: Bearer <令牌>` 与 `Content-Type: application/json`。每次上传一个地点的完整读数，最大 4096 字节。下列样例会将图书馆标记为实测来源，只用于本地联调。

```powershell
$reading = @{
  placeId  = 'library'
  people   = 805
  capacity = 1800
  kw       = 183.2
  kwh      = 1337.7
  temp     = 23.6
  humidity = 51
  devices  = 80
  online   = 79
}
Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:4173/api/telemetry' `
  -Headers @{ Authorization = "Bearer $env:CAMPUS_TOKEN" } `
  -ContentType 'application/json' -Body ($reading | ConvertTo-Json)
(Invoke-RestMethod 'http://127.0.0.1:4173/api/snapshot').places.library
```

| 字段 | 约束 |
| --- | --- |
| `placeId` | 已定义的地点编号，例如 `library`、`gym`、`hall` |
| `people` | 当前人数，0–100000 的整数 |
| `capacity` | 容量，1–100000 的整数 |
| `kw` | 当前功率，0–100000 kW |
| `kwh` | 当日累计电量，0–2400000 kWh，北京时间零点清零 |
| `temp` | 温度，−50 至 75 ℃ |
| `humidity` | 相对湿度，0–100，单位为百分比 |
| `devices` | 设备总数，1–100000 的整数 |
| `online` | 在线设备数，0 至 `devices` 的整数 |

服务以收到数据的时间为准。成功时返回 HTTP 200 和 `{ "placeId": "library", "time": 1797660000000 }`。错误响应含 `error` 字段。400 表示字段或 JSON 错误，401 表示令牌错误，403 表示禁止写入，413 表示超过大小限制，415 表示请求格式错误。

实测值会替换该地点的演示数据与演示告警。在线率低于 90% 会触发 `critical` 告警。温度超过 30 ℃、相对湿度超过 70% 或人数超过容量时触发 `warning` 告警。持续异常沿用同一告警编号，下一次正常读数会解除该告警。

建议每分钟上报一次。超过 5 分钟没有更新或跨过北京时间零点后，该地点恢复演示并标记来源。历史整点采用该整点及此前 5 分钟内的最后一次有效读数，其余部分使用模拟值。实测数据仅在内存中保留，重启服务后全部恢复演示。

联调结束后，可在启动服务的 PowerShell 中清理本次会话。

```powershell
Stop-Process -Id $server.Id
Remove-Item -LiteralPath Env:CAMPUS_TOKEN
```
