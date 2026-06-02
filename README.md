# 海上钻井平台人员调度软件

尝试做一个调度软件 - 用于海上钻井平台的人员排班与调度管理

## 项目简介

本项目旨在开发一个专业的海上钻井平台人员调度管理系统，解决海上作业人员的排班、轮岗、资质管理等核心需求。

## 核心功能

### 1. 人员管理
- 船员信息管理（姓名、职位、联系方式）
- 资质证书管理（证书类型、有效期、提醒）
- 健康状态跟踪

### 2. 排班调度
- 支持多种轮班制度（14天工作/14天休息、28天/28天等）
- 智能排班算法（考虑资质、疲劳度、公平性）
- 临时调班与替班管理
- 班次类型管理（白班、夜班、值班等）

### 3. 合规与安全
- 工作时长限制监控（防止疲劳作业）
- 安全培训记录管理
- 应急演练安排与记录
- 法规合规性检查

### 4. 报表与统计
- 人员出勤统计
- 人力成本分析
- 证书到期提醒
- 排班表导出（Excel、PDF）

## 技术栈

- **后端**: Python 3.9+ / Flask
- **数据库**: SQLite（开发）/ PostgreSQL（生产）
- **前端**: HTML5 + CSS3 + JavaScript + Bootstrap 5
- **图表**: ECharts / Chart.js
- **导出**: openpyxl（Excel）、reportlab（PDF）

## 快速开始

### 安装依赖

```bash
cd kingzbs-diaodu
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 初始化数据库

```bash
python init_db.py
```

### 运行应用

```bash
python app.py
```

访问: http://localhost:5000

## 项目结构

```
kingzbs-diaodu/
├── app.py                  # 主应用入口
├── config.py               # 配置文件
├── models/                # 数据模型
│   ├── person.py         # 人员模型
│   ├── schedule.py       # 排班模型
│   └── certificate.py    # 证书模型
├── routes/                # 路由控制器
│   ├── person.py        # 人员管理路由
│   ├── schedule.py      # 排班管理路由
│   └── report.py        # 报表路由
├── templates/            # 前端模板
├── static/               # 静态资源
├── utils/                # 工具函数
│   ├── scheduler.py     # 排班算法
│   └── exporter.py      # 导出工具
├── init_db.py           # 数据库初始化
├── requirements.txt      # 依赖列表
└── README.md           # 项目说明
```

## 开发计划

- [x] 项目初始化
- [ ] 数据模型设计
- [ ] 人员管理模块
- [ ] 排班算法实现
- [ ] 前端界面开发
- [ ] 报表导出功能
- [ ] 系统测试
- [ ] 部署文档

## 贡献指南

欢迎提交 Issue 和 Pull Request！

## 许可证

MIT License

---

**作者**: kingzbs  
**创建时间**: 2026-06-02  
**GitHub**: https://github.com/kingzbs/kingzbs-diaodu
