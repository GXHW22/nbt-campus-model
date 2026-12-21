# 浙大宁波理工学院 · 三维校园与数字孪生

**[打开三维校园](https://gxhw22.github.io/nbt-campus-model/)** · [项目源码与使用说明](campus-twin/) · [离线 HTML](campus-twin/校园数字孪生.html) · [Blender 模型与建模视频](交付/)

从西校门进入校园，沿中轴线找到图书馆，或点击「自动巡游」浏览 10 个地点。你也可以直接搜索 40 个校园地点，切换鸟瞰、总平面和夜景，按区域比较人数、用电和设备状态。

[![浙大宁波理工学院三维校园总览，含图书馆、体育馆、教学区和学生公寓](campus-twin/docs/overview.png)](https://gxhw22.github.io/nbt-campus-model/)

> 这是基于室外近似模型制作的演示项目。公开页面中的人数、能耗、传感器读数和告警均为模拟数据。网页在浏览器中独立运行，无需登录或连接学校系统。

## 浏览与运行

| 想做什么 | 入口 |
| --- | --- |
| 分享给朋友 | 发送 [GitHub Pages 公开网址](https://gxhw22.github.io/nbt-campus-model/)，手机和电脑均可访问 |
| 离线演示 | 在 [单文件 HTML](campus-twin/校园数字孪生.html) 页面点击 **Download raw file**，保存后用 Edge 或 Chrome 打开 |
| 本地接入数据 | 使用 Node.js 24.2 或更新版本，在 `campus-twin` 内运行 `node server.mjs`，详见 [本地接口说明](campus-twin/docs/api.md) |
| 编辑校园模型 | 用 Blender 打开 [浙大宁波理工学院.blend](交付/浙大宁波理工学院.blend)，也可查看 [建模过程视频](交付/浙大宁波理工学院_从零建模记录.mp4) |

## 模型与资料

建模脚本和 `plan.json` 位于 [source](source/)。入口 `campus.py` 会在完成后退出 Blender。重新生成前请备份交付目录并使用独立的 Blender 进程。网页模型的转换步骤见 [数字孪生项目说明](campus-twin/README.md)。

地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，ODbL 1.0，经 [OpenFreeMap](https://openfreemap.org/) 提供。详见 [地理数据说明](refs_geo/README.md) 和 [第三方许可与资料来源](campus-twin/THIRD_PARTY_NOTICES.txt)。
