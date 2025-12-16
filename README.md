# API Auto Test Framework

一个基于 **FastAPI + pytest + xlsx 数据驱动 + YAML 环境管理**
的自动化测试框架。\
面向普通测试人员，**零代码即可编写用例**，并提供可视化执行、环境切换、复杂
JSON 断言、Allure 报告等能力。

------------------------------------------------------------------------

## 🚀 核心特性

### ✔ 数据驱动（Excel）

-   使用 `testcases/*.xlsx` 编写用例\
-   支持：Headers、Query Params、Body、Expect 断言\
-   无需 Python 技能，填写表格即可运行

### ✔ 环境切换（dev/test/prod）

-   通过 `config/env.yaml` 管理当前环境\
-   每个环境独立 `dev.yaml / test.yaml / prod.yaml`\
-   运行时自动加载配置（域名、token、密钥等）

### ✔ YAML 配置管理

-   所有系统配置集中管理\

-   用例可引用变量，例如：

        ${env.host}
        ${user.token}

### ✔ 复杂 JSON 断言引擎

-   支持 JSONPath\

-   支持集合、包含、长度、类型校验\

-   示例：

        assert: $.data.list[*].id > 0
        assert: $.code == 200
        assert: len($.data.items) == 5

### ✔ Allure 报告（含请求/响应附件）

-   自动上传：请求 URL、Headers、Body、响应 JSON\
-   测试失败时自动附加 curl 命令\
-   支持截图/附加文本/附加文件

### ✔ 丰富日志能力

-   详细记录每次测试执行过程\
-   错误日志自动保存到 /logs 目录\
-   便于定位接口问题

### ✔ FastAPI Web 前端（可选）

-   图形化管理用例\
-   在线执行测试集\
-   查看测试结果与报告

------------------------------------------------------------------------

## 📁 目录结构示例

    api_auto_test/
    │── config/ ## 环境配置目录
    │     ├── env.yaml
    │     ├── dev.yaml
    │     ├── test.yaml
    │     ├── prod.yaml
    │── testcases/ #测试API脚本目录
    │     ├── user_login.xlsx
    │     ├── order_flow.xlsx
    │── libs/ ## 公共能力（HttpClient，日志、Json断言）
    │     ├── runner.py
    │     ├── env_loader.py
    │     ├── excel_parser.py
    │     ├── json_assert.py
    │── logs/ #日志目录
    │── data/ #测试数据目录
    │── reports/ #结果日志存放目录
    │── service/ #业务流封装
    │── api/ #API封装
    │── web/ #web端目录后期会分离
    │     ├── main.py
    │── README.md

------------------------------------------------------------------------

## 🧪 编写用例（Excel）

Excel 示例字段：

  CaseName   Method   URL      Headers   Body    Expect      Enable
  ---------- -------- -------- --------- ------- ----------- --------
  用户登录   POST     /login   {...}     {...}   code==200   Y

### JSON 断言示例

    $.code == 200
    $.data.userId > 0
    len($.data.roles) >= 1
    "admin" in $.data.roles

------------------------------------------------------------------------

## ▶ 运行方式

### 1. 在命令行执行所有测试

    pytest -vs --alluredir=./report/allure 
### 2. 指定环境运行
    pytest --env qa  -vs --alluredir=./report/allure 

### 3. 打开 Allure 报告

    allure serve ./report/allure

### 4. 启动 Web 管理端（可选）（只实现了一部分、可以忽略）

    uvicorn web.main:app --reload --port 8000

------------------------------------------------------------------------

## ⚠ 注意事项

-   Excel 中的 JSON 内容必须为合法 JSON
-   YAML 中变量需遵循 `${variable}` 格式
-   JSONPath 使用 `$.field.sub[*]` 语法
-   Web UI 当前处于 **实验性功能**，界面会持续优化

------------------------------------------------------------------------

## 🌱 未来规划（计划中）

-   支持 Postman / Swagger 自动导入
-   提供用例可视化流程图
-   支持异步测试与压测模式
-   接口依赖的前置/后置操作

------------------------------------------------------------------------


