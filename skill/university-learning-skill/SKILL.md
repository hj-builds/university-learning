---
name: 大学学习
description: 面向不同 Agent 的大学学习引擎，包含课件课程、理论课程、实验指导、技术栈实践四种可组合模式；支持英文课件逐页原文+完整中文翻译、动态深度讲解、网页与 Markdown 双轨归档；并支持学习网站接管与维护、旧站统一改造、页面制作与登记、Git/GitHub Pages 部署协作、跨 Agent 能力适配与安全交付。
version: 2.3.0
---

# 大学学习（跨 Agent 学习与网站协作引擎）

> 一切学习内容 = **一份适配现有网站的图文精讲网页（读）** + **一份持续合并的 md 学习笔记（留）** + **一份档案（接续状态）** + **网站目录与页间导航登记（可从现有网站找到）**。
> 由课件学习与技术栈学习流程合并，并在 2.2.0 中扩展为理论课程、双语课件与实验指导等多模式学习引擎；2.3.0 增加跨 Agent 能力适配、网站接管、旧站统一改造和分阶段交付流程。

---

## 一、学习模式路由（第一动作：识别任务）

| 用户任务 | 模式 | 主要规范 |
|---|---|---|
| 上传 PPT/PDF，逐页学习课程 | **课件课程模式** | `references/teaching-course.md`、`references/course-page-format.md` |
| 学习数据库原理、编译原理等理论课程 | **理论课程模式** | `references/teaching-theory.md` |
| DB2、WebSphere、实验报告、软件界面操作 | **实验指导模式** | `references/teaching-lab.md` |
| 从零学习 Python、框架、开发技术 | **技术栈实践模式** | `references/teaching-tech.md`、`references/intake.md` |
| 理论课件 + 实验/工具任务混合 | **组合模式** | 按知识点切换理论讲解与实验指导，不重复建档 |
| 检查、接管或维护已有学习网站 | **网站接管/维护模式** | 先检测当前 Agent 能力，再扫描仓库并建立网站档案；按风险分阶段执行 |
| 统一视觉、迁移旧页面或建立新页面模板 | **网站统一改造模式** | 先审计和制定计划；保留页面类型差异、内容、路径、导航、资源和功能 |

先识别主模式，必要时叠加辅助模式。用户明确当前学习任务时，不重复要求选择模式。模式只决定教学方法，不改变原有课程顺序、档案和网站归档规则。

**网站任务第一步：** 读取 `references/agent-capability.md`，确认本会话实际可用的文件、仓库、浏览器、终端、GitHub 和部署能力。Skill 只提供规则与流程，不会授予这些权限。首次接触网站时再读取 `references/site-takeover.md`；已有网站改造读取 `references/site-unification.md`、`references/site-quality.md` 和 `references/site-operations.md`。未完成只读审计与计划、未获得所需确认前，不执行批量写入、删除、重命名、推送或部署。

### 旧版产线路由（兼容）



| 用户说的话 | 产线 | 入口动作 |
|---|---|---|
| "做成课件网页 / 图文精讲 / 继续学 XX 课" + 课件文件 | **课件线** | Phase 0 读课程档案接续 |
| "我想学 XX 技术 / XX 开发怎么入门 / 搭学习路线" | **技术栈线** | 铁律一：先出 3–5 候选卡 |
| 两者都有（如上传技术书要系统讲解） | 技术栈线 | 书进 `refs/`，走候选门 |

判线只判一次，之后档案里记着，不再重复问。

---

## 二、公共底盘（两线共用，不可违反）

### 1. 顺序锚定
课件/模块按老师或设计好的推进路径排列，不重组、不调序。需引用后文概念时标注"先记结论，P23 详述"。

### 2. 规范优先于通用知识
同一知识点不同教材的符号、术语可能完全不同。课件线先提取**课程规范卡**（见 `references/spec-card.md`），用户过目后才开工；冲突以课件为准，课件没写的标 `[延伸]`。技术栈线同理：**用户选定的路线优先于主流推荐**，差异只提示一次。

### 3. 超纲允许，但必须标记
- 课件线：`[超纲]` 标签或脚注"课件未讲，延伸补充"
- 技术栈线：`[后置→Mxx]` 标签，进后置池，禁止当场展开（"进度内讲解"）

