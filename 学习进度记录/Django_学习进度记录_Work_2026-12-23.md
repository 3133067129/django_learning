# Django 学习进度记录

**记录日期：** 2026年12月23日\
**项目：** Django 长期学习项目\
**当前开发电脑：** 工作电脑

## 一、学习目标与固定开发环境

-   学习目标：能够独立开发完整网站或 Web 管理系统。
-   Python 基础：已掌握基础语法，不需要从零学习 Python。
-   操作系统：Windows 10。
-   IDE：Visual Studio Code。
-   终端：PowerShell / Windows CMD，优先 PowerShell。
-   Python：3.15.2。
-   Django：6.1.4。
-   数据库：初期 SQLite，后续学习 PostgreSQL。
-   浏览器：Chrome 或 Edge。
-   不使用 WSL、Linux Shell 或 Bash 作为本地开发步骤。
-   本地项目命令必须适用于 Windows。

## 二、项目与 GitHub

-   GitHub 仓库：https://github.com/3133067129/django_learning
-   工作电脑项目路径：`D:\project\django_learning`
-   当前分支（最近一次检查）：`main`
-   最近一次 Git 检查结果：当时与 `origin/main` 同步，工作区 clean。
-   注意：该 Git 状态是在本次动态 URL 代码修改之前检查的；修改后的最新
    Git 状态尚未确认。
-   工作电脑已 Clone 仓库并成功激活 `.venv`。
-   `requirements.txt` 内容：
    -   `asgiref==3.14.0`
    -   `Django==6.1.4`
    -   `sqlparse==0.6.1`
    -   `tzdata==2026.6`
-   工作电脑 Python 启动器检测到 Python 3.15.2、3.13 和
    3.12.14；当前项目使用 Python 3.15.2。
-   `python -m django --version` 输出：`6.1.4`。

## 三、已完成课程

### 第一课：Web 后端的工作原理

已学习： - 前端、后端、数据库的分工。 - HTTP 请求与响应。 -
GET、POST、PUT、PATCH、DELETE。 - 浏览器到 Django 的请求处理链路。 -
服务器、127.0.0.1、localhost、端口。 - Django Template
与前后端分离模式。 - 常见 HTTP 状态码。

### 第二课：Windows 开发环境搭建与第一个 Django 项目

已完成： - Python、VS Code 和 Django 环境准备。 -
创建项目目录与虚拟环境。 - 安装 Django。 - 使用
`django-admin startproject config .` 创建项目。 - 启动 Django
开发服务器。 - VS Code 选择虚拟环境解释器。 - 生成
`requirements.txt`。 - 浏览器访问本地 Django 首页成功。

### 第三课：Django 项目结构与路由基础

#### 第三课第一节：manage.py

已学习： - `manage.py` 的作用。 - Python import。 - `os` 和 `sys`
模块。 - `main()` 函数。 - `DJANGO_SETTINGS_MODULE` 环境变量。 -
`config.settings` 的含义。 - `execute_from_command_line()`。 -
`sys.argv` 命令行参数。 - `if __name__ == '__main__'`。 -
知识检测：3/3。

#### 第三课第二节：settings.py

已学习： - `SECRET_KEY`、`DEBUG`、`ALLOWED_HOSTS`。 -
`INSTALLED_APPS`、`MIDDLEWARE`、`ROOT_URLCONF`。 -
`TEMPLATES`、`DATABASES`。 -
`LANGUAGE_CODE`、`TIME_ZONE`、`USE_I18N`、`USE_TZ`。 -
`STATIC_URL`、`DEFAULT_AUTO_FIELD`、`AUTH_PASSWORD_VALIDATORS`。 -
知识检测：3/3。

#### 第三课第三节：urls.py 与 Django 路由

已学习并实践： - URL 路由（URL Routing）的作用。 - `urlpatterns`。 -
`path()`。 - URL 与 View 的映射关系。 - `HttpResponse`。 - `request`
请求对象的基本作用。 - 创建 `pages` App。 - 编写 `home(request)` 和
`about(request)`。 - 配置 `/` 与 `/about/` 两条路由。 -
浏览器截图确认首页和 About 页面均成功显示。 - 代码审查指出：`views.py`
中暂时未使用的 `render` 导入可以删除；函数之间应空两行；英文
`successfully` 拼写已在后续上传代码中修正。 - 知识检测：前一轮 3/3。

