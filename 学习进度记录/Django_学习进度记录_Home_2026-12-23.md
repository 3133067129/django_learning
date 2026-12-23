# Django 学习进度记录

**记录日期：** 2026年12月23日  
**项目：** Django 长期学习项目  
**当前学习位置：** 第三课第五节已完成核心学习与代码审查；浏览器功能验收尚待确认。

## 一、学习目标与固定开发环境

- 学习目标：能够独立开发完整网站或 Web 管理系统。
- Python 基础：已掌握基础语法，不需要从零学习 Python。
- 操作系统：Windows 10。
- IDE：Visual Studio Code。
- 终端：PowerShell / Windows CMD，优先 PowerShell。
- Python：3.15.2。
- Django：6.1.4。
- 数据库：初期 SQLite，后续 PostgreSQL。
- 浏览器：Chrome 或 Edge。
- 不使用 WSL、Linux Shell 或 Bash 作为本地开发步骤。

## 二、项目与 GitHub

- GitHub 仓库：https://github.com/3133067129/django_learning
- 项目路径存在两份记录：
  - 较早记录：`D:\project\django_learning`
  - 用户最近终端显示：`C:\projects\PythonProjects\django_learning`
- 后续以用户当前实际打开的项目目录为准。
- 最近一次已知 Git 分支：`main`，当时与 `origin/main` 同步。
- 最近一次已知 Git 状态（模板改动之前）：
  - `config/urls.py`：modified
  - `pages/views.py`：modified
  - `main-prompt.md`：untracked
- 模板课程相关修改之后的最新 `git status` 尚未检查。
- Python 虚拟环境：`.venv`。
- Python 版本：3.15.2。
- Django 版本：6.1.4。
- `requirements.txt` 已存在，之前记录的依赖：
  - `asgiref==3.14.0`
  - `Django==6.1.4`
  - `sqlparse==0.6.1`
  - `tzdata==2026.6`

## 三、已完成课程

### 第一课：Web 后端的工作原理

已学习：
- 前端、后端、数据库的分工。
- HTTP 请求与响应。
- GET、POST、PUT、PATCH、DELETE。
- 浏览器到 Django 的请求处理链路。
- 服务器、127.0.0.1、localhost、端口。
- Django Template 与前后端分离模式。
- 常见 HTTP 状态码。

### 第二课：Windows 开发环境搭建与第一个 Django 项目

已完成：
- Python、VS Code 和 Django 环境准备。
- 创建项目目录与虚拟环境。
- 安装 Django。
- 使用 `django-admin startproject config .` 创建项目。
- 启动 Django 开发服务器。
- VS Code 选择虚拟环境解释器。
- 生成 `requirements.txt`。
- 浏览器访问本地 Django 首页成功。

### 第三课：Django 项目结构与路由基础

#### 第三课第一节：manage.py
已学习：
- `manage.py` 的作用。
- Python import、`os` 和 `sys`。
- `main()` 函数。
- `DJANGO_SETTINGS_MODULE`、`config.settings`。
- `execute_from_command_line()`、`sys.argv`。
- `if __name__ == '__main__'`。
- 知识检测：3/3。

#### 第三课第二节：settings.py
已学习：
- `SECRET_KEY`、`DEBUG`、`ALLOWED_HOSTS`。
- `INSTALLED_APPS`、`MIDDLEWARE`、`ROOT_URLCONF`。
- `TEMPLATES`、`DATABASES`。
- `LANGUAGE_CODE`、`TIME_ZONE`、`USE_I18N`、`USE_TZ`。
- `STATIC_URL`、`DEFAULT_AUTO_FIELD`、`AUTH_PASSWORD_VALIDATORS`。
- 知识检测：3/3。

#### 第三课第三节：urls.py 与 Django 路由
已学习并实践：
- URL 路由、`urlpatterns`、`path()`。
- URL 与 View 的映射关系。
- `HttpResponse`、`request`。
- 创建 `pages` App。
- 编写 `home(request)` 和 `about(request)`。
- 配置 `/` 与 `/about/`。
- 浏览器确认首页和 About 页面正常显示。
- 知识检测：3/3。

#### 第三课第四节：动态 URL 参数与路径转换器
已学习并完成代码编写：
- 动态 URL 参数。
- Path Converters：`str`、`int`、`slug`、`uuid`、`path`。
- 使用 `<int:product_id>` 提取整数参数。
- Django 将 URL 参数传递给 View。
- View 参数顺序：先 `request`，再 URL 参数。
- URL 格式匹配与数据库记录是否存在是两回事。
- 知识检测：4/4。
- 已通过截图确认 `/products/abc/` 返回 404，原因是 URL 不符合 `int` 转换器要求。
- `/products/1/`、`/products/25/`、`/products/100/` 的浏览器结果尚未得到明确确认。

#### 第三课第五节：Django URL 命名与反向解析、模板中的 `{% url %}`

已学习：
- `name` 参数为路由命名。
- `reverse()` 在 Python 代码中根据路由名称生成 URL。
- 动态路由通过 `kwargs` 或 `args` 传递参数。
- `reverse()` 与模板 `{% url %}` 的使用场景区别。
- URL 硬编码的维护问题，以及反向解析的优势。
- Django Template 的基本作用。
- `render(request, 'pages/home.html')` 的基本用法。
- 模板标签 `{% url 'about' %}`。
- 动态模板反向解析 `{% url 'product_detail' product_id=25 %}`。
- `APP_DIRS=True` 允许 Django 在已安装 App 的模板目录中查找模板。
- 知识检测：4/4，全部正确。