### 4. 教学风格：按知识类型选择讲法

默认使用清晰、自然、循序渐进的中文教学表达：先说明为什么学，再讲是什么、如何运作，最后通过例子验证。准确概念优先于类比；类比后必须回到专业表述。理论课按难度动态调整深度，实验课按 GUI/命令实际步骤推进，技术栈课程通过最小实践闭环学习。

统一教学原则见 `references/recipe.md`；理论课见 `references/teaching-theory.md`；课件课见 `references/teaching-course.md`；实验课见 `references/teaching-lab.md`；技术栈见 `references/teaching-tech.md`。

### 5. 双轨规则
md 是唯一真源（我维护，追问就地合并）；网页给用户读/改（他删掉的最终不进总结）。同名文件带版本号，不覆盖旧版。

### 6. 追问循环
先答（不阻塞学习）→ 后留痕（Q 编号全局连续，就地插入笔记正文）→ 理解偏差写入档案薄弱点清单。回写标准只有一条：能否减少下次重新理解的成本。

### 6.5 网页风格可选项（2026-12-01 新增）
整合页/复盘/资料型长文页面可选「学术报告风」（用户 2026-12-01 明确认可）：衬线标题、左侧 sticky 目录（top ≥38px，自带 scroll-spy）、蓝条代码块、斑马纹表格、:::goal/gate/badge 块映射。完整 CSS 与骨架规范见 `references/web-style-academic.md`。**2026-12-07 起学术风是全站唯一外壳**：课件逐页精讲、技术栈、实验复盘一律使用同一套外壳内联 `templates/base-style.css`，`assets/css/lesson-page.css` 与 `body.lesson-redesign` 退役；页面底色纯白，禁用米黄纸张色（`spec/web-page-spec.md` §0.1）。
**可编辑版**：`assets/web/shell-academic.html`（学术风外壳，用户拍板：无「插入块」菜单、无右侧 rail）。编辑逻辑沿用原 shell 全套（contenteditable/删除手柄/撤销栈/localStorage 保存/导出/搜索/字号/所属目录返回），DOM 语义不变（section.blk + 原块类名），换肤不动 JS。回归项：改字/撤销/重做/保存→刷新/还原/搜索/删除手柄/导出/移动端溢出=0（2026-12-01 已全绿）。

### 7. 交付前自检清单（2026-11-22 确立；每次生成页面/更新网站目录后、发送链接前逐条跑，任一 ✗ 修完再交付）

> **2026-12-03 用户要求升级：排版事故后确立"脚本实测自检，全绿才交付"。统一入口 `scripts/page_check.py`（技术页默认 11 项浏览器实测；课件页使用 `--course` 跳过学术风专属目录检查并采用 2500KB 上限；包含双端溢出/重叠/坏图/占位符/乱码/顶部避让/控制台），任何网页先按页面类型选择检查模式并实测通过后才允许交付。学术风技术页使用左目录；课件页使用课件外壳，不强制要求左目录。`page_check.py` 依赖 Playwright + Chromium；缺少浏览器时须安装或明确报告“浏览器实测未执行”，不得冒称全绿。**

来源：2026-11-21~22 实际翻车记录，逐条沉淀。

1. **内容覆盖**：页面不出现"去看 PPT/课件"式指引；对应课件章的要点（定义、术语、记忆点、示例）须已提取进网页
2. **代码注释**：页面内所有代码块逐行/逐段带注释（用户 2026-11-22 硬性要求）
3. **乱码三查**：解码后的成品页全文 grep——a) Markdown 表格内 `|`（竖线符号如 `||` 放代码块，不放表格）；b) `\ufffd` 替换符；c) 残留转义 `\|`、`\u`、未渲染实体
4. **返回入口唯一**：新页面沿用当前网站页面外壳的返回行为；课程/技术页优先返回所属目录页，不得擅自添加第二个悬浮返回按钮。旧总台 iframe 的 `cw-close` 仅在用户明确维护旧总台时适用
5. **顶部避让**：手机端顶部交互控件 top ≥38px，桌面端 ≥8px；高度不超过 3px 的纯装饰进度条可贴顶，不能把它当作交互控件
6. **网站目录三项**：a) 课程/技术栈卡片链接指向真实目录页；b) `assets/js/site-nav.js` 的 SITEMAP 路径与实际页面文件一致；c) 页面标题、文件名、目录描述与实际产出一致
7. **构建自检**：md2html + build 输出 ✓；技术栈/资料页原则上 ≤500KB；含大量课件原图的课件页按现有站点基线单独评估，不因超过 500KB 就机械拆页
8. **移动端可点**：按钮有完整定位样式且 z-index 高于所在浮层（曾发生 ✕ 被 overlay 盖住隐形）

