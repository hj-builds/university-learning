#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把「模块内容片段」装进技能自带网页外壳，产出可交付的学习网页，并做交付前自检。

用法：
    python3 build.py --content _build/01-pages.html \
        --title "安卓开发 · M01 环境搭建" --out web/01-环境搭建-v1.html --kind module

    --kind map      全景页：链路/环境/工具/项目结构（放宽 gate 要求）
    --kind module   模块页：六段式 + 目标卡 + 动手关卡（严格）
    --kind summary  阶段总结页：只读（自动隐藏编辑/插入/保存）
    --kind course   课件逐页页：pN 锚点、原图/原文 + 讲解
    --max-kb        页面体积上限（默认 500；课件页可设 2500）
    --site-nav      插入网站公共导航脚本的相对路径
    --readonly      强制只读

内容片段约定：
    <header class="hero">…</header>              封面（.eyebrow / h1 / .sub / .meta>.chip）
    <nav class="toc">…</nav>                     目录（链接指向 #m01）
    <section id="m01" class="blk">…</section>    一块一模块
    <footer>…</footer>                           页尾（后置池 / 版本锚点）

自检项：占位符 / 标签配平 / 外部依赖 / 块锚点唯一且递增 / 每块的目标卡与讲解 /
        badge 类型标记 / 动手关卡 / 六段式小标题数量 / 目录锚点可达 / 体积。
