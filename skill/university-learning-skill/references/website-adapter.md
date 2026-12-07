# 当前网站适配规范（University Learning）

本文件是网站发布与登记的项目适配规范。它记录此前交接中检查过的 `university-learning-main.zip` 源码快照；该源码快照不在本次 2.2.0 Skill 包中，因此以下页面数量、目录和配置属于历史基线，首次实际操作前必须重新检查仓库，不得把旧目录假定为永远不变。

> **快照声明（重要）：本文件所有具体数字（如 43 个 HTML、SITEMAP 29 条）均为 2026-12-05 快照的审计参考，不是规范值。网站持续演进，任何任务必须以现场扫描的实际情况为准；发现快照与实况不一致时，以实况为准并向用户说明，不得按快照数字"纠正"实际网站。**

## 1. 已确认的网站基线

- 仓库：`hj-builds/university-learning`
- GitHub Pages 基址：`https://hj-builds.github.io/university-learning/`
- 源码压缩包目录名：`university-learning-main`（说明快照来自 `main` 命名的分支归档；不等于已验证 Pages 发布分支）
- 站点类型：静态 HTML/CSS/JavaScript；本次快照中未发现 `package.json`、Vite/React 配置、Jekyll 配置或 `.github/workflows/`。
- README 只有项目名称和一句个人课程/技术学习网站说明。
- 本次快照含 43 个 HTML 文件，`assets/js/site-nav.js` 的 SITEMAP 有 29 条内容页记录。
- 实际 GitHub Pages 发布源（branch/folder 或 Actions workflow）不在此源码快照内，必须在仓库 Settings → Pages / Actions 中核实；不得凭空生成 npm build 命令或声称已有 CI。

## 2. 当前目录约定

```text
index.html                         网站首页
overview.html                      学习内容总览（7 条学习线）
courses/
  index.html                       课程支线入口
  database/index.html              数据库系统目录
  compile/index.html               编译原理目录
  microcomputer/index.html         微机系统与接口目录
  websphere/index.html             IBM WebSphere 实验目录
tech/
  index.html                       技术栈支线入口
  java/index.html                  Java 开发目录
  git/index.html                   Git 版本控制目录
  cpp/index.html                   C++ OOP × 算法目录
assets/
  css/common.css                   目录页公共样式
  js/site-nav.js                   内容页底部上一篇/目录/下一篇导航与工具栏整理
manifest.json                      PWA manifest
sw.js                              Service Worker
```

**页面分层：**

1. 根 `index.html`：站点首页。快照中的 `<title>` 仍写着“现代化改版效果示意”，但页面内容是学习工作台首页；这属于可提示用户核实的元数据问题，未经用户确认不要擅自改名。
2. `overview.html`：课程和技术栈总览看板。新增学习线时通常需要更新这里。
3. `courses/index.html`、`tech/index.html`：两条支线的入口目录。
4. `courses/<slug>/index.html`、`tech/<slug>/index.html`：具体课程/技术栈目录。
5. 同目录下的内容 HTML：用户实际阅读的学习页面。

`学习总台·在线版.html`（约 26 MB）、`学习总台·分支版.html` 和“现代化改版效果示意”是旧总台/实验性存档。当前新内容默认进入上述普通静态网站目录，不再自动 base64 嵌入旧总台。

## 3. 两种内容页外壳，不得混用

| 页面类型 | Skill 模板 | 目标目录 | 构建参数 | 验收模式 |
|---|---|---|---|---|
| 课件逐页精讲 | `assets/web/shell.html` | `courses/<slug>/` | `--kind course --max-kb 2500` | `page_check.py --course` |
| 技术栈模块/全景/总结 | `assets/web/shell-academic.html` | `tech/<slug>/` | `--kind module/map/summary`，默认 `--max-kb 500` | `page_check.py` 默认模式 |