#### 第三课第四节：动态 URL 参数与路径转换器

已学习并完成代码编写： - 动态 URL 参数的用途。 - Django Path Converters
的概念。 - 常见转换器：`str`、`int`、`slug`、`uuid`、`path`。 - 使用
`<int:product_id>` 从 URL 中提取整数参数。 - Django 将 URL 参数传递给
View。 - 视图函数参数顺序：先 `request`，再接收 URL 参数。 - `f-string`
的基本用法。 - 理解 URL 格式匹配与数据库中是否存在真实产品是两回事。 -
知识检测：4/4，全部正确。

## 四、当前项目文件结构

根据目前已提供的文件，项目结构为：

``` text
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

目前上传的代码实现了： - `home(request)`：返回首页 HTML。 -
`about(request)`：返回 About Us。 -
`product_detail(request, product_id)`：返回产品详情标题及 URL
中提取的产品 ID。

当前代码中仍有
`from django.shortcuts import render`，但尚未使用；后续学习模板时会用到
`render`，当前可以保留或删除，建议暂时删除未使用导入以保持代码整洁。

### `config/urls.py`

目前配置了： - `/admin/` → Django Admin。 - `/` → `views.home`，路由名称
`home`。 - `/about/` → `views.about`，路由名称 `about`。 -
`/products/<int:product_id>/` → `views.product_detail`，路由名称
`product_detail`。

代码逻辑已从上传文件中确认。`config/urls.py`
中动态路由的结束括号缩进不够整齐，建议规范为：

``` python
path(
    'products/<int:product_id>/',
    views.product_detail,
    name='product_detail',
),
```

## 六、当前项目功能

已编写： - 首页 `/`。 - 关于页面 `/about/`。 - 动态产品详情路径
`/products/<整数ID>/`。

已通过浏览器截图确认： - `/` 首页正常显示。 - `/about/` 显示
`About Us`。

尚未收到动态产品详情页 `/products/1/`、`/products/25/`、`/products/100/`
和非法参数 `/products/abc/`
的浏览器测试截图或终端验证结果。因此动态路由代码已完成编写，但运行测试状态仍待确认。

## 七、当前尚未解决或待确认事项

1.  在浏览器中验证 `/products/1/`、`/products/25/`、`/products/100/`。
2.  验证 `/products/abc/` 是否因 `int` 转换器不匹配而返回 404。
3.  检查并规范 `config/urls.py` 的缩进与尾随逗号。
4.  清理 `pages/views.py` 中未使用的 `render`
    导入（或在后续模板课程中再使用）。
5.  动态 URL 代码修改后的最新 `git status` 尚未提供；提交前应检查差异。
6.  暂无已报告的未解决运行错误。

## 八、下一节课

**第三课第五节：Django URL 命名与反向解析**

计划学习： - `name` 参数的用途。 - `reverse()`。 - 模板中的
`{% url %}`。 - 如何根据路由名称生成 URL。 -
动态路由反向解析时如何传递参数。 - 为什么不应该在项目中到处硬编码 URL。

开始下一节前，先确认第三课第四节的动态 URL
浏览器测试结果，并检查最新代码。

## 九、长期教学要求

-   每次只讲一个主题。
-   按照概念 → 原理 → 代码 → 实践 → 知识检测的顺序教学。
-   重要代码逐行解释，注明文件路径。
-   终端命令注明执行目录，优先 PowerShell，并提供必要的 CMD 对应命令。
-   不默认用户已掌握尚未学习的知识。
-   不直接替用户完成所有代码，应引导用户动手。
-   收到代码或报错时先分析具体原因，再给修改方案。
-   以实际项目代码和本进度记录为续接依据，不重复已经掌握的知识。
-   技术版本或行为不确定时核实官方文档。
-   Linux、Nginx、Gunicorn 等仅在后续部署阶段单独讲解，不混入本地
    Windows 开发步骤。
