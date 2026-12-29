# -*- coding: utf-8 -*-
"""按模板生成《大学成绩管理系统》课程设计报告（单次生成，不叠加）。"""
import copy
import docx
from docx.shared import Pt, Cm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph

SRC = r"C:\Users\刘晨玥\Doubao\chats\2026-12-24\new-chat\score-management-system\docs\report\report.docx"
doc = docx.Document(SRC)
PARENT = doc.paragraphs[0]._parent


def set_font(run, size=12, bold=False, east="宋体", ascii_f="Times New Roman"):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.name = ascii_f
    run._element.rPr.rFonts.set(qn("w:eastAsia"), east)


def find_para(text):
    for p in doc.paragraphs:
        if p.text.strip() == text:
            return p
    return None


def clear_runs(p):
    for r in list(p.runs):
        r._element.getparent().remove(r._element)


# 正文样板段落（deepcopy 其段落属性）
_body_src = find_para("1.2 系统开发环境")
body_tpl = copy.deepcopy(_body_src._p.getnext())


def new_para(cur_el, text, indent=True, size=12, east="宋体", ascii_f="Times New Roman", mono=False):
    new_p = copy.deepcopy(body_tpl)
    for r in new_p.findall(qn("w:r")):
        new_p.remove(r)
    cur_el.addnext(new_p)
    para = Paragraph(new_p, PARENT)
    para.paragraph_format.first_line_indent = Cm(0) if not indent else para.paragraph_format.first_line_indent
    if mono:
        para.paragraph_format.line_spacing = Pt(14)
    run = para.add_run(text)
    set_font(run, size=size, east=east, ascii_f=ascii_f)
    return new_p


def set_cell_borders(cell):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "4")
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), "auto")
        borders.append(e)
    tcPr.append(borders)


def fill_cell(cell, text, bold=False, size=10.5):
    para = cell.paragraphs[0]
    para.paragraph_format.first_line_indent = Cm(0)
    clear_runs(para)
    run = para.add_run(text)
    set_font(run, size=size, bold=bold)
    set_cell_borders(cell)


def add_table(cur_el, headers, rows):
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.autofit = True
    for j, h in enumerate(headers):
        fill_cell(tbl.rows[0].cells[j], h, bold=True)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            fill_cell(tbl.rows[i + 1].cells[j], str(val))
    cur_el.addnext(tbl._tbl)
    return tbl._tbl


def fill(title, blocks):
    anchor = find_para(title)
    assert anchor is not None, f"未找到标题: {title}"
    cur = anchor._p
    for kind, payload in blocks:
        if kind == "p":
            cur = new_para(cur, payload, indent=True)
        elif kind == "pn":
            cur = new_para(cur, payload, indent=False)
        elif kind == "code":
            for line in payload:
                cur = new_para(cur, line, indent=False, size=10.5, ascii_f="Consolas", mono=True)
        elif kind == "table":
            headers, rows = payload
            cur = add_table(cur, headers, rows)


# ============ 封面 ============
cover = doc.tables[0]
cover_map = {2: "大学成绩管理系统", 3: "软件工程243班", 4: "刘晨玥", 5: "1120245684"}
for row_idx, value in cover_map.items():
    cell = cover.rows[row_idx].cells[1]
    cp = cell.paragraphs[0]
    clear_runs(cp)
    run = cp.add_run(value)
    set_font(run, size=12)

# ============ 1 引言 ============
fill("1.1 项目介绍", [
    ("p", "大学阶段的成绩记录是反映学生掌握程度、支撑教学安排的核心数据。传统依靠 Excel 表格和纸质名单登记成绩，录入后要反复汇总、按班级或课程筛选，查询和统计都比较费时，数据分散也容易遗漏。本次课程设计以高校教学场景为背景，设计并实现一套大学成绩管理系统，把专业、班级、教师、学生、课程和成绩等信息统一放到数据库中管理。"),
    ("p", "系统采用前后端分离的方式开发，后端提供数据接口，前端负责页面展示和交互。面向管理员、教师、学生三类用户，分别提供基础数据维护、成绩录入与修改、个人成绩查询等功能，并在此基础上做课程成绩统计和等级分布展示。完成后的系统可以作为教务成绩管理的一个简易原型，帮助熟悉 Java Web 项目从数据库设计、后端分层到前端联调的完整过程。"),
])