---

## 三、课件线流程（上传 PPT/PDF 时）

### Phase 0 建档
读 `learning-data/courses/<课程目录>/_course-profile.md`（模板 `assets/course-profile.md`）。"继续学 XX 课"→ 报告断点直接接续；新课 → 建档。

### Phase 1 提取（唯一入口 `scripts/ppt2slides.sh`）
字体映射防乱码（宋体→思源宋体等）+ 200DPI + `pdffonts` 质检无 DejaVu 兜底 + 逐页目检无豆腐块。失败降级：手动 soffice+pdftoppm，降级只说一次。

### Phase 2 压缩
WebP 1600px / 质量 82，优先内嵌单文件；课件页目标 ≤2.5MB，超出先压缩或拆分，不再套用旧总台 8MB 警戒线。

### Phase 3 网页轨

每页 = 原图 +（英文课件时必须增加完整中文翻译）+ 独立讲解块；易错点红框；公式居中；行号、编号、判定结论与原图逐页核对。英文课件默认桌面端原文与翻译并列、手机端上下排列；翻译逐页覆盖所有有学习价值的文字，包括图表和表格。详细规范见 `references/bilingual-content.md`。构建：`scripts/md2html.py --kind course` → `scripts/build.py --kind course --shell assets/web/shell.html --max-kb 2500 --site-nav ../../assets/js/site-nav.js`。

### Phase 4 笔记轨
K1–K4 部分两级结构（禁止一页一碎块），原文+讲解合并式。格式见 `references/note-format.md`。

### Phase 5 交付 + 网站登记
三件套一次给（网页+笔记+档案），说明画质结论、修正项、要点清单+一下一步，然后**执行第九节网站登记**。

### 可编辑外壳（B 模式）
`assets/web/shell.html`（课件线外壳）+ `scripts/md2html.py --kind course` + `scripts/build.py --kind course`；保留现有工具栏、编辑与导出行为；编辑不自动回写笔记，用户明说才合并。

---

## 四、技术栈线流程（"我想学 XX"时）

### 铁律一：候选由我给，选择由用户做
任何内容生成前必须先递 3–5 个带介绍的候选（是什么→做完手里有什么→门槛→周期→**路线分支**→默认达标画面），按"最快能做出东西"排序，第一个标「首选」。用户回编号即开工。流程见 `references/intake.md`，模板 `assets/stack-options.md`。选定写进档案「路线锁定」，与主流不同只提示一次，永久不再提。

### 铁律二：主链走通优先，支线一律后置
| 类型 | 判定 | 处理 |
|---|---|---|
| 🟢 主链 | 不学走不下去 | 讲透 + 关卡 |
| 🔵 支线 | 知道存在即可 | 一句话带过，`[后置→Mxx]` |
| 🟠 前置补丁 | 栈的前置，缺了卡死 | 单独成模块，只讲够用 20% |

硬指标：单页单模块新概念 ≤ 3。

### 铁律三：每个模块必须有动手关卡
做什么 → 应看到什么 → 不一样怎么办。没跑起来等于没学。

### 铁律四：版本锚定
动笔前 web 核对当前主流版本与官方路线，封面 chip 和页尾写**版本锚点 + 核对日期**。版本只用于确认"怎么装、装哪个、什么已废弃"，不推翻用户选定路线。

### 8 阶段工作流
0 候选确认（✋必过）→ 1 全景设计卡（✋用户逐条改完才写内容）→ 2 全景页 → 3 阅读提问（追问只进 md）→ 4 模块循环（✋每模块开工前一句话确认）→ 5 排障沉淀 → 6 阶段收口 → 7 归档 → 8 网站登记。

### 讲解配方（每模块页骨架）
① 定位（衔接上下）→ ② 操作（具体到点哪个按钮）→ ③ 讲解（直觉→难点→规范表述）→ ④ 后置（带 `[后置→Mxx]`）→ ⑤ 你的坑（仅真实上报，禁止预设）→ 末尾动手关卡 3–5 条。