"""
import argparse
import os
import re
import sys

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(encoding="utf-8", errors="replace")
        except (OSError, ValueError):
            pass

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_SHELL = os.path.join(HERE, "..", "assets", "web", "shell.html")
SENT = "@@CONTENT@@"
ID_RE = r"m\d+[a-z]?"


def build(content: str, title: str, shell_path: str) -> str:
    shell = open(shell_path, encoding="utf-8").read()
    if SENT not in shell:
        sys.exit("✗ 外壳里找不到内容插槽 @@CONTENT@@")
    return shell.replace(SENT, content).replace("{{TITLE}}", title)


def _blocks(content: str, kind: str = "module"):
    id_re = r"p\d+[a-z]?" if kind == "course" else ID_RE
    parts = re.split(r'(?=<section[^>]*id="' + id_re + r'")', content)
    out = []
    for p in parts:
        m = re.search(r'<section[^>]*id="(' + id_re + r')"', p)
        if m:
            out.append((m.group(1), p))
    return out


def check(html: str, content: str, kind: str = "module", max_kb: int = 500) -> list:
    msgs, bad = [], []

    # 1 占位符
    for ph in ("{{TITLE}}", SENT):
        if ph in html:
            bad.append(f"✗ 占位符未替换：{ph}")

    # 2 标签配平
    for tag in ("div", "section", "header", "nav", "footer", "table", "ul", "ol", "figure"):
        o = len(re.findall(rf"<{tag}[\s>]", html))
        c = html.count(f"</{tag}>")
        if o != c:
            bad.append(f"✗ <{tag}> 未配平：开 {o} / 闭 {c}")

    # 3 零外部依赖
    ext = re.findall(r'(?:src|href)\s*=\s*["\'](?:https?:)?//', html)
    if ext:
        bad.append(f"✗ 外部依赖 {len(ext)} 处（必须完全自包含，离线可读）")

    # 4 块锚点
    blocks = _blocks(content, kind)
    ids = [b[0] for b in blocks]
    if not ids:
        bad.append(f"✗ 未识别到模块块（要求 <section id=\"m01\">）")
        return msgs + bad
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        bad.append(f"✗ 模块锚点重复：{sorted(dup)}")
    nums = [int(re.sub(r"[a-z]", "", i[1:])) for i in ids]
    if nums != sorted(nums):
        bad.append(f"✗ 模块锚点未按序排列：{ids}")
    msgs.append(f"✓ 内容块 {len(ids)} 个：{ids[0]} … {ids[-1]}")

    # 5 每块必备件：课件页与技术栈页采用不同的内容骨架
    if kind == "course":
        no_quote, no_explain = [], []
        for pid, blk in blocks:
            if 'class="quote"' not in blk and 'class="shot"' not in blk and '<img ' not in blk:
                no_quote.append(pid)
            if not re.search(r"<h3[\s>]", blk):
                no_explain.append(pid)
        if no_quote:
            bad.append(f"✗ 课件页缺原文/原图块：{no_quote}")
        if no_explain:
            bad.append(f"✗ 课件页缺讲解标题：{no_explain}")
    else:
        no_goal, no_explain, no_gate, no_badge, few_h3 = [], [], [], [], []
        for mid, blk in blocks:
            if f'data-id="{mid}-goal"' not in blk:
                no_goal.append(mid)
            if f'data-id="{mid}-explain"' not in blk:
                no_explain.append(mid)
            if 'class="gate"' not in blk and "gate-checked" not in blk:
                no_gate.append(mid)
            if not re.search(r'class="badge (main|branch|patch)"', blk):
                no_badge.append(mid)
            if len(re.findall(r"<h3[\s>]", blk)) < 4:
                few_h3.append(mid)
        if no_goal:
            bad.append(f"✗ 缺目标卡的模块：{no_goal}")
        if no_explain:
            bad.append(f"✗ 缺讲解块的模块：{no_explain}")
        if no_badge:
            bad.append(f"✗ 缺主链/支线徽章的模块：{no_badge}")
        if kind in ("module", "map") and no_gate:
            bad.append(f"✗ 缺动手关卡的模块：{no_gate}（kind={kind} 必查）")
        if kind == "module" and few_h3:
            bad.append(f"✗ 讲解骨架不完整（h3 < 4 个）的模块：{few_h3}")

    # 6 目录锚点可达
    id_re = r"p\d+[a-z]?" if kind == "course" else ID_RE
    hrefs = set(re.findall(r'href="#(' + id_re + r')"', content))
    missing = sorted(hrefs - set(ids))
    if missing:
        bad.append(f"✗ 目录里有指向不存在模块的锚点：{missing}")
    if not hrefs:
        bad.append("✗ 没有目录或目录中没有可达锚点")

    # 7 统计
    defer_n = len(re.findall(r'class="defer"', html))
    pit_n = len(re.findall(r'class="pit"', html))
    code_n = len(re.findall(r"<pre", html))
    msgs.append(f"✓ 后置标记 {defer_n} 处 · 报错表 {pit_n} 个 · 代码块 {code_n} 个")

    # 7.1 右侧段落导航必须内置（每块自动生成一项）
    if ".layout" in html and 'class="toc"' in content:
        msgs.append("✓ 学术风左侧目录结构已内置")
    elif ".rail{" in html and "function buildRail" in html:
        msgs.append(f"✓ 右侧段落导航已内置：{len(ids)} 个标记")
    else:
        bad.append("✗ 外壳缺少目录/段落导航结构：请检查所选 shell")

    # 8 体积
    kb = len(html.encode()) / 1024
    msgs.append(f"✓ 文件 {kb:.0f} KB")
    if kb > max_kb:
        bad.append(f"✗ 超过 {max_kb} KB：请压缩图片或拆分页面")

    return msgs + bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--content", required=True, help="内容片段 html")
    ap.add_argument("--title", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--kind", default="module", choices=["map", "module", "summary", "course"])
    ap.add_argument("--shell", default=DEFAULT_SHELL)
    ap.add_argument("--readonly", action="store_true")
    ap.add_argument("--max-kb", type=int, default=500)
    ap.add_argument("--site-nav", default="", help="可选：插入现有网站导航脚本的相对路径")
    a = ap.parse_args()

    content = open(a.content, encoding="utf-8").read()
    html = build(content, a.title, a.shell)
    if a.site_nav:
        tag = f'<script src="{a.site_nav}"></script>'
        html = html.replace("</body>", tag + "</body>", 1)

    if a.kind == "summary" or a.readonly:
        html = html.replace(
            "</head>",
            '<style>.toolbar #editBtn,.toolbar #insertBtn,.toolbar #saveBtn,'
            '.toolbar #undoBtn,.toolbar #redoBtn,.toolbar #resetBtn{display:none!important}</style></head>',
            1,
        )

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    open(a.out, "w", encoding="utf-8").write(html)

    report = check(html, content, a.kind, a.max_kb)
    print("\n".join(report))
    bad = [m for m in report if m.startswith("✗")]
    print("\n结果：" + ("✗ 未通过，修完再交付" if bad else "✓ 通过，可交付"))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