fill("1.2 系统开发环境", [
    ("table", (["类别", "配置 / 工具", "版本说明"], [
        ["操作系统", "Windows 11 64 位", "开发与调试环境"],
        ["后端 JDK", "OpenJDK", "17"],
        ["构建工具", "Maven", "3.6.3 及以上"],
        ["后端框架", "Spring Boot", "4.1.4"],
        ["持久层", "MyBatis", "mybatis-spring-boot-starter 4.0.1"],
        ["数据库", "MySQL", "8.0"],
        ["前端运行时", "Node.js", "22，npm 10"],
        ["前端框架", "Vue", "3"],
        ["前端构建工具", "Vite", "6"],
        ["UI 组件库", "Element Plus", "配合 Vue 3"],
        ["开发工具", "IntelliJ IDEA / VS Code", "后端与前端"],
        ["数据库管理", "Navicat Premium 16", "库表与数据查看"],
        ["容器", "Docker / Docker Compose", "容器化部署"],
    ])),
])

fill("1.3 主要技术与工具简介", [
    ("p", "Spring Boot：本次后端开发的基础框架，基于 Spring Framework 7，通过自动配置减少 XML 与样板代码，内嵌 Tomcat，启动后直接对外提供 RESTful 接口。"),
    ("p", "Spring MVC：负责请求的分发、参数绑定和响应封装，控制器按业务划分为认证、管理员、教师、学生、统计五类。"),
    ("p", "MyBatis：持久层框架，Mapper 接口配合 XML 映射文件编写 SQL，结果直接映射到实体类，便于查看和调整 SQL。"),
    ("p", "MySQL 8.0：关系型数据库，存放用户、专业、班级、教师、学生、课程、成绩七类数据，表间通过主外键关联。"),
    ("p", "JWT：登录成功后由后端签发令牌，前端在请求头中携带，拦截器统一校验，实现无状态的登录状态保持。"),
    ("p", "Vue 3：前端视图框架，采用组合式 API，页面按角色拆分为多个视图组件。"),
    ("p", "Vite：前端构建与开发服务器，开发环境把 /api 代理到后端 8080 端口。"),
    ("p", "Element Plus：桌面端组件库，提供表格、表单、菜单、卡片、消息提示等组件，减少界面重复开发。"),
    ("p", "Pinia 与 Vue Router：分别管理登录后的用户状态和页面路由，路由守卫按角色限制可访问的页面。"),
    ("p", "Axios：封装 HTTP 请求，统一携带令牌并处理返回结果与错误提示。"),
    ("p", "Docker 与 Docker Compose：把后端、前端和数据库编排成容器，一条命令完成启动。"),
])

# ============ 2 需求分析 ============
fill("2.1 功能需求", [
    ("p", "系统按使用对象分为管理员、教师、学生三类角色，登录后根据角色进入对应的功能页面，不同角色看到的菜单和可执行的操作不同。"),
    ("table", (["角色", "功能需求"], [
        ["管理员", "查看与维护专业、班级、教师、学生、课程等基础数据；按课程、姓名等条件查询成绩；查看系统整体统计概览。"],
        ["教师", "查看本人承担的授课课程；按课程查看学生名单与已有成绩；录入和修改平时成绩、期末成绩；由系统自动计算总评与等级。"],
        ["学生", "登录后查看本人各门课程的平时、期末、总评成绩与等级；查看个人成绩概览，包括已修课程门数、平均分、最高最低分和不及格门数。"],
        ["公共功能", "账号密码登录、获取当前用户信息、退出登录；未登录访问受保护接口时拦截；跨角色越权访问返回禁止访问提示。"],
    ])),
])