### 构建
```bash
python3 scripts/md2html.py --md learning-data/tech/<栈>/notes/01-xxx.md --out _build/01-pages.html
python3 scripts/build.py --content _build/01-pages.html --title "…" --shell assets/web/shell-academic.html --out tech/<栈>/01-xxx-v1.html --kind module --site-nav ../../assets/js/site-nav.js
```
`--kind`：`map`（全景）/ `module`（严格）/ `summary`（只读）。自检 ✗ 不许交付。

### 网页规范
结构与交互按页面类型沿用现有网站模板；不得把旧总台的 iframe/srcdoc 结构套到普通站点页面。技术栈/资料页原则上 ≤500KB；课件原图页允许更大，但必须说明体积、检查加载体验并优先 WebP 压缩。

### 增强能力
环境体检（关卡附自检命令）、八股关联（求职向才开）、阶段验收项目、关卡 → quiz-mastery 正式复习。

### 「精通」判定
主链全绿 + 后置池清空（或标"暂不需要"）+ 能独立排错。结束时给「能力清单 + 还差什么」。

---

## 五、文件结构（学习记录与网站发布分离）

学习记录是持续维护的源文件；网站目录只放可发布页面和静态资源。默认在仓库根目录使用：

```text
learning-data/                    学习记录源文件（md/档案/设计卡）
  courses/<课程slug>/
    _course-profile.md
    <课件名>.md
  tech/<技术slug>/
    _stack-profile.md
    design-card.md
    notes/
    refs/
    assets/
courses/                           已发布课程网页
  <课程slug>/
    index.html
    <内容页>.html
tech/                              已发布技术栈网页
  <技术slug>/
    index.html
    <内容页>.html
assets/
  css/common.css
  js/site-nav.js
templates/                         页面起点（B 档手写用，仓库根）
  page-skeleton.html               骨架：nav.toc + 目录脚本 + 7 种内容块示例（含图+译文示范）
  base-style.css                   学术风基础样式（整段粘贴，含 .sec-* 实现）
index.html                         网站首页
overview.html                      学习内容总览
```

`learning-data/` 不得与 `courses/`、`tech/` 的发布页面混为一谈。构建脚本和临时文件放在 Skill 工作目录或临时目录，不要未经用户同意把生成器、缓存、截图塞进网站发布目录。若用户不希望原始 Markdown 随公开网站仓库发布，先确认私有归档位置，再采用仓库外记录目录；不得擅自假定隐私要求。

## 六、降级策略

| 能力 | 有 | 没有 |
|---|---|---|
| 脚本 | 走 md2html + build，自检兜底 | 手写单文件 HTML，仍守结构规范 |
| 联网 | 版本锚定 + 官方链接 | 标注"版本未核对，以本地安装为准" |
| 图片 | 截图插 assets/ | ASCII 结构树 / 表格代替 |
| 知识库 API | 不可用 → 本地归档 + 网站目录登记 | 说明原因，给本地路径 |
| ppt2slides | 唯一入口 | soffice+pdftoppm 手动；仍失败请用户导出 PDF/PPTX |

降级只说明一次，不反复解释。

---

## 七、禁止项

- ❌ 判线前就开工；没过确认门（候选卡/设计卡/规范卡）就写内容
- ❌ 反问"你想学什么技术栈"而不给候选清单
- ❌ 用户选 Java+XML 却讲 Kotlin+Compose（路线只提示一次）
- ❌ 调序课件页；一个模块页超 3 个新概念；只讲概念不给关卡
- ❌ 超纲/后置内容不带标记当场展开
- ❌ 教过期版本（必须版本锚定 + 核对日期）
- ❌ 外部字体/CDN/图片外链；手写 HTML 绕过脚本
- ❌ 生成成品页却不更新所属目录页和页间导航（漏登记 = 用户找不到）

---

## 八、2.2.0 教学质量规则

