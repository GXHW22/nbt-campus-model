// Local metres from the Blender project. +X follows the main avenue east, +Y points
// towards the north gate. z anchors map labels. bounds are approximate hit boxes
// [minX, minY, maxX, maxY], not surveyed building footprints.
export const places = [
  {
    id: 'library', name: '图书馆', category: '场馆',
    x: 0, y: 0, z: 57, width: 155, bounds: [-43, -26, 26, 26],
    description: '图书馆位于校园中轴线上，西侧大台阶通向阅览区。屋顶有五座锥形采光天窗。'
  },
  {
    id: 'admin', name: '行政楼', category: '行政',
    x: -283.2, y: 69.1, z: 45, width: 130, bounds: [-301, 51, -265, 87],
    description: '西校门内北侧的办公楼，转角采用玻璃幕墙。西立面上方可见校名。'
  },
  {
    id: 'north', name: '北教学区', category: '教学',
    x: -197, y: 150, z: 17, width: 390, bounds: [-293, 47, -96, 237],
    description: '中轴线北侧的 NA 至 NF 教学楼由连廊串联。NE 和 NF 两翼斜向布置，围合出内院。'
  },
  {
    id: 'south', name: '南教学区', category: '教学',
    x: -196, y: -149, z: 15, width: 390, bounds: [-300, -257, -95, -72],
    description: '中轴线南侧的 SA 至 SF 教学楼围绕庭院展开，内侧的两栋实验楼通过连廊相接。'
  },
  {
    id: 'stadium', name: '北操场', category: '运动',
    x: 108, y: 211, z: 1, width: 310, bounds: [26, 120, 170, 302],
    description: '体育馆西南侧的田径场设有八条跑道，中间是足球场。西看台中央有波浪形雨棚。'
  },
  {
    id: 'gym', name: '体育馆', category: '场馆',
    x: 224, y: 338, z: 22, width: 165, bounds: [185, 307, 274, 370],
    description: '体育馆坐落在府溪河北岸，椭圆形屋顶下设篮球场和两侧看台，主入口朝东。'
  },
  {
    id: 'hall', name: '可珍讲堂', category: '场馆',
    x: -89, y: 342, z: 19, width: 205, bounds: [-145, 321, -34, 369],
    description: '石麟大楼北侧的讲堂用于报告与集会。向外挑出的折面屋顶覆盖扇形厅体和玻璃前厅。'
  },
  {
    id: 'clock', name: '钟楼', category: '景观',
    x: -292, y: -64, z: 48, width: 117, bounds: [-299, -71, -285, -57],
    description: '钟楼位于西校门南侧，隔着迎宾广场与行政楼相望。塔顶四面都有钟盘。'
  },
  {
    id: 'gate', name: '西校门', category: '行政',
    x: -312.6, y: 0, z: 9, width: 103, bounds: [-318, -43, -307, 43],
    description: '校园主入口正对图书馆，三道门洞上方为金色校名，两侧设有步行廊道。'
  },
  {
    id: 'research', name: '科研大楼', category: '教学',
    x: 190, y: -206, z: 21, width: 214, bounds: [140, -251, 231, -163],
    description: '南门西侧的科研实验楼，南北两翼由中部楼体连接，入口设在西侧庭院。'
  },
  {
    id: 'lab', name: '通用实验楼', category: '教学',
    x: -213, y: 284, z: 25, width: 274, bounds: [-288, 271, -136, 305],
    description: '北教学区与学术交流中心之间的实验教学楼。屋顶铺设光伏板，向南有连廊接入北教学区。'
  },
  {
    id: 'workshop', name: '实习工场', category: '教学',
    x: -63, y: -209, z: 14, width: 220, bounds: [-114, -254, 1, -166],
    description: '南教学区东侧的实践教学场地，由锯齿形屋顶的工场及东、南两侧配楼组成。'
  },
  {
    id: 'conference', name: '学术交流中心', category: '场馆',
    x: -261, y: 366, z: 30, width: 195, bounds: [-296, 306, -195, 387],
    description: '校园西北角的学术交流场所。主楼沿河布置，东南侧有一座圆形大厅。'
  },
  {
    id: 'shilin', name: '石麟大楼', category: '场馆',
    x: -84, y: 306, z: 50, width: 157, bounds: [-111, 290, -59, 320],
    description: '可珍讲堂南侧的高层建筑，两翼设楼梯塔。南立面顶部可见石麟大楼的题字。'
  },
  {
    id: 'theater', name: '露天剧场', category: '场馆',
    x: 208, y: 0, z: 4, width: 105, bounds: [187, -24, 228, 24],
    description: '图书馆以东的户外演出场地，扇形看台朝向东侧舞台。'
  },
  {
    id: 'dorm-east', name: '东区学生公寓', category: '生活',
    x: 376, y: 68, z: 22, width: 264, bounds: [300, 17, 448, 126],
    description: '开物园餐厅以南的 18 至 23 号学生公寓分东西两列，靠近东校门。'
  },
  {
    id: 'dorm-north', name: '北岸新公寓', category: '生活',
    x: 120, y: 375, z: 52, width: 258, bounds: [51, 352, 188, 400],
    description: '北门与体育馆之间的两栋学生公寓沿府溪河排列，底部通过两层裙房连接。'
  },
  {
    id: 'dorm-south', name: '南区新公寓', category: '生活',
    x: 82, y: -211, z: 45, width: 234, bounds: [40, -254, 124, -168],
    description: '科研大楼西侧的学生公寓从三面围合内院，院内设有环形景观连廊。'
  },
  {
    id: 'dorm-phase-two', name: '学生宿舍二期', category: '生活',
    x: 355, y: 319, z: 29, width: 239, bounds: [300, 277, 446, 356],
    description: '校园东北角的宿舍项目，模型展示南北两翼的结构框架、连廊和东侧食堂附楼。'
  },
  {
    id: 'dorm-riverside', name: '滨河学生公寓', category: '生活',
    x: 376, y: 240, z: 22, width: 263, bounds: [296, 191, 456, 276],
    description: '学生宿舍二期南侧的 9、16、17 号公寓分布在河道两岸，西侧靠近湖滨路。'
  },
  {
    id: 'dorm-hongyi', name: '弘毅园公寓', category: '生活',
    x: 376, y: -86, z: 22, width: 315, bounds: [326, -168, 433, -13],
    description: '弘毅园餐厅附近的 24 至 30 号学生公寓以坡屋顶为主，部分楼栋之间设有架空连廊。'
  },
  {
    id: 'kaiwu', name: '开物园餐厅', category: '生活',
    x: 328, y: 161, z: 16, width: 125, bounds: [305, 133, 351, 190],
    description: '湖滨路东侧、18 号公寓以北的学生餐厅。屋面中央设有采光顶。'
  },
  {
    id: 'hongyi', name: '弘毅园餐厅', category: '生活',
    x: 309, y: -72, z: 12, width: 139, bounds: [292, -107, 325, -40],
    description: '餐厅位于湖滨路与 28 号公寓之间，西侧临近连接生活区和运动区的桥。'
  },
  {
    id: 'mingde', name: '明德园餐厅', category: '生活',
    x: 296, y: -222, z: 12, width: 103, bounds: [284, -244, 308, -203],
    description: '东南生活区的学生餐厅，东邻 32 号公寓，向西过桥可到南门一带。'
  },
  {
    id: 'clinic', name: '医务室', category: '生活',
    x: 402, y: -183, z: 10, width: 72, bounds: [391, -199, 413, -176],
    description: '位于 31 号公寓东侧，入口上方有红色十字标识。'
  },
  {
    id: 'dorm-mingde', name: '明德园公寓', category: '生活',
    x: 349, y: -220, z: 22, width: 240, bounds: [281, -266, 411, -174],
    description: '东南角的 31 至 35 号学生公寓靠近明德园餐厅，32 号楼围合出一处小院。'
  },
  {
    id: 'basketball', name: '湖滨路篮球场', category: '运动',
    x: 223, y: 148, z: 2, width: 221, bounds: [181, 81, 259, 219],
    description: '湖滨路西侧的室外篮球场成排布置，与开物园餐厅隔河相望。'
  },
  {
    id: 'basketball-north', name: '体育馆南篮球场', category: '运动',
    x: 185, y: 245, z: 2, width: 168, bounds: [154, 192, 213, 292],
    description: '体育馆南侧、北操场东侧的五片室外篮球场沿跑道方向排列。'
  },
  {
    id: 'basketball-west', name: '看台西篮球场', category: '运动',
    x: 48, y: 112, z: 2, width: 125, bounds: [29, 77, 67, 146],
    description: '北操场西看台旁的两片篮球场，西侧紧邻华家池路。'
  },
  {
    id: 'futsal', name: '五人制足球场', category: '运动',
    x: 172, y: 102, z: 2, width: 92, bounds: [156, 78, 188, 127],
    description: '北操场东南角的小型足球场，四周设有围网，东侧是篮球场。'
  },
  {
    id: 'volleyball', name: '排球场', category: '运动',
    x: 102, y: -82, z: 2, width: 98, bounds: [85, -100, 119, -60],
    description: '南部运动区的两片红土色排球场，西侧和南侧都是网球场。'
  },
  {
    id: 'tennis', name: '网球场', category: '运动',
    x: 68, y: -103, z: 2, width: 178, bounds: [33, -143, 128, -70],
    description: '华家池路东侧有两组蓝色网球场，分别位于排球场西侧和南侧。'
  },
  {
    id: 'south-courts', name: '多功能球场', category: '运动',
    x: 185, y: -121, z: 2, width: 177, bounds: [139, -139, 232, -75],
    description: '科研大楼北侧有五片蓝色球场，北边保留了原南操场的一段弯道。'
  },
  {
    id: 'zhuyuan', name: '竺园', category: '景观',
    x: -46, y: 93, z: 5, width: 44, bounds: [-79, 55, -9, 144],
    description: '图书馆西北侧的林间小园，圆形铺地中央是竺可桢坐像。'
  },
  {
    id: 'suiyuan', name: '随园', category: '景观',
    x: -36, y: -112, z: 5, width: 44, bounds: [-84, -151, 5, -60],
    description: '南教学区与华家池路之间的林间花园，园中有王阳明立像。'
  },
  {
    id: 'avenue', name: '迎宾广场', category: '景观',
    x: -153, y: 0, z: 1, width: 385, bounds: [-279, -27, -44, 27],
    description: '从西校门沿广场步道可直达图书馆。步道两侧为对称草坪，北面和南面分别是两片教学区。'
  },
  {
    id: 'waterfront', name: '西侧水岸', category: '景观',
    x: -511, y: 49, z: 1, width: 247, bounds: [-568, 25, -455, 74],
    description: '西校门外的公园水岸，栈桥横跨水面并连接两侧绿地。'
  },
  {
    id: 'gate-north', name: '北校门', category: '行政',
    x: 14, y: 410, z: 4, width: 110, bounds: [8, 403, 37, 416],
    description: '华家池路北端的校园出入口。向南过桥可前往北操场和图书馆。'
  },
  {
    id: 'gate-south', name: '南校门', category: '行政',
    x: 253, y: -268, z: 4, width: 110, bounds: [246, -275, 278, -262],
    description: '湖滨路南端的校园出入口，西侧为科研大楼，东侧为学生生活区。'
  },
  {
    id: 'gate-east', name: '东校门', category: '行政',
    x: 446, y: 10, z: 4, width: 110, bounds: [441, -22, 452, 22],
    description: '东区学生公寓旁的校园出入口，位于 23 号和 25 号公寓之间。'
  }
]
