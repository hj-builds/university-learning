# 学习网站·网页制作规范（v2.3）

> **本文档的目标**：任何平台的 agent（ChatGPT / Claude Code / 其他）拿到本规范，不需要额外背景，就能产出与本站现有页面完全同款的学习网页。
> 站点：https://hj-builds.github.io/university-learning/
> 版本：v2.3 ｜ 2026-12-07 ｜ v2.2 于 2026-12-07 ｜ v2.1 于 2026-12-06 ｜ v2.0 定稿于 2026-12-05

**v2.3 修订（2 项，均为"统一口径"）**

1. **全站只保留一套外壳**（学术风）。`assets/css/lesson-page.css` 与 `body.lesson-redesign` 退役，所有内容页统一内联 `templates/base-style.css` + 同一套外壳 DOM。原先"讲解页允许外链共享 CSS"的例外一并取消——两种基样式并存，正是配色、目录、导出行为各不一致的根源。
2. **配色硬约束**：页面底色必须是 `#ffffff`，禁止米黄/暖白"纸张色"（`#faf9f6`、`#fdf9ee`、`#fdf8ec`、`#fffdf7` 等）。语义只靠左侧色条区分：蓝=补充、红=警示、金=目标。见 §0.1。

**v2.2 修订（2 项）**

1. **内容块从 6 种增到 7 种**，新增 `sec-trans`（课件中文翻译块），并立 §2.7 硬性要求：英文课件一图一译、按条目分条、翻译与讲解分离、页面标 `data-source-lang="en"`。来源是 `references/bilingual-content.md`（原则）与 `course-page-format.md`（Markdown 口径）——这条要求本来就有，缺的是它在手工 HTML 讲解页上的落地形式，此前 v2 的讲解页因此漏译。
2. **课件原图尺寸收缩**：`figure.shot img` 由「撑满内容宽 + 70vh」改为 `max-width: min(100%, 620px)` + `max-height: 52vh`，避免一屏只剩一张图。需要有整版大图时给 `figure` 加 `class="shot-lg"`。点图可放大，细节不丢。

**v2.1 修订（4 项，均为"规范说了、仓库里没有 / 说了、实际不是"的修正）**

1. `templates/page-skeleton.html` 与 `templates/base-style.css` 已随仓库提供，§0 第 1 步不再是死路。
2. §一 拆成 **A 档（外壳构建）** 与 **B 档（手写骨架）** 两条路径——原来只有一份"最小骨架"，照它写出来的页面会被 `page_check.py` 判为"左目录缺失"且不具备搜索/编辑能力。
3. §二 的 6 种内容块此前只有类名、没有任何样式实现；现由 `templates/base-style.css` 统一实现。
4. §三 红线 1、红线 4 与 §四 的"接入后自动获得"按实况校正：讲解页允许共享 CSS；`site-nav.js` 只补页间导航，搜索/编辑/导出来自外壳 JS。

---

## 0. 快速上手（TL;DR）

1. 选路径：**能跑 Python 脚本 → A 档**（`shell-academic.html` + `build.py`）；**只能手写 → B 档**（复制 `templates/page-skeleton.html`）
2. 内容只用 §二 的 7 种内容块（英文课件页另需 `sec-trans`，见 §2.7）
3. 过一遍 §三 的 9 条红线
4. 页面加 site-nav.js 一行 + 登记到 `assets/js/site-nav.js` 的 SITEMAP（§四）
5. 按 §五 跑自检（能跑代码走 A 档，否则 B 档手工清单）
6. 按 §六 完工定义交付：不能推送的 agent，把文件+改动清单交还用户

---

## 0.1 配色硬约束（v2.3）

页面要像**普通网页**，不像纸质书。三条硬规则：

| 规则 | 要求 | 反例 |
|---|---|---|
| 底色 | 页面 `background` 必须 `#ffffff`，正文 `#1a1a1a` | `#faf9f6`、`#fdf9ee`、`#fdf8ec` 这类暖白纸张色 |
| 语义 | 只允许三种语义色条：蓝 `#0d47a1`（补充）、红 `#b71c1c`（警示）、金 `#c9a227`（目标） | 自创第四种主色；用整块米黄底表达"重要" |
| 块底 | 提示块底色近白或浅灰蓝（`#f5f7fa` / `#fbfcfe`），靠左侧 3~4px 色条区分 | 整块黄底 + 深黄文字 |

理由：暖色纸张底在长文里持续压低对比度，截图与打印发灰；语义交给色条，读者扫一眼就知道是"补充"还是"警示"，不必依赖底色深浅。`templates/base-style.css` 已按此实现，改基准先改它，不要在单页覆盖。