- 两个 shell 都使用 `@@CONTENT@@` 插槽，可由 `scripts/build.py --shell ...` 选择。
- 课件线内容使用 `## p01 页面标题` 形式，调用 `scripts/md2html.py --kind course`。
- 技术栈线继续使用 `## m01 模块标题 {main}` 形式，调用默认 `scripts/md2html.py`。
- 所有新内容页都要注入本网站导航脚本：`--site-nav ../../assets/js/site-nav.js`。内容页位于两层子目录，因此这个相对路径适用；如果页面层级改变，必须重新计算。
- 课件 shell 与技术栈 shell 的 DOM、目录和工具栏不同。不要把技术栈左侧 sticky 目录检查强加给课件 shell，也不要把旧总台 iframe/srcdoc 的结构放进普通内容页。

## 4. 新增或修改页面的登记顺序

### 只新增一篇内容页

1. 先读取目标目录的 `index.html`、同目录一篇相邻内容页、`assets/js/site-nav.js`。
2. 在 `learning-data/` 保存 Markdown 源文件、档案和必要图片；网站目录只放生成后的 HTML 与确实需要发布的资源。
3. 生成 HTML 到目标目录，文件命名遵循同目录现有风格。新版本优先新增 `-v2` 等版本后缀；只有用户明确要求替换时才覆盖。
4. 更新目标目录的 `index.html`，添加真实可访问的链接和准确描述。
5. 更新 `assets/js/site-nav.js` 中的 `SITEMAP`：
   - `g` 使用该学习线已有的分组名称；
   - `idx` 指向该线的 `index.html`；
   - `p` 使用相对仓库根目录的真实路径，保留原始 Unicode 文件名；
   - `t` 使用简短、可辨识的页面标题；
   - 新页面插入同一学习线的正确位置，不能让上一篇/下一篇跨到另一条学习线。
6. 验证目录页链接、上一篇/下一篇、返回目录、图片、移动端布局与控制台。
7. 需要改公共 CSS/JS 时，先评估影响所有页面；不得为了单页随意改全站公共样式。

### 新增一门课程或技术栈

- 新建 `courses/<slug>/index.html` 或 `tech/<slug>/index.html`。
- 更新 `courses/index.html` 或 `tech/index.html` 对应卡片。
- 更新 `overview.html` 中对应学习线、页面数和进度文案。
- 如果确实改变首页主入口，再更新根 `index.html`；不要把 `index.html`、`overview.html` 当成同一个页面。
- 新增的所有内容页都加入 SITEMAP。

## 5. 现有公共资源和行为

### `assets/css/common.css`

当前 7 个课程/技术栈目录页引用它，定义 `.topnav`、`.hero`、`.tabs`、`.list`、`.item` 等通用结构。新增目录页优先复用这些类，不要复制一套全新的目录 CSS。

根首页、`overview.html`、课程/技术栈总入口当前有较多内联 CSS；改动时以对应页面现有风格为准。

### `assets/js/site-nav.js`

- 文件内维护 `SITEMAP`，当前有 29 条内容页记录。
- 根据页面路径定位当前项，并在页面底部注入上一篇、所属目录跳转和下一篇。
- 左右方向键可翻同一学习线的上一篇/下一篇。
- 还会调整内容页编辑工具栏文字和按钮分组。
- 新增页面但不更新 SITEMAP，会造成页间导航缺失或顺序错误。

### PWA / Service Worker

- `manifest.json` 的 `start_url` 和 `scope` 都是 `./`。
- `sw.js` 当前缓存名为 `study-hub-v1`。
- HTML 请求采用网络优先，网络失败时回退缓存。
- 非 HTML 同源资源采用缓存优先，并会动态写入缓存。
- 修改 `assets/js/site-nav.js`、`assets/css/common.css` 或其他静态资源时，检查是否需要递增 `sw.js` 的 `CACHE_NAME`，避免用户继续命中旧缓存。
- 不要为每次普通 HTML 内容更新机械修改缓存名；HTML 已采用网络优先。
- PWA 缓存行为应在真实部署环境验证，不能只凭本地 file:// 检查断言。

## 6. 页面体积基线

本次快照中的普通技术栈页大多约 50–80 KB；资料型总结页约 90–150 KB。课件原图页因内嵌图片明显更大，最大约 2.12 MB。

因此：
- 技术栈/普通资料页默认上限 500 KB。
- 课件原图页使用 2500 KB 检查上限；超过时先检查是否可转 WebP、缩放或拆页，再决定是否需要用户确认更高上限。
- 不得将 500 KB 规则机械套用到课件原图页。
- 旧在线总台约 26 MB，是存档单文件，不作为新页面体积标准。

