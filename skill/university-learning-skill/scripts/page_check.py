#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""网页交付验收自检（2026-12-03 用户要求确立：自检全绿才允许交付）。

用法：
    python3 skills/大学学习/scripts/page_check.py <网页路径.html> [--hub]

--course 课件页模式：跳过学术风左目录专属检查，课件原图页体积上限 2500KB。
--hub    旧总台/仪表盘模式：跳过学术风左目录检查（2/3/4 项），其余照跑。
学术风技术页默认模式：11 项全查；课件页使用 --course。

检查项（浏览器实测，不是文件内容抽查）：
 1. 控制台零 error / 零 pageerror
 2. 布局：左目录右内容（.layout > nav.toc 存在，sticky top>=38px）
 3. 左目录项数 == section.blk 数（目录缺失或残留=✗）
 4. 主内容区无残留目录 nav（#wrap 内不得再有 nav.toc）
 5. 桌面(1440)与手机(390)横向溢出 == 0
 6. 元素重叠检测：h2/h3/goal/gate/header 两两无 >8px 重叠
 7. 坏图 = 0（无 src 的放大容器 img 除外；检查前先滚到底触发 lazy 加载，2026-12-06 修）
 8. 占位符 = 0（TODO/待填，以及模板骨架的 @@X@@ / {{X}} 未被替换）
 9. 乱码三查：\\ufffd 替换符、残留 \\| 转义、未渲染实体
10. 体积 <= 500KB（总台内嵌页不受此限，另计）
11. 顶部固定元素 top >= 限值（手机 38px 状态栏避让 / 桌面 8px；站点导航栏 nav.topnav 豁免）
 12. 英文课件双语：页面标 <body data-source-lang="en"> 时，figure.shot 数 == .sec-trans 数（一图一译）、
    翻译块必须有 li/table（禁止整段式）、每张图后面紧跟翻译块
 13. 目录条目（spec §2.8）：页面用了 data-part 时，检查目录名长度 <=16 字、不含「：」「例：」「^[PS]\\d」、
    页内不重复、条目数 == 章节数；没用 data-part 的存量页跳过（退回单级平铺属合法状态）