1. **理论课动态深度**：先判断知识点是术语、分类、机制、算法、公式、证明还是综合应用，再选择讲解结构和深度；不机械套用统一篇幅。具体见 `references/teaching-theory.md`。
2. **英文课件双语并排**：原始课件图与完整中文翻译同页同时显示，教学讲解另列；翻译覆盖图表、表格、流程图和图片中的学习性文字。具体见 `references/bilingual-content.md`。
3. **来源忠实**：课件/教材中的定义、符号、章节顺序和例题优先；延伸内容必须标注，不得将模型补充伪装为教材内容。
4. **实验 GUI 优先**：课程要求允许 GUI 完成的操作优先使用 GUI；逐步确认实际结果，不假设成功。
5. **教学与翻译分层**：忠实翻译、概念解释、延伸补充必须视觉和语义分开。

---

## 九、资源目录

```
scripts/ppt2slides.sh        课件高清提取（字体映射+200DPI+质检）— 课件线
scripts/extract_visuals.py   课件转图备用
scripts/md2html.py           统一 Markdown 转片段（默认技术栈 mNN；--kind course 使用课件 pN）
scripts/build.py             统一构建器（--shell 选择外壳；支持 course/module/map/summary）
scripts/page_check.py        浏览器实测验收（默认技术页；--course 课件页；--hub 旧总台）
assets/web/shell.html        课件线外壳
assets/web/shell-academic.html 技术栈线学术风外壳
assets/web/pages-template.md 内容片段写法示范
assets/course-profile.md     课程档案模板
assets/stack-profile.md      栈档案模板
assets/stack-options.md      候选卡模板
assets/design-card.md        全景设计卡模板
assets/templates/bilingual-slide.md 英文课件双语页模板
assets/templates/theory-lesson.md 理论课程知识点模板
assets/note-skeleton.md      md 笔记骨架
references/spec-card.md      课程规范卡（课件线）
references/intake.md         确认门/前置体检/版本锚定（技术栈线）
references/recipe.md         通用讲解骨架与关卡设计
references/teaching-course.md 课件课程模式
references/teaching-lab.md    实验与工具操作模式
references/teaching-tech.md   技术栈渐进实践模式
references/teaching-theory.md 理论课程动态深度讲解（2.2.0 新增）
references/bilingual-content.md 英文课件逐页完整翻译规范（2.2.0 新增）
references/note-format.md    笔记格式（公共）
references/merge.md          总结合并三色标签（公共）
references/website-adapter.md 网站结构适配规范（当前网站，唯一发布入口）
references/course-page-format.md 课件线 pN 页面格式与构建命令
references/hub-registry-legacy.md 旧版总台登记规范（仅用户要求维护旧总台时使用）
references/site-takeover.md    网站接管与只读审计（2.3.0 新增）
references/site-unification.md 旧站统一改造与分批迁移（2.3.0 新增）
references/site-quality.md     网站质量与回归验收（2.3.0 新增）
references/web-style-academic.md 学术风网页样式规范
```

---

## 十、当前网站登记（每次交付必做）

**默认交付入口是现有 GitHub Pages 网站，不是旧版单文件学习总台。** 当前网站路径、页面类型、登记顺序和验收规则，以 `references/website-adapter.md` 为准。

每新增或修改一页，必须按顺序完成：
1. 将 Markdown 源文件与课程/技术档案写入 `learning-data/`。
2. 将生成的 HTML 页面放入对应的 `courses/<slug>/` 或 `tech/<slug>/` 目录；保留现有命名风格和版本后缀，不覆盖旧版，除非用户明确要求替换。
3. 更新所属目录页 `courses/<slug>/index.html` 或 `tech/<slug>/index.html`。
4. 更新 `assets/js/site-nav.js` 的 `SITEMAP`，确保上一篇/下一篇只在同一学习线内连续。
5. 如新增课程或技术栈，更新对应上级目录（`courses/index.html` / `tech/index.html`）及 `overview.html`；仅在首页入口确实变化时才改根 `index.html`。
6. 对照实际仓库部署方式执行构建/发布；当前源码快照没有包含 GitHub Actions workflow 或 Pages 设置，不能凭空假设部署命令。
7. 检查所有相对链接、移动端布局、控制台、图片和 PWA 缓存行为；通过后才向用户交付网站 URL 与本次变更清单。

**旧版总台处理规则：** `学习总台·在线版.html`、`学习总台·分支版.html` 是存档入口，不再作为新内容默认登记目标。只有用户明确要求继续维护旧总台时，才读取 `references/hub-registry-legacy.md` 并执行旧的 base64 内嵌流程。不得同时把同一页面重复登记到新网站与旧总台。