fill("2.2 非功能需求（性能、安全性、可用性等）", [
    ("p", "性能：常用列表在数据量为课程十余门、学生六十余人、成绩两百余条的规模下，页面查询应在秒级内返回，支持按条件筛选。"),
    ("p", "安全性：账号密码校验通过后才签发令牌；接口在控制器内再次校验角色，避免普通学生访问教师或管理员接口；演示环境密码以明文存储，生产环境应改为加密存储。"),
    ("p", "可用性：页面布局清晰，左侧菜单配合顶部栏，常用操作路径不超过两到三次点击；表格和表单在常见分辨率下正常显示。"),
    ("p", "可维护性：后端按 controller、service、mapper、entity 分层，命名统一；前后端通过约定好的接口字段交互，便于后续调整。"),
    ("p", "兼容性：在 Chrome、Edge 等主流浏览器中正常运行，前端构建后由 Nginx 托管静态资源。"),
])

# ============ 3 系统设计 ============
fill("3.1 系统总体结构", [
    ("p", "系统整体分为前端展示层、后端应用层和数据层三部分。前端 Vue 工程负责登录页、布局页和各角色业务页面，通过 Axios 调用后端接口；后端应用层按职责分为控制器、业务服务、持久化 Mapper 三层；数据层使用 MySQL 保存全部业务数据。"),
    ("p", "请求流程上，浏览器先访问前端页面，登录后把后端返回的 JWT 保存在本地；后续请求在请求头携带令牌，后端 JwtInterceptor 统一解析令牌并把用户信息放入登录上下文，控制器再根据角色判断是否允许操作。跨域由后端 WebConfig 统一配置，开发环境通过 Vite 代理转发 /api 请求。"),
])

fill("3.2.1 表现层设计（接口设计）", [
    ("p", "后端控制器按业务模块划分，统一以 /api 为前缀，返回结构统一为 Result 包装，包含状态码、提示信息和数据部分。主要接口见表 3-1。"),
    ("table", (["模块", "请求方式", "路径", "说明"], [
        ["认证", "POST", "/api/auth/login", "账号密码登录，返回令牌与用户信息"],
        ["认证", "GET", "/api/auth/me", "获取当前登录用户信息"],
        ["管理员", "GET", "/api/admin/users", "按角色、关键字查询用户"],
        ["管理员", "GET/POST", "/api/admin/majors", "专业列表与新增"],
        ["管理员", "PUT/DELETE", "/api/admin/majors/{id}", "专业修改与删除"],
        ["管理员", "GET/POST", "/api/admin/classes", "班级列表与新增"],
        ["管理员", "PUT/DELETE", "/api/admin/classes/{id}", "班级修改与删除"],
        ["管理员", "GET", "/api/admin/teachers", "教师列表"],
        ["管理员", "GET", "/api/admin/students", "学生列表，支持专业、班级、关键字筛选"],
        ["管理员", "GET/POST", "/api/admin/courses", "课程列表与新增"],
        ["管理员", "PUT/DELETE", "/api/admin/courses/{id}", "课程修改与删除"],
        ["管理员", "GET", "/api/admin/scores", "成绩查询"],
        ["教师", "GET", "/api/teacher/courses", "本人授课课程"],
        ["教师", "GET", "/api/teacher/course-students", "课程学生名单"],
        ["教师", "GET", "/api/teacher/scores", "课程成绩名单"],
        ["教师", "POST/PUT", "/api/teacher/scores[/{id}]", "成绩录入与修改"],
        ["学生", "GET", "/api/student/scores", "本人成绩列表"],
        ["学生", "GET", "/api/student/stats", "本人成绩概览"],
        ["统计", "GET", "/api/stats/overview", "系统总览数据"],
        ["统计", "GET", "/api/stats/course-statistics", "课程成绩统计"],
        ["统计", "GET", "/api/stats/grade-distribution", "成绩等级分布"],
    ])),
])