## 7. 学习记录与发布文件

默认把持续维护的 Markdown、课程档案、技术栈档案放在仓库根目录 `learning-data/`，与网站发布目录分开：

```text
learning-data/
  courses/<slug>/
    _course-profile.md
    notes/
    assets/
  tech/<slug>/
    _stack-profile.md
    design-card.md
    notes/
    refs/
    assets/
```

注意：如果仓库作为公开 GitHub Pages 源发布，`learning-data/` 中的文件可能也会被公开访问。**2026-12-06 起处理方式已确定**：仓库内只跟踪 `learning-data/README.md`，其余内容由 `.gitignore`（`learning-data/*` + `!learning-data/README.md`）排除，即本机私有。因此新克隆仓库里该目录只有 README、没有档案是**正常状态**，按"新线建档"处理，不要为了流程完整而补写空档案。若用户决定公开笔记，删掉那两行 gitignore 即可，本文件与 AGENTS.md 无需改动。

## 8. 部署与验证纪律

- `scripts/page_check.py` 使用 Playwright 启动 Chromium。执行环境若缺少浏览器，先尝试安装 Chromium（例如 `python -m playwright install chromium`）；若 Agent 环境不允许安装，必须把浏览器实测标记为“未执行”，不能把静态检查冒充为全绿。
- 本次源码快照没有 `.github/workflows/`，也没有 package/build 配置。它只能证明仓库内容是静态 HTML/CSS/JS，不能证明 Pages 当前使用哪个分支、哪个目录或哪条 Action。
- 发布前读取当前仓库真实配置。若 GitHub Pages 配置为从 `main` 根目录发布，新增文件通常随提交发布；若使用 Actions，则按现有 workflow 操作。
- 不得新建一套 workflow 或更改 Pages 来源，除非用户明确授权。
- 如果 Agent 只能修改本地仓库，交付时区分“本地文件已更新”“已推送仓库”“线上页面已验证”三个状态。
- 只有成功访问线上页面并确认新内容后，才能说“已上线”。

## 9. 每次任务开始前的项目体检

即使已经读取过本文件，也应检查当前仓库是否仍符合基线：

- 根目录是否仍有 `index.html`、`overview.html`、`courses/`、`tech/`、`assets/`；
- `site-nav.js` 的 SITEMAP 与实际内容页是否一致；
- 目标目录页是否已存在、是否有同类页面；
- `sw.js` 的缓存版本和缓存策略是否变化；
- GitHub Pages 发布源/Actions 是否可读取；
- 是否出现新构建工具或框架。

如果发现差异，以当前仓库为准，并先向用户说明差异，再修改 Skill 中的项目适配信息。

## 10. 交接记录中的视觉与功能基线（待复核）

此前交接记录称，用户确认的方向为现代学习平台、支持亮色/暗色主题、信息密度适中；当时源码观察包括蓝色现代首页、卡片式课程目录、数据库/编译原理等理论阅读页、具有独立布局的 WebSphere 实验页和不同风格的技术实践页。以上是设计讨论和历史源码观察，不代表本次已重新打开或检查线上网站。

交接还要求迁移前识别并保护实际存在的阅读进度、固定工具栏、目录、页内搜索、图片查看、字号调整、页面编辑/本地保存/导出、前后页、键盘快捷键、移动端菜单以及 PWA/Service Worker 行为。每项功能是否存在必须逐页扫描确认；未检查时标记未知，不得声称已经保留或通过回归。

实际改造按 `site-unification.md` 的五阶段流程进行。不得把某一页面的装饰风格或交互直接扩散到全站；先验证当前页面类型与共享依赖，再定义设计 token 和专用模板。

## 11. 讲解页基准迁移状态（2026-12-06 建立，随仓库更新）

`assets/css/lesson-page.css` + `spec/lesson-page-design.md` 目前只覆盖少数页面。**本清单是唯一准，勿凭 spec 里的数字判断。**

### 已接入 `lesson-page.css` 的页面（6 / 36）