---

## 一、页面骨架（唯一，禁止自创）

全站内容页共用**一套**外壳，DOM 与样式固定。产出方式有两条，区别只在"谁来写"：

- **A 档（能跑脚本）**：`scripts/build.py` + `assets/web/shell-academic.html`，内容由 md2html 填充插槽。
- **B 档（只能手写）**：复制 `templates/page-skeleton.html`，替换占位符。

两条路产出的 DOM 必须完全一致：

```html
<body [data-source-lang="en"]>
  <div class="progress" id="bar"></div>
  <div class="toolbar">…总台/搜索/字号/编辑/保存/导出…</div>
  <div class="banner" id="banner">…</div>
  <button class="tocfab" id="tocFab">☰ 目录</button>
  <div class="toc-mask" id="tocMask"></div>
  <nav class="toc-drawer" id="tocDrawer">…</nav>

  <div class="layout">
    <nav class="toc" id="tocNav"><div class="toc-title">目 录</div></nav>
    <main>
      <div class="wrap" id="wrap">
        <header>…</header>
        <section class="blk" id="s01">…</section>
      </div>
    </main>
  </div>

  <script src="../../assets/js/site-nav.js"></script>
  <script>/* 目录生成 + scroll-spy + 抽屉，勿删 */</script>
</body>
```

**样式挂载**（v2.3 硬性要求）：

```html
<head>
  <style id="base">/* templates/base-style.css 全文，禁止精简 */</style>
  <style id="page">/* 仅本页私有样式；没有就整块省略 */</style>
</head>
```

要点：

- 一个 `<h2>` = 一个 `section.blk`，`id` 依次 `s01、s02…`；顺序即目录顺序。
- 左侧目录与移动抽屉由脚本扫描 `section.blk[id]` 的 h2 生成，**页面里禁止手写目录 `<a>`**（手写会与自动生成双份）。
- 内容只写在 `section.blk` 内；`<header>` 只放类型标签、标题、导语、元信息行。
- `body` 不带 `lesson-redesign` / `slide-lesson` / `text-lesson` 等旧类。
- 旧页面迁移时，脚本重建外壳后**必须**用 `page_check.py` 复验——历史页的导出函数里常带 `<div`、`<style>`、`</body>` 字面量，盲改会截断 JS。

---

## 二、内容块：只用 7 种

所有讲解内容都在 `<section class="blk">` 内部，用以下 7 种子结构：

| 类名/形式 | 用途 | 视觉与结构要求 |
|---|---|---|
| `sec-p` | 正文讲解段 | 结构固定：概念一句话 → 严谨定义 → 1 个例子 → 1 个易错点。英文术语首现必须括号给原文 |
| `sec-code` | 代码块 | 蓝色左边框 + 等宽字体。**逐行/逐段注释（硬性要求）**；关键词大小写与原文一致，禁止改写 |
| `sec-table` | 对比/参数表 | 斑马纹表格，表头加粗 |
| `sec-note` | 补充说明 | 蓝底块，开头固定「**我的补充：**」 |
| `sec-warn` | 易错警示 | 红色系块，开头固定「**注意：**」 |
| `sec-goal` | 目标/自检 | 金色系块，用于章节开头的「本节你将…」或结尾的「学完自检」 |
| `sec-trans` | **课件中文翻译** | 浅蓝灰竖线 + 淡底，顶部一行「课件翻译 · 课件页 N」。**必须分条排版**（见 §2.7） |

### 2.7 英文课件必须逐页给中文翻译

来源：`references/bilingual-content.md`（原则）、`references/course-page-format.md`（Markdown 流水线口径）。本节是它们在**手工 HTML 讲解页**上的落地形式，两者口径一致。

**适用范围**：讲解页里出现的每一张英文课件原图（`figure.shot`）。中文课件页不受此约束。

**硬性要求**：

1. **一图一译，逐页对应**。图片后紧跟它的翻译块，不得两张图共用一块翻译，也不得整节只给一段概括翻译。
2. **按课件的条目结构分条，禁止写成整段**。课件是 3 个 bullet，译文就是 3 个 `<li>`；课件有子级缩进就嵌套 `<ul>`；课件是表格就给 `<table>`。判断标准很简单——**读者对照原图能不能一眼找到「这句译文对应图上哪一条」**。
3. **完整翻译有学习价值的文字**：标题、每条项目符号、表格（含表头与每个单元格）、代码与公式旁的解释、图注、箭头旁标注。版权水印与装饰性页眉页脚可略。
4. **术语首次出现写「中文（English term）」**，之后统一用中文译名；SQL 关键字、函数名、变量名、表名、API 名一律原样保留在 `<code>` 里，不翻译。
5. **原文看不清就标 `[原文不清]`，禁止猜写**。
6. **翻译与讲解分离**：翻译块只回答「原文说了什么」，紧接着的 `sec-p` 才回答「这意味着什么、为什么」。两块不得混写。
7. **页面必须声明原课件语言**：英文课件页写 `<body class="lesson-redesign slide-lesson" data-source-lang="en">`。`page_check.py` 第 12 项据此校验「图数 = 翻译块数」「翻译块必须有 `li`/`table`」「每张图后紧跟翻译块」。不标这个属性 = 自检形同虚设。