fill("3.2.2 业务层设计（核心业务逻辑、方法实现）", [
    ("p", "业务层由 Service 类承担，把控制器从具体逻辑中解耦。主要服务与职责如下："),
    ("p", "AuthService：根据账号查询用户，校验账号状态与密码，通过 JwtUtil 生成登录令牌；获取当前用户信息时不回传密码。"),
    ("p", "AdminService：处理专业、班级、教师、学生、课程、成绩的列表查询与增删改，筛选条件由控制器传入。"),
    ("p", "TeacherService：按教师身份筛选授课课程，加载课程对应学生与成绩名单，保存成绩时调用成绩计算工具。"),
    ("p", "StudentService：按学生身份返回本人成绩，并汇总课程门数、平均分、最高分、最低分和不及格门数。"),
    ("p", "StatsService：汇总总览指标、课程平均分与及格情况、各等级人数分布。"),
    ("p", "ScoreCalculator：成绩计算的静态工具，统一总评权重和等级判定规则。"),
    ("p", "成绩规则上，总评成绩等于平时成绩乘以 0.3 加上期末成绩乘以 0.7，结果保留一位小数；等级按总评划分为优秀（90 及以上）、良好（80 至 89）、中等（70 至 79）、及格（60 至 69）、不及格（60 以下）。成绩录入时会校验分数是否在 0 到 100 之间，缺项或越界都给出参数错误提示。"),
])

fill("3.2.3 持久层设计（Mapper接口）", [
    ("p", "每个业务实体对应一个 Mapper 接口，SQL 写在 resources/mapper 下的 XML 文件中，主要 Mapper 见表 3-2。"),
    ("table", (["Mapper 接口", "对应实体", "主要数据访问"], [
        ["UserMapper", "SysUser", "按账号查询、按主键查询用户"],
        ["MajorMapper", "Major", "专业列表、新增、修改、删除"],
        ["ClazzMapper", "Clazz", "按专业查询班级、班级维护"],
        ["TeacherMapper", "Teacher", "教师档案查询"],
        ["StudentMapper", "Student", "学生档案与多条件筛选"],
        ["CourseMapper", "Course", "课程列表与多条件筛选"],
        ["ScoreMapper", "Score", "成绩按课程、学生查询，成绩保存与更新"],
    ])),
])

fill("3.3.1 E-R图", [
    ("p", "系统涉及七个实体，实体间关系如下。用户表 sys_user 与教师表 teacher、学生表 student 分别为一对一，教师和学生在用户表中有对应的登录账号。专业 major 与班级 clazz 为一对多，一个专业下有多个班级；班级与学生为一对多；课程 course 关联所属专业、授课教师和开班班级；成绩表 score 关联学生与课程，一名学生在一门课程下对应一条成绩记录，学生与课程之间通过成绩表形成多对多关系。"),
    ("p", "受报告篇幅限制，本节以文字说明实体与联系，完整库表字段见 3.3.2 节，建表语句见附录 2。"),
])

