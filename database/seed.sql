USE new_lost_found;

-- 4 个基础分类。
INSERT INTO categories (id, name) VALUES
  (1, '证件'),
  (2, '电子产品'),
  (3, '书籍文具'),
  (4, '其他');

-- password_hash 是 bcrypt 生成的占位值；正式数据应由后端 bcrypt 生成并写入。
INSERT INTO users (id, username, password_hash, contact) VALUES
  (1, 'demo_user', '$2b$10$N9qo8uLOickgx2ZMRZoMyeIjZAgcfl7p92ldGxad68LJZdL17lhWy', 'demo@example.com'),
  (2, 'demo_finder', '$2b$10$N9qo8uLOickgx2ZMRZoMyeIjZAgcfl7p92ldGxad68LJZdL17lhWy', 'finder@example.com');

INSERT INTO items (
  id,
  user_id,
  type,
  category_id,
  title,
  description,
  location,
  happen_time,
  image_url,
  status
) VALUES
  (1, 1, 'lost', 1, '遗失学生证', '蓝色卡套中的学生证，姓名已模糊。', '图书馆一楼', '2026-12-20 14:30:00', NULL, 'open'),
  (2, 2, 'found', 2, '拾到无线耳机', '白色无线耳机，收纳盒上有小号贴纸。', '教学楼二楼', '2026-12-20 16:10:00', NULL, 'open'),
  (3, 1, 'lost', 3, '遗失笔记本', '绿色封面笔记本，内有课程笔记。', '食堂附近', '2026-12-21 12:00:00', NULL, 'closed');

INSERT INTO claims (id, item_id, claimant_id, message, status) VALUES
  (1, 2, 1, '耳机盒上的贴纸与我的一致。', 'pending'),
  (2, 1, 2, '我在图书馆捡到过类似学生证。', 'rejected');