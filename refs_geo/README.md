# 校园地理与北岸建筑参考

## 校园轮廓

原始地理数据 © OpenStreetMap contributors，按 ODbL 1.0 许可提供。
https://www.openstreetmap.org/copyright
https://opendatacommons.org/licenses/odbl/1-0/

瓦片来自 OpenFreeMap，使用 OpenMapTiles 的图层规范。
https://openfreemap.org/
https://openmaptiles.org/
https://tiles.openfreemap.org/planet/20261214_190122_pt/14/{x}/{y}.pbf

tile_*.pbf 为缩放级别 14、覆盖校园的四块矢量瓦片。geo.json 为本地提取的地理数据，使用东向和北向米制坐标。中心在东经 121.57036、北纬 29.81761。该数据沿用 ODbL 1.0 许可。模型脚本另行将坐标旋转到与校内道路一致的方向。

preview.png 仅供识别校园大致分布，图中数字是几何对象索引，与楼号无关。地图上部分楼宇存在合并、缺失或更新延迟。render_height 为 5 的楼宇多为默认值，不宜用作实测高度。校园建模时另以卫星参考、校方平面图与现场照片校核。

提取脚本为 extract.py，使用 mapbox-vector-tile 和 shapely。预览脚本为 preview.py，使用 Pillow。overpass_error_*.html 是前期查询失效的服务响应，没有进入数据处理。

## 北岸建筑

浙江省住建厅《带定位槽预制楼梯安装施工工法》第 15、16 页，含两栋 15 层塔楼和两层附楼的工程说明与效果图。
https://jst.zj.gov.cn/module/download/downfile.jsp?classid=0&filename=9516780ed320435986eaa443ef67c546.pdf#page=15

未来网《浙大宁波理工学院体育馆》，用于校核弧形石墙与玻璃幕墙的交接方式。
https://college.k618.cn/gxzt/zjdxnblgxy/xyfg/202103/t20210316_18142826.html

校方《2026年宁波市大学生篮球锦标赛（甲组）在浙大宁波理工学院圆满落幕》。体育馆内的球场与看台为用途示意，尺寸与布局没有经过现场测量。
https://qxxy.nbt.edu.cn/info/1076/5652.htm

## 东部生活区

学生宿舍建设二期项目正式封顶，校方新闻。
https://www.nit.zju.edu.cn/info/1024/106912.htm

校方餐厅介绍，明德园名称依据学校较早期平面图与介绍。
https://zsw.nbt.edu.cn/info/1016/2229.htm
https://www.nbt.edu.cn/info/1025/21636.htm