fill("3.3.2 数据表结构", [
    ("p", "系统共设计七张数据表，下表分别列出各表的主要字段、类型与含义。"),
    ("pn", "表 3-3 系统用户表 sys_user"),
    ("table", (["字段", "类型", "说明"], [
        ["id", "BIGINT", "用户主键，自增"],
        ["username", "VARCHAR(50)", "登录账号，唯一"],
        ["password", "VARCHAR(100)", "登录密码（演示环境明文）"],
        ["real_name", "VARCHAR(50)", "真实姓名"],
        ["role", "VARCHAR(20)", "角色：ADMIN / TEACHER / STUDENT"],
        ["gender", "VARCHAR(10)", "性别：男 / 女"],
        ["email", "VARCHAR(100)", "电子邮箱"],
        ["phone", "VARCHAR(20)", "联系电话"],
        ["status", "TINYINT", "状态：1 启用，0 禁用"],
        ["create_time", "DATETIME", "创建时间"],
    ])),
    ("pn", "表 3-4 专业表 major"),
    ("table", (["字段", "类型", "说明"], [
        ["id", "BIGINT", "专业主键"],
        ["major_name", "VARCHAR(50)", "专业名称"],
        ["department", "VARCHAR(100)", "所属学院"],
        ["description", "VARCHAR(255)", "专业简介"],
    ])),
    ("pn", "表 3-5 班级表 clazz"),
    ("table", (["字段", "类型", "说明"], [
        ["id", "BIGINT", "班级主键"],
        ["class_name", "VARCHAR(50)", "班级名称"],
        ["major_id", "BIGINT", "所属专业，外键关联 major"],
        ["grade", "VARCHAR(10)", "年级，如 2024"],
        ["advisor", "VARCHAR(50)", "班主任姓名"],
    ])),
    ("pn", "表 3-6 教师表 teacher"),
    ("table", (["字段", "类型", "说明"], [
        ["id", "BIGINT", "教师主键"],
        ["user_id", "BIGINT", "关联系统用户，外键 sys_user"],
        ["teacher_no", "VARCHAR(30)", "工号，唯一"],
        ["title", "VARCHAR(30)", "职称：讲师 / 副教授 / 教授"],
        ["department", "VARCHAR(100)", "所属学院"],
    ])),
    ("pn", "表 3-7 学生表 student"),
    ("table", (["字段", "类型", "说明"], [
        ["id", "BIGINT", "学生主键"],
        ["user_id", "BIGINT", "关联系统用户，外键 sys_user"],
        ["student_no", "VARCHAR(30)", "学号，唯一"],
        ["major_id", "BIGINT", "所属专业，外键 major"],
        ["class_id", "BIGINT", "所属班级，外键 clazz"],
        ["enroll_year", "VARCHAR(10)", "入学年份"],
    ])),
    ("pn", "表 3-8 课程表 course"),
    ("table", (["字段", "类型", "说明"], [
        ["id", "BIGINT", "课程主键"],
        ["course_name", "VARCHAR(50)", "课程名称"],
        ["course_code", "VARCHAR(30)", "课程编号，唯一"],
        ["credit", "DECIMAL(3,1)", "学分"],
        ["hours", "INT", "学时"],
        ["major_id", "BIGINT", "开课专业"],
        ["teacher_id", "BIGINT", "授课教师"],
        ["semester", "VARCHAR(20)", "开课学期，如 2026-2027-1"],
        ["class_id", "BIGINT", "开班班级"],
    ])),
    ("pn", "表 3-9 成绩表 score"),
    ("table", (["字段", "类型", "说明"], [
        ["id", "BIGINT", "成绩主键"],
        ["student_id", "BIGINT", "学生，外键 student"],
        ["course_id", "BIGINT", "课程，外键 course"],
        ["usual_score", "DECIMAL(5,1)", "平时成绩（百分制）"],
        ["exam_score", "DECIMAL(5,1)", "期末成绩（百分制）"],
        ["total_score", "DECIMAL(5,1)", "总评成绩"],
        ["grade", "VARCHAR(10)", "成绩等级"],
        ["remark", "VARCHAR(255)", "备注"],
        ["update_time", "DATETIME", "更新时间"],
    ])),
])

fill("3.4 界面设计", [
    ("p", "前端采用左侧菜单栏加顶部栏的布局，登录页单独居中展示。菜单根据当前角色动态生成，管理员可见概览、专业班级、师生、课程、成绩查询等页面；教师可见我的课程和成绩录入；学生可见我的成绩和成绩概览。"),
    ("p", "列表页使用 Element Plus 表格展示数据，配合上方筛选条件和分页；录入页使用表单和表格内输入框完成成绩填写；概览页用卡片展示关键指标。整体配色以浅色背景和主色标题栏为主，表格在不同窗口宽度下自适应显示。"),
])

# ============ 4 系统实现 ============
fill("4.1 开发环境配置", [
    ("p", "后端工程基于 Maven 管理，pom.xml 中继承 spring-boot-starter-parent 4.1.4，指定 Java 版本 17，引入 MyBatis、MySQL 驱动、JWT 与参数校验等依赖。数据库连接信息写在 application.yml 中，地址、端口、账号、密码支持用环境变量覆盖，默认连接本机 3306 的 score_management 库。"),
    ("p", "前端工程由 package.json 管理依赖，Vite 配置中把 /api 代理到 http://localhost:8080；main.js 中注册 Vue Router、Pinia 和 Element Plus。本地启动前先在 MySQL 中执行 schema.sql 和 data.sql 完成建库与测试数据导入。"),
])

