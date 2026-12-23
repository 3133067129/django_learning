# Django 学习进度记录

**记录日期：** 2026年12月23日\
**项目：** Django 长期学习项目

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
-   本地开发不使用 WSL、Linux Shell 或 Bash。

## 二、项目与 Git 状态

-   GitHub 仓库：https://github.com/3133067129/django_learning
-   先前进度记录中的工作电脑项目路径：`D:\project\django_learning`。
-   最近一次用户终端输出所在目录：`C:\projects\PythonProjects\django_learning`。
-   当前分支：`main`。
-   最近一次 `git status` 显示本地分支与 `origin/main` 同步。
-   最近一次 `git status` 显示：
    -   `config/urls.py`：modified
    -   `pages/views.py`：modified
    -   `main-prompt.md`：untracked
-   上述 Git 状态是用户本次提供的输出；此后是否又有修改尚未确认。
-   虚拟环境提示符为 `(.venv)`。
-   先前确认的依赖版本：
    -   `Django==6.1.4`
    -   `asgiref==3.14.0`
    -   `sqlparse==0.6.1`
    -   `tzdata==2026.6`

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

#### 第一节：manage.py

已学习： - `manage.py` 的作用。 - Python import。 - `os` 和 `sys`
模块。 - `main()` 函数。 - `DJANGO_SETTINGS_MODULE` 环境变量。 -
`config.settings` 的含义。 - `execute_from_command_line()`。 -
`sys.argv` 命令行参数。 - `if __name__ == '__main__'`。 -
知识检测：3/3。

#### 第二节：settings.py

已学习： - `SECRET_KEY`、`DEBUG`、`ALLOWED_HOSTS`。 -
`INSTALLED_APPS`、`MIDDLEWARE`、`ROOT_URLCONF`。 -
`TEMPLATES`、`DATABASES`。 -
`LANGUAGE_CODE`、`TIME_ZONE`、`USE_I18N`、`USE_TZ`。 -
`STATIC_URL`、`DEFAULT_AUTO_FIELD`、`AUTH_PASSWORD_VALIDATORS`。 -
知识检测：3/3。

#### 第三节：urls.py 与 Django 路由

已学习并实践： - URL 路由（URL Routing）的作用。 -
`urlpatterns`、`path()`。 - URL 与 View 的映射关系。 -
`HttpResponse`。 - `request` 请求对象的基本作用。 - 创建 `pages` App。 -
编写 `home(request)` 和 `about(request)`。 - 配置 `/` 与 `/about/`
两条路由。 - 浏览器确认首页和 About 页面正常显示。

#### 第四节：动态 URL 参数与路径转换器

已学习并完成代码编写： - 动态 URL 参数的用途。 - Path
Converters：`str`、`int`、`slug`、`uuid`、`path`。 - 使用
`<int:product_id>` 从 URL 中提取整数参数。 - Django 将 URL 参数传递给
View。 - 视图函数参数顺序：先 `request`，再接收 URL 参数。 - `f-string`
的基本用法。 - URL 格式匹配与数据库中是否存在真实产品是两回事。 -
知识检测：4/4。 - 用户提供 `/products/abc/` 的浏览器截图，确认返回
Django 404，且路由未匹配；这证明 `int` 转换器拒绝非整数参数。 -
`/products/1/`、`/products/25/`、`/products/100/` 的测试结果尚未确认。

#### 第五节：Django URL 命名与反向解析（正在学习）

已讲解的知识： - `name` 参数为 URL 路由设置名称。 -
正向解析与反向解析的区别。 - `reverse()`
的作用及导入方式：`from django.urls import reverse`。 - 使用
`reverse('home')`、`reverse('about')`。 - 动态 URL
反向解析：`reverse('product_detail', kwargs={'product_id': 25})`。 -
`kwargs` 与 `args` 的区别。 - Python 代码中的 `reverse()` 与 Django
模板中的 `{% url %}` 的使用场景区别。 - `{% url 'about' %}` 和
`{% url 'product_detail' product_id=25 %}` 的基本语法。 - URL
命名可以减少硬编码 URL，并降低路由路径调整时的维护成本。

