﻿content = '''# 项目记录

## 一、项目进度

### 1.1 项目概述
- **项目名称**：汽车数据大屏可视化平台
- **技术栈**：Vue2 + Django6 + DataV组件库
- **数据来源**：爬虫爬取的汽车数据（588条）
- **当前版本**：version2.0

### 1.2 版本历史

| 版本 | 更新内容 | 更新时间 |
|------|----------|----------|
| version2.0 | 最终版本，完成所有图表组件开发（centerLeft1品牌销量占比饼图、centerLeft2品牌词云图、centerRight1油电车对比排行榜、centerRight2价格区间销量分布、bottomLeft品牌销量统计柱状图、bottomRight汽车排行榜），实现词云图显示优化、环形图自动播放、柱状图滚动播放等功能 | 2026-06-17 |
| version1.7.5 | 测试小版本，环形图自动播放功能（centerLeft1Chart和centerRight2Chart实现自动轮播高亮、tooltip自动显示） | 2026-06-17 |
| version1.7.4 | 测试小版本，页面标题优化（centerLeft2品牌词云、bottomLeft品牌销量统计、bottomRight汽车排行榜标题显示修复，添加flex布局、蓝色字体、加粗样式） | 2026-06-17 |
| version1.7.3 | 测试小版本，bottomRight组件数据显示修复（后端语法错误、前端数据解析错误）和字体样式修复（移除60px超大字体，统一调整为14px/16px） | 2026-06-17 |
| version1.7.2 | 测试小版本，bottomRight组件开发进行中（修改bottomRight.vue、index.vue、getBottomRightData.py等文件） | 2026-06-17 |
| version1.7.1 | 测试小版本，bottomRight组件开发准备，新增getBottomRightData.py工具文件 | 2026-06-17 |
| version1.7 | 项目记录文档更新，完善版本历史、问题解决方法、接口文档和数据统计 | 2026-06-17 |
| version1.6 | centerRight1组件开发完成，实现油电车对比排行榜功能（滚动表格显示销量排名和能源类型） | 2026-06-17 |
| version1.4 | 将bottomLeftChart柱状图的增长率改为偏离度，更准确反映品牌销量相对于市场平均水平的偏差程度 | 2026-06-17 |
| version1.3 | 修复ESLint错误，优化bottomLeftChart柱状图 | - |
| version1.2 | 优化词云图铺满框、饼图数据URL修正、tooltip显示真实销量 | - |
| version1.1 | 优化centerLeft1Chart饼图、centerLeft2Chart词云图样式与后端API | - |
| version1 | 完成汽车数据大屏中部数据展示、品牌排行榜、能源占有率统计 | - |

### 1.3 已完成功能

| 模块 | 功能 | 状态 |
|------|------|------|
| 环境搭建 | 虚拟环境配置、Git版本管理 | 已完成 |
| 后端服务 | Django API接口开发 | 已完成 |
| 数据导入 | 爬虫数据CSV导入数据库 | 已完成 |
| 中部数据展示 | 6个数据卡片展示（总数、销量、车型、品牌、价格） | 已完成 |
| 排行榜 | 汽车品牌排行榜（动态数据） | 已完成 |
| 能源占有率 | 油车/电车/混动比率统计展示 | 已完成 |
| 图表组件 | 环形图、水波纹图展示 | 已完成 |
| centerLeft1Chart | 饼图展示品牌销量占比 | 已完成 |
| centerLeft2Chart | 词云图展示品牌车型销量 | 已完成 |
| bottomLeftChart | 柱状图展示品牌销量统计（销量、车型数、偏离度） | 已完成 |
| centerRight1Chart | 油电车对比排行榜（滚动表格显示销量排名和能源类型） | 已完成 |
| centerRight2Chart | 价格区间销量分布（横向柱状图+环形图） | 已完成 |

### 1.4 待开发功能

| 模块 | 功能 | 优先级 |
|------|------|--------|
| 左侧图表 | 数据分析1（饼图等）数据对接 | 高 |
| 地图组件 | 地图数据填充 | 高 |
| 底部图表 | 柱状图、折线图数据对接 | 中 |
| 右侧组件 | 产品缺陷分析等组件数据对接 | 中 |

---

## 二、问题与解决方法

### 2.1 环境启动问题

#### 问题1：Network Error
- **现象**：前端请求后端接口时出现 AxiosError: Network Error
- **原因**：后端Django服务器未启动
- **解决方法**：启动Django服务
  bash
  python manage.py runserver 8000
  

#### 问题2：MySQL驱动版本错误
- **现象**：mysqlclient 1.4.3 required 错误
- **原因**：Python环境中mysqlclient版本过低
- **解决方法**：临时切换为SQLite数据库，修改 settings.py 中的DATABASE配置

#### 问题3：数据库表不存在
- **现象**：500 - no such table: carInfo
- **原因**：SQLite数据库未执行迁移
- **解决方法**：运行迁移命令
  bash
  python manage.py migrate
  

### 2.2 数据计算问题

#### 问题4：销量排序错误
- **现象**：销量最高车辆计算不正确
- **原因**：saleVolume 字段为字符串类型，直接排序会按字典序
- **解决方法**：转换为整数后排序
  python
  cars_sorted_by_volume = sorted(cars, key=lambda x: int(x.saleVolume) if x.saleVolume.isdigit() else 0, reverse=True)
  

#### 问题5：油电混合比率为0
- **现象**：混动车型统计为0
- **原因**：能源类型匹配逻辑顺序错误，部分混动类型未识别
- **解决方法**：调整匹配顺序，优先匹配电动车，再匹配混动车，增加对增程、轻混的识别
  python
  if electric in energy_type or 纯电 in energy_type:
      electricCarCount += 1
  elif 混动 in energy_type or 插混 in energy_type or 油电混合 in energy_type or 增程 in energy_type or 轻混 in energy_type:
      hybridCarCount += 1
  elif 燃油 in energy_type or 汽油 in energy_type or 柴油 in energy_type:
      fuelCarCount += 1
  

### 2.3 前端展示问题

#### 问题6：数据不显示（数字翻牌器）
- **现象**：后端数据正确，但前端数字翻牌器不显示数据
- **原因**：通过修改数组内部属性无法触发Vue响应式更新
- **解决方法**：使用computed计算属性动态生成组件配置

#### 问题7：排行榜消失
- **现象**：排行榜组件初始化时数据为空，后续更新无法渲染
- **原因**：dv-scroll-ranking-board组件初始化后数据更新不触发重渲染
- **解决方法**：使用computed计算属性替代data中的静态配置

#### 问题8：标题不显示
- **现象**：排行榜标题汽车品牌榜不可见
- **原因**：标题样式未定义或被覆盖
- **解决方法**：添加专用样式类
  scss
  .title {
    color: #3fc0fb;
    font-size: 16px;
    font-weight: bold;
    display: inline-block;
    margin-bottom: 8px;
  }
  

### 2.4 布局对齐问题

#### 问题9：中部卡片对齐混乱
- **现象**：卡片内容行数不一致导致对齐混乱
- **原因**：部分卡片有文本+数字，部分只有数字
- **解决方法**：统一卡片高度，使用flex布局让标题和内容上下分布

---

## 三、接口文档

### 3.1 中部数据接口
- **URL**：GET /myApp/center/
- **返回数据**：
  json
  {
    sumCar: 588,
    highVolume: 44274,
    topCar: 星愿,
    mostModel: 紧凑型SUV,
    mostBrand: 比亚迪,
    averagePrice: 21.17,
    brandRanking: [[比亚迪, 58], [大众, 45], ...],
    fuelCarRate: 38.95,
    electricCarRate: 33.67,
    hybridRate: 10.71
  }
  

---

## 四、关键代码位置

| 文件 | 功能 | 关键行 |
|------|------|--------|
| myApp/utils/getCenterData.py | 数据计算逻辑 | 1-93 |
| myApp/views.py | 接口视图 | 6-9 |
| big-screen-vue-datav-master/src/views/center.vue | 中部组件 | 1-220 |
| myApp/models.py | 数据模型 | 4-19 |

---

## 五、数据统计

### 5.1 基础数据
- **车辆总数**：588辆
- **最高销量**：44274辆（星愿）
- **销量最多车型**：紧凑型SUV
- **车型最多品牌**：比亚迪
- **平均价格**：21.17万

### 5.2 品牌排行（前5）
1. 比亚迪：58款
2. 大众：45款
3. 丰田：42款
4. 本田：25款
5. 红旗：19款

### 5.3 能源类型分布
- **油车占有率**：38.95%
- **电车占有率**：33.67%
- **油电混合比率**：10.71%
'''
with open(r'c:\D\project\car_screen_test\记录.md', 'w', encoding='utf-8') as f:
    f.write(content)
print('文件更新成功')
