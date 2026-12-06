# 课件线 Markdown 页面格式（pN）

本格式供 `scripts/md2html.py --kind course` 使用，输出交给 `scripts/build.py --kind course`，再放入网站的 `courses/<slug>/`。

## 文件骨架

```markdown
---
title: 数据库系统 · Chapter 3 Introduction to SQL
eyebrow: 数据库系统 · Chapter 3 · Introduction to SQL
sub: 本讲围绕 SQL 基础查询与数据定义展开
chips: 课件精讲 · 78 页 · 中英双语
---

## p01 Introduction to SQL

![Original slide P1](assets/slide-01.webp)

:::translation 中文翻译 · P1
# SQL 简介

- SQL（Structured Query Language，结构化查询语言）……
- 图中标签：……

| Original | 中文翻译 |
|---|---|
| ... | ... |
:::

### 讲解
先解释本页概念的学习背景，再讲准确定义、原理和例子。

## p02 SQL Data Definition

![Original slide P2](assets/slide-02.webp)

:::translation 中文翻译 · P2
……
:::

### 讲解
……
```

## 规则

1. 每个二级标题必须以 `p` + 页码开头，例如 `## p01 标题`；按原课件顺序排列，不调序。
2. 每页必须保留原始页图；不得用重绘图替代原图。
3. 英文课件每页必须有 `:::translation 中文翻译 · Pn` 容器，逐页完整翻译所有有学习价值的文字，包括图表、表格、流程图和图片标注。无法辨认的文字标 `[原文不清]`，不得猜测。
4. 中文课件可不强制双语翻译容器，但仍需保留原图与讲解。
5. 每页必须有 `### 讲解`，且与本页原图和翻译对应；讲解不得混入忠实翻译面板。
6. 公式、SQL、代码、专业符号、变量名和 API 保持原样；术语首次出现时采用“英文术语（中文译名）”。
7. 图片路径相对于当前 Markdown 所在课程 `notes/` 的上一级课程目录；图片由脚本转成 base64，网页离线可读。
8. 不要在表格单元格中放含竖线的 SQL/逻辑表达式；复杂代码放 fenced code block。
9. 英文双语页由 `md2html.py` 自动将原图与翻译面板组成响应式双栏布局，移动端自动堆叠。

## 页面构建

```bash
python3 scripts/md2html.py --kind course \
  --md learning-data/courses/database/notes/01-introduction-to-sql.md \
  --out _build/01-pages.html

python3 scripts/build.py \
  --content _build/01-pages.html \
  --title "数据库系统 · Chapter 3 Introduction to SQL" \
  --shell assets/web/shell.html \
  --out courses/database/数据库系统·03-SQL-v1.html \
  --kind course --max-kb 2500 \
  --site-nav ../../assets/js/site-nav.js
```

生成后运行 `python3 scripts/page_check.py <页面路径> --course`，并按 `references/bilingual-content.md` 逐页核验翻译完整度。发布前更新课程目录和 `assets/js/site-nav.js` 的 SITEMAP。