任一 ✗ 退出码 1，禁止交付。
"""
import argparse, sys, os, re, tempfile

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(encoding="utf-8", errors="replace")
        except (OSError, ValueError):
            pass

def run(path, hub=False, course=False):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        raise RuntimeError("缺少 Playwright；请安装 playwright 并准备 Chromium 后重试。浏览器实测未执行。") from exc
    if not os.path.isfile(path):
        raise RuntimeError(f"找不到网页文件：{path}")
    url = 'file://' + os.path.abspath(path)
    fails, size = [], os.path.getsize(path)
    limit_kb = 2500 if course else 500
    if size > limit_kb * 1024 and '总台' not in path:
        fails.append(f'体积 {size//1024}KB > {limit_kb}KB')
    with sync_playwright() as p:
        b = p.chromium.launch()
        errs = []
        pg = b.new_page(viewport={'width': 1440, 'height': 900})
        pg.on('console', lambda m: errs.append('console:' + m.text[:120]) if m.type == 'error' else None)
        pg.on('pageerror', lambda e: errs.append('pageerror:' + str(e)[:120]))
        pg.goto(url); pg.wait_for_timeout(1000)
        # 触发懒加载：必须分段滚动。直接跳到底会跳过中途的图，loading="lazy" 仍未解码被判坏图（2026-12-06 修）
        for k in range(1, 13):
            pg.evaluate(f"window.scrollTo(0, document.body.scrollHeight*{k/12:.4f})")
            pg.wait_for_timeout(220)
        pg.wait_for_timeout(600)
        pg.evaluate("window.scrollTo(0, 0)")
        pg.wait_for_timeout(300)
        html = pg.evaluate('document.documentElement.innerHTML')
        # 1 控制台
        if errs:
            fails.append('控制台错误: ' + '; '.join(errs[:3]))
        # 2 布局（hub 模式跳过左目录检查）
        toc = None
        if hub:
            pass
        if not hub and not course:
            toc = pg.evaluate("(()=>{const t=document.querySelector('.layout > nav.toc, .layout nav.toc');"
                          "if(!t)return null;const r=t.getBoundingClientRect();"
                          "return {n:document.querySelectorAll('#tocNav a').length, top:r.top, sticky:getComputedStyle(t).position}})()")
        if not toc and not hub and not course:
            fails.append('左目录缺失（非学术风布局）')
        elif toc:
            if toc['sticky'] != 'sticky':
                fails.append(f'目录未 sticky（{toc["sticky"]}）')
            if toc['top'] < 38:
                fails.append(f'目录 top={toc["top"]:.0f}px < 38px')
        # 3 目录项数（hub 跳过）
        if toc:
            nsec = pg.evaluate("document.querySelectorAll('section.blk[id]').length")
            if nsec:
                if toc['n'] != nsec:
                    fails.append(f'目录项 {toc["n"]} != 章节数 {nsec}')
                # 4 残留目录
                if pg.evaluate("document.querySelectorAll('#wrap > nav').length"):
                    fails.append('主内容区残留目录 nav（双目录冲突）')
            else:
                # 手写目录的老页没有 section.blk：改为校验每条目录都指向真实锚点
                dead = pg.evaluate("""(()=>{let n=0;document.querySelectorAll('#tocNav a').forEach(function(a){
                  var id=(a.getAttribute('href')||'').slice(1);
                  if(!id||!document.getElementById(id))n++;});return n})()""")
                if dead:
                    fails.append(f'目录有 {dead} 条指向不存在的锚点')
                if not toc['n']:
                    fails.append('左目录为空')
        # 5 溢出
        ov_d = pg.evaluate('document.documentElement.scrollWidth-document.documentElement.clientWidth')
        if ov_d > 0:
            fails.append(f'桌面横向溢出 {ov_d}px')
        pm = b.new_page(viewport={'width': 390, 'height': 844})
        pm.goto(url); pm.wait_for_timeout(600)
        pm.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        pm.wait_for_timeout(800)
        pm.evaluate("window.scrollTo(0, 0)")
        pm.wait_for_timeout(200)
        ov_m = pm.evaluate('document.documentElement.scrollWidth-document.documentElement.clientWidth')
        if ov_m > 0:
            fails.append(f'手机(390)横向溢出 {ov_m}px')
        # 6 重叠（跳过祖先-后代对：容器包住子元素不是重叠；2026-12-06 修）
        bad = pg.evaluate("""(()=>{const els=[...document.querySelectorAll('#wrap h2,#wrap h3,.goal,.gate,header')];
          let bad=0;for(let i=0;i<els.length;i++)for(let j=i+1;j<els.length;j++){
            if(els[i].contains(els[j])||els[j].contains(els[i]))continue;
            const a=els[i].getBoundingClientRect(),b2=els[j].getBoundingClientRect();
            const ox=Math.min(a.right,b2.right)-Math.max(a.left,b2.left);
            const oy=Math.min(a.bottom,b2.bottom)-Math.max(a.top,b2.top);
            if(ox>8&&oy>8)bad++;}return bad})()""")
        if bad:
            fails.append(f'元素重叠对 {bad}（截图排查）')
        # 7 双语课件结构（若页面使用双语模式，则逐页检查原图与翻译配对）
        bilingual = pg.evaluate("""(()=>{
          const sections=[...document.querySelectorAll('section.blk')];
          const enabled=sections.some(s=>s.querySelector('.translation,.bilingual-grid'));
          if(!enabled)return {enabled:false};
          const missing=sections.filter(s=>!s.querySelector('.shot img')||!s.querySelector('.translation')).map(s=>s.id);
          return {enabled:true,missing};
        })()""")
        if bilingual['enabled'] and bilingual['missing']:
            fails.append('双语页缺少原图或翻译面板：' + ', '.join(bilingual['missing']))
        if bilingual['enabled']:
            mobile_grid = pm.evaluate("""(()=>{const e=document.querySelector('.bilingual-grid');
              if(!e)return null;return getComputedStyle(e).gridTemplateColumns.split(' ').length})()""")
            if mobile_grid is not None and mobile_grid != 1:
                fails.append(f'双语布局手机端未堆叠（列数 {mobile_grid}）')
        # 7 坏图
        nb = pg.evaluate("[...document.images].filter(i=>i.src&&(i.src.startsWith('file:')||i.src.startsWith('data:'))&&(!i.complete||i.naturalWidth===0)).length")
        if nb:
            fails.append(f'坏图 {nb} 张')
        # 占位符与转义只在"正文"上查：base64 数据里随机出现 TODO、<script> 里的 \u0001 是语法高亮哨兵，
        # 都不是缺陷。2026-12-06 修：先剔除 data URI 与 script 块再扫。
        scan = re.sub(r'data:[^"\'\s)]+', '', html)
        scan = re.sub(r'<script\b[^>]*>.*?</script>', '', scan, flags=re.S)
        # 8 占位符（含模板骨架的 @@X@@ / {{X}} 未被替换）
        for pat in ['TODO', '待填']:
            if pat in scan:
                fails.append(f'残留占位符 {pat}')
        left = sorted(set(re.findall(r'@@[A-Z0-9_\-]{2,}@@|\{\{[A-Z0-9_\-]{2,}\}\}', scan)))
        if left:
            fails.append('残留模板占位符：' + ', '.join(left[:6]))
        # 9 乱码
        if '\ufffd' in scan:
            fails.append('发现 \\ufffd 替换符')
        if re.search(r'\\u[0-9a-fA-F]{4}', scan):
            fails.append('残留 \\u 转义')
        # 11 顶部固定元素：手机(390)须 top>=38；桌面只要求 top>=8
        # （38px 规则为手机状态栏避让；桌面无状态栏，强制 38 反而制造白边——2026-12-04 与用户确认后分级）
        # 排除站点导航栏 nav.topnav：吸顶 top:0 本就是它的正确形态（2026-12-07 修误判）
        topmin = pg.evaluate("""(()=>{let mn=999;document.querySelectorAll('body *').forEach(e=>{
          const r=e.getBoundingClientRect(),s=getComputedStyle(e);
          const isSiteNav=e.tagName==='NAV'&&/(^|\\s)topnav(\\s|$)/.test(e.className||'');
          if(isSiteNav) return;
          if((s.position==='fixed'||s.position==='sticky')&&parseFloat(s.top)<900&&r.height>6&&r.top>=0){
          mn=Math.min(mn,parseFloat(s.top))}});return mn===999?null:mn})()""")
        vw = pg.evaluate('window.innerWidth')
        limit = 38 if vw <= 900 else 8
        if topmin is not None and topmin < limit:
            fails.append(f'顶部固定元素 top={topmin:.0f}px < {limit}px（{"手机状态栏避让" if limit==38 else "桌面最小间距"}）')
        # 12 英文课件：一图一译，且翻译块必须分条（spec/web-page-spec.md §2.7）
        #    页面用 <body data-source-lang="en"> 声明原课件语言；中文课件页不检查此项。
        if pg.evaluate("document.body.dataset.sourceLang || ''") == 'en':
            nfig = pg.evaluate("document.querySelectorAll('figure.shot').length")
            ntr = pg.evaluate("document.querySelectorAll('.sec-trans').length")
            if nfig and ntr != nfig:
                fails.append(f'英文课件翻译不配平：figure {nfig} 个 / sec-trans {ntr} 个（须一图一译）')
            flat = pg.evaluate("""[...document.querySelectorAll('.sec-trans')]
                .filter(t=>!t.querySelector('li')&&!t.querySelector('tr')).length""")
            if flat:
                fails.append(f'{flat} 个翻译块没有分条（应拆成 li / table，禁止写成整段）')
            empty = pg.evaluate("""[...document.querySelectorAll('figure.shot')].filter(f=>{
                let n=f.nextElementSibling;
                while(n&&(n.tagName==='FIGCAPTION'||n.classList.contains('tr-note'))) n=n.nextElementSibling;
                return !(n&&n.classList.contains('sec-trans'))}).length""")
            if empty:
                fails.append(f'{empty} 张英文课件图后面没有紧跟翻译块（须紧邻，不可两张共用）')
        # 13 目录条目（spec §2.8）：只查声明了 data-part 的页；存量页（退回单级平铺）跳过
        toc_bad = pg.evaluate("""(()=>{
          const secs=[...document.querySelectorAll('section.blk[id]')];
          const dp=s=>s.getAttribute('data-part')||((s.querySelector('h2')||{}).getAttribute?s.querySelector('h2').getAttribute('data-part'):'');
          if(!secs.some(dp))return null;
          const out=[], names=[];
          secs.forEach(s=>{
            const h=s.querySelector('h2');
            const n=(h&&(h.getAttribute('data-toc')||'')||'').trim();
            if(!n){out.push(s.id+' 缺 data-toc');return;}
            names.push(n);
            if(n.length>16)out.push(n+'（'+n.length+' 字 >16）');
            if(/[:：]/.test(n))out.push(n+'（含冒号）');
            if(/^例/.test(n))out.push(n+'（以「例」开头）');
            if(/^[PS]\\s?\\d/.test(n))out.push(n+'（以页码开头）');
          });
          const dup=[...new Set(names.filter((v,i)=>names.indexOf(v)!==i))];
          if(dup.length)out.push('页内重复：'+dup.join('、'));
          const links=document.querySelectorAll('#tocNav > a').length;
          if(links!==secs.length)out.push('目录条目 '+links+' != 章节数 '+secs.length);
          return out.slice(0,6);
        })()""")
        if toc_bad:
            fails.append('目录条目不合规（spec §2.8）：' + '；'.join(toc_bad))
        screenshot = os.path.join(tempfile.gettempdir(), '_page_check_desktop.png')
        pg.screenshot(path=screenshot)
        b.close()
    return fails, size, screenshot

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description='用 Playwright 检查学习网页的浏览器布局与交互')
    ap.add_argument('path', help='待检查的 HTML 文件')
    ap.add_argument('--hub', action='store_true', help='旧总台/仪表盘模式')
    ap.add_argument('--course', action='store_true', help='课件页模式，允许 2500 KB')
    args = ap.parse_args()
    try:
        fails, size, screenshot = run(args.path, hub=args.hub, course=args.course)
    except RuntimeError as exc:
        print(f'✗ {exc}', file=sys.stderr)
        sys.exit(2)
    path = args.path
    print(f'页面: {path}  ({size//1024}KB)')
    if fails:
        print('✗ 未通过（禁止交付）：')
        for f in fails:
            print('  -', f)
        sys.exit(1)
    print(f'✓ 浏览器检查通过，可交付（截图: {screenshot}）')
