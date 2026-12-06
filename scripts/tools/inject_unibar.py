#!/usr/bin/env python3
"""inject_unibar.py — 给内容页注入统一顶栏（uni-bar）+ unified.css
规则：跳过已含「学习工作台」顶栏的页面（首页/目录/overview 等）。
幂等：已注入的页面跳过。
顺序：先按 body 偏移插入顶栏，再插 link（避免偏移失效）。"""
import re, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def rel_prefix(path):
    depth = path.replace(os.sep, '/').rstrip('/').count('/')
    return '../' * depth

def inject(path):
    rel = os.path.relpath(path, ROOT).replace(os.sep, '/')
    s = open(path, encoding='utf-8').read()
    if 'uni-bar' in s or '学习工作台' in s:
        return 'skip(已有)'
    body_m = re.search(r'<body[^>]*>', s, re.I)
    if not body_m or '</head>' not in s:
        return 'skip(结构异常)'
    prefix = rel_prefix(rel)
    on_course = 'class="on" ' if rel.startswith('courses/') else ''
    on_tech = 'class="on" ' if rel.startswith('tech/') else ''
    bar = (
        '<nav class="uni-bar">'
        f'<a class="brand" href="{prefix}index.html">'
        '<span class="brand-mark">学</span><span class="brand-name">学习工作台</span></a>'
        '<div class="nav-links">'
        f'<a href="{prefix}index.html">首页</a>'
        f'<a {on_course}href="{prefix}courses/index.html">课程</a>'
        f'<a {on_tech}href="{prefix}tech/index.html">技术栈</a>'
        '</div></nav>'
    )
    tag = body_m.group(0)
    if 'class="' in tag:
        new_tag = tag.replace('class="', 'class="has-unibar ', 1)
    else:
        new_tag = tag[:-1] + ' class="has-unibar">'
    # 1) 先按偏移插顶栏
    s = s[:body_m.start()] + new_tag + '\n' + bar + s[body_m.end():]
    # 2) 再插 link（此时 body 偏移已失效，不再使用）
    link = f'<link rel="stylesheet" href="{prefix}assets/css/unified.css">'
    s = s.replace('</head>', link + '\n</head>', 1)
    open(path, 'w', encoding='utf-8').write(s)
    return 'OK'

def main():
    targets = []
    for base in ('courses', 'tech'):
        for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, base)):
            if 'slides_recursive' in dirpath:
                dirnames[:] = []
                continue
            for fn in filenames:
                if fn.endswith('.html'):
                    targets.append(os.path.join(dirpath, fn))
    ok = skip = 0
    for p in sorted(targets):
        r = inject(p)
        print(os.path.relpath(p, ROOT).replace(os.sep, '/'), '->', r)
        ok += r == 'OK'
        skip += r.startswith('skip')
    print(f'-- injected {ok}, skipped {skip}, total {len(targets)}')

if __name__ == '__main__':
    main()