**结构模板**：

```html
<figure class="shot"><img class="shot" src="…" alt="课件页 5.8 Prepared Statement">
  <figcaption>课件页 5.8 · Prepared Statement</figcaption></figure>

<div class="sec-trans">
  <div class="tr-h"><span class="tr-tag">课件翻译</span><b>课件页 5.8</b><em>Prepared Statement（预编译语句）</em></div>
  <ul>
    <li>预编译语句：用 <code>?</code> 作占位符……</li>
    <li>逐个绑定：<code>setString(1, …)</code>……</li>
    <li>警告：凡用户输入进入查询，一律使用预编译语句——
      <ul><li>绝不拼接字符串来构造查询。</li></ul>
    </li>
  </ul>
  <div class="tr-note">图中示例代码的行为说明：……</div>
</div>

<p class="sec-p">……这才是讲解……</p>
```

**验收**：每个英文课件 `<figure>` 后面必须有一个 `.sec-trans`；数量不等即视为漏译。

其他规则：
- **这 7 个类的样式统一由 `templates/base-style.css` 实现**（全站唯一基准，v2.3 起不再有第二份）。页面里禁止再写一套 `.sec-*`，也禁止只写类名不给样式——那样页面会渲染成裸文本。
- 超纲/课件未讲的内容必须标 `[延伸]`（技术栈线标 `[后置→Mxx]`）。
- 引用后文概念时写「先记结论，第 N 节详述」，不展开。

---

## 三、硬性红线（违反任意一条 = 打回重做）

1. **自包含单文件**：图片 base64 内嵌（WebP、宽≤1600px、质量≈82）；CSS/JS 全内嵌；不引外部 CDN、字体、统计脚本。
   样式一律写在页内：`style#base` 装 `templates/base-style.css` 全文，`style#page` 装本页私有样式。**v2.3 起没有任何"外链共享 CSS"的例外**；全站唯一合法的外链是 `assets/js/site-nav.js`。
2. **单页 ≤500KB**（构建脚本会校验）。
3. **顶部固定元素定位 ≥38px**：手机状态栏会遮挡 top:0~15px 的元素，禁止使用。
4. **三个禁止**：A 档页面不得自带 `<nav class="toc">`（外壳生成；B 档相反，必须由骨架自带，见 §一）；不加右下角悬浮按钮（左下角「☰ 目录」是移动端唯一合法浮钮）；不加第二个返回入口。
5. **内容自足**：页面不得出现「去看 PPT / 去看课件」式指引；对应材料的定义、术语、记忆点、示例必须已提取进页面。
6. **代码必须带注释**，且不改写原文大小写（尤其 SQL 关键词小写）。
7. **返回入口唯一**：页面工具栏首位的「⌂ 总台」由外壳 DOM 提供（iframe 内 postMessage，独立打开先 history.back）；`site-nav.js` 只整理位置，不新建返回按钮。B 档没有工具栏时，由 `site-nav.js` 底部导航的「本线目录」承担唯一返回入口，不要另加悬浮返回键。
8. **讲解风格**：温和学长型、先严谨后类比、一口气讲完不反问、收尾有要点清单+延伸指路。
9. **中文正文无乱码**：交付前全文检查 `|` 竖线不进表格正文、无 `\ufffd` 替换符、无残留转义 `\|` `\u`。

---

## 四、site-nav 接线（一行代码 + 一处登记）

### 4.1 页面侧
在 `</body>` 前、页面私有 script 之前加：

```html
<script src="{相对层级}/assets/js/site-nav.js"></script>
```

相对层级：`courses/<课程>/` 下为 `../../assets/js/site-nav.js`；`tech/<栈>/` 下同。

`site-nav.js` 提供（页面无需写代码）：
- 底部「‹ 上一篇 ｜ 本线目录 + 跳转任意页下拉 ｜ 下一篇 ›」；无上游/下游时显示灰态，不放假链接
- 键盘 ← / → 翻本线上一篇/下一篇（输入框内不触发）
- 若页面已有 `.toolbar`：把编辑类按钮收进「✏️ 编辑 ▾」下拉，并改名「⤓ 暂存(本机)」「↺ 清空我的编辑」