| 页面 | 体裁 |
|---|---|
| `courses/compile/自底向上语法分析概述·图文精讲-v2.html` | `body.lesson-redesign.slide-lesson`（课件图文） |
| `courses/compile/LR(0)方法一·LRSM0状态机-v2.html` | `body.lesson-redesign.slide-lesson`（课件图文） |
| `courses/compile/LR(0)方法二·分析表与驱动程序-v2.html` | `body.lesson-redesign.slide-lesson`（课件图文） |
| `courses/database/数据库系统·02-关系模型.html` | `body.lesson-redesign.text-lesson`（文本讲解） |
| `courses/database/数据库系统·06-SQL中级-v2.html` | `body.lesson-redesign.slide-lesson`（课件图文） |
| `courses/database/数据库系统·07-SQL高级-v2.html` | `body.lesson-redesign.slide-lesson`（课件图文） |

06 / 07 两页带 `data-source-lang="en"`，并已配齐逐页中文翻译块（`sec-trans`）：39 与 67 块，图数与翻译块数相等。

### 未接入（30 页，按目录）

- `courses/compile/` 6 页（含 4 个归档页）
- `courses/database/` 9 页（01/03/04/08/Ch3 + 05 旧版 + 05-v2 + 06、07 的旧版）
- `courses/microcomputer/` 2 页、`courses/websphere/` 2 页
- `tech/` 11 页（git 6、java 3、cpp 2）

仍用外壳内联 CSS（`shell.html` / `shell-academic.html` 产物）。

例外说明：`数据库系统·05-SQL基础-v2.html` 是用户自建的学术风外壳（`<body>` 无 `lesson-redesign` 类、不引 `lesson-page.css`），不是本基准的产物，不计入迁移债。它同样含 57 张英文课件图但没有翻译块 —— 若要收敛到 v2.2 口径，需补 `.sec-trans`。

### 推进规则

- 不搞"全站一次性换肤"。改某页内容时，若该页属于读型长文，顺手迁到 `lesson-page.css` 并更新本表；否则不动。
- 迁一页就把该页从"未接入"移到"已接入"，并注明体裁。账目必须与实际一致。
- 迁移后必须跑 `page_check.py`（课件页加 `--course`）。

### 归档页登记策略（同日起生效）

- `courses/compile/自底向上语法分析概述·图文精讲.html`（被 `-v2` 取代）、`自底向上语法分析概述·阅读风预览.html`（风格预览）不再进主线链条，登记到 SITEMAP 的独立分组 `编译原理·历史版本`，并在 `courses/compile/index.html` 的「历史版本」区给出入口。
- 通用规则：**被新版本取代的旧页，用独立 `g` 分组登记 + 目录页归档区入口**，不得混进主线 `prev/next`，也不得删除（版本策略是"新增不覆盖"）。
- 2026-12-07：`数据库系统·06-SQL中级` / `07-SQL高级` 按同一规则重做为 `-v2`，旧页移入独立分组 `数据库系统·历史版本`，目录页 `courses/database/index.html` 加归档区入口。

### 体例迁移待办（2026-12-06 实测登记）

用 `page_check.py` 全站扫一遍（31 个内容页，23 通过）后剩下的体例问题，**不是内容缺陷，是布局遗留在旧模板**：

| 页面 | 现状 | 过检查需要 |
|---|---|---|
| `tech/git/01-M00-M01-起步-v1`、`01-终局与版本控制-v1`、`02-M02-M05-从安装到撤销-v1`、`03-M06-M09-分支到协作闭环-v1` | 有 `nav.toc`，但不在 `.layout` 内、非 sticky 左栏 | 迁到 `shell-academic.html` 结构 |
| `tech/java/01`、`02`、`03` | 同上（01/02 的导出函数字符串拼接 bug 已单独修掉） | 同上 |

处理顺序按 `site-unification.md` 分批：先迁一页做样板 → 验证 → 再批量。**不要为了通过检查做全站换肤。**

`courses/compile/自底向上语法分析概述·阅读风预览.html` 的 `nav#chapbar`（top:0）是**存档页已知例外**：它是版式试验稿，改吸顶位置就改掉了它要展示的东西。