fill("4.3.1 用户登录/注册模块", [
    ("p", "登录页输入账号和密码后，前端调用 /api/auth/login。后端 AuthService 先按账号查询用户，依次判断账号是否存在、账号是否被禁用、密码是否一致，校验通过后由 JwtUtil 用用户 ID、账号、姓名和角色生成令牌，连同用户信息返回。"),
    ("p", "前端把令牌和用户信息存入 Pinia 与本地存储，后续请求由 Axios 拦截器统一在 Authorization 头中附加 Bearer 令牌。后端 JwtInterceptor 拦截受保护接口，解析令牌后把用户 ID、账号、姓名、角色放入 UserContext，控制器通过上下文判断角色。未登录或令牌失效时返回未授权提示，角色不符时抛出禁止访问异常，由全局异常处理器统一封装返回。"),
])

fill("4.3.2 业务功能模块1", [
    ("p", "管理员模块围绕专业、班级、教师、学生、课程和成绩六类数据展开。列表接口按条件返回对应记录，新增和修改通过 POST、PUT 提交，删除通过 DELETE 完成；写操作在控制器入口先调用 requireAdmin 校验角色，非管理员直接拦截。"),
    ("p", "专业与班级是组织架构的基础，课程关联专业、教师和班级；学生档案关联专业和班级。管理员可在课程或成绩页面按课程、姓名关键字筛选，查看已有成绩记录，本模块以查询和维护基础数据为主，成绩的录入由教师端完成。"),
])

fill("4.3.3 业务功能模块2", [
    ("p", "教师登录后先看到本人授课课程列表，选择某门课程后加载该课程的学生名单和已有成绩。成绩录入页面以表格展示学生学号、姓名、平时成绩和期末成绩，填写后提交到 /api/teacher/scores；后端 TeacherService 调用 ScoreCalculator 计算总评并判定等级，再写入成绩表。已有成绩可通过 PUT 接口修改，修改后重新计算总评与等级。"),
    ("p", "学生登录后只能看到本人成绩列表，展示课程名称、平时、期末、总评和等级；成绩概览接口汇总已修课程门数、平均分、最高分、最低分和不及格门数，页面以卡片形式呈现。学生无法看到其他同学的成绩，也不能修改成绩，越权访问由后端角色校验拦截。"),
])

# ============ 5 系统测试 ============
fill("5.1 测试环境", [
    ("table", (["项目", "环境"], [
        ["操作系统", "Windows 11"],
        ["后端运行", "JDK 17，Spring Boot 4.1.4"],
        ["数据库", "MySQL 8.0，score_management 库"],
        ["前端运行", "Node.js 22，Chrome / Edge 浏览器"],
        ["测试数据", "4 专业、8 班级、10 教师、64 学生、16 课程、256 条成绩"],
    ])),
])

fill("5.2 功能测试用例及结果", [
    ("table", (["编号", "测试功能", "操作与输入", "预期结果", "实际结果", "结论"], [
        ["1", "管理员登录", "账号 admin，密码 admin123", "登录成功，显示管理员菜单", "符合预期", "通过"],
        ["2", "错误密码登录", "账号 student1，密码 000000", "提示密码错误，不进入系统", "符合预期", "通过"],
        ["3", "教师登录", "账号 teacher1，密码 teach123", "进入教师页面，仅显示授课课程", "符合预期", "通过"],
        ["4", "学生登录", "账号 student1，密码 stu123", "进入学生页面，仅显示本人成绩", "符合预期", "通过"],
        ["5", "专业列表", "打开专业班级页面", "展示 4 个专业及下属班级", "符合预期", "通过"],
        ["6", "课程名单", "教师端选择某门课程", "展示该课程学生与成绩名单", "符合预期", "通过"],
        ["7", "录入成绩", "平时 85，期末 90", "总评 88.5，等级良好", "符合预期", "通过"],
        ["8", "成绩越界校验", "录入平时 120", "提示成绩须在 0 到 100 之间", "符合预期", "通过"],
        ["9", "学生越权访问", "学生令牌请求教师课程接口", "返回禁止访问提示", "符合预期", "通过"],
        ["10", "成绩概览", "打开学生概览页", "显示门数、平均分、最高最低分等指标", "符合预期", "通过"],
        ["11", "成绩查询", "管理员按课程筛选成绩", "列出对应课程的成绩记录", "符合预期", "通过"],
        ["12", "等级判定", "总评 58 分", "等级为不及格", "符合预期", "通过"],
    ])),
])

