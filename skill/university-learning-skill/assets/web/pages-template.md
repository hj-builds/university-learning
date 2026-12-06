> 当前推荐的课件线 Markdown 输入格式见 `references/course-page-format.md`。本文件保留为 HTML 内容片段的旧版参考，不应绕过统一构建脚本直接拼装发布页。

# 内容片段写法（build.py 的输入）

把整册课件的正文写成一个**纯内容片段**，不写 `<html>/<head>/<style>/<script>`——外壳由 `shell.html` 提供。
外层会自动包上：进度条、工具条（搜索/编辑/插入/保存/导出/还原）、搜索面板、提示条、样式与交互脚本。

## 最小骨架

```html
<!-- ① 封面 -->
<header class="hero">
  <div class="hero-bar"></div>
  <div class="hero-in">
    <span class="eyebrow">编译原理 · 第 3 章 语法分析</span>
    <h1>07 语法树与文法等价变化</h1>
    <p class="sub">一句话说清这讲在干什么</p>
    <div class="meta">
      <span class="chip">课件 24 页</span><span class="chip">4 个主题</span>
      <span class="chip">2026-11-10</span><span class="chip">作者：编译原理</span>
    </div>
  </div>
</header>

<!-- ② 目录：按主题分组，链接指向页锚点 -->
<nav class="toc">
  <h2>目录</h2>
  <ol>
    <li><a href="#p3"><span class="num">P3–P10</span>语法树与四个“语”概念</a></li>
    <li><a href="#p11"><span class="num">P11–P16</span>文法的二义性</a></li>
  </ol>
</nav>

<!-- ③ 正文：一页一块，先原文后讲解 -->
<section id="p3" class="blk">
  <h2><span class="pn">P3</span>语言树的定义<span class="pages">P3</span></h2>

  <div class="quote" data-id="p3-quote"><span class="tag">课件原话 · P3</span>
    设 G 是给定的语法，称满足下列条件的树为 G 的一棵语法树：……
  </div>

  <h3 data-id="p3-explain">讲解</h3>
  <p><strong>直觉：</strong>把非终结符当成<strong>待办任务</strong>,产生式是它的拆解方案。</p>
  <p><strong>难点：</strong>……</p>
  <div class="concl"><span class="lab">规范表述</span>……</div>
</section>

<!-- ④ 页尾 -->
<footer>
  <div class="end">— 完 —</div>
  编译原理 · 07 语法树与文法等价变化　|　2026-11-10
</footer>
```

## 可用的样式类（外壳已定义）

| 用途 | 写法 |
|---|---|
| 课件原话 | `<div class="quote"><span class="tag">课件原话 · P12</span>…</div>` |
| 直觉/要点提示 | `<div class="note">…</div>`（米黄） |
| 易错/警告 | `<div class="warn">…</div>`（浅红） |
| 结论/验收 | `<div class="concl"><span class="lab">结论</span>…</div>` |
| 表格 | `<div class="table-wrapper"><table>…</table></div>`（**必须包一层**） |
| 树形图/代码 | `<pre class="tree">…</pre>`（等宽 + 深色底） |
| 四步流程 | `<ol class="steps"><li>…</li></ol>` |
| 并列两栏 | `<div class="pair"><div class="mini"><h4>标题</h4>…</div>…</div>` |
| 要点列表 | `<ul class="plain"><li>…</li></ul>` |
| 页内小标签 | `<span class="pn">P12</span>` / `<span class="pages">P12</span>` |

## 硬性约定

1. **每个 `<section>` 必须有 `id="pN"`**（N = 页码），一个 section = 一页（或一组连续同主题页，如 `id="p13"` 覆盖 P13–P14）
2. 每块必须同时含 **原文**（`.quote`）与 **讲解**（`h3` + 段落）——自检脚本会检查
3. 内容块根元素带 `data-id="pN-quote"` / `pN-explain`,供合并阶段识别"哪些块被用户保留"
4. **纯过渡页压成一行**：`<p>【P2 过渡页·跳过原文】（内容介绍：…）</p>`
5. 不写 `<style>`、不写外链、不写 `<script>`——需要新样式请先改 `shell.html`,所有课共用
