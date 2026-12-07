## 2.3.0 修订三（2026-12-07，未升版本号）

**全站统一到学术风外壳，取消双基准。**

- `spec/web-page-spec.md` 升 **v2.3**：§一 由「两种合法骨架」改为「唯一骨架 + 两条产出方式」；新增 §0.1 配色硬约束（页面底色 `#ffffff`，禁用 `#faf9f6` / `#fdf9ee` / `#fdf8ec` 等米黄纸张色，语义只靠蓝/红/金色条）；红线 1 删除「讲解页可外链共享 CSS」的例外，改为 `style#base` + `style#page` 全内嵌。
- `assets/css/lesson-page.css` 删除；`spec/lesson-page-design.md` 改写为归档说明（记录废弃原因与吸收关系）。`body.lesson-redesign / slide-lesson / text-lesson` 全站清除，导出函数里的旧外壳 DOM 一并去掉。
- `templates/base-style.css` 改为唯一基准：`.note` / `.sec-goal` / `.banner` / `.badge.branch|patch` 的暖底全部改中性（详见 §0.1）；`img.shot` 补 620px / 52vh 上限与 `figure.shot-lg` 例外。
- 35 个内容页重建外壳：统一 `progress / toolbar / banner / toc / layout` DOM，补 `nav.toc` 与目录抽屉脚本，删除内容区自带的小目录（`.rail`）避免双目录；页头 `.eyebrow` → `.doc-type`、`.sub` → `.subtitle`。
- 历史页导出函数修三处：取 CSS 改为 `style#base + style#page`；`</body>` 插入点取最后一个；`#wrap` 闭合定位跳过 `<script>`。
- 课件图去掉 `loading="lazy"`（base64 内嵌本无网络收益，零尺寸会永不触发解码，被误判坏图）。
- `references/website-adapter.md` §11 由「迁移账目」改为「外壳统一状态 + 迁移三坑」。

# 更新记录

## 2.3.0 修订二（2026-12-07，未升版本号）

- `spec/web-page-spec.md` 升 **v2.2**：内容块 6 种 → 7 种，新增 `sec-trans`（英文课件中文翻译块）与 §2.7 的七条硬性要求（一图一译、按条目分条、术语首现双语、代码不翻译、原文不清标 `[原文不清]`、翻译与讲解分离、页面标 `data-source-lang="en"`）。这条要求原本只在 `references/bilingual-content.md`（原则）与 `course-page-format.md`（Markdown 口径）里，缺的是它在手写 HTML 讲解页上的落地形式。
- 课件原图收缩：`figure.shot img` 改为 `max-width: min(100%, var(--shot-max, 620px))` + `max-height: var(--shot-maxh, 52vh)`；需要整版大图时给 `figure` 加 `shot-lg`，或就地覆盖 `--shot-max`。
- `assets/css/lesson-page.css` 与 `templates/base-style.css` 同步实现 `.sec-trans`（含 `pre` 整段代码、`.tr-scroll` 横向滚动表格、纯代码条目去圆点）；`templates/page-skeleton.html` 增 s03「图 + 译文」示例，骨架说明由 6 种内容块改为 7 种。
- `scripts/page_check.py` 新增第 12 项双语校验：`data-source-lang="en"` 的页面要求「`figure.shot` 数 = `.sec-trans` 数」「每个翻译块至少含 `li`/`table`」「每张图后紧跟翻译块」。同时第 11 项排除站点导航栏 `nav.topnav`（吸顶 `top:0` 是其正确形态，原先四类目录页全被误判）。
- `references/website-adapter.md`：迁移账目随实际更新为 6 / 36，并登记 `05-SQL基础-v2`（用户自建学术风外壳，不计入迁移债、尚无译文块）为体例例外。

## 2.3.0 修订（2026-12-06，未升版本号）

只修"规范说了、仓库里没有 / 说了、实际不是"的不一致，不改教学流程。

- `scripts/page_check.py`：占位符检查改为正则，覆盖 `@@X@@` 与 `{{X}}` 未被替换的情形。原先只认 4 个固定串，`@@BASE_STYLE@@` 这类模板标记能蒙过自检。
- 仓库根新增 `templates/page-skeleton.html`、`templates/base-style.css`；`spec/web-page-spec.md` 升 v2.1（骨架分 A/B 两档、6 种内容块给出样式实现、红线 1 与红线 4 按实况校正、`site-nav.js` 能力边界写明、`scripts/` 路径改为相对 skill 目录）。`spec/lesson-page-design.md` 补「与 web-page-spec 的关系」段。
- `references/website-adapter.md`：第 7 节确定 `learning-data/` 的 gitignore 口径（只跟踪 README）；新增第 11 节记录讲解页基准迁移清单与归档页登记策略。
- `SKILL.md`：文件结构补 `templates/`；网站登记一节补"被新版本取代的旧页"处理规则。

## 2.3.0

- 保留 2.2.0 的课件、双语翻译、理论课程、实验指导、技术栈实践、归档和网页构建能力。
- 新增跨 Agent 能力检测与真实状态汇报规则，明确 Skill 本身不授予工具或权限。
- 新增网站首次接管流程：只读扫描仓库、页面、资源、链接、交互和部署配置，并建立可更新的网站档案与审计报告。
- 新增已有网站五阶段统一改造方法：审计、设计系统、页面模板、分批迁移、部署与线上验收。
- 新增旧页面保护、回归检查、变更确认、Git 恢复和部署状态分级规则。
- 新增通用安装指南、升级说明、验收清单及文件清单。
- 交接记录有完整升级设计，但此前的 2.3.0 文件级工作副本未能恢复；本版依据原始 2.2.0 与交接文档重新实施，未声称恢复不可见的既有文件修改。
- 修复 Windows 控制台输出勾号时的编码异常；网页检查器增加参数帮助、缺少 Playwright 时的明确提示，并将截图保存到系统临时目录。

## 2.2.0

- 新增理论课程动态深度教学规范，覆盖概念、分类、机制、算法、公式、证明和综合应用。
- 新增英文课件逐页双语规范：原始课件与完整中文翻译同页同时展示，桌面并列、移动端堆叠。
- 翻译要求覆盖图表、表格、流程图、图片标注等有学习价值的文字，并与教学讲解分层。
- 新增课件课程、实验指导、技术栈实践等模式化参考文件。
- 扩展课件 Markdown 格式，支持 `:::translation` 容器；更新课件外壳响应式双语样式。
- 保留 2.0.0 网站适配、脚本构建、自检和目录登记机制。

## 2.0.0

- 将默认交付方式改为更新现有 GitHub Pages 静态站点。
- 以源码快照确认的目录为准：`courses/`、`tech/`、`assets/css/common.css`、`assets/js/site-nav.js`。
- 新增 `references/website-adapter.md`，说明目录、SITEMAP、PWA 缓存和部署验证。
- 新增 `references/course-page-format.md`，定义课件线 `pN` 页面 Markdown。
- 扩展 `scripts/md2html.py` 支持 `--kind course`。
- 扩展 `scripts/build.py` 支持 `--kind course`、`--max-kb`、`--site-nav`。
- 旧版学习总台登记规范改为 Legacy。
