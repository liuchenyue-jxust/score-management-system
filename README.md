# 大学成绩管理系统

基于 **Spring Boot 4 + Vue 3** 的前后端分离成绩管理系统，面向高校教学场景，支持管理员、教师、学生三类角色，覆盖专业、班级、课程、学生、教师与成绩的全流程管理。

## 一、技术栈

| 层级 | 技术选型 |
| --- | --- |
| 后端 | Spring Boot 4.1、Spring MVC、MyBatis、MySQL 8.0、JWT 鉴权、Validation |
| 前端 | Vue 3、Vite 6、Pinia、Vue Router、Axios、Element Plus |
| 部署 | Docker、Docker Compose、Nginx、Maven、JDK 17、Node 22 |

## 二、目录结构

```
score-management-system/
├── backend/                  # Spring Boot 后端
│   ├── src/main/java/com/jxust/score/
│   │   ├── config/          # Web 跨域与拦截器配置
│   │   ├── common/          # 统一返回、业务异常、全局异常处理
│   │   ├── controller/      # 控制器（Auth/Admin/Teacher/Student/Stats）
│   │   ├── service/          # 业务层与成绩计算工具
│   │   ├── mapper/           # MyBatis Mapper 接口
│   │   ├── entity/           # 实体类
│   │   ├── dto/              # 数据传输对象
│   │   └── security/         # JWT 工具、登录上下文、拦截器
│   ├── src/main/resources/mapper/   # MyBatis XML 映射
│   └── Dockerfile
├── frontend/                 # Vue 3 前端
│   ├── src/views/            # 登录、布局及各角色页面
│   ├── src/router/           # 路由与角色守卫
│   ├── src/store/            # Pinia 登录状态
│   ├── src/api/              # Axios 封装
│   ├── nginx.conf
│   └── Dockerfile
├── sql/
│   ├── schema.sql           # 建表脚本
│   ├── data.sql             # 测试数据脚本
│   ├── 01_schema.sql / 02_data.sql   # Docker 初始化顺序副本
│   └── gen_data.py           # 测试数据生成脚本
└── docker-compose.yml
```

## 三、环境要求

- JDK 17、Maven 3.6.3+
- Node.js 22、npm 10+
- MySQL 8.0（本地运行时）
- Docker 与 Docker Compose（容器化运行时）

## 四、本地运行

### 1. 初始化数据库

```sql
-- 在 MySQL 中依次执行
source sql/schema.sql;
source sql/data.sql;
```

### 2. 启动后端

```bash
cd backend
# 修改 src/main/resources/application.yml 中的数据库连接信息
mvn spring-boot:run
```

后端默认端口：`http://localhost:8080`

### 3. 启动前端

```bash
cd frontend
npm install
npm run dev
```

前端默认端口：`http://localhost:5173`，开发环境已配置 `/api` 代理到后端 8080。

## 五、Docker 一键部署

```bash
docker compose up -d --build
```

启动后访问：

| 服务 | 地址 | 说明 |
| --- | --- | --- |
| 前端（Nginx） | http://localhost | 80 端口，页面入口 |
| 后端接口 | http://localhost:8080 | 容器 score-backend |
| MySQL | localhost:3307 | 宿主机映射 3307，避免与本机 MySQL 的 3306 冲突 |

> 首次构建会拉取 MySQL、Maven、JDK、Node、Nginx 基础镜像并编译前后端，约需 5–15 分钟。国内网络建议在 `~/.docker/daemon.json` 中配置 `registry-mirrors`。
>
> 数据库初始化脚本按 `sql/01_schema.sql`、`sql/02_data.sql` 顺序自动执行，容器首次启动即带 410 名学生与 1696 条成绩。
>
> 常用命令：`docker compose ps`（查看状态）、`docker compose logs -f backend`（看后端日志）、`docker compose down`（停止）、`docker compose down -v`（连数据卷一起清空）。

## 六、演示账号

| 角色 | 账号 | 密码 | 说明 |
| --- | --- | --- | --- |
| 管理员 | admin | admin123 | 专业、班级、教师、学生、课程与成绩查询 |
| 教师 | teacher1 | teach123 | 我的课程、成绩录入与修改 |
| 学生 | student1 | stu123 | 本人成绩查询与成绩概览 |

> 测试数据隶属工业软件学院，包含 7 个专业、7 个班级、10 名教师、410 名学生、18 门课程、1696 条成绩记录。

## 七、主要业务规则

- 总评成绩 = 平时成绩 × 0.3 + 期末成绩 × 0.7，保留一位小数。
- 等级划分：优秀 ≥90，良好 80–89，中等 70–79，及格 60–69，不及格 <60。
- 登录后后端签发 JWT，后续请求在请求头携带 `Authorization: Bearer <token>`。
- 各角色接口在后端控制器内做角色校验，越权访问返回 403。
- 教师接口额外校验课程归属，只能操作本人任教课程的成绩。

## 八、响应式与交互设计

| 视口宽度 | 布局表现 |
| --- | --- |
| ≥ 1024px | 侧边导航常驻 220px，可折叠为 64px 图标模式；统计卡片四列 |
| 768–1024px | 侧边导航自动收起，点击顶部按钮以抽屉浮层展开并带遮罩；卡片两列，表格横向滚动 |
| < 768px | 卡片单列堆叠、字号与内边距压缩；登录页卡片宽度随视口自适应；对话框宽度收窄到 94vw |
| < 480px | 统计卡片改为纵向排列，按钮与表单控件撑满整行 |

所有断点均实测无横向溢出与元素遮挡，桌面浏览器、平板与手机端可直接使用。
