# 项目重构迁移指南

## 重构概要

你的项目已经从 1193 行的单文件架构重构为模块化、可维护的 Flask 项目结构。

## 目录对比

### 重构前
```
web_kimiai/
├── app.py              # 1193行，所有代码
├── requirements.txt
└── templates/
```

### 重构后
```
web_kimiai/
├── app_legacy.py       # 备份的旧版本
├── run.py              # 新版本启动入口
├── config.py           # 集中配置管理
├── __init__.py         # 应用工厂
├── models/             # 数据模型层
├── routes/             # 路由蓝图层
├── services/           # 业务逻辑层
├── utils/              # 工具函数层
├── tests/              # 测试目录
└── templates/          # HTML模板
```

## 如何使用

### 使用新版本（推荐）

```bash
# 1. 确保依赖已安装
pip install flask-sqlalchemy

# 2. 配置环境变量
# 编辑 .env 文件，确保包含：
KIMI_API_KEY="your-api-key"
FLASK_SECRET_KEY="your-secret-key"

# 3. 启动应用
python run.py
```

### 使用旧版本（原代码）

如果新版本有任何问题，可以随时切换回旧版本：

```bash
# 直接使用备份的旧版本
python app_legacy.py
```

## 主要改进

### 1. 数据库 ORM 化
- **之前**: 原生 `sqlite3`，手写 SQL
- **之后**: SQLAlchemy ORM，类型安全、防注入

```python
# 之前
conn = sqlite3.connect('users.db')
c.execute('SELECT * FROM users WHERE username = ?', (username,))

# 之后
User.query.filter_by(username=username).first()
```

### 2. 配置集中管理
- **之前**: 配置分散在代码各处
- **之后**: 统一在 `config.py` 管理

### 3. 路由模块化
- **之前**: 所有路由在一个文件
- **之后**: Blueprint 分离
  - `auth.py` - 登录注册
  - `upload.py` - 文件上传
  - `evaluation.py` - 信用评估

### 4. 业务逻辑分离
- **之前**: 混杂在路由中
- **之后**: `services/` 目录独立封装
  - `credit_model.py` - 信用评估模型
  - `kimi_client.py` - KIMI API 客户端
  - `pdf_processor.py` - PDF 处理

### 5. 代码行数对比
| 文件 | 之前 | 之后 |
|------|------|------|
| app.py | 1193行 | 已拆分 |
| models/user.py | - | 47行 |
| models/analysis.py | - | 40行 |
| services/credit_model.py | - | 280行 |
| services/kimi_client.py | - | 180行 |
| services/pdf_processor.py | - | 48行 |
| routes/*.py | - | 约200行 |

## 注意事项

1. **数据库**: 新版本使用新的 ORM，但会自动创建新表，不影响旧数据
2. **依赖**: 新增 `flask-sqlalchemy`，需安装
3. **启动方式**: 新版本使用 `python run.py` 而非 `python app.py`

## 遇到问题？

如果遇到任何问题：
1. 检查 `.env` 文件配置
2. 确保安装了所有依赖: `pip install -r requirements.txt`
3. 随时切换回旧版本: `python app_legacy.py`
4. 查看项目 README.md 获取更多信息

## 后续建议

1. **添加测试**: 在 `tests/` 目录添加单元测试
2. **CI/CD**: 配置 GitHub Actions 自动化测试
3. **Docker**: 添加 Dockerfile 便于部署
4. **API 文档**: 使用 Flask-RESTX 或 Flasgger 生成 API 文档
