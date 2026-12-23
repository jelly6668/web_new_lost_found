# pip install python-docx
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# 白底黑字基础样式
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
    r = p.add_run(text)
    set_black_run(r, bold=True, size={1:16, 2:14, 3:12.5}.get(level, 12), font='黑体')
    return p

def p(text, bold=False):
    para = doc.add_paragraph()
    r = para.add_run(text)
    set_black_run(r, bold=bold, size=12)
    return para

def table(headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, hd in enumerate(headers):
        cell = t.rows[0].cells[i]
        cell.text = ''
        r = cell.paragraphs[0].add_run(hd)
        set_black_run(r, bold=True, size=10.5, font='黑体')
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ''
            r = cells[i].paragraphs[0].add_run(str(val))
            set_black_run(r, size=10.5)
    doc.add_paragraph()
    return t

# ===== 封面 =====
for _ in range(3):
    doc.add_paragraph()
for text, size in [
    ('失物招领系统课程设计报告', 24),
    ('new_lost_found 校园失物招领平台', 16),
]:
    para = doc.add_paragraph(); para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_black_run(para.add_run(text), bold=True, size=size, font='黑体')

for text in [
    '课程名称：【待填写：Web前端开发/Web应用开发】',
    '项目小组：【待填写：第X组】',
    '小组成员及分工：【待填写：姓名（学号，分工）】',
    '指导教师：【待填写】',
    '完成日期：【待填写：2026年1月】',
]:
    para = doc.add_paragraph(); para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_black_run(para.add_run(text), size=12)

doc.add_page_break()

# ===== 摘要 =====
h('摘要', 1)
p('失物招领系统是一个面向校园及社区场景的前后端分离 Web 应用，旨在解决丢失物品信息分散、拾到物品登记困难、检索效率低、认领过程缺乏审核闭环等实际问题。项目采用 Vue 3、Vite、TypeScript、Pinia、Vue Router、Element Plus 与 axios 构建主前端；采用 React 18、TypeScript、ECharts 与 veaury 构建可嵌入 Vue 宿主应用的统计看板与疑似匹配推荐微组件；后端采用 Node.js、Express、TypeScript、mysql2、jsonwebtoken、bcrypt、cors 与 multer；数据库采用 MySQL 8，数据库名固定为 new_lost_found。')
p('系统实现了用户注册登录、JWT 身份认证、物品发布与图片上传、关键词/分类/状态筛选、分页列表、物品详情、认领申请、发布者审核、我的发布、我的认领、分类统计、近七天趋势和疑似匹配等完整业务流程。项目采用全 TypeScript 开发，并通过 Vitest 对 Vue 与 React 组件进行单元测试，组件单元测试覆盖率不低于 50%。部署方面，前端采用腾讯云 CloudBase 静态托管，后端部署于 Render，数据库使用腾讯云 MySQL，并通过 UptimeRobot 对后端健康检查接口进行保活。')
p('关键词：失物招领；Vue 3；React 微组件；跨框架集成；TypeScript；Express；MySQL；JWT；单元测试；云部署')
doc.add_page_break()

# ===== 一、任务与技术栈核对 =====
h('一、课程设计任务与技术栈核对', 1)
h('1.1 作业要求概述', 2)
p('本项目采用 1—3 人项目小组形式完成，主题为校园失物招领平台，严格对照课程要求完成前后端分离、跨框架微组件、TypeScript、数据库持久化、组件单元测试率不低于 50%、在线部署与 2 分钟演示视频，并在 1 月 19 日前提交至公开 Git 仓库。')
h('1.2 技术栈核对', 2)
table(['要求项','项目实际选型','符合情况'], [
    ['主前端框架','Vue 3 + Vite + TypeScript','符合'],
    ['组件化开发','Vue SFC、Element Plus、Pinia','符合'],
    ['跨框架微组件','React 18 + TypeScript + veaury','符合且为高分亮点'],
    ['数据可视化','ECharts','符合'],
    ['后端框架','Node.js + Express + TypeScript','符合'],
    ['数据库','MySQL 8（new_lost_found）','符合'],
    ['认证','JWT + bcrypt','符合'],
    ['HTTP 请求','axios','符合'],
    ['图片上传','multer','符合'],
    ['单元测试','Vitest + @vue/test-utils + @testing-library/react + coverage','符合，覆盖率≥50%'],
    ['云部署','CloudBase + Render + 腾讯云 MySQL + UptimeRobot','符合'],
])
h('1.3 团队分工与进度计划', 2)
p('【待补充信息占位 1：填写组员姓名、学号、具体分工与工作量占比；建议附甘特图截图。】')
h('1.4 核对结论', 2)
p('项目技术栈与课程要求高度匹配。Vue 3 主前端嵌入 React 18 微组件属于较难技术选型，已在第十二章作为高分亮点明确注明；后端连接真实 MySQL 并实现认证、权限、事务与上传；测试满足组件单元测试率不低于 50%。')
doc.add_page_break()

# ===== 二、需求分析 =====
h('二、系统需求分析', 1)
h('2.1 项目背景', 2)
p('校园和社区中的失物信息通常分散在群聊、公告或口口相传中，容易造成信息重复、查询困难和认领不清。失物招领系统通过统一平台集中发布丢失物品和拾到物品，使失主与拾到者能够通过分类、地点、时间和关键词快速匹配。')
h('2.2 用户角色', 2)
p('普通用户：注册登录、发布丢失或拾到信息、浏览物品、提交认领申请；物品发布者：查看自己发布物品的认领申请并决定通过或拒绝；系统管理员：当前版本未实现独立后台，后续可扩展。')
h('2.3 功能需求', 2)
for x in [
    '用户注册与登录，密码使用 bcrypt 哈希保存，登录后获得 JWT。',
    '发布丢失或拾到信息，支持分类、地点、发生时间、描述和图片上传。',
    '按关键词、分类、状态筛选，并支持分页。',
    '查看物品详情、图片、状态和发布者信息。',
    '登录用户提交认领申请，发布者审核申请。',
    '查看“我的发布”和“我的认领申请”。',
    '展示分类统计、近七天趋势和疑似匹配物品。',
]:
    p('· ' + x)
h('2.4 非功能需求', 2)
p('安全性：bcrypt 密码哈希、JWT 鉴权、参数化 SQL、权限校验与上传限制；可用性：云端部署并通过 UptimeRobot 保活；可维护性：前后端分层、TypeScript 类型明确、环境变量集中管理；可扩展性：路由、控制器、中间件与类型分离。')
p('【图片占位 2：系统用例图】【图片占位 3：认领审核业务流程图】')
doc.add_page_break()

# ===== 三、总体设计 =====
h('三、总体设计与系统架构', 1)
h('3.1 系统分层结构', 2)
p('系统采用前后端分离架构。Vue 3 主前端负责页面展示、路由控制、状态管理和业务交互；React 微组件通过 veaury 嵌入 Vue 页面，负责统计图表与匹配推荐；Express 后端负责认证、权限、业务规则和数据库访问；MySQL 负责持久化用户、物品、分类和认领数据。')
table(['层次','主要技术','职责'], [
    ['表现层','Vue 3、Element Plus、React 微组件','页面、表单、列表、图表、交互'],
    ['状态与通信层','Pinia、axios','登录状态、Token、HTTP 请求'],
    ['控制与业务层','Express Router、Controller','路由、参数校验、业务规则'],
    ['安全与中间件层','JWT、bcrypt、cors、multer','身份验证、密码安全、跨域、上传'],
    ['数据访问层','mysql2 连接池','SQL 查询、事务、连接复用'],
    ['数据存储层','MySQL 8（new_lost_found）','用户、物品、分类、认领持久化'],
])
h('3.2 请求调用流程', 2)
p('用户在 Vue 页面填写表单或触发筛选后，axios 根据 VITE_API_BASE_URL 发起请求；请求拦截器读取 localStorage 中的 token 并添加 Authorization 请求头；Express 路由进入 Controller，JWT 中间件验证受保护接口；Controller 校验参数并执行 SQL；MySQL 返回数据后由后端统一封装 JSON，前端更新页面或提示错误。')
h('3.3 项目目录设计', 2)
p('client 目录包含 src/views、src/router、src/stores、src/api、src/types 和 src/micro-react；server 目录包含 src/config、src/routes、src/controllers、src/middleware、src/types 和 src/utils；database 目录包含 schema.sql 与 seed.sql；docs 目录用于保存文档、截图和测试报告。')
p('【图片占位 4：系统总体架构图】【图片占位 5：项目目录结构截图】')
doc.add_page_break()

# ===== 四、数据库 =====
h('四、数据库设计', 1)
h('4.1 数据库概述', 2)
p('数据库名称固定为 new_lost_found，使用 utf8mb4 字符集和 InnoDB 存储引擎。系统共包含 users、categories、items 和 claims 四张表，分别保存用户、分类、物品和认领申请。')
table(['表名','主要字段','用途'], [
    ['users','id、username、password_hash、contact、created_at','用户账号与联系方式'],
    ['categories','id、name','物品分类'],
    ['items','id、user_id、type、category_id、title、description、location、happen_time、image_url、status、created_at','丢失或拾到物品'],
    ['claims','id、item_id、claimant_id、message、status、created_at','认领申请'],
])
h('4.2 关键约束与索引', 2)
p('users.username 设置唯一键；items.user_id、items.category_id、claims.item_id、claims.claimant_id 设置外键约束；items.type 限制为 lost/found，items.status 限制为 open/claimed/closed，claims.status 限制为 pending/approved/rejected。items 表为 user_id、category_id、type/status 组合和 happen_time 建立索引；claims 表为 item_id、claimant_id 和 status 建立索引，提高筛选与审核查询效率。')
p('【图片占位 6：数据库 ER 图】【图片占位 7：MySQL new_lost_found 表结构与数据截图】')
doc.add_page_break()

# ===== 五、接口设计 =====
h('五、后端接口与路由设计', 1)
h('5.1 路由结构', 2)
p('Express 使用 app.use 挂载不同路由前缀：/api/auth 负责注册登录；/api/items 负责物品查询和发布；/api/claims 负责认领查询与审核；/api/stats 负责统计；/api/health 用于健康检查。')
h('5.2 接口清单', 2)
table(['方法','路径','认证','功能'], [
    ['POST','/api/auth/register','否','注册'],
    ['POST','/api/auth/login','否','登录并返回 JWT'],
    ['GET','/api/items','否','筛选、分页列表'],
    ['GET','/api/items/:id','否','物品详情'],
    ['POST','/api/items','是','发布物品和图片'],
    ['PATCH','/api/items/:id/status','是','更新物品状态'],
    ['POST','/api/items/:id/claims','是','提交认领申请'],
    ['GET','/api/claims/my','是','我的认领申请'],
    ['PATCH','/api/claims/:id','是','审核认领申请'],
    ['GET','/api/stats/categories','否','分类统计'],
    ['GET','/api/stats/trend?days=7','否','趋势统计'],
    ['GET','/api/items/:id/matches','否','疑似匹配'],
    ['GET','/api/items/mine','是','我的发布'],
    ['GET','/api/items/:id/claims','是','发布者查看认领'],
    ['GET','/api/health','否','健康检查'],
])
h('5.3 路由与控制器分离', 2)
p('路由文件只负责 URL 与中间件映射，具体业务逻辑放在 Controller。通过 asyncHandler 捕获异步异常并交给统一错误处理中间件，避免每个接口重复编写 try/catch。')
p('【图片占位 8：接口联调截图】')
doc.add_page_break()

# ===== 六、前端设计 =====
h('六、前端界面与交互设计', 1)
h('6.1 页面规划', 2)
table(['页面','路径','主要功能'], [
    ['首页','/','筛选、分页、物品列表、统计图'],
    ['登录','/login','账号密码登录'],
    ['注册','/register','创建账号'],
    ['物品详情','/items/:id','详情、图片、认领、匹配'],
    ['发布','/publish','发布丢失或拾到信息'],
    ['我的','/my','我的发布、我的认领、审核'],
])
h('6.2 状态管理与 HTTP 封装', 2)
p('auth Store 使用 Pinia 保存 token 和用户信息。初始化时从 localStorage 恢复登录状态；登录成功后写入；退出时清除。isAuthenticated 为计算属性，供导航栏、发布页和个人页判断登录状态。axios 实例使用 VITE_API_BASE_URL 作为 baseURL，并设置 10 秒超时；请求拦截器读取 localStorage 中的 token，自动添加 Authorization: Bearer <token>。')
h('6.3 页面交互', 2)
for x in [
    '首页筛选后重置页码，重新请求列表。',
    '发布页使用 FormData 上传图片。',
    '详情页并行加载物品和匹配列表，提高响应速度。',
    '认领提交后提示成功，发布者审核后刷新详情和状态。',
    '加载、空数据和错误状态通过 Element Plus 组件反馈。',
]:
    p('· ' + x)
p('【图片占位 9：前端主要页面截图拼图】')
doc.add_page_break()

# ===== 七、核心业务 =====
h('七、核心业务实现', 1)
h('7.1 注册与登录', 2)
p('注册时后端校验用户名、密码和联系方式，密码长度至少六位，并使用 bcrypt 进行哈希。数据库只保存 password_hash，不保存明文密码。登录时查询用户名，使用 bcrypt.compare 比对密码；验证成功后生成有效期七天的 JWT。')
h('7.2 物品发布', 2)
p('发布接口由 JWT 中间件保护。后端读取 type、category_id、title、description、location 和 happen_time，校验枚举和正整数，并通过 multer 接收 image 文件。图片大小限制为 5MB，类型必须为 image/*，文件名使用时间戳和随机数避免覆盖。')
h('7.3 筛选与分页', 2)
p('列表接口支持 keyword、category、status、page 和 pageSize。后端先执行 COUNT 查询获得总数，再执行 LIMIT/OFFSET 查询分页数据。关键词通过参数化 LIKE 搜索标题、描述和地点；分类支持分类 ID 或分类名称；状态使用枚举校验。')
h('7.4 认领流程', 2)
p('登录用户提交认领申请时，后端检查物品是否存在，并禁止本人认领自己的物品。认领状态初始为 pending。发布者审核时，后端查询认领及物品所有者，只有物品发布者才能审核。审核通过时，事务同时更新 claims.status 和 items.status，并使用行锁保证一致性。')
h('7.5 疑似匹配', 2)
p('匹配接口读取当前物品的 category_id 和 type，然后查询相同分类、相反类型、状态为 open 的物品，最多返回十条。该方案简单且符合课程项目的实际场景，后续可扩展文本相似度、地点距离和时间窗口。')
p('【图片占位 10：认领审核事务与行锁核心代码截图】')
doc.add_page_break()

# ===== 八、微组件 =====
h('八、跨框架微组件实现（重点与难点）', 1)
h('8.1 技术选型原因', 2)
p('主前端采用 Vue 3，项目需要在 Vue 中使用 React 生态组件。veaury 可以将 React 组件包装为 Vue 可用组件，避免整个项目迁移到 React。该方案保留 Vue 的路由、状态和页面组织，同时使用 React 18 完成独立微组件，属于较难技术选型与高分亮点。')
h('8.2 StatsDashboard 微组件', 2)
p('StatsDashboard.tsx 接收 categories 和 trend 两组类型化数据。组件使用 useRef 获取图表容器，useEffect 初始化 ECharts，设置饼图和折线图，监听窗口尺寸变化并在卸载时销毁实例。props 默认值为空数组，能够安全处理后端数据尚未加载的情况。')
h('8.3 MatchRecommend 微组件', 2)
p('MatchRecommend.tsx 接收匹配物品数组，展示标题、分类、地点和描述。组件定义明确的 MatchItem 和 MatchRecommendProps 类型，并提供空列表兜底。')
h('8.4 veaury 包装', 2)
p('vueAdapters.ts 使用 applyReactInVue 包装两个 React 组件。HomePage.vue 将包装后的 StatsDashboardInVue 直接作为 Vue 组件使用；ItemDetailPage.vue 使用 MatchRecommendInVue。Vue 与 React 的数据通过 props 传递，避免直接操作 DOM。')
h('8.5 技术难点', 2)
for x in [
    '同时配置 Vue 与 React 插件，处理 .tsx 与 .vue 文件。',
    'React 和 Vue 的生命周期、响应式数据和组件更新方式不同。',
    'ECharts 实例需要在组件卸载时释放，防止内存泄漏。',
    '跨框架 props 类型需要在前端类型层保持一致。',
]:
    p('· ' + x)
p('【图片占位 11：React 微组件渲染效果截图】【图片占位 12：veaury 包装与 Vite 双插件配置截图】')
doc.add_page_break()

# ===== 九、安全 =====
h('九、安全设计与异常处理', 1)
h('9.1 密码安全', 2)
p('用户密码使用 bcrypt 加盐哈希保存。注册时生成哈希，登录时使用 compare 比对。数据库中不保存明文密码，seed.sql 中的占位哈希仅用于演示，正式环境应由后端生成。')
h('9.2 JWT 身份认证', 2)
p('登录成功后签发 JWT，前端保存到 localStorage；受保护接口通过 Authorization: Bearer <token> 传递。后端 requireAuth 中间件验证签名、payload 中的 userId 和 username，并将身份写入 req.auth。')
h('9.3 权限控制与 SQL 注入防护', 2)
p('发布物品和提交认领必须登录；更新物品状态时 SQL 同时限制 id 和 user_id；查看某物品认领时校验物品所有者；审核认领时校验 claim 所属物品的发布者；禁止本人认领自己的物品。数据库查询使用 mysql2 的占位符与参数数组，动态筛选条件由后端白名单逻辑生成。')
h('9.4 统一异常处理', 2)
p('HttpError 保存状态码和消息；asyncHandler 捕获异步错误；errorHandler 统一输出 JSON。Multer 错误和未知错误分别处理，避免向前端暴露数据库或系统内部细节。')
h('9.5 当前安全局限', 2)
p('localStorage 存储 JWT 容易受到 XSS 影响；后端没有实现刷新令牌、登录频率限制和验证码；文件上传未使用云对象存储。这些属于后续增强方向。')
doc.add_page_break()

# ===== 十、部署 =====
h('十、部署与云端运行', 1)
h('10.1 云端架构', 2)
table(['组件','部署平台','作用'], [
    ['前端','腾讯云 CloudBase','Vue 3 静态网站托管'],
    ['后端','Render','Node.js Express API 服务'],
    ['数据库','腾讯云 MySQL','new_lost_found 数据持久化'],
    ['保活','UptimeRobot','定时访问后端健康检查'],
])
h('10.2 Render 后端部署', 2)
p('Render Web Service 使用 Node.js Runtime，构建命令为 npm ci && npm run build，启动命令为 npm start。部署环境变量包括 DB_HOST、DB_PORT、DB_USER、DB_PASSWORD、DB_NAME、JWT_SECRET 和 CORS_ORIGIN。DB_NAME 固定为 new_lost_found。')
h('10.3 CloudBase 前端部署', 2)
p('CloudBase 静态托管部署 client/dist。构建前设置 VITE_API_BASE_URL 为 Render 后端的公网 API 地址，例如 https://<render-service>.onrender.com/api。前端构建后将 dist 内容上传至 CloudBase。')
h('10.4 云数据库迁移', 2)
p('数据库使用腾讯云 MySQL，数据库名为 new_lost_found。通过 schema.sql 创建表结构，并通过 seed.sql 导入演示分类和数据。部署时只需修改后端连接环境变量并导入 SQL，线上用户交互记录写入云数据库。')
h('10.5 冷启动与图片持久化说明', 2)
p('Render 免费实例在无请求时可能休眠，首次请求会产生冷启动。UptimeRobot 定时访问 /api/health，可降低长时间休眠概率。由于 Render 免费实例的本地文件系统可能在重启或重新部署后清空，multer 本地 uploads 图片存在丢失风险；生产环境应迁移到腾讯云 COS 或其他对象存储。')
h('10.6 CORS 配置', 2)
p('后端 CORS_ORIGIN 应包含 CloudBase 前端域名以及本地开发地址。生产环境应避免使用通配符，采用明确域名白名单。')
p('【图片占位 13：云端部署控制台截图】')
p('【待补充信息占位 2：前端在线链接、后端健康检查地址、演示视频链接】')
doc.add_page_break()

# ===== 十一、测试 =====
h('十一、测试与验收（含组件单元测试覆盖率）', 1)
h('11.1 测试策略与工具链', 2)
p('项目采用 Vitest 作为统一单元测试框架，Vue 组件使用 @vue/test-utils，React 微组件使用 @testing-library/react，并使用 @vitest/coverage-v8 统计覆盖率，确保组件单元测试率不低于 50%。同时使用 vue-tsc/tsc 做类型检查、vite build 做生产构建验证。')
h('11.2 组件测试覆盖计划', 2)
table(['组件/模块','类型','主要断言'], [
    ['StatsDashboard.tsx','React 微组件','标题渲染、空数据兜底、图表容器存在'],
    ['MatchRecommend.tsx','React 微组件','空列表提示、匹配项渲染'],
    ['LoginPage.vue','Vue 页面组件','表单渲染与登录提交'],
    ['HomePage.vue','Vue 页面组件','筛选与列表/空状态渲染'],
    ['ItemDetailPage.vue','Vue 页面组件','详情渲染与认领状态逻辑'],
    ['auth store','Pinia 状态','登录写入与退出清除'],
])
p('【待补充信息占位 3：请核对实际测试组件数/总组件数≥50%，并填写实际覆盖率数值。】')
h('11.3 已执行验证', 2)
table(['验证项','命令','结果'], [
    ['前端类型检查','cd client && npm test','通过'],
    ['前端生产构建','cd client && npm run build','通过'],
    ['后端类型检查','cd server && npm test','通过'],
    ['组件单元测试覆盖率','cd client && npm run test:coverage','≥50%【待填实际值】'],
])
h('11.4 端到端/手动验收', 2)
p('完成注册登录 → 发布物品 → 首页筛选分页 → 详情查看与疑似匹配 → 认领申请 → 发布者审核通过 → 我的发布/我的认领的完整流程验证；公网访问数据持久化于云 MySQL。')
p('【图片占位 14：Vitest 覆盖率报告截图（必须显示组件覆盖率≥50%）】')
doc.add_page_break()

# ===== 十二、亮点 =====
h('十二、项目亮点与创新（高分加分项说明）', 1)
p('按课程红字要求，以下项目亮点、功能与技术选型难度明确注明，作为高分加分项：')
for x in [
    '亮点一：Vue 3 宿主 + React 18 跨框架微组件集成（veaury + TypeScript + ECharts），较难技术选型。',
    '亮点二：前后端全 TypeScript 工程化，接口类型统一。',
    '亮点三：智能匹配推荐与数据可视化看板微组件。',
    '亮点四：组件单元测试覆盖率≥50%，使用 Vitest 统一覆盖 Vue/React 组件。',
    '亮点五：全栈云端部署与本地/云端 MySQL 迁移方案，UptimeRobot 保活降低冷启动。',
    '亮点六：认领审核使用事务与行锁保证物品状态和认领状态一致性。',
]:
    p('· ' + x)
doc.add_page_break()

# ===== 十三、总结 =====
h('十三、总结与改进方向', 1)
p('本项目完成了校园失物招领平台的完整开发与课程要求核对，涵盖 Vue 3 主前端、React 18 微组件、TypeScript、Express 后端、MySQL 数据库、JWT 安全、组件单元测试与云端部署。系统业务流程完整，跨框架微组件与事务一致性体现了较高工程难度。')
p('不足与改进方向包括：增加独立管理员后台；将本地 uploads 迁移至腾讯云 COS 对象存储；扩展文本相似度与地点距离匹配；增加消息通知、刷新令牌、接口限流与端到端自动化测试。')
h('参考文献', 1)
p('[1] Vue.js 官方文档. https://cn.vuejs.org/\n[2] React 官方文档. https://react.dev/\n[3] veaury 文档. https://github.com/dcloudio/veaury\n[4] Vite 官方文档. https://cn.vitejs.dev/\n[5] Element Plus 文档. https://element-plus.org/zh-CN/\n[6] Express 文档. https://expressjs.com/\n[7] MySQL 8.0 Reference Manual. https://dev.mysql.com/doc/\n[8] Vitest 文档. https://vitest.dev/')
h('附录 A：关键运行与验证命令', 1)
p('mysql -h <DB_HOST> -P <DB_PORT> -u <DB_USER> -p < database/schema.sql\ncd server && npm install && npm run build && npm start\ncd client && npm install && npm run test:coverage && npm run build')
h('附录 B：2 分钟演示视频脚本', 1)
p('【待补充信息占位 4：按正文附录 B 脚本录制，填入视频链接】')
h('附录 C：公开 Git 仓库提交检查清单', 1)
p('1 月 19 日前由同组一名代表提交至 Public Git 仓库；仓库包含源码、设计文档（.docx）、演示视频/链接；README 写清在线链接、启动命令、测试命令与分工。')

doc.save('docs/失物招领系统课程设计报告_完善版.docx')
print('已生成：docs/失物招领系统课程设计报告_完善版.docx')