**它不提供**：搜索、字号调节、contenteditable 编辑、撤销/重做、导出、⌂ 总台按钮。这些来自外壳（A 档）自带的 JS 与 DOM——B 档页面没有它们，别在交付说明里承诺。

### 4.2 SITEMAP 登记（漏登记 = 导航不出现）

编辑 `assets/js/site-nav.js` 顶部的 SITEMAP 数组，按现有格式追加：

```js
{ g: '编译原理', idx: 'courses/compile/index.html', p: 'courses/compile/xxx.html', t: '页标题' }
```

- `idx` 指向本学习线目录页；`p` 用相对仓库根的真实路径，**保留原始 Unicode 文件名**，不要写成 `%E4%B8…`。
- 上一篇/下一篇是按数组相邻项推导的，且**只在同 `g` 内连续**——插入位置错了就会串线。
- 已归档的旧版本页：用独立分组名（如 `编译原理·历史版本`）登记，避免混进主线链条。

---

## 五、交付前自检（两档，选其一）

### A 档：能跑代码的 agent（推荐）
用无头浏览器运行 `skill/university-learning-skill/scripts/page_check.py <页面路径>`，11 项实测全绿：
双端(桌面 1440 + 手机 390)溢出 / 元素重叠 / 双目录残留 / 目录-章节配平 / 坏图 / 占位符 / 乱码 / 38px 避让 / 控制台报错 等。任一 ✗ 修完重跑。
课件页加 `--course`（体积上限放宽到 2500KB、豁免左目录检查）；旧总台加 `--hub`。
依赖 Playwright + Chromium。**装不上浏览器就必须如实写"浏览器实测未执行"，不得用静态检查冒充全绿。**

### B 档：纯对话 agent（无法执行代码时）
逐条勾以下手工清单：

- [ ] 只用了 §二 的 7 种内容块；英文课件页图数 = 翻译块数
- [ ] §三 9 条红线逐条过
- [ ] 每个 h2 唯一且对应一个 section.blk
- [ ] 页面已加 site-nav.js 一行，SITEMAP 已登记且相邻页 prev/next 已回改
- [ ] 所有代码块带注释，大小写未改写
- [ ] 英文术语首现已解释
- [ ] 无「去看课件」式指引
- [ ] 页面底色为 `#ffffff`，无米黄/暖白纸张色（§0.1）
- [ ] 没有引用 `lesson-page.css`，`body` 也没有 `lesson-redesign` 类
- [ ] 图片 base64 内嵌且无占位图
- [ ] 标题/导语/元信息行齐全
- [ ] 页面私有 script 仅一个

---

## 六、完工定义（agent 交付 = 以下全部满足）

| # | 完工项 | 说明 |
|---|---|---|
| 1 | HTML 文件就位 | 放入对应目录：`courses/<课程名>/` 或 `tech/<栈名>/`，文件名带语义 |
| 2 | SITEMAP 已登记 | 含相邻页回改 |
| 3 | 自检通过 | A 档全绿 或 B 档 10/10 |
| 4 | md 笔记同步 | 若 agent 有仓库写权限，同步更新 `notes/` 对应笔记；否则在改动清单中注明「笔记待更新」 |
| 5 | 交付方式 | 能推送：提交→推送→CDN 刷新后浏览器实测→把纯文字 URL 写在正文交给用户。不能推送：产出文件+改动清单交还用户，由有推送权限的 agent 提交 |

---

## 七、待确认项

1. **图片策略**：当前红线 1 为 base64 内嵌（自包含但单页体积大）；备选为 `images/` 目录外链（仓库清爽、加载快，但页面不自包含）。**建议改外链**——迟迟未定，先按现状执行。
2. **课件逐页精讲页**（原图+讲解体例）是否并入本规范单列一节，还是维持独立体例（现由 `course-page-format.md` + `shell.html` 独立管辖）。
3. **双线维护**（课件线/技术栈线的完整流程）暂缓，本规范仅覆盖网页制作环节；完整流程见 `skill/university-learning-skill/SKILL.md`。
4. ~~讲解页基准推广~~：**v2.3 已收口**。全部内容页统一为学术风外壳（`base-style.css` 内联 + 统一 DOM），`lesson-page.css` 退役。唯一例外是 `courses/compile/自底向上语法分析概述·阅读风预览.html`——版式试验稿，按存档保留原样，不参与统一。
