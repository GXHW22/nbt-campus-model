# 浙大宁波理工学院 · 校园数字孪生

**[在线体验三维校园](https://gxhw22.github.io/nbt-campus-model/)** · [离线文件](校园数字孪生.html) · [校园建模工程](../)

项目把现有校园 Blender 模型与 40 个地点的运行指标关联起来。可从一条告警定位到建筑，也可在地图上选取地点查看人数、功率、当日用电、设备和环境读数。

**数据范围**　原模型是室外近似复原，地点边界按建筑或功能区估算。没有室内楼层、测绘精度或校方传感器连接。运行数据默认为模拟值，用于演示交互。右上角和地点详情会标明数据来源。

## 打开项目

| 版本 | 启动方法 | 用途 |
| --- | --- | --- |
| 公开网页版 | [打开 GitHub Pages](https://gxhw22.github.io/nbt-campus-model/) | 使用内嵌模型与模拟数据，直接分享网址即可 |
| 单文件离线版 | 双击 `校园数字孪生.html`，推荐使用新版 Edge 或 Chrome | 无需网络或安装依赖，可直接复制该文件演示 |
| 本地服务版 | 在项目目录执行 `node server.mjs`，打开 [本机页面](http://127.0.0.1:4173/) | 使用 Node.js 24.2 或更新版本，可接入本地采集程序 |

服务版已包含构建产物，直接运行服务无需先执行 npm install。默认仅监听本机，按 Ctrl + C 停止。若 4173 端口已占用，可在 PowerShell 设置 `$env:PORT = '4180'` 后启动，改用对应端口访问。直接打开 dist 内的 index.html 无法加载完整资源，请使用外层单文件版。

## 体验路线

1. 打开校园总览，用左键拖动旋转、右键或 Shift 加拖动平移、滚轮缩放。触屏支持单指旋转和双指平移、缩放。切换到 2D 后，拖动即可平移。右侧准星恢复全景，指南针调整朝向。
2. 点击“自动巡游”，从西校门开始游览 10 个地点。可暂停、切换站点或结束。图层菜单可调整标记密度、告警提示和植被。太阳图标切换日景和夜景。
3. 按 Ctrl + K 搜索“图书馆”，按 Enter 查看地点指标。地图标记可直接选中，建筑点击范围按模型中的近似边界计算。按 Esc 返回。手机上可用搜索框下方的面板按钮展开统计。
4. 从“实时告警”进入事件，确认后到告警中心筛选“已确认”，可在详情中撤销。确认状态保存在本浏览器，只影响查看状态，实际告警是否解除取决于后续上报。
5. 点击“在校人数”、能源监测或设备监测，按地点类型筛选。地图蓝色至橙色对应当前筛选范围内数值从零到最大值，点击色带可恢复原色。设备图按离线率着色，标记为在线数 / 设备总数。下载按钮导出当前筛选范围内各地点的 CSV 快照。

浏览器启用 WebGL 2 时提供自由旋转、动态着色和日夜场景。若图形环境不可用，自动改用预渲染鸟瞰图和总平面，仍可缩放、平移、搜索和查看指标。

## 数据接入

服务每 10 秒由页面请求一次快照，时间按北京时间计算。未接入地点由 `src/demo.js` 按不同时段的教学、运动、餐饮和住宿规律模拟。人数为地点估计值之和。今日累计用电在北京时间零点归零，功率单位 kW，电量单位 kWh。

- 默认禁写，给服务进程设置 `CAMPUS_TOKEN` 后可向 `POST /api/telemetry` 提交单地点的完整读数。地点编号见 `src/places.js`。
- 当前读数按地点覆盖模拟值。超过 5 分钟未更新或跨过北京时间零点，该地点恢复模拟。实测记录仅存于内存，重启后清空。部分接入时顶部显示“混合数据”。
- 接口字段、鉴权、历史点规则、告警阈值及可运行的 PowerShell 示例见 [docs/api.md](docs/api.md)。

## 维护与验证

项目使用原生 JavaScript、Three.js、Lucide 和 esbuild。只有重新构建前端或运行浏览器自动化测试时才需要安装开发依赖。

```powershell
npm ci
npm run build
npm test
npm run smoke
```

`npm run build` 生成 dist 和单文件离线版。修改 src 或 public 下的内容后需重新构建。服务端测试用 Node 内置测试框架。浏览器测试使用已安装的 Microsoft Edge，临时创建本地服务和独立浏览器配置，截图保存在 checks 中。

公开站点从 `gh-pages` 分支根目录发布。更新时将构建出的 `校园数字孪生.html` 作为该分支的 `index.html`，保留 `.nojekyll`。页面内嵌资源并在浏览器中生成演示数据。更新 `main` 分支不会自动更新公开页面。

| 文件 | 用途 |
| --- | --- |
| src/places.js | 地点、位置、浏览视角和拾取边界 |
| src/scene.js、src/model.js | 相机控制、坐标投影、模型解码、阴影、着色与渲染降级 |
| src/app.js、src/ui.js、src/styles.css | 交互状态、图表、告警和布局 |
| src/demo.js、server.mjs | 模拟数据、快照、传感器写入与本地静态服务 |
| public | 网页模型与两张备用视图 |
| tools/export.py | 从原始 Blender 工程重新生成 public 资源 |
| THIRD_PARTY_NOTICES.txt | 地图署名、建模参考和第三方软件许可证 |

## 重新导出模型

网页资源已随项目提供。原始 Blender 工程与渲染图保留在建模工作区，不包含在网页源码包内。修改建筑后才需要重新导出。导出脚本读取当前 Blender 场景中除渲染底衬以外的静态网格，使用世界坐标和基础材质颜色。图书馆为坐标原点，单位为米，X 沿校园主轴向东，Y 朝北门，Z 向上。修改建筑位置时请同步更新 places.js 和备用视图。

保持 `campus-twin`、`交付`、`renders` 三个目录并列，在 campus-twin 内使用 Blender 5.3 命令行运行。备用视图取自 `../renders/1.png` 和 `../renders/7.png`。

```powershell
blender --background --factory-startup --disable-autoexec "../交付/浙大宁波理工学院.blend" --python-exit-code 1 --python tools/export.py
npm run build
```

原始地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，ODbL 1.0，经 [OpenFreeMap](https://openfreemap.org/) 提供。模型与地理资料详见第三方说明。