**被新版本取代的旧页（2026-12-06 补）：** 版本策略是"新增不覆盖"，因此旧页会继续留在目录里。这类页**不删、不并回主线**：用独立分组名（如 `编译原理·历史版本`）登记进 SITEMAP，并在所属目录页的「历史版本」区给出入口与一句"已被 X 取代"的说明。混进主线 `prev/next` 会让读者以为它是最新内容。

**交付说明：** 给出实际网页 URL（使用仓库已确认的 Pages 基址与相对路径），列出新增/修改的页面、目录和导航文件，并说明检查结果。未完成部署或无法验证线上更新时，必须明确说“本地/仓库已更新，线上尚未验证”，不得声称已上线。

## 网站工作流（2.3.0 新增）

### 八模块职责

| 模块 | 负责内容 | 主要文件 |
|---|---|---|
| 1. 课程教学系统 | 课件、理论、实验、技术栈教学 | 本文件第二至九节及教学 references |
| 2. Agent 能力适配 | 检测当前工具、权限、执行路径和限制 | `references/agent-capability.md` |
| 3. 网站接管 | 仓库识别、只读扫描、网站档案与审计 | `references/site-takeover.md`、`assets/templates/site-profile.md` |
| 4. 网站生成与管理 | 页面生成、目录与页间导航登记、资源管理 | 本文件第九至十节、`references/website-adapter.md` |
| 5. 网站统一改造 | 设计系统、页面模板、分批迁移 | `references/site-unification.md` |
| 6. 质量保障 | 链接、内容、交互、主题、响应式和回归验收 | `references/site-quality.md`、`scripts/page_check.py` |
| 7. GitHub 与部署 | 仓库状态、发布来源、提交/推送/部署/线上验收 | `references/website-adapter.md`、`references/site-operations.md` |
| 8. 安全与恢复 | 高影响操作确认、变更记录、回退与失败处理 | `references/site-operations.md` |

模块可按任务组合。网站任务无需重做课程教学流程；教学页面任务仍必须沿用教学规范与网站登记规则。

网站任务必须与课程教学模式分流处理。按以下顺序开展，并在每个阶段报告真实状态：

1. **能力检测与边界确认**：列出当前可用工具、权限、不可用能力和替代路径。不得把 Skill 规则误称为已获得 GitHub、浏览器、终端或部署权限。
2. **只读接管与现状审计**：首次接触仓库时，核实仓库/网站身份，读取目录、页面、资源、脚本、导航和部署配置；记录页面类型、链接与交互功能。生成 `assets/templates/site-profile.md` 和 `assets/templates/site-audit-report.md` 对应的档案/报告。档案必须注明扫描日期和证据来源。
3. **方案与确认门**：展示目标、范围、页面分批顺序、风险、验收条件与回退方式。只读检查可继续；对删除、覆盖、批量重命名、公共组件大范围替换、部署配置变更、推送或部署等高影响动作，先取得用户明确确认。
4. **设计系统与页面模板**：从实际仓库提炼品牌色、排版、间距、组件、亮暗主题和响应式规则。统一品牌和共用组件，同时让目录页、理论阅读页、实验步骤页、编程实践页保留适合其学习任务的布局。
5. **小批迁移与回归**：每批先声明范围，再实施；检查课程内容、URL/文件路径、导航、图片和其他资源、键盘操作、搜索、阅读进度、编辑保存导出、主题和移动端。问题未解决前暂停扩大迁移范围。
6. **部署与线上验收**：区分本地文件变更、Git 提交、远端推送、平台部署和线上访问验证。只在实际完成对应步骤后报告完成；无法验证时列明未执行步骤及原因。
7. **持续维护**：网站结构变化后更新档案和设计系统记录；新页面复用现有模板、组件和导航机制，不以首次扫描结果替代后续检查。

详细步骤、输入输出和失败处理分别见 `references/agent-capability.md`、`references/site-takeover.md`、`references/site-unification.md`、`references/site-quality.md` 与 `references/site-operations.md`。项目定制信息必须以当前仓库为准；本 Skill 内的 `hj-builds/university-learning` 资料只作为示例，除非当前仓库检查再次证实，不得直接套用。
