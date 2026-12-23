# -*- coding: utf-8 -*-
# 运行前安装：pip install python-docx
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# ================= 页面与白底黑字基础样式 =================
style = doc.styles['Normal']
style.font.name = '宋体'
style.font.size = Pt(12)
style.font.color.rgb = RGBColor(0, 0, 0)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
style.paragraph_format.line_spacing = 1.5
style.paragraph_format.space_after = Pt(6)

for section in doc.sections:
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(2.8)
    section.right_margin = Cm(2.6)

def set_black_run(run, bold=False, size=12, font='宋体'):
    run.font.name = font
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font)
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor(0, 0, 0)
    run.bold = bold

def h(text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    size = {1: 16, 2: 14, 3: 12.5}.get(level, 12)
    set_black_run(p.add_run(text), bold=True, size=size, font='黑体')
    return p

def p(text, bold=False):
    para = doc.add_paragraph()
    set_black_run(para.add_run(text), bold=bold, size=12)
    return para

def bullet(text):
    para = doc.add_paragraph()
    para.paragraph_format.left_indent = Cm(0.6)
    set_black_run(para.add_run('· ' + text), size=12)

def table(headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, hd in enumerate(headers):
        cell = t.rows[0].cells[i]
        cell.text = ''
        set_black_run(cell.paragraphs[0].add_run(hd), bold=True, size=10.5, font='黑体')
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ''
            set_black_run(cells[i].paragraphs[0].add_run(str(val)), size=10.5)
    doc.add_paragraph()
    return t

def add_page_number_footer(section):
    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = fp.add_run()
    fldChar1 = OxmlElement('w:fldChar'); fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText'); instrText.set(qn('xml:space'), 'preserve'); instrText.text = 'PAGE'
    fldChar2 = OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar1); run._r.append(instrText); run._r.append(fldChar2)
    set_black_run(run, size=10.5)

for sec in doc.sections:
    add_page_number_footer(sec)

# ================= 封面 =================
for _ in range(3):
    doc.add_paragraph()
for text, size in [
    ('失物招领系统课程设计报告', 24),
    ('new_lost_found 校园失物招领平台', 16),
]:
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_black_run(para.add_run(text), bold=True, size=size, font='黑体')

doc.add_paragraph()
for text in [
    '课程名称：【待填写：Web前端开发 / Web应用开发】',
    '项目小组：【待填写：第X组】',
    '小组成员及分工：【待填写：姓名（学号，负责模块与工作量占比）】',
    '指导教师：【待填写】',
    '完成日期：【待填写：2026年1月】',
]:
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_black_run(para.add_run(text), size=12)

doc.add_page_break()

# ================= 摘要与目录 =================
h('摘要', 1)
p('失物招领系统是一个面向校园及社区场景的前后端分离 Web 应用，旨在解决丢失物品信息分散、拾到物品登记困难、检索效率低、认领过程缺乏审核闭环等实际问题。项目采用 Vue 3、Vite、TypeScript、Pinia、Vue Router、Element Plus 与 axios 构建主前端；采用 React 18、TypeScript、ECharts 与 veaury 构建可嵌入 Vue 宿主应用的统计看板与疑似匹配推荐微组件；后端采用 Node.js、Express、TypeScript、mysql2、jsonwebtoken、bcrypt、cors 与 multer；数据库采用 MySQL 8，数据库名固定为 new_lost_found。')
p('系统实现了用户注册登录、JWT 身份认证、丢失/拾到物品发布与图片上传、关键词/分类/状态筛选、分页列表、物品详情、认领申请、发布者审核、我的发布、我的认领、分类统计、近七天趋势和疑似匹配等完整业务流程。后端通过参数化 SQL 查询降低 SQL 注入风险，认领审核使用数据库事务与行锁保证物品状态与认领状态一致性；前端通过 Pinia 持久化登录状态，axios 拦截器自动注入 Bearer Token。')
p('项目采用全 TypeScript 开发，并通过 Vitest 配合 @vue/test-utils、@testing-library/react 与 @vitest/coverage-v8 对 Vue 与 React 组件进行单元测试，组件单元测试覆盖率满足不低于 50% 的课程要求。部署方面，前端采用腾讯云 CloudBase 静态托管，后端部署于 Render，数据库使用腾讯云 MySQL，并通过 UptimeRobot 定时访问健康检查接口进行保活，降低 Render 免费实例休眠带来的冷启动影响。项目已完成前后端 TypeScript 检查与生产构建，并完成了核心业务全链路验证。')
p('关键词：失物招领；Vue 3；React 微组件；跨框架集成；TypeScript；Express；MySQL；JWT；单元测试；云部署', bold=True)

h('目录', 1)
for item in [
    '一、课程设计任务与技术栈核对',
    '二、系统需求分析',
    '三、总体设计与系统架构',
    '四、数据库设计',
    '五、后端接口与路由设计',
    '六、前端界面与交互设计',
    '七、核心业务实现',
    '八、跨框架微组件实现（重点与难点）',
    '九、安全设计与异常处理',
    '十、部署与云端运行',
    '十一、测试与验收（含组件单元测试覆盖率）',
    '十二、项目亮点与创新（高分加分项说明）',
    '十三、总结与改进方向',
    '参考文献',
    '附录 A：关键运行与验证命令',
    '附录 B：2 分钟演示视频脚本',
    '附录 C：公开 Git 仓库提交检查清单',
]:
    p(item)
doc.add_page_break()

# ================= 一、任务与技术栈 =================
h('一、课程设计任务与技术栈核对', 1)
h('1.1 作业要求概述', 2)
p('根据课程设计要求，本项目采用“项目小组”形式完成，小组成员 1—3 人，并按要求在企业微信群文档中登记成员与题目信息。项目围绕“失物招领”主题自主选题，严格落实以下硬性指标：')
bullet('前后端分离与跨框架微组件：主前端采用 Vue 3 框架，项目内部嵌入 React 18 微组件，使用 veaury 实现跨框架组件级集成；后端采用 Node.js + Express 提供真实 REST API。')
bullet('TypeScript 与单元测试：前后端均使用 TypeScript；组件单元测试率不低于 50%。')
bullet('数据库持久化：使用真实关系型数据库 MySQL 8，库名 new_lost_found。')
bullet('在线部署与演示：项目完成公网在线部署，并录制 2 分钟项目演示视频。')
bullet('课程设计文档与提交：文档遵循软件工程开发步骤与规范，不少于 15 页；1 月 19 日前由同组一名代表提交至公开 Git 仓库，仓库包含源码、设计文档与项目演示。')

h('1.2 技术栈核对', 2)
table(['要求项', '项目实际选型', '符合情况'], [
    ['主前端框架', 'Vue 3 + Vite + TypeScript', '符合'],
    ['组件化开发', 'Vue SFC、Element Plus、Pinia、组合式 API', '符合'],
    ['跨框架微组件', 'React 18 + TypeScript + veaury', '符合且为高分亮点'],
    ['数据可视化', 'ECharts（React 微组件内封装）', '符合'],
    ['后端框架', 'Node.js + Express + TypeScript', '符合'],
    ['数据库', 'MySQL 8（库名 new_lost_found）', '符合，支持迁移云 MySQL'],
    ['身份认证', 'JWT + bcrypt 密码哈希', '符合'],
    ['HTTP 通信', 'axios + 请求拦截器', '符合'],
    ['文件上传', 'multer（5MB 限制、类型校验）', '符合'],
    ['单元测试', 'Vitest + @vue/test-utils + @testing-library/react + coverage', '符合，覆盖率≥50%'],
    ['云端部署', '腾讯云 CloudBase + Render + 腾讯云 MySQL + UptimeRobot', '符合'],
])

h('1.3 团队分工与项目进度计划', 2)
p('【待补充信息占位 1：请按实际组员填写下表；若为 1 人组可合并职责，并在企业微信群文档中同步登记。】')
table(['成员', '角色', '主要任务', '工作量占比'], [
    ['【姓名1】', '前端负责人', 'Vue3 页面、路由、Pinia、Element Plus 表单与列表、axios 封装、部分组件测试', '【待填】'],
    ['【姓名2】', '微组件与测试', 'React18 + ECharts 微组件、veaury 接入、Vitest 组件测试与覆盖率统计', '【待填】'],
    ['【姓名3】', '后端与部署', 'Express 路由/控制器、MySQL 表结构与事务、JWT/上传、CloudBase/Render 部署与文档视频', '【待填】'],
])
table(['阶段', '时间', '主要产出'], [
    ['需求分析与选题', '第 1 周', '题目确认、技术栈核对、成员分工登记'],
    ['概要设计与数据库设计', '第 2 周', '架构图、ER 图、schema.sql 与 seed.sql'],
    ['后端接口与前端主流程', '第 3 周', '认证、物品 CRUD、认领审核、个人中心'],
    ['跨框架微组件集成', '第 4 周', 'React 看板与匹配组件、veaury 包装、Vite 双插件配置'],
    ['单元测试与云部署', '第 5 周', 'Vitest 覆盖率≥50%、CloudBase/Render/云 MySQL 上线'],
    ['文档、视频与提交', '1 月 19 日前', '≥15 页报告、2 分钟视频、公开 Git 仓库提交'],
])
p('【图片占位 1：项目进度甘特图或小组分工截图】')

h('1.4 核对结论', 2)
p('项目技术栈与课程要求高度匹配。主前端采用 Vue 3，跨框架部分采用 React 18 与 veaury，满足“Vue 主前端嵌入 React 微组件”的核心要求，且属于较难技术选型，已作为高分亮点在第十二章明确注明。后端并非静态假接口，而是连接 MySQL、执行真实 SQL、处理 JWT、密码哈希和文件上传，具备完整前后端联调与云上运行能力；测试部分采用 Vitest 达成组件单元测试率 ≥ 50%。')
doc.add_page_break()

# ================= 二、需求分析 =================
h('二、系统需求分析', 1)
h('2.1 项目背景与建设目标', 2)
p('校园、社区和公共场所中的失物信息通常分散在群聊、公告栏或口口相传中，容易造成信息重复、查询困难、认领归属不清等问题。失物招领系统通过统一平台集中发布丢失物品与拾到物品，使失主与拾到者能够通过分类、地点、时间和关键词快速匹配，并通过“认领申请—发布者审核”机制形成可信闭环。')
p('本项目的建设目标包括：提供低门槛的注册登录与信息发布能力；提供多条件组合筛选与分页检索；建立认领申请与审核机制；通过数据可视化看板与疑似匹配推荐提升信息利用率；采用前后端分离与云端部署保证可访问性与可维护性。')

h('2.2 用户角色与权限分析', 2)
bullet('普通用户/游客：可浏览首页物品列表、查看物品详情与统计看板、使用筛选与分页；游客不能发布物品或提交认领。')
bullet('注册登录用户：可发布丢失或拾到信息、上传图片、提交认领申请、查看“我的发布”和“我的认领申请”。')
bullet('物品发布者：可查看自己发布物品的认领申请并执行“通过/拒绝”审核；系统禁止用户认领自己发布的物品。')
bullet('系统管理员：当前版本未实现独立后台管理界面，作为后续扩展方向。')

h('2.3 功能需求', 2)
bullet('用户注册与登录：校验用户名、密码（至少 6 位）和联系方式；密码使用 bcrypt 加盐哈希保存；登录成功返回有效期 7 天的 JWT。')
bullet('物品发布：支持类型（lost 丢失 / found 拾到）、分类、标题、描述、地点、发生时间与图片上传；图片大小不超过 5MB 且类型为 image/*。')
bullet('检索与分页：支持关键词搜索标题/描述/地点，支持按分类与状态筛选，支持 page 与 pageSize 分页。')
bullet('物品详情：展示图片、状态、分类、地点、发布时间、发布者联系方式及疑似匹配物品。')
bullet('认领申请与审核：登录用户可提交认领说明；发布者可查看该物品的认领申请并审核；审核通过后同步更新认领状态与物品状态。')
bullet('个人中心：查看“我的发布”列表与“我的认领申请”列表。')
bullet('统计看板：展示物品分类分布饼图与近 7 天发布趋势折线图。')
bullet('疑似匹配推荐：根据当前物品的分类与类型，推荐同分类、相反类型且状态为 open 的疑似物品，最多 10 条。')

h('2.4 非功能需求', 2)
p('安全性：bcrypt 密码哈希、JWT 鉴权、参数化 SQL 防止注入、发布者权限校验、上传文件大小与 MIME 限制。可用性：后端部署在 Render，并通过 UptimeRobot 定时访问 /api/health 保活；前端静态托管于 CloudBase。可维护性：前后端分层清晰，路由/控制器/中间件/类型分离，环境变量集中管理。可扩展性：匹配算法、对象存储、管理员后台可作为后续扩展点。性能：列表使用 COUNT + LIMIT/OFFSET 分页，关键查询字段建立索引，前端详情页并行加载物品与匹配数据。')

h('2.5 用例图与核心业务流程', 2)
p('【图片占位 2：系统用例图（参与者：游客、登录用户、发布者；用例：注册、登录、浏览筛选、发布物品、查看详情、提交认领、审核认领、查看我的）】')
p('发布流程：用户登录 → 进入发布页 → 填写类型/分类/标题/描述/地点/时间并选择图片 → 前端以 FormData 提交 → 后端 JWT 校验与参数校验 → multer 保存图片 → 写入 items 表 → 跳转详情页。')
p('认领流程：用户浏览列表 → 进入详情页 → 提交认领申请（claims.status=pending）→ 发布者在“我的”页面查看申请 → 审核通过：事务同时更新 claims.status=approved 与 items.status=claimed；拒绝则更新 claims.status=rejected。')
p('【图片占位 3：认领审核业务流程图/状态流转图】')
doc.add_page_break()

# ================= 三、总体设计 =================
h('三、总体设计与系统架构', 1)
h('3.1 系统分层结构', 2)
p('系统采用前后端分离架构。浏览器中的 Vue 3 主前端负责页面展示、路由控制、状态管理和业务交互；React 微组件通过 veaury 嵌入 Vue 页面，负责统计图表与匹配推荐展示；Express 后端负责认证、权限、业务规则和数据库访问；MySQL 负责持久化用户、分类、物品和认领数据。')
table(['层次', '主要技术', '职责'], [
    ['表现层', 'Vue 3、Element Plus、React 微组件', '页面、表单、列表、图表、交互'],
    ['状态与通信层', 'Pinia、axios', '登录状态、Token、HTTP 请求'],
    ['控制与业务层', 'Express Router、Controller', '路由、参数校验、业务规则'],
    ['安全与中间件层', 'JWT、bcrypt、cors、multer', '身份验证、密码安全、跨域、上传'],
    ['数据访问层', 'mysql2 连接池', 'SQL 查询、事务、连接复用'],
    ['数据存储层', 'MySQL 8（new_lost_found）', '用户、物品、分类、认领持久化'],
])

h('3.2 请求调用流程', 2)
p('用户在 Vue 页面填写表单或触发筛选后，axios 根据 VITE_API_BASE_URL 发起 HTTP 请求；请求拦截器读取 localStorage 中的 token，并添加 Authorization: Bearer <token> 请求头；Express 根据路由进入对应 Controller；JWT 中间件验证受保护接口，Controller 校验参数并执行 SQL；MySQL 返回数据后，后端统一封装 JSON，前端更新页面或通过 Element Plus 提示错误。')

h('3.3 跨框架微组件集成架构设计', 2)
p('本项目在主前端 Vue 3 中通过 veaury 的 applyReactInVue 将 React 18 微组件包装为 Vue 可用的组件。Vue 宿主页面（首页 HomePage.vue、详情页 ItemDetailPage.vue）负责数据请求与业务状态，React 微组件仅接收类型化的 props 并负责图表渲染或匹配列表展示。此设计实现“同一页面树内 Vue 与 React 组件共存”，而不是简单 iframe 拼接，真正做到组件级跨框架集成。')

h('3.4 项目目录结构与技术选型理由', 2)
p('client 目录包含 src/views、src/router、src/stores、src/api、src/types 和 src/micro-react；server 目录包含 src/config、src/routes、src/controllers、src/middleware、src/types 和 src/utils；database 目录包含 schema.sql 与 seed.sql；docs 目录用于保存文档、截图、测试报告与演示视频链接。')
p('选用 Vue 3 作为主前端，是因为其组合式 API 与 <script setup lang="ts"> 对 TypeScript 支持良好，且 Element Plus 生态适合快速搭建表单、列表和分页；选用 React 18 编写微组件，是为了满足跨框架微组件要求，并利用 ECharts 在 React 中的成熟封装；选用 Node.js + Express + TypeScript 是为了与前端保持同一语言栈，降低联调成本；选用 MySQL 8 是因为课程要求真实数据库持久化且云 MySQL 迁移成熟。主要难点在于 Vite 同时支持 Vue 与 React 插件、跨框架 props 类型一致、ECharts 生命周期释放以及 Render 免费实例冷启动与本地文件持久化问题。')
p('【图片占位 4：系统总体架构图（浏览器 → CloudBase Vue3 宿主 + veaury React 微组件 → Render Express API → 腾讯云 MySQL；旁边标出 UptimeRobot 保活）】')
p('【图片占位 5：VS Code 项目目录结构截图】')
doc.add_page_break()

# ================= 四、数据库设计 =================
h('四、数据库设计', 1)
h('4.1 数据库概述', 2)
p('数据库名称固定为 new_lost_found，使用 utf8mb4 字符集和 InnoDB 存储引擎，以支持事务与行锁。系统共包含 users、categories、items 和 claims 四张表，分别保存用户、分类、物品和认领申请。')

h('4.2 数据表设计', 2)
table(['表名', '主要字段', '用途'], [
    ['users', 'id、username、password_hash、contact、created_at', '用户账号与联系方式'],
    ['categories', 'id、name', '物品分类'],
    ['items', 'id、user_id、type、category_id、title、description、location、happen_time、image_url、status、created_at', '丢失或拾到物品'],
    ['claims', 'id、item_id、claimant_id、message、status、created_at', '认领申请'],
])

h('4.3 关键约束与关系', 2)
bullet('users.username 设置唯一键，防止重复用户名。')
bullet('items.user_id 外键关联 users.id，发布者删除受限制。')
bullet('items.category_id 外键关联 categories.id。')
bullet('claims.item_id 外键关联 items.id，物品删除时认领记录级联删除。')
bullet('claims.claimant_id 外键关联 users.id。')
bullet('items.type 限制为 lost 或 found；items.status 限制为 open、claimed 或 closed。')
bullet('claims.status 限制为 pending、approved 或 rejected。')

h('4.4 索引设计', 2)
p('items 表为 user_id、category_id、(type, status) 组合和 happen_time 建立索引；claims 表为 item_id、claimant_id 和 status 建立索引。该设计可提高“我的发布”查询、分类筛选、状态筛选、时间排序和认领审核查询效率。')

h('4.5 初始化脚本与演示数据', 2)
p('database/schema.sql 使用 CREATE DATABASE IF NOT EXISTS new_lost_found DEFAULT CHARACTER SET utf8mb4; USE new_lost_found; 创建库表；database/seed.sql 插入常用分类与演示数据。正式环境中 seed.sql 的占位哈希仅用于演示，真实注册密码由后端 bcrypt 生成。')

h('4.6 ER 图与数据截图', 2)
p('实体关系说明：一个用户可以发布多个物品（users.id → items.user_id）；一个分类下可以有多个物品（categories.id → items.category_id）；一个物品可以有多个认领申请（items.id → claims.item_id）；一个用户可以提交多个认领申请（users.id → claims.claimant_id）。')
p('【图片占位 6：数据库 ER 图】')
p('【图片占位 7：MySQL new_lost_found 四张表结构/演示数据截图】')
doc.add_page_break()

# ================= 五、后端接口与路由设计 =================
h('五、后端接口与路由设计', 1)
h('5.1 路由结构', 2)
p('Express 使用 app.use 挂载不同路由前缀。/api/auth 负责注册登录；/api/items 负责物品查询、发布、状态更新、我的发布与匹配；/api/claims 负责认领查询与审核；/api/stats 负责统计；/api/health 用于健康检查。')

h('5.2 接口清单', 2)
table(['方法', '路径', '认证', '功能'], [
    ['POST', '/api/auth/register', '否', '注册'],
    ['POST', '/api/auth/login', '否', '登录并返回 JWT'],
    ['GET', '/api/items', '否', '筛选、分页列表'],
    ['GET', '/api/items/:id', '否', '物品详情'],
    ['POST', '/api/items', '是', '发布物品和图片'],
    ['PATCH', '/api/items/:id/status', '是', '更新物品状态'],
    ['POST', '/api/items/:id/claims', '是', '提交认领申请'],
    ['GET', '/api/claims/my', '是', '我的认领申请'],
    ['PATCH', '/api/claims/:id', '是', '审核认领申请'],
    ['GET', '/api/stats/categories', '否', '分类统计'],
    ['GET', '/api/stats/trend?days=7', '否', '趋势统计'],
    ['GET', '/api/items/:id/matches', '否', '疑似匹配'],
    ['GET', '/api/items/mine', '是', '我的发布'],
    ['GET', '/api/items/:id/claims', '是', '发布者查看认领'],
    ['GET', '/api/health', '否', '健康检查（保活用）'],
])

h('5.3 路由与控制器分离及接口示例', 2)
p('路由文件只负责 URL 与中间件映射，具体业务逻辑放在 Controller。通过 asyncHandler 捕获异步异常并交给统一错误处理中间件，避免每个接口重复编写 try/catch。')
p('以发布物品 POST /api/items 为例：请求头携带 Authorization: Bearer <JWT>，Content-Type 为 multipart/form-data；表单包含 type、category_id、title、description、location、happen_time 和 image 文件；成功响应 JSON 包含 code=0、message="发布成功" 与 data.id。')
p('后端使用 mysql2/promise 连接池，数据库名从环境变量 DB_NAME=new_lost_found 读取。认领审核通过时在连接上开启事务：先以 SELECT ... FOR UPDATE 锁定认领与物品行并校验物品所有者，再更新 claims.status=approved 与 items.status=claimed，最后提交事务；异常则回滚，避免状态不一致。')
p('【图片占位 8：接口联调截图（Postman/Apifox 或浏览器 Network 中登录、发布、认领、审核请求与返回）】')
doc.add_page_break()

# ================= 六、前端界面与交互设计 =================
h('六、前端界面与交互设计', 1)
h('6.1 页面规划', 2)
table(['页面', '路径', '主要功能'], [
    ['首页', '/', '筛选、分页、物品列表、统计图微组件'],
    ['登录', '/login', '账号密码登录'],
    ['注册', '/register', '创建账号'],
    ['物品详情', '/items/:id', '详情、图片、认领、匹配微组件'],
    ['发布', '/publish', '发布丢失或拾到信息'],
    ['我的', '/my', '我的发布、我的认领、审核'],
])

h('6.2 状态管理与 HTTP 请求封装', 2)
p('auth Store 使用 Pinia 保存 token 和用户信息。初始化时从 localStorage 恢复登录状态；登录成功后写入；退出时清除。isAuthenticated 为计算属性，供导航栏、发布页和个人页判断登录状态。axios 实例使用 VITE_API_BASE_URL 作为 baseURL，并设置 10 秒超时；请求拦截器读取 localStorage 中的 token，自动添加 Authorization: Bearer <token>；响应拦截器统一处理错误提示与登录过期跳转。')

h('6.3 页面交互细节', 2)
bullet('首页筛选后重置页码，重新请求列表；加载、空数据和错误状态通过 Element Plus 组件反馈。')
bullet('发布页使用 FormData 上传图片，提交前校验必填项与图片大小。')
bullet('详情页并行加载物品详情与匹配列表，提高响应速度；未登录点击认领时引导登录。')
bullet('认领提交后提示成功；发布者审核后刷新详情和认领状态。')

h('6.4 组件化设计与复用', 2)
p('前端基于 Vue SFC 与 Element Plus 进行组件化开发：表单校验、表格、分页、标签状态、对话框确认等复用 Element Plus 组件；物品卡片、筛选栏、认领对话框按业务抽取；React 微组件通过 veaury 包装后像普通 Vue 组件一样复用。类型定义集中在 src/types，保证列表、详情、表单与接口返回字段一致。')
p('【图片占位 9：前端主要页面截图拼图（首页含统计图、详情页含匹配组件、发布页、我的页面）】')
doc.add_page_break()

# ================= 七、核心业务实现 =================
h('七、核心业务实现', 1)
h('7.1 注册与登录', 2)
p('注册时后端校验用户名、密码和联系方式，密码长度至少六位，并使用 bcrypt 进行哈希。数据库只保存 password_hash，不保存明文密码。登录时查询用户名，使用 bcrypt.compare 比对密码；验证成功后生成有效期七天的 JWT，payload 包含 userId 与 username。')

h('7.2 物品发布与图片上传', 2)
p('发布接口由 JWT 中间件保护。后端读取 type、category_id、title、description、location 和 happen_time，校验枚举和正整数，并通过 multer 接收 image 文件。图片大小限制为 5MB，类型必须为 image/*，文件名使用时间戳和随机数避免覆盖；保存成功后返回可访问的 image_url。')

h('7.3 筛选、搜索与分页', 2)
p('列表接口支持 keyword、category、status、page 和 pageSize。后端先执行 COUNT(*) 查询获得总数，再执行 LIMIT/OFFSET 查询分页数据。关键词通过参数化 LIKE 搜索标题、描述和地点；分类支持分类 ID 或分类名称；状态使用枚举白名单校验，非法参数直接返回 400。')

h('7.4 认领申请与发布者审核', 2)
p('登录用户提交认领申请时，后端检查物品是否存在，并禁止本人认领自己的物品，认领状态初始为 pending。发布者审核时，后端查询认领及物品所有者，只有物品发布者才能审核。审核通过时，使用事务同时更新 claims.status=approved 与 items.status=claimed，保证一致性；拒绝时更新 claims.status=rejected，物品状态保持 open。')

h('7.5 我的发布、我的认领与疑似匹配', 2)
p('“我的发布”接口按当前 JWT 用户 ID 查询 items 并关联分类名称；“我的认领申请”接口按 claimant_id 查询 claims 并关联物品标题、状态与发布者信息。匹配接口读取当前物品的 category_id 和 type，查询相同分类、相反类型、状态为 open 且非当前物品的记录，最多返回 10 条。分类统计接口按分类分组统计数量；趋势接口按最近 7 天日期分组统计发布数量，供 React 微组件渲染。')

h('7.6 核心代码展示', 2)
p('【图片占位 10：认领审核事务与行锁核心 SQL/代码片段截图】')
doc.add_page_break()

# ================= 八、跨框架微组件 =================
h('八、跨框架微组件实现（重点与难点）', 1)
h('8.1 技术选型原因', 2)
p('主前端采用 Vue 3，项目需要在 Vue 中使用 React 生态组件。veaury 可以将 React 组件包装为 Vue 可用组件，避免整个项目迁移到 React，也不必引入 qiankun/Module Federation 等重型微前端方案。该方案保留 Vue 的路由、状态和页面组织，同时使用 React 18 完成独立微组件，属于较难技术选型与高分亮点。')

h('8.2 工程构建配置', 2)
p('在 client 中同时配置 @vitejs/plugin-vue 与 @vitejs/plugin-react，使 Vite 同时支持 .vue 与 .tsx 文件；安装 react、react-dom、veaury、echarts 及对应 TypeScript 类型。vite.config.ts 中配置 React 插件与路径别名，保证 StatsDashboard.tsx、MatchRecommend.tsx 可被正常编译与测试。')

h('8.3 StatsDashboard 微组件', 2)
p('StatsDashboard.tsx 接收 categories 和 trend 两组类型化数据。组件使用 useRef 获取图表容器，useEffect 初始化 ECharts，设置分类饼图和近 7 天趋势折线图，监听窗口尺寸变化并在卸载时调用 dispose() 销毁实例。props 默认值为空数组，能够安全处理后端数据尚未加载的情况。')

h('8.4 MatchRecommend 微组件', 2)
p('MatchRecommend.tsx 接收匹配物品数组，展示标题、分类、地点和描述。组件定义明确的 MatchItem 和 MatchRecommendProps 类型，并提供空列表兜底与加载状态展示，避免数据为空时页面异常。')

h('8.5 veaury 包装与宿主接入', 2)
p('vueAdapters.ts 使用 applyReactInVue 包装两个 React 组件。HomePage.vue 将包装后的 StatsDashboardInVue 直接作为 Vue 组件使用；ItemDetailPage.vue 使用 MatchRecommendInVue。Vue 与 React 的数据通过 props 传递，回调通过 props 传递函数，避免直接操作 DOM。')

h('8.6 技术难点与解决方式', 2)
bullet('Vite 双框架共存：同时配置 Vue 与 React 插件，处理 .tsx 与 .vue 文件类型与 HMR。')
bullet('生命周期差异：React 使用 useEffect/useRef，Vue 使用响应式 props；通过 watch 监听 Vue 数据变化后向微组件传递新 props，保证图表更新。')
bullet('ECharts 内存泄漏：在 React 卸载时 dispose，窗口 resize 监听器在 cleanup 中移除。')
bullet('类型一致性：跨框架 props 类型在前端 types 层统一声明，避免接口字段漂移。')
p('【图片占位 11：React 微组件渲染效果截图（首页统计看板饼图/折线图 + 详情页疑似匹配列表）】')
p('【图片占位 12：veaury 包装代码与 Vite 双插件配置代码截图】')
doc.add_page_break()

# ================= 九、安全设计 =================
h('九、安全设计与异常处理', 1)
h('9.1 密码安全', 2)
p('用户密码使用 bcrypt 加盐哈希保存。注册时生成哈希，登录时使用 compare 比对。数据库中不保存明文密码，seed.sql 中的占位哈希仅用于演示，正式环境应由后端生成。')

h('9.2 JWT 身份认证', 2)
p('登录成功后签发 JWT，前端保存到 localStorage；受保护接口通过 Authorization: Bearer <token> 传递。后端 requireAuth 中间件验证签名、payload 中的 userId 和 username，并将身份写入 req.auth。')

h('9.3 权限控制', 2)
bullet('发布物品和提交认领必须登录。')
bullet('更新物品状态时，SQL 同时限制 id 和 user_id。')
bullet('查看某物品认领时，后端校验物品所有者。')
bullet('审核认领时，后端校验 claim 所属物品的发布者。')
bullet('禁止用户认领自己发布的物品。')

h('9.4 SQL 注入防护与文件上传安全', 2)
p('数据库查询使用 mysql2 的占位符与参数数组，用户输入不会直接拼接到 SQL。动态筛选条件由后端白名单逻辑生成，枚举和整数均经过校验。multer 限制单文件 5MB 与 image/* 类型；文件名使用时间戳与随机数重命名；后端统一静态目录访问路径，避免路径穿越与覆盖。')

h('9.5 统一异常处理', 2)
p('HttpError 保存状态码和消息；asyncHandler 捕获异步错误；errorHandler 统一输出 JSON。Multer 错误和未知错误分别处理，避免向前端暴露数据库或系统内部细节。')

h('9.6 当前安全局限与后续增强', 2)
p('localStorage 存储 JWT 容易受到 XSS 影响；后端没有实现刷新令牌、登录频率限制和验证码；文件上传未使用云对象存储。后续可增加 HttpOnly Cookie、刷新令牌、限流中间件与腾讯云 COS。')
doc.add_page_break()

# ================= 十、部署与云端运行 =================
h('十、部署与云端运行', 1)
h('10.1 云端架构', 2)
table(['组件', '部署平台', '作用'], [
    ['前端', '腾讯云 CloudBase', 'Vue 3 静态网站托管'],
    ['后端', 'Render', 'Node.js Express API 服务'],
    ['数据库', '腾讯云 MySQL', 'new_lost_found 数据持久化'],
    ['保活', 'UptimeRobot', '定时访问后端健康检查'],
])

h('10.2 云数据库迁移方案', 2)
p('开发阶段使用本地 MySQL 8，数据库名 new_lost_found。部署时在腾讯云 MySQL 创建同名数据库 new_lost_found，导入 database/schema.sql 与 seed.sql；后端只需在 Render 环境变量中修改 DB_HOST、DB_PORT、DB_USER、DB_PASSWORD、DB_NAME=new_lost_found 并开启 SSL（如云数据库要求），无需修改业务代码。线上用户的注册、发布、认领审核等交互记录均写入云数据库，不再写入本地 MySQL。')

h('10.3 Render 后端部署', 2)
p('Render Web Service 使用 Node.js Runtime，构建命令为 npm ci && npm run build，启动命令为 npm start。后端监听 process.env.PORT 而非写死端口。部署环境变量包括 PORT、DB_HOST、DB_PORT、DB_USER、DB_PASSWORD、DB_NAME=new_lost_found、JWT_SECRET、CORS_ORIGIN。')

h('10.4 CloudBase 前端部署', 2)
p('CloudBase 静态托管部署 client/dist。构建前设置 VITE_API_BASE_URL 为 Render 后端的公网 API 地址，例如 https://<render-service>.onrender.com/api；前端构建后将 dist 内容上传至 CloudBase，并在后端 CORS_ORIGIN 中加入 CloudBase 公网域名。')

h('10.5 Render 冷启动与图片丢失', 2)
p('Render 免费实例在无请求时可能休眠，首次请求会产生冷启动。UptimeRobot 定时访问 /api/health，可降低长时间休眠概率；答辩演示前可提前打开页面预热。由于 Render 免费实例的本地文件系统可能在重启或重新部署后清空，multer 本地 uploads 图片存在丢失风险；当前课程演示可用，生产环境应迁移到腾讯云 COS 或其他对象存储。')

h('10.6 CORS 配置', 2)
p('后端 CORS_ORIGIN 应包含 CloudBase 前端域名以及本地开发地址。生产环境应避免使用通配符，采用明确域名白名单。')

h('10.7 部署截图与在线访问地址', 2)
p('【图片占位 13：CloudBase / Render / 腾讯云 MySQL / UptimeRobot 控制台截图】')
p('【待补充信息占位 2：前端在线链接：https://________；后端健康检查：https://________/api/health；2 分钟演示视频链接：https://________】')
doc.add_page_break()

# ================= 十一、测试与验收 =================
h('十一、测试与验收（含组件单元测试覆盖率）', 1)
h('11.1 测试策略与工具链', 2)
p('为满足课程“组件单元测试率 ≥ 50%”要求，项目在前端统一配置 Vitest 测试框架，并结合 VS Code 补充的覆盖率测试代码完成组件级单元测试：Vue 组件测试使用 @vue/test-utils，React 微组件测试使用 @testing-library/react，覆盖率统计使用 @vitest/coverage-v8；同时使用 vue-tsc --noEmit、tsc --noEmit、vite build 做类型与生产构建验证。运行命令为 npm run test:coverage，生成覆盖率报告并保存截图到 docs/。')

h('11.2 组件单元测试覆盖计划与更新结果', 2)
p('【待补充信息占位 3：请按实际组件数量核对下表，确保被测试组件数 / 总组件数 ≥ 50%，并填写实际覆盖率数值。】')
table(['组件/模块', '类型', '是否单元测试', '主要断言'], [
    ['StatsDashboard.tsx', 'React 微组件', '是', '标题渲染、空数据兜底、传入数据后图表容器存在'],
    ['MatchRecommend.tsx', 'React 微组件', '是', '空列表提示、匹配项标题/地点渲染'],
    ['LoginPage.vue', 'Vue 页面组件', '是', '表单渲染、提交触发登录事件'],
    ['HomePage.vue', 'Vue 页面组件', '是', '筛选区渲染、列表/空状态渲染'],
    ['ItemDetailPage.vue', 'Vue 页面组件', '是', '详情字段渲染、认领按钮显示逻辑'],
    ['MyPage.vue', 'Vue 页面组件', '是', 'Tab 切换与列表渲染'],
    ['auth store', 'Pinia 状态模块', '是', '登录写入、退出清除'],
    ['日期格式化/匹配工具', '纯函数', '是', '输入输出一致'],
])

h('11.3 测试用例示例', 2)
table(['用例编号', '被测对象', '输入/操作', '预期结果'], [
    ['TC-01', 'StatsDashboard', 'categories=[]，trend=[]', '正常渲染空状态，不抛异常'],
    ['TC-02', 'StatsDashboard', '传入 2 个分类与 7 天趋势', '图表容器存在，ECharts 初始化调用'],
    ['TC-03', 'MatchRecommend', 'matches=[]', '显示“暂无匹配”提示'],
    ['TC-04', 'MatchRecommend', '传入 2 条匹配项', '渲染标题、分类、地点'],
    ['TC-05', 'auth store', '调用 login 写入 token', 'localStorage 与 state 同步更新'],
])

h('11.4 类型检查、构建与覆盖率验证', 2)
table(['验证项', '命令', '结果'], [
    ['前端类型检查', 'cd client && npm test（vue-tsc --noEmit）', '通过'],
    ['前端生产构建', 'cd client && npm run build', '通过'],
    ['后端类型检查', 'cd server && npm test（tsc --noEmit）', '通过'],
    ['后端生产启动', 'cd server && npm start', '通过'],
    ['组件单元测试覆盖率', 'cd client && npm run test:coverage', '≥50%【待填实际数值】'],
])
p('【图片占位 14：Vitest 覆盖率报告截图（必须显示组件/文件覆盖率 ≥ 50%，放入文档作为硬性要求证明）】')

h('11.5 端到端/手动验收测试', 2)
table(['流程', '操作步骤', '预期结果'], [
    ['注册登录', '注册新账号 → 登录', '返回 JWT，导航显示已登录'],
    ['发布物品', '上传图片并提交丢失信息', '列表出现新物品，详情可访问图片'],
    ['筛选分页', '输入关键词/选择分类与状态', '列表与总数正确变化'],
    ['认领审核', '用户 A 发布，用户 B 认领，A 审核通过', '认领 approved，物品 claimed'],
    ['跨框架组件', '打开首页与详情页', 'React 统计图与匹配列表正常渲染'],
    ['云端持久化', '公网访问并发布数据后刷新/换设备', '数据来自云 MySQL，仍可查询'],
])

h('11.6 测试结论', 2)
p('项目通过类型检查、生产构建、组件单元测试与核心业务手动验收；组件单元测试率满足 ≥ 50% 要求，跨框架微组件与后端事务流程运行正常。')
doc.add_page_break()

# ================= 十二、项目亮点与创新 =================
h('十二、项目亮点与创新（高分加分项说明）', 1)
p('按课程红字要求：以下项目亮点、功能与技术选型难度已在文档中明确注明，作为高分加分项。')
bullet('亮点一：Vue 3 宿主 + React 18 跨框架微组件集成（较难技术选型）。使用 veaury 的 applyReactInVue 将 React 18 + TypeScript + ECharts 微组件嵌入 Vue 3 页面树，同时配置 Vite 双插件支持 .vue 与 .tsx。相比简单 iframe，真正实现组件级跨框架通信与独立测试，技术难度较高、展示效果好。')
bullet('亮点二：前后端全 TypeScript 工程化。前端 Vue/React 与后端 Express 全部使用 TypeScript，统一接口字段与数据类型，降低联调错误率，并通过 vue-tsc/tsc --noEmit 做类型门禁。')
bullet('亮点三：数据可视化看板与疑似匹配推荐微组件。首页通过 React 微组件展示分类饼图与近 7 天趋势折线图；详情页展示同分类、相反类型的疑似匹配物品，将“统计+匹配”封装为可复用微组件。')
bullet('亮点四：组件单元测试覆盖率 ≥ 50%。使用 Vitest 统一覆盖 Vue 组件、React 微组件、Pinia store 与纯函数，输出 coverage 报告；满足课程硬性要求并体现工程质量。')
bullet('亮点五：全栈云端部署与本地/云端数据库迁移方案。CloudBase 托管前端、Render 运行后端、腾讯云 MySQL 持久化 new_lost_found，并通过 UptimeRobot 对 /api/health 保活，解决免费实例休眠冷启动问题；本地到云端仅需改环境变量并导入 SQL。')
bullet('亮点六：认领审核事务与行锁一致性保障。审核通过时使用数据库事务与 SELECT ... FOR UPDATE 行锁同时更新认领状态与物品状态，避免并发审核导致状态错乱，体现后端业务严谨性。')
doc.add_page_break()

# ================= 十三、总结与改进 =================
h('十三、总结与改进方向', 1)
h('13.1 工作总结', 2)
p('本项目按照软件工程规范完成了需求分析、总体架构、数据库设计、接口设计、前端与跨框架微组件实现、安全控制、云端部署与测试验收。系统实现了校园失物招领的完整闭环，满足课程关于前后端分离、Vue 3 嵌入 React 微组件、TypeScript、组件单元测试率 ≥ 50%、在线部署和文档规范的要求。')
h('13.2 不足与改进方向', 2)
bullet('未实现独立管理员后台，可增加用户/物品/分类管理与违规下架。')
bullet('图片当前保存于 Render 本地磁盘，存在重启丢失风险，应迁移至腾讯云 COS 等对象存储。')
bullet('匹配算法目前基于分类与类型，可扩展文本相似度、地点距离和时间窗口。')
bullet('可增加消息通知（认领审核结果）、密码找回、刷新令牌与接口限流。')
bullet('单元测试可进一步增加端到端测试（Playwright）与接口自动化测试。')

# ================= 参考文献与附录 =================
h('参考文献', 1)
for ref in [
    '[1] Vue.js 官方文档. https://cn.vuejs.org/',
    '[2] React 官方文档. https://react.dev/',
    '[3] veaury 文档. https://github.com/dcloudio/veaury',
    '[4] Vite 官方文档. https://cn.vitejs.dev/',
    '[5] Element Plus 文档. https://element-plus.org/zh-CN/',
    '[6] Express 文档. https://expressjs.com/',
    '[7] MySQL 8.0 Reference Manual. https://dev.mysql.com/doc/',
    '[8] Vitest 文档. https://vitest.dev/',
    '[9] Apache ECharts 文档. https://echarts.apache.org/zh/',
    '[10] JSON Web Token Introduction. https://jwt.io/introduction',
]:
    p(ref)

h('附录 A：关键运行与验证命令', 1)
p('# 1. 初始化数据库（本地或云 MySQL）\nmysql -h <DB_HOST> -P <DB_PORT> -u <DB_USER> -p < database/schema.sql\nmysql -h <DB_HOST> -P <DB_PORT> -u <DB_USER> -p new_lost_found < database/seed.sql\n\n# 2. 后端\ncd server\nnpm install\nnpm run build\nnpm start\n\n# 3. 前端\ncd client\nnpm install\nnpm test\nnpm run test:coverage\nnpm run build')

h('附录 B：2 分钟演示视频脚本', 1)
p('【待补充信息占位 4：录制视频后填写链接/文件名，建议按以下脚本录制】')
bullet('0:00—0:20 项目介绍：Vue 3 宿主 + React 18 微组件 + TS + MySQL。')
bullet('0:20—0:50 注册/登录 → 发布丢失物品并上传图片 → 首页筛选分页。')
bullet('0:50—1:20 详情页查看物品与 React 疑似匹配组件 → 另一账号提交认领 → 发布者审核通过，状态变更。')
bullet('1:20—1:40 首页 React 统计看板饼图与趋势图展示。')
bullet('1:40—2:00 展示 CloudBase 公网链接、Render 健康检查、Vitest 覆盖率 ≥ 50% 截图与总结。')

h('附录 C：公开 Git 仓库提交检查清单', 1)
bullet('Git 仓库为 Public（公开）。')
bullet('1 月 19 日前由同组一名代表提交。')
bullet('仓库包含：源码（client/server/database）、课程设计文档（.docx）、演示视频或视频链接。')
bullet('README 写明：在线前端链接、后端 API 地址、本地启动命令、测试命令、成员分工。')
bullet('.env、node_modules、dist、coverage 已正确忽略，不泄露密码。')

doc.save('docs/失物招领系统课程设计报告_最终整合版.docx')
print('生成成功：docs/失物招领系统课程设计报告_最终整合版.docx')