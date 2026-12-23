# new_lost_found

基于 Vue 3、React 18、Node.js、Express 和 MySQL 8 开发的失物招领平台。

## 在线访问

- 前端在线地址：<https://web-new-lost-found-jelly-self-dev-d8g784xsj02eeb195.webapps.tcloudbase.com>
- 后端 API 地址：<https://web-new-lost-found.onrender.com/api>
- 后端健康检查：<https://web-new-lost-found.onrender.com/api/health>

## 技术栈

- 主前端：Vue 3、Vite、TypeScript、Pinia、Vue Router、Element Plus、axios
- 跨框架微组件：React 18、TypeScript、ECharts、veaury
- 后端：Node.js、Express、TypeScript、mysql2、jsonwebtoken、bcrypt、cors、multer
- 数据库：MySQL 8，数据库名 `new_lost_found`
- 测试：Vitest、@vue/test-utils、@testing-library/react、@vitest/coverage-v8
- 部署：前端腾讯云 CloudBase，后端 Render，数据库腾讯云 MySQL

## 项目目录

- `client/`：Vue 3 前端项目
- `server/`：Node.js + Express 后端项目
- `database/`：数据库结构与演示数据
- `docs/`：课程设计文档、测试报告和相关资料

## 本地启动

### 1. 安装依赖

在项目根目录分别安装前后端依赖：

```powershell
cd client
npm install

cd ../server
npm install
```

### 2. 配置后端环境变量

在 `server/` 目录创建 `.env`，并填写本地数据库信息：

```.env中已配置
```

`.env` 已被 `.gitignore` 忽略，不要提交到 Git。

### 3. 初始化数据库

```powershell
mysql -u root -p < database/schema.sql
mysql -u root -p < database/seed.sql
```

### 4. 启动后端

```powershell
cd server
npm run dev
```

后端默认地址：

```text
https://web-new-lost-found.onrender.com
```

健康检查：

```text
https://web-new-lost-found.onrender.com/api/health
```

### 5. 启动前端

新开一个终端：

```powershell
cd client
npm run dev
```

前端默认地址：

```text
https://web-new-lost-found-jelly-self-dev-d8g784xsj02eeb195.webapps.tcloudbase.com
```

## 测试命令

### 前端类型检查

```powershell
cd client
npm test
```

### 前端覆盖率测试

```powershell
cd client
npm run test:coverage
```

覆盖率报告生成在：

```text
client/coverage/index.html
```

### 后端类型检查

```powershell
cd server
npm test
```

### 生产构建

```powershell
cd client
npm run build

cd ../server
npm run build
```

## 主要功能

- 用户注册、登录和 JWT 身份认证
- 发布丢失或拾到物品
- 图片上传与物品详情展示
- 关键词、分类、状态筛选和分页
- 认领申请、发布者审核和个人中心
- 分类统计、近七天趋势和疑似匹配
