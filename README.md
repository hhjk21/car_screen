# 汽车数据大屏可视化平台 - 项目说明

## 一、项目概述

### 1.1 项目简介

**汽车数据大屏可视化平台**是一个基于 Vue2 + Django 的大数据可视化展示系统，用于展示汽车销量、品牌、价格等多维数据的可视化大屏。

### 1.2 项目背景

本项目基于爬虫获取的588条汽车数据，构建一个现代化的数据可视化大屏，实现：
-品牌销量占比分析
-车型词云展示
-油电车对比
-价格区间分布
-品牌销量统计

### 1.3 当前版本

**version2.0**（最终版本）

---

## 二、技术栈

### 2.1 前端技术栈

|技术 | 版本 | 用途 |
|------|------|------|
|Vue | ^2.6.11 | 前端框架 |
|Vue 路由器 | ^3.1.5 | 路由管理 |
|Vuex | ^3.1.2 | 状态管理 |
|ECharts | ^4.6.0 | 图表绑定 |
|echarts-wordcloud | ^1.1.3 | 词云图扩展 |
|DataV | ^2.7.3 | 大屏组件库 |
|公理 | ^1.18.0 |HTTP请求 |
|SCSS | ^1.25.0 |CSS预处理器 |

### 2.2 后端技术栈

|技术 | 版本 | 用途 |
|------|------|------|
|姜戈 |6.x |Web框架 |
|SQLite | - | 数据库（开发环境） |
|Python |3.x | 开发语言 |

### 2.3 开发工具

|工具 | 用途 |
|------|------|
|Git | 版本控制 |
|Vue CLI | 前端构建工具 |
|ESLint | 代码规范检查 |

---

## 三、项目结构

### 3.1 整体架构

```
car_screen_test/
├── big-screen-vue-datav-master/    # 前端项目
├── car_screen_test/                # Django配置目录
├── myApp/                          # 后端应用
├── spiderMan/                      # 爬虫模块
├── manage.py                       # Django管理入口
└── 记录.md                         # 项目记录文档
```

### 3.2 前端项目结构

```
big-screen-vue-datav-master/src/
├── api/                            # API请求封装

# 激活虚拟环境
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 运行迁移（首次）
python manage.py migrate

# 启动Django服务器
python manage.py runserver 0.0.0.0:8000
```

### 8.3 前端启动

```bash
# 进入前端目录
cd big-screen-vue-datav-master

# 安装依赖（首次）
npm install

# 启动开发服务器
npm run serve
```

### 8.4 访问地址

- 前端：http://localhost:8081
- 后端API：http://localhost:8000/myApp/

---

## 九、版本历史

| 版本号 | 更新内容 | 更新时间 |
|--------|----------|----------|
| version2.0 | 最终版本，完成所有图表组件开发，实现词云图、环形图自动播放、柱状图滚动播放等功能 | 2026-06-17 |
| version1.7.5 | 环形图自动播放功能 | 2026-06-17 |
| version1.7.4 | 页面标题优化 | 2026-06-17 |
| version1.7.3 | bottomRight组件数据显示和字体样式修复 | 2026-06-17 |
| version1.7.2 | bottomRight组件开发进行中 | 2026-06-17 |
| version1.7.1 | bottomRight组件开发准备 | 2026-06-17 |
| version1.7 | 项目记录文档更新 | 2026-06-17 |
| version1.6 | centerRight1组件开发完成 | 2026-06-17 |
| version1.5 | centerRight2组件开发完成 | 2026-06-17 |
| version1.4 | 将增长率改为偏离度 | 2026-06-17 |
| version1.3 | 修复ESLint错误 | 2026-06-17 |
| version1.2 | 优化词云图、饼图URL修正 | 2026-06-17 |
| version1.1 | 优化centerLeft1Chart、centerLeft2Chart | 2026-06-17 |
| version1 | 完成中部数据展示、品牌排行榜、能源占有率统计 | 2026-06-17 |

---

## 十、常见问题

### 10.1 网络错误

**现象**：前端请求后端接口时出现 Network Error

**解决方法**：启动Django服务
```bash
python manage.py runserver 8000
```

### 10.2 数据库表不存在

**现象**：500 - no such table: carInfo

**解决方法**：运行迁移命令
```bash
python manage.py migrate
```

### 10.3 销量排序错误

**现象**：销量最高车辆计算不正确

**原因**：saleVolume字段为字符串类型，直接排序会按字典序

**解决方法**：转换为整数后排序
```派森
cars_sorted_by_volume = sorted(cars, key=lambda x: int(x.saleVolume) if x.saleVolume.isdigit() else 0, reverse=True)
```

### 10.4 图表不显示

**现象**：图表区域空白

**解决方法**：检查容器尺寸计算、延迟初始化、数据格式

---

## 十一、开发建议

### 11.1 代码规范

- Vue组件命名采用 PascalCase
- SCSS变量使用 $ 前缀
- 图表配置集中在chart.vue中
- 使用mock数据作为API失败兜底

### 11.2 性能优化

- 限制数据量（词云60条、饼图8条、柱状图15条）
- 使用防抖处理resize事件
- 组件销毁时清理定时器
- ECharts图表使用ref引用并在组件销毁时dispose

### 11.3 安全建议

- 后端使用Django ORM防止SQL注入
- 前端使用Axios拦截器处理错误
- 敏感数据加密传输
- API接口添加访问控制

---

## 十二、后续规划

| 功能 | 优先级 | 说明 |
|------|--------|------|
| 左侧图表数据对接 | 高 | 数据分析1区域数据填充 |
| 地图组件开发 | 高 | 添加地理分布展示 |
| 实时数据更新 | 中 | WebSocket实时推送 |
| 用户权限管理 | 中 | 登录认证、角色权限 |
| 数据导出 | 低 | Excel/PDF导出功能 |
| 移动端适配 | 低 | 响应式大屏适配 |

---

**文档版本**：v1.0  
**创建时间**：2026-06-17  
**项目状态**：version2.0（最终版本）