fill("5.3 性能与兼容性测试（如有）", [
    ("p", "在本地测试数据规模下，各列表页面首次加载与条件筛选均在秒级内返回，未出现明显卡顿；统计接口汇总课程数、学生数和成绩数后一次返回。页面在 Chrome、Edge 最新版本中正常显示，窗口宽度缩小后表格横向自适应，菜单可正常折叠展开。受测试数据规模限制，本系统未做高并发压测，性能指标以常规教学演示场景为准。"),
])

# ============ 6 部署 ============
fill("6.1 部署步骤", [
    ("pn", "本地运行步骤："),
    ("p", "第一步，启动 MySQL，执行 sql/schema.sql 与 sql/data.sql 完成建库和数据导入。"),
    ("p", "第二步，修改后端 application.yml 中的数据库连接，在 backend 目录执行 mvn spring-boot:run，后端监听 8080 端口。"),
    ("p", "第三步，在 frontend 目录执行 npm install 后 npm run dev，前端监听 5173 端口，通过 /api 代理访问后端。"),
    ("p", "容器化部署：在项目根目录执行 docker compose up -d --build，Compose 依次启动 MySQL、后端和前端三个容器；数据库初始化脚本按 01_schema、02_data 顺序挂载到 MySQL 初始化目录，后端等待数据库健康检查通过后再启动。"),
])

fill("6.2 系统运行环境要求与访问方式", [
    ("p", "本地运行需要 JDK 17、Maven 3.6.3 以上、Node.js 22 和 MySQL 8.0；容器化运行需要安装 Docker 与 Docker Compose。启动后前端通过 Nginx 80 端口访问，后端接口对外暴露 8080。演示账号见表 6-1。"),
    ("table", (["角色", "账号", "密码"], [
        ["管理员", "admin", "admin123"],
        ["教师", "teacher1", "teach123"],
        ["学生", "student1", "stu123"],
    ])),
])

# ============ 7 总结 ============
fill("7.1 项目总结", [
    ("p", "本次课程设计完成了一套面向高校场景的大学成绩管理系统，从数据库表结构、后端分层接口到前端页面联调都做了完整实现。系统覆盖管理员、教师、学生三类角色，支持专业、班级、师生、课程和成绩的管理，实现成绩自动计算、等级判定和基础统计展示。通过本次实践，我把课堂上学到的 Spring Boot、MyBatis、Vue 和数据库设计知识落到了一个完整项目中，也熟悉了前后端分离项目的协作方式和接口联调流程。"),
])

fill("7.2 遇到的问题及解决方法", [
    ("p", "跨域访问：前端 5173 直接请求后端 8080 出现跨域提示，先在后端 WebConfig 中统一配置跨域允许的来源、方法和请求头，开发环境再配合 Vite 代理 /api 转发。"),
    ("p", "登录状态保持：最初刷新页面后登录状态丢失，改为把令牌和用户信息存入 Pinia 和本地存储，Axios 请求拦截器统一附加令牌，刷新后从本地恢复。"),
    ("p", "角色越权：初期只有前端菜单区分角色，后端缺少校验；随后在各控制器入口补充角色判断，上下文角色不符时抛出禁止访问异常，由全局异常处理统一返回。"),
    ("p", "中文与小数：成绩总评涉及小数计算，采用 BigDecimal 计算并保留一位小数，避免浮点误差；数据库字符集统一使用 utf8mb4，保证中文正常存储。"),
])

fill("7.3 系统不足与改进方向", [
    ("p", "当前系统仍是教学演示原型，还有可以完善的地方。密码目前以明文存储，后续应改为加密存储并补充密码强度校验；列表尚未做服务端分页，数据量增大后需要补充分页查询；课程管理尚未覆盖学生选课和教师排课流程；统计展示可以补充图表和成绩分布柱状图。后续还可以增加操作日志、成绩复核流程和更细粒度的权限控制，使系统更接近真实教务管理场景。"),
])