已开始讲解的模板内容： - Django Template 的作用，以及
View、Template、Model 的基本分工。 - 使用
`render(request, 'pages/home.html')` 渲染模板。 - 模板中使用 `{% url %}`
生成静态和动态 URL。 -
建议的模板路径：`pages/templates/pages/home.html`。 - `APP_DIRS=True`
的模板查找作用。 - 将首页 HTML 从 `HttpResponse`
移入模板文件的实践方案。

**注意：第三课第五节尚未完成。** 用户目前要求继续学习该节的"模板中的 URL
反向解析"，已收到该部分讲解，但尚未确认是否动手完成模板实践，也尚未完成本节知识检测。

## 四、当前项目文件结构

根据此前进度记录，现有结构如下；模板文件夹是本节实践建议创建的内容，尚未确认已创建：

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

计划新增但尚未确认完成：

``` text
pages/
└── templates/
    └── pages/
        └── home.html
```

## 五、当前代码状态

### `config/urls.py`

已配置： - `/admin/` → Django Admin。 - `/` → `views.home`，路由名称
`home`。 - `/about/` → `views.about`，路由名称 `about`。 -
`/products/<int:product_id>/` → `views.product_detail`，路由名称
`product_detail`。

已审查并建议规范动态路由的缩进和尾随逗号。用户的 Git
状态显示该文件有未提交修改。

### `pages/views.py`

此前实现： - `home(request)`：返回首页 HTML。 - `about(request)`：返回
About Us。 - `product_detail(request, product_id)`：返回产品详情标题及
URL 中提取的产品 ID。

已建议删除未使用的 `render` 导入并规范格式。随后在模板实践中，建议将
`home()` 修改为：

``` python
def home(request):
    return render(request, 'pages/home.html')
```

并保留 `HttpResponse`，因为 About
和产品详情视图仍在使用它。用户尚未确认已执行该修改。

## 六、当前已完成的项目功能

-   首页 `/`。
-   关于页面 `/about/`。
-   动态产品详情路径 `/products/<整数ID>/`。
-   已通过截图确认非法参数 `/products/abc/` 返回 404。
-   正常整数参数的浏览器测试尚待确认。
-   首页模板化和模板 URL 链接尚待实践。

## 七、当前待办事项

1.  确认 `/products/1/`、`/products/25/`、`/products/100/` 正常显示对应
    ID。
2.  完成第三课第五节模板实践：
    -   创建 `pages/templates/pages/home.html`。
    -   将首页 HTML 移入模板。
    -   在 `pages/views.py` 中使用 `render()`。
    -   检查 `settings.py` 的 `APP_DIRS=True` 和 `INSTALLED_APPS` 中的
        `pages`。
    -   使用 `{% url 'product_detail' product_id=25 %}`
        生成产品详情链接。
    -   使用 `{% url 'about' %}` 生成 About 链接。
    -   浏览器测试两个链接。
3.  完成第三课第五节 4 道知识检测题；目前尚无答题结果。
4.  检查本次实践后的 `git status`，确认是否需要提交，以及如何处理
    `main-prompt.md`。
5.  确认实际工作项目路径：先前记录为
    `D:\project\django_learning`，最近终端输出显示
    `C:\projects\PythonProjects\django_learning`，两者不一致，不能擅自假定是同一个目录。

## 八、下一节课

先完成**第三课第五节：Django URL 命名与反向解析**，特别是模板中的
`{% url %}` 实践和知识检测。

完成后再进入下一节： - Django URL 命名空间（Namespace）。 - 多个 App
路由名称冲突问题。 - App 级 URL 配置与项目级 URL 配置的组织方式。

## 九、长期教学要求

-   每次只讲一个主题。
-   按照概念 → 原理 → 代码 → 实践 → 知识检测的顺序教学。
-   重要代码逐行解释，注明文件路径。
-   终端命令注明执行目录，优先 PowerShell，并提供必要的 CMD 对应命令。
-   不默认用户已掌握尚未学习的知识。
-   不直接替用户完成所有代码，应引导用户动手。
-   收到代码或报错时先分析具体原因，再给修改方案。
-   以最新进度记录和实际项目代码为续接依据，不重复已经掌握的知识。
-   技术版本或行为不确定时核实官方文档。
-   Linux、Nginx、Gunicorn 等仅在后续部署阶段单独讲解，不混入本地
    Windows 开发步骤。
