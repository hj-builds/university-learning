#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""技术栈学习笔记（md 记录轨）→ 学习网页内容片段（build.py 的输入）。

一份 md 就是一份网页的**唯一真源**：md 是记录轨（我维护、追问就地合并），
网页由它生成。改内容只改 md，再重跑本脚本。

用法：
    python3 md2html.py --md learning-data/tech/android/notes/01-环境搭建.md \
                      --out tech/android/_build/01-pages.html

md 写法（示例见 references/note-format.md）：

    ---
    eyebrow: 安卓开发（Java + XML）· 阶段 A 打通闭环
    sub: 从装环境到手机上看到自己写的一个字
    chips: 主链 · 5 段 · 1 个关卡 · 版本锚定 2026-11
    ---

    ## M01 环境搭建 {main}

    :::goal 学完你能做到
    - 一次装对环境，不再反复重装
    :::

    :::badge main 主链｜不装就跑不起来

    ### ① 定位
    正文…

    :::gate 动手关卡
    - [ ] 装 JDK 17
    **应看到**：`java -version` 输出 17.x
    :::

    :::defer M07 状态与交互

    :::footer
    后置池：…
    :::
"""
import argparse
import base64
import html
import os
import re
import sys

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(encoding="utf-8", errors="replace")
        except (OSError, ValueError):
            pass

ROOT = os.environ.get("IMA_WORKSPACE", "/sandbox/workspace")
_BASE = ROOT
BOX = {
    "quote": '<div class="quote">{la}<span class="tag">{tag}</span>\n',
    "translation": '<div class="translation">{la}<span class="tag">{tag}</span>\n',
    "note": '<div class="note">{la}\n',
    "warn": '<div class="warn">{la}\n',
    "ok": '<div class="ok">{la}\n',
    "concl": '<div class="concl">{la}<span class="lab">{tag}</span>',
    "goal": '<div class="goal">{la}<span class="lab">{tag}</span>',
    "gate": '<div class="gate">{la}<span class="lab">{tag}</span>',
    "pit": '<div class="pit">{la}',
    "defer": '<div class="note">{la}',
    "q": '<div class="q">{la}',
}
CLOSE = "</div>"


def set_base(d):
    global _BASE
    _BASE = d


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\[后置([^\]]*)\]", r'<span class="defer">[后置\1]</span>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    return t


def img_tag(path, alt=""):
    cands = [path] if os.path.isabs(path) else [os.path.join(_BASE, path), os.path.join(ROOT, path)]
    full = next((c for c in cands if os.path.exists(c)), None)
    if not full:
        raise FileNotFoundError(f"图片找不到：{path}")
    b64 = base64.b64encode(open(full, "rb").read()).decode()
    ext = os.path.splitext(full)[1].lstrip(".").lower().replace("jpg", "jpeg")
    cap = f"<figcaption>{html.escape(alt)}</figcaption>" if alt else ""
    return (f'<figure class="shot"><img src="data:image/{ext};base64,{b64}" alt="" '
            f'loading="lazy" decoding="async">{cap}</figure>')


def render(md):
    lines = md.split("\n")
    out, i, n = [], 0, len(lines)
    while i < n:
        s = lines[i].strip()
        if not s:
            i += 1
            continue

        # 容器
        m = re.match(r"^:::\s*(\w+)\s*(.*)$", s)
        if m:
            kind, title = m.group(1), m.group(2).strip()
            if kind == "footer":
                body = []
                i += 1
                while i < n and lines[i].strip() != ":::":
                    body.append(lines[i])
                    i += 1
                i += 1
                out.append("<footer>" + render("\n".join(body)) + "</footer>")
                continue
            if kind == "badge":
                # 单行指令，不需要 ::: 闭合；写了闭合符也能容忍
                cls, _, label = title.partition(" ")
                out.append(f'<div class="modflags"><span class="badge {cls}">{inline(label or cls)}</span></div>')
                i += 1
                if i < n and lines[i].strip() == ":::":
                    i += 1
                continue
            body = []
            i += 1
            while i < n and lines[i].strip() != ":::":
                body.append(lines[i])
                i += 1
            i += 1
            inner = render("\n".join(body))
            if kind == "gate":
                inner = re.sub(
                    r"<p><strong>应看到</strong>：?(.*?)</p>",
                    r'<div class="expect"><b>应看到</b>\1</div>', inner, flags=re.S)
            if kind in BOX:
                out.append(BOX[kind].format(la="", tag=inline(title) or "") + inner + CLOSE)
            else:
                out.append(inner)
            continue

        # 代码块
        if s.startswith("```"):
            lang = s[3:].strip()
            body = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                body.append(lines[i])
                i += 1
            i += 1
            cls = "tree" if lang in ("", "text", "tree", "bash", "java", "kotlin") else f"tree {lang}"
            out.append(f'<pre class="{cls}"><code>' + html.escape("\n".join(body)) + "</code></pre>")
            continue

        # 表格
        if s.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
            head = cells[0]
            body = [r for r in cells[1:] if not re.match(r"^[-: ]+$", "".join(r))]
            h = '<div class="table-wrapper"><table><thead><tr>' + "".join(
                f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            for r in body:
                h += "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
            out.append(h + "</tbody></table></div>")
            continue

        # 小标题
        m = re.match(r"^(#{3,4})\s+(.*)$", s)
        if m:
            lv = len(m.group(1))
            out.append(f"<h{lv}>{inline(m.group(2))}</h{lv}>")
            i += 1
            continue

        # 图片
        m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", s)
        if m:
            out.append(img_tag(m.group(2), m.group(1)))
            i += 1
            continue

        # 列表（含 - [ ] 复选框）
        if re.match(r"^([-*]|\d+\.)\s+", s):
            ordered = bool(re.match(r"^\d+\.", s))
            tag = "ol" if ordered else "ul"
            cls = "" if ordered else ' class="plain"'
            items = []
            while i < n and re.match(r"^([-*]|\d+\.)\s+", lines[i].strip()):
                raw = re.sub(r"^([-*]|\d+\.)\s+", "", lines[i].strip())
                ck = re.match(r"^\[[ xX]\]\s*(.*)$", raw)
                if ck:
                    items.append(f'<li class="ck">{inline(ck.group(1))}</li>')
                else:
                    items.append(f"<li>{inline(raw)}</li>")
                i += 1
            out.append(f"<{tag}{cls}>" + "".join(items) + f"</{tag}>")
            continue

        # 引用
        if s.startswith(">"):
            body = []
            while i < n and lines[i].strip().startswith(">"):
                body.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            out.append("<blockquote>" + render("\n".join(body)) + "</blockquote>")
            continue

        # 段落
        body = []
        while i < n and lines[i].strip() and not re.match(
                r"^(:::|```|\||#{3,4}\s|!\[|>\s?|[-*]\s|\d+\.\s)", lines[i].strip()):
            body.append(lines[i].strip())
            i += 1
        out.append("<p>" + inline(" ".join(body)) + "</p>")
    return "\n".join(out)


def split_sections(md):
    """按 '## mNN 标题 {type}' 切块。返回 (head_md, [(mid, title, type, body_md), ...])"""
    idx = [m.start() for m in re.finditer(r"^##\s+" + r"m\d+[a-z]?", md, re.M | re.I)]
    if not idx:
        return md, []
    head = md[: idx[0]]
    secs = []
    for k, st in enumerate(idx):
        en = idx[k + 1] if k + 1 < len(idx) else len(md)
        chunk = md[st:en]
        first = chunk.split("\n", 1)[0]
        m = re.match(r"^##\s+(m\d+[a-z]?)\s*(.*?)\s*(?:\{(\w+)\})?\s*$", first, re.I)
        mid, title, typ = m.group(1).lower(), m.group(2), (m.group(3) or "")
        body = chunk.split("\n", 1)[1] if "\n" in chunk else ""
        secs.append((mid, title, typ, body))
    return head, secs


BADGE = {"main": ("main", "主链｜不学就卡住"), "branch": ("branch", "支线｜可以先跳"),
         "patch": ("patch", "前置补丁｜补上才能往前走")}
LBL = {"main": "主链", "branch": "支线", "patch": "补丁"}


def convert(md_text):
    head, secs = split_sections(md_text)
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", head, re.S)
    fm = m.group(1) if m else ""
    meta = dict(re.findall(r"^(\w+):\s*(.*)$", fm, re.M))

    parts = []
    chips = meta.get("chips", "")
    chip_html = "".join(f'<span class="chip">{html.escape(c.strip())}</span>'
                        for c in chips.split("·") if c.strip())
    parts.append(
        '<header class="hero"><div class="hero-bar"></div><div class="hero-in">'
        f'<span class="eyebrow">{html.escape(meta.get("eyebrow", ""))}</span>'
        f'<h1>{html.escape(meta.get("title", ""))}</h1>'
        f'<p class="sub">{inline(meta.get("sub", ""))}</p>'
        f'<div class="meta">{chip_html}</div></div></header>')

    # 目录
    toc = ['<nav class="toc"><h2>本次内容</h2><ol>']
    for mid, title, typ, _ in secs:
        k = typ if typ in LBL else "main"
        toc.append(f'<li><a href="#{mid}"><span class="num">{mid.upper()}</span>'
                   f'<span>{inline(title)} <span class="badge {k}">{LBL[k]}</span></span></a></li>')
    toc.append("</ol></nav>")
    parts.append("".join(toc))

    # 正文
    for k, (mid, title, typ, body) in enumerate(secs):
        b = BADGE.get(typ, ("main", "主链｜不学就卡住"))
        inner = render(body)
        # 目标卡带 data-id
        inner = inner.replace('<div class="goal">',
                              f'<div class="goal" data-id="{mid}-goal">', 1)
        # 第一个 h3 视为讲解块
        inner = re.sub(r"<h3>", f'<h3 data-id="{mid}-explain">', inner, count=1)
        inner = inner.replace('<div class="gate">', f'<div class="gate" data-id="{mid}-gate">')
        inner = inner.replace('<div class="pit">', f'<div class="pit" data-id="{mid}-pit">')
        if not re.search(r'class="badge ', inner):
            inner = f'<div class="modflags"><span class="badge {b[0]}">{b[1]}</span></div>' + inner
        parts.append(
            f'<section id="{mid}" class="blk">'
            f'<h2><span class="pn">{mid.upper()}</span>{inline(title)}'
            f'<span class="pages">{mid.upper()}</span></h2>{inner}</section>')
    return "\n".join(parts)



def convert_course(md_text):
    """课件线 Markdown -> pN 页面片段，保留原图/原文与逐页讲解。"""
    head_match = re.match(r"^---\n(.*?)\n---\n(.*)$", md_text, re.S)
    if head_match:
        fm, body = head_match.group(1), head_match.group(2)
        meta = dict(re.findall(r"^([\w-]+):\s*(.*)$", fm, re.M))
    else:
        meta, body = {}, md_text

    starts = list(re.finditer(r"^##\s+(p\d+[a-z]?)\s*(.*?)\s*$", body, re.M | re.I))
    if not starts:
        raise ValueError("课件线 Markdown 至少需要一个二级标题：## p01 页面标题")
    sections = []
    for i, match in enumerate(starts):
        end = starts[i + 1].start() if i + 1 < len(starts) else len(body)
        sections.append((match.group(1).lower(), match.group(2).strip(), body[match.end():end]))

    parts = []
    chips = "".join(
        f'<span class="chip">{html.escape(c.strip())}</span>'
        for c in meta.get("chips", "").split("·") if c.strip()
    )
    parts.append(
        '<header class="hero"><div class="hero-bar"></div><div class="hero-in">'
        f'<span class="eyebrow">{html.escape(meta.get("eyebrow", ""))}</span>'
        f'<h1>{html.escape(meta.get("title", "课件图文精讲"))}</h1>'
        f'<p class="sub">{inline(meta.get("sub", ""))}</p>'
        f'<div class="meta">{chips}</div></div></header>'
    )

    toc = ['<nav class="toc"><h2>本次内容</h2><ol>']
    for pid, title, _ in sections:
        toc.append(f'<li><a href="#{pid}"><span class="num">{pid.upper()}</span>'
                   f'<span>{inline(title)}</span></a></li>')
    toc.append("</ol></nav>")
    parts.append("".join(toc))

    for pid, title, section_md in sections:
        inner = render(section_md)
        # 为网页编辑/合并保留稳定 data-id；原图/原文与讲解分别标记。
        if 'class="quote"' in inner:
            inner = inner.replace('class="quote"', f'class="quote" data-id="{pid}-source"', 1)
        elif 'class="shot"' in inner:
            inner = inner.replace('class="shot"', f'class="shot" data-id="{pid}-source"', 1)
        elif '<figure' in inner:
            inner = inner.replace('<figure', f'<figure data-id="{pid}-source"', 1)
        if "<h3>" in inner:
            inner = inner.replace("<h3>", f'<h3 data-id="{pid}-explain">', 1)
        # 英文课件双语页：原始课件图与逐页中文翻译并列，移动端由 CSS 自动堆叠。
        if 'class="translation"' in inner and 'class="shot"' in inner:
            inner = re.sub(
                r'(<figure class="shot".*?</figure>)\s*(<div class="translation".*?</div>)',
                r'<div class="bilingual-grid"><div class="slide-original"><span class="bilingual-label">原始课件</span>\1</div><div class="slide-translation">\2</div></div>',
                inner, count=1, flags=re.S)
        parts.append(
            f'<section id="{pid}" class="blk">'
            f'<h2><span class="pn">{pid.upper()}</span>{inline(title)}'
            f'<span class="pages">{pid.upper()}</span></h2>{inner}</section>'
        )
    return "\n".join(parts)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--md", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--kind", choices=["module", "course"], default="module")
    a = ap.parse_args()
    md = open(a.md, encoding="utf-8").read()
    set_base(os.path.dirname(os.path.dirname(os.path.abspath(a.md))))
    out = convert_course(md) if a.kind == "course" else convert(md)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    open(a.out, "w", encoding="utf-8").write(out)
    print(f"✓ 内容片段已生成：{a.out}（{len(out.encode())/1024:.0f} KB）")


if __name__ == "__main__":
    main()