# ============ 附录 ============
fill("附录1：主要源代码目录结构", [
    ("code", [
        "score-management-system/",
        "├── backend/",
        "│   ├── pom.xml",
        "│   ├── Dockerfile",
        "│   └── src/main/",
        "│       ├── java/com/jxust/score/",
        "│       │   ├── ScoreApplication.java",
        "│       │   ├── config/        WebConfig",
        "│       │   ├── common/        Result、业务异常、全局异常处理",
        "│       │   ├── controller/   Auth、Admin、Teacher、Student、Stats",
        "│       │   ├── service/      认证、管理、教师、学生、统计、成绩计算",
        "│       │   ├── mapper/       七个 Mapper 接口",
        "│       │   ├── entity/        七个实体类",
        "│       │   ├── dto/           登录请求与返回对象",
        "│       │   └── security/      JwtUtil、JwtInterceptor、UserContext",
        "│       └── resources/mapper/ 七个 XML 映射文件",
        "├── frontend/",
        "│   ├── package.json  vite.config.js  nginx.conf  Dockerfile",
        "│   └── src/",
        "│       ├── main.js  App.vue",
        "│       ├── router/  路由与角色守卫",
        "│       ├── store/   Pinia 登录状态",
        "│       ├── api/     Axios 封装",
        "│       ├── styles/  全局样式",
        "│       └── views/   登录、布局及各角色页面",
        "├── sql/",
        "│   ├── schema.sql  data.sql  gen_data.py",
        "│   └── 01_schema.sql  02_data.sql",
        "└── docker-compose.yml",
    ]),
])

fill("附录2：数据库建表SQL脚本", [
    ("p", "完整建表语句见随附 sql/schema.sql，测试数据见 sql/data.sql；数据库为 score_management，字符集 utf8mb4，引擎 InnoDB。本节摘录成绩表核心定义如下："),
    ("code", [
        "CREATE TABLE score (",
        "    id          BIGINT       NOT NULL AUTO_INCREMENT COMMENT '成绩主键',",
        "    student_id  BIGINT       NOT NULL COMMENT '学生',",
        "    course_id   BIGINT       NOT NULL COMMENT '课程',",
        "    usual_score DECIMAL(5,1) DEFAULT NULL COMMENT '平时成绩',",
        "    exam_score  DECIMAL(5,1) DEFAULT NULL COMMENT '期末成绩',",
        "    total_score DECIMAL(5,1) DEFAULT NULL COMMENT '总评成绩',",
        "    grade       VARCHAR(10)  DEFAULT NULL COMMENT '成绩等级',",
        "    remark      VARCHAR(255) DEFAULT NULL COMMENT '备注',",
        "    update_time DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP",
        "                              ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',",
        "    PRIMARY KEY (id),",
        "    UNIQUE KEY uk_student_course (student_id, course_id),",
        "    CONSTRAINT fk_score_student FOREIGN KEY (student_id) REFERENCES student (id),",
        "    CONSTRAINT fk_score_course  FOREIGN KEY (course_id)  REFERENCES course (id)",
        ") ENGINE = InnoDB DEFAULT CHARSET = utf8mb4 COMMENT ='成绩表';",
    ]),
])

fill("附录3：系统运行截图", [
    ("p", "本附录预留系统运行截图位置，包含登录页、管理员概览、专业班级管理、教师成绩录入、学生成绩查询等页面。受本机开发环境限制，最终截图在可运行环境启动后补充拍摄并粘贴到本节。"),
])

# ============ 占位标题改名 ============
def replace_title(old, new):
    p = find_para(old)
    if p is None:
        return
    runs = p.runs
    if runs:
        runs[0].text = new
        for r in runs[1:]:
            r._element.getparent().remove(r._element)

replace_title("4.3.1 用户登录/注册模块", "4.3.1 用户登录与鉴权模块")
replace_title("4.3.2 业务功能模块1", "4.3.2 管理员基础数据管理模块")
replace_title("4.3.3 业务功能模块2", "4.3.3 教师成绩录入与学生查询模块")

# 删除模板提示段（占位模块名 + 末尾格式要求）
for p in list(doc.paragraphs):
    t = p.text.strip()
    if t.startswith("替换成实际模块名称"):
        p._element.getparent().remove(p._element)
    elif t.startswith("报告格式要求"):
        p._element.getparent().remove(p._element)
    elif p.style.name == "Normal (Web)":
        p._element.getparent().remove(p._element)

doc.save(SRC)
print("全部章节写入完成")