## 四、当前项目文件结构

根据已提供代码，项目相关结构为：

```text
django_learning/
├── .venv/
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── pages/
│   ├── migrations/
│   ├── templates/
│   │   └── pages/
│   │       └── home.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
├── db.sqlite3
├── manage.py
└── requirements.txt
```

## 五、当前代码实现

### `pages/views.py`

最近上传并审查的代码：

```python
from django.http import HttpResponse
from django.shortcuts import render


def home(request):
    return render(request, 'pages/home.html')


def about(request):
    return HttpResponse("<h1>About Us</h1>")


def product_detail(request, product_id):
    return HttpResponse(
        f"<h1>Product Details</h1>"
        f"<p>Product ID: {product_id}</p>"
    )
```

审查结论：代码逻辑正确，`render()` 使用正确；`HttpResponse` 仍被 About 和产品详情 View 使用，因此保留导入正确。

### `pages/templates/pages/home.html`

已上传并检查。包含：
- HTML 文档基本结构。
- 页面标题和首页内容。
- 产品 ID 25 的链接，使用 `{% url 'product_detail' product_id=25 %}`。
- About 链接，使用 `{% url 'about' %}`。

文件文本提取结果显示页面内容包括 Django Learning、Welcome to Django、Products manage、Product ID: 25、browser product detail、about us。完整 HTML 源码应以用户本地文件为准。

### `config/settings.py`

已检查以下配置：
- `INSTALLED_APPS` 包含 `'pages'`。
- `TEMPLATES` 中 `'APP_DIRS': True`。
- `'DIRS': []`，当前使用 App 内模板目录，无需为了本练习修改。
- 数据库仍为 SQLite。
- 语言设置 `zh-hans`，时区 `Asia/Shanghai`。

安全提醒：上传的 `settings.py` 中含有开发用 `SECRET_KEY`。正式部署时应使用环境变量管理密钥，不要将真实密钥提交到公开仓库；若真实密钥曾公开，应轮换。

### `config/urls.py`

已有路由：
- `/admin/` → Django Admin
- `/` → `views.home`，名称 `home`
- `/about/` → `views.about`，名称 `about`
- `/products/<int:product_id>/` → `views.product_detail`，名称 `product_detail`

## 六、当前已实现的项目功能

- 首页 View 已改为使用 Django Template 渲染。
- 新建首页模板 `pages/templates/pages/home.html`。
- 首页包含产品详情链接和 About 链接，均使用 URL 反向解析。
- About 页面仍可由原 View 返回。
- 动态产品详情路由仍可接收整数 ID。
- 已确认非法参数 `/products/abc/` 返回 404。

## 七、待确认事项

1. 尚未收到首页 `/` 的浏览器截图，无法确认模板实际渲染成功。
2. 尚未确认点击首页产品链接是否成功到达 `/products/25/`。
3. 尚未确认点击 About 链接是否成功到达 `/about/`。
4. `/products/1/`、`/products/25/`、`/products/100/` 的浏览器测试结果仍待确认。
5. 模板相关修改后的最新 `git status` 尚未提供。
6. 旧 Git 状态中 `main-prompt.md` 为 untracked；是否纳入仓库由用户决定。
7. 项目路径有 `D:\project\django_learning` 与 `C:\projects\PythonProjects\django_learning` 两种记录，需以后续用户当前环境为准。

## 八、下一节课

**第三课第六节：Django URL 命名空间（Namespace）与 App 路由管理。**

计划学习：
- 为什么多个 App 可能出现相同的 URL name。
- `app_name` 的作用。
- `include()` 的作用与 App 独立路由文件。
- 命名空间 `namespace`。
- `reverse()` 和 `{% url %}` 如何引用命名空间路由。
- 将当前项目路由逐步整理为更适合多 App 项目的结构。

开始下一节前，可以先确认上一节首页模板的浏览器运行结果；不必重复已经完成的知识检测。

## 九、关于回答截断与题目未渲染问题

用户反馈此前有长回答被截断，以及交互式单选题未能加载。

目前没有客户端渲染日志或错误诊断信息，无法确定唯一技术根因。已知现象与可能原因：
- 较长回答可能受到客户端消息渲染、网络传输、流式输出中断或页面显示问题影响；目前不能断言是哪一种。
- 之前使用的交互式单选题依赖客户端交互组件，客户端未正确渲染时可能出现题目区域空白或控件不显示。
- 后续教学改进：知识检测默认采用纯文本编号题目，用户直接回复 A/B/C/D；较长课程拆成较短的连续部分；避免在一个回答中堆叠过多交互控件；如内容被截断，从明确的小节标题继续，不重复整课。

## 十、长期教学要求

- 每次只讲一个主题。
- 按照概念 → 原理 → 代码 → 实践 → 知识检测的顺序教学。
- 重要代码逐行解释，注明文件路径。
- 终端命令注明执行目录，优先 PowerShell，必要时提供 CMD 对应命令。
- 不默认用户已掌握尚未学习的知识。
- 不直接替用户完成所有代码，应引导用户动手。
- 收到代码或报错时先分析具体原因，再给修改方案。
- 以本记录和用户实际提供的项目代码为续接依据，不重复已经掌握的基础知识。
- 技术版本或行为不确定时核实官方文档。
- Linux、Nginx、Gunicorn 等仅在部署阶段单独讲解，不混入本地 Windows 开发步骤。
