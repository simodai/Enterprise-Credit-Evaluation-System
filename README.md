# 企业信用智能评估系统

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

基于 **Flask + SQLAlchemy + LightGBM + PyTorch** 的企业财务信用评估 Web 应用。通过 AI 智能解析 PDF 财务报告，结合机器学习模型进行企业信用评级。

## 功能亮点

- **PDF 智能解析** - 集成 KIMI AI 自动提取财务数据
- **机器学习评估** - LightGBM + MLP 组合模型，支持 7 级信用评级 (CCC-AAA)
- **模块化架构** - 从 1193 行单体代码重构为清晰的分层架构
- **响应式界面** - 现代化的 Web UI，支持拖拽上传

## 演示截图

### 系统界面

<table>
  <tr>
    <td width="50%" align="center">
      <img src="https://raw.githubusercontent.com/simodai/Enterprise-Credit-Evaluation-System/master/screenshots/login_page.png" alt="登录界面" width="100%"/><br/>
      <b>登录界面</b>
    </td>
    <td width="50%" align="center">
      <img src="https://raw.githubusercontent.com/simodai/Enterprise-Credit-Evaluation-System/master/screenshots/upload_page.png" alt="上传界面" width="100%"/><br/>
      <b>PDF 上传界面</b>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="https://raw.githubusercontent.com/simodai/Enterprise-Credit-Evaluation-System/master/screenshots/analysis_result.png" alt="AI分析结果" width="100%"/><br/>
      <b>AI 财务数据提取</b>
    </td>
    <td width="50%" align="center">
      <img src="https://raw.githubusercontent.com/simodai/Enterprise-Credit-Evaluation-System/master/screenshots/credit_evaluation.png" alt="信用评估" width="100%"/><br/>
      <b>智能信用评估</b>
    </td>
  </tr>
</table>

### 生成的信用报告

<img src="https://raw.githubusercontent.com/simodai/Enterprise-Credit-Evaluation-System/master/screenshots/final_report.png" alt="信用评估报告" width="100%"/>

<img src="https://raw.githubusercontent.com/simodai/Enterprise-Credit-Evaluation-System/master/screenshots/credit_report.jpg" alt="完整信用报告" width="100%"/>

## 技术栈

| 层级 | 技术 |
|------|------|
| Web 框架 | Flask 3.0 + Flask-SQLAlchemy |
| 机器学习 | LightGBM + PyTorch (MLP) |
| AI API | KIMI (Moonshot) |
| 前端 | Bootstrap 5 + Vanilla JS |
| 数据库 | SQLite (SQLAlchemy ORM) |

## 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/yourusername/enterprise-credit-system.git
cd enterprise-credit-system/web_kimiai
```

### 2. 配置环境

```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env 文件，填入你的 KIMI API Key
# KIMI_API_KEY="sk-your-actual-api-key"
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 启动应用

```bash
python run.py
```

访问 http://localhost:5006

## 项目架构

```
web_kimiai/
├── run.py                 # 应用启动入口
├── config.py              # 配置管理
├── models/                # 数据模型层 (SQLAlchemy)
│   ├── user.py
│   └── analysis.py
├── routes/                # 路由蓝图层
│   ├── auth.py           # 认证
│   ├── upload.py         # 文件上传
│   └── evaluation.py     # 信用评估
├── services/              # 业务逻辑层
│   ├── credit_model.py   # ML 信用评估模型
│   ├── kimi_client.py    # AI API 客户端
│   └── pdf_processor.py  # PDF 处理
└── utils/                 # 工具函数层
    ├── decorators.py
    └── validators.py
```

## 重构演进

本项目经历了从单体架构到模块化架构的完整重构：

| 指标 | 重构前 | 重构后 |
|------|--------|--------|
| 代码组织 | 单文件 1193 行 | 16 个模块化文件 |
| 数据库 | 原生 sqlite3 | SQLAlchemy ORM |
| 配置 | 硬编码 | config.py 集中管理 |
| 路由 | 全部在主文件 | Blueprint 分离 |

详见 [MIGRATION.md](MIGRATION.md) 了解完整重构历程。

## 使用流程

1. **注册/登录** - 创建账户并登录系统
2. **上传 PDF** - 上传企业财务报告 PDF
3. **AI 分析** - KIMI AI 自动提取关键财务指标
4. **信用评估** - ML 模型给出信用评级和分数
5. **生成报告** - 查看并下载完整分析报告

## 开发

### 运行测试

```bash
pytest
```

### 代码格式化

```bash
black .
```

## 环境变量

| 变量 | 说明 | 必需 |
|------|------|------|
| `KIMI_API_KEY` | KIMI API 密钥 | ✅ |
| `FLASK_SECRET_KEY` | Flask 会话密钥 | ✅ |
| `FLASK_DEBUG` | 调试模式 | ❌ |

## 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

## 作者

- 大二课程项目 → 大三重构优化
- 用于展示代码演进和工程能力提升

---

> 这是一个学习项目，展示了从初学者代码到工程化实践的完整成长过程。
