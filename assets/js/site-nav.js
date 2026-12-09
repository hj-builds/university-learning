/* site-nav.js — 学习站内容页通用导航 + 工具栏整改（第一轮改造 P0 / 第二轮 UI）
 * 用法：在内容页 </body> 前加一行 <script src="../../assets/js/site-nav.js"></script>
 * 功能：
 *   1) 按 SITEMAP 注入底部导航：[‹ 上一篇] [本线目录 + 跳转任意页下拉] [下一篇 ›]
 *      无上一篇/下一篇时不放假链接；跨学习线不串页
 *   2) 键盘 ← / → 直接翻上一篇 / 下一篇
 *   3) 可编辑外壳工具栏整改：编辑类按钮收进「✏️ 编辑」下拉，
 *      「保存」→「暂存(本机)」，「还原」→「清空我的编辑」+二次确认，「学到 P#」隐藏
 */
(function () {
  'use strict';
  var SITEMAP = window.SITENAV_SITEMAP = [
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·01-概述.html', t: '01-概述' },
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·02-关系模型.html', t: '02-关系模型' },
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·03-ER建模.html', t: '03-ER建模' },
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·04-形式化语言演算.html', t: '04-形式化语言演算' },
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·05-SQL基础-v2.html', t: '05-SQL基础' },
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·06-SQL中级-v2.html', t: '06-SQL中级' },
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·07-SQL高级-v2.html', t: '07-SQL高级' },
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·08-设计理论.html', t: '08-设计理论' },
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·Ch3-SQL用法总结.html', t: 'Ch3-SQL用法总结' },
    { g: '编译原理', idx: 'courses/compile/index.html', p: 'courses/compile/LL(1)语法分析·图文精讲·可编辑版.html', t: 'LL(1) 语法分析' },
    { g: '编译原理', idx: 'courses/compile/index.html', p: 'courses/compile/递归下降法·图文精讲.html', t: '递归下降法' },
    { g: '编译原理', idx: 'courses/compile/index.html', p: 'courses/compile/自底向上语法分析概述·图文精讲-v2.html', t: '自底向上语法分析概述' },
    { g: '编译原理', idx: 'courses/compile/index.html', p: 'courses/compile/LR(0)方法一·LRSM0状态机-v2.html', t: 'LR(0) 方法（一）' },
    { g: '编译原理', idx: 'courses/compile/index.html', p: 'courses/compile/LR(0)方法二·分析表与驱动程序-v2.html', t: 'LR(0) 方法（二）' },
    { g: '编译原理', idx: 'courses/compile/index.html', p: 'courses/compile/SLR(1)与LR(1)·展望符精讲.html', t: 'SLR(1) 与 LR(1)' },
    /* 历史版本：被新版本取代的旧页。独立分组，避免混进主线 prev/next；
       入口同时登记在 courses/compile/index.html 的「历史版本」区。 */
    { g: '编译原理·历史版本', idx: 'courses/compile/index.html', p: 'courses/compile/自底向上语法分析概述·图文精讲.html', t: '自底向上概述（旧版，已被 v2 取代）' },
    { g: '编译原理·历史版本', idx: 'courses/compile/index.html', p: 'courses/compile/自底向上语法分析概述·阅读风预览.html', t: '自底向上概述（阅读风预览）' },
    { g: '编译原理·历史版本', idx: 'courses/compile/index.html', p: 'courses/compile/LR(0)方法一·LRSM0状态机.html', t: 'LR(0) 方法（一）（旧版）' },
    { g: '编译原理·历史版本', idx: 'courses/compile/index.html', p: 'courses/compile/LR(0)方法二·分析表与驱动程序.html', t: 'LR(0) 方法（二）（旧版）' },
    { g: '数据库系统·历史版本', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·06-SQL中级.html', t: '06-SQL中级（旧版）' },
    { g: '数据库系统·历史版本', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·05-SQL基础.html', t: '05-SQL基础（旧版，已被 v2 取代）' },
    { g: '数据库系统·历史版本', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·07-SQL高级.html', t: '07-SQL高级（旧版）' },
    { g: '微机系统与接口', idx: 'courses/microcomputer/index.html', p: 'courses/microcomputer/微机系统与接口实验复盘总结.html', t: '实验复盘总结' },
    { g: '微机系统与接口', idx: 'courses/microcomputer/index.html', p: 'courses/microcomputer/微机系统与接口实验_选做实验代码汇总.html', t: '选做实验代码汇总' },
    { g: 'WebSphere 实验课', idx: 'courses/websphere/index.html', p: 'courses/websphere/00-WebSphere实验课·总览与实验地图-v1.html', t: '总览与实验地图' },
    { g: 'WebSphere 实验课', idx: 'courses/websphere/index.html', p: 'courses/websphere/01-实验1·简单注册Servlet-v1.html', t: '实验1 · 简单注册 Servlet' },
    { g: 'WebSphere 实验课', idx: 'courses/websphere/index.html', p: 'courses/websphere/02-实验2·搭建图书馆数据库-v1.html', t: '实验2 · 搭建图书馆数据库' },
    { g: 'Java 开发', idx: 'tech/java/index.html', p: 'tech/java/01-M00-M02-起步与语法基础-v1.html', t: 'M00–M02 起步与语法基础' },
    { g: 'Java 开发', idx: 'tech/java/index.html', p: 'tech/java/02-M03-M04-数组方法与面向对象-v1.html', t: 'M03–M04 数组方法与面向对象' },
    { g: 'Java 开发', idx: 'tech/java/index.html', p: 'tech/java/03-M05-M06-继承多态与异常-v1.html', t: 'M05–M06 继承多态与异常' },
    { g: 'Git 版本控制', idx: 'tech/git/index.html', p: 'tech/git/01-终局与版本控制-v1.html', t: '终局与版本控制' },
    { g: 'Git 版本控制', idx: 'tech/git/index.html', p: 'tech/git/01-M00-M01-起步-v1.html', t: 'M00–M01 起步' },
    { g: 'Git 版本控制', idx: 'tech/git/index.html', p: 'tech/git/02-M02-M05-从安装到撤销-v1.html', t: 'M02–M05 从安装到撤销' },
    { g: 'Git 版本控制', idx: 'tech/git/index.html', p: 'tech/git/03-M06-M09-分支到协作闭环-v1.html', t: 'M06–M09 分支到协作闭环' },
    { g: 'Git 版本控制', idx: 'tech/git/index.html', p: 'tech/git/00-M00-M09-全模块整合-学术风.html', t: 'M00–M09 整合（只读版）' },
    { g: 'Git 版本控制', idx: 'tech/git/index.html', p: 'tech/git/00-M00-M09-全模块整合-学术风-可编辑版.html', t: 'M00–M09 整合（可编辑版）' },
    { g: 'C++ OOP × 算法', idx: 'tech/cpp/index.html', p: 'tech/cpp/00-路线总览-v2.html', t: '路线总览 v2' },
    { g: 'C++ OOP × 算法', idx: 'tech/cpp/index.html', p: 'tech/cpp/01-M00-C++语法基础-v1.html', t: 'M00 C++ 语法基础' }
  ];

  /* ---------- 定位当前页 ---------- */
  var rel = decodeURIComponent(location.pathname);
  rel = rel.replace(/^.*\/university-learning\//, '').replace(/^\/+/, '');
  if (rel.indexOf('university-learning/') === 0) rel = rel.slice('university-learning/'.length);
  var root = /^(courses|tech)\/[^/]+\/[^/]+$/.test(rel) ? '../../' : '';
  function norm(p) { return decodeURIComponent(p).replace(/^\//, ''); }
  var cur = null, curIdx = -1;
  for (var i = 0; i < SITEMAP.length; i++) {
    if (norm(SITEMAP[i].p) === rel || rel.indexOf(norm(SITEMAP[i].p)) !== -1) { cur = SITEMAP[i]; curIdx = i; break; }
  }

  /* ---------- 1) 底部导航（仅清单内页面注入） ---------- */
  if (cur) {
    var prev = curIdx > 0 && SITEMAP[curIdx - 1].g === cur.g ? SITEMAP[curIdx - 1] : null;
    var next = curIdx < SITEMAP.length - 1 && SITEMAP[curIdx + 1].g === cur.g ? SITEMAP[curIdx + 1] : null;

    var css = document.createElement('style');
    css.textContent = [
      '.ul-nav{max-width:900px;margin:34px auto 0;padding:0 4px;font-family:var(--sans,-apple-system,"PingFang SC","Microsoft YaHei",sans-serif);}',
      '.ul-nav .bar{display:grid;grid-template-columns:1fr auto 1fr;gap:10px;border-top:1px solid var(--line,#dde4ec);padding-top:16px;}',
      '.ul-nav a{display:block;padding:12px 16px;border-radius:14px;background:var(--page,#fefefe);border:1px solid var(--line,#dde4ec);color:var(--gold,#155fa0);text-decoration:none;font-size:14px;line-height:1.55;transition:transform .2s,box-shadow .2s,border-color .2s;}',
      '.ul-nav a:hover{transform:translateY(-2px);border-color:var(--gold,#155fa0);box-shadow:0 10px 24px -14px rgba(9,30,56,.35);}',
      '.ul-nav a.dis{opacity:.35;pointer-events:none;}',
      '.ul-nav .lbl{font-size:11.5px;color:var(--ink3,#8b95a3);display:block;margin-bottom:2px;}',
      '.ul-nav .mid{display:flex;flex-direction:column;justify-content:center;align-items:center;gap:7px;min-width:150px;}',
      '.ul-nav .mid .idx{background:none;border:none;padding:4px 10px;font-size:13.5px;font-weight:600;border-radius:8px;box-shadow:none;}',
      '.ul-nav .mid .idx:hover{transform:none;box-shadow:none;background:rgba(21,95,160,.06);}',
      '.ul-nav .jump{max-width:180px;width:100%;font-family:inherit;font-size:12.5px;color:var(--ink3,#8b95a3);padding:6px 8px;border:1px solid var(--line,#dde4ec);border-radius:9px;background:var(--page,#fefefe);outline:none;cursor:pointer;-webkit-appearance:none;appearance:none;text-align:center;}',
      '.ul-nav .jump:focus{border-color:var(--gold,#155fa0);}',
      '@media (max-width:640px){.ul-nav .bar{grid-template-columns:1fr;}.ul-nav .mid{flex-direction:row;flex-wrap:wrap;justify-content:center;}}'
    ].join('\n');
    document.head.appendChild(css);

    var box = document.createElement('div');
    box.className = 'ul-nav';
    var h = '<div class="bar">';
    h += prev
      ? '<a href="' + root + prev.p + '"><span class="lbl">‹ 上一篇</span>' + prev.t + '</a>'
      : '<a class="dis" aria-disabled="true"><span class="lbl">‹ 上一篇</span>已是本线第一篇</a>';
    /* 中列：本线目录 + 跳转任意页下拉 */
    var opts = '';
    for (var j = 0; j < SITEMAP.length; j++) {
      if (SITEMAP[j].g !== cur.g) continue;
      opts += '<option value="' + root + SITEMAP[j].p + '"' + (j === curIdx ? ' selected' : '') + '>' + SITEMAP[j].t + '</option>';
    }
    h += '<span class="mid"><a class="idx" href="' + root + cur.idx + '">' + cur.g + ' · 目录</a>' +
         '<select class="jump" aria-label="跳转到本线任意一页"><option value="" disabled>跳转任意页 ⌄</option>' + opts + '</select></span>';
    h += next
      ? '<a href="' + root + next.p + '" style="text-align:right"><span class="lbl">下一篇 ›</span>' + next.t + '</a>'
      : '<a class="dis" aria-disabled="true" style="text-align:right"><span class="lbl">下一篇 ›</span>已是本线最新一篇</a>';
    h += '</div>';
    box.innerHTML = h;

    var foot = document.querySelector('footer');
    if (foot && foot.parentNode) foot.parentNode.insertBefore(box, foot);
    else document.body.appendChild(box);

    /* 跳转下拉 */
    var jump = box.querySelector('.jump');
    jump.addEventListener('change', function () {
      if (jump.value) location.href = jump.value;
    });

    /* 键盘 ← / → 翻页（输入控件内不触发） */
    document.addEventListener('keydown', function (e) {
      if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.altKey) return;
      var t = e.target;
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
      if (e.key === 'ArrowLeft' && prev) location.href = root + prev.p;
      else if (e.key === 'ArrowRight' && next) location.href = root + next.p;
    });
  }

  /* ---------- 2) 可编辑外壳工具栏整改（有 .toolbar 的页面生效） ---------- */
  var tb = document.querySelector('.toolbar');
  if (tb) {
    var tcss = document.createElement('style');
    tcss.textContent = [
      '.toolbar .tb-group{position:relative;display:inline-flex;}',
      '.toolbar .tb-toggle{display:inline-block!important;border:1px solid #dde4ec;background:#fcfdfe;color:inherit;font:inherit;font-size:13px;padding:8px 14px;border-radius:999px;cursor:pointer;box-shadow:0 2px 10px rgba(40,70,120,.12);white-space:nowrap;}',
      '.toolbar .tb-panel{display:none;position:absolute;top:calc(100% + 6px);right:0;min-width:150px;background:#fff;border:1px solid #dde4ec;border-radius:12px;box-shadow:0 14px 40px -18px rgba(9,30,56,.4);padding:6px;z-index:999;flex-direction:column;gap:2px;}',
      '.toolbar .tb-group.open .tb-panel{display:flex;}',
      /* 面板内按钮无视外壳的 editing 态隐藏规则，保证任何状态下都可见可点 */
      '.toolbar .tb-panel button{display:block!important;border:none;background:none;font:inherit;color:inherit;padding:9px 12px;border-radius:8px;text-align:left;cursor:pointer;white-space:nowrap;width:100%;}',
      '.toolbar .tb-panel button:hover{background:#f0f4fa;}',
      '@media (max-width:640px){.toolbar .tb-panel{position:fixed;right:10px;left:10px;min-width:0;}}'
    ].join('\n');
    document.head.appendChild(tcss);

    var q = function (id) { return tb.querySelector('#' + id); };
    /* 改名 + 隐藏 */
    var mark = q('markBtn'); if (mark) mark.style.display = 'none';
    var save = q('saveBtn'); if (save) save.textContent = '⤓ 暂存(本机)';
    var ins = q('insertBtn'); if (ins) ins.textContent = '＋ 笔记';
    var reset = q('resetBtn');
    if (reset) {
      reset.textContent = '↺ 清空我的编辑';
      reset.addEventListener('click', function (e) {
        if (!window.confirm('将清除你在本页的全部手写编辑（不可恢复），确定吗？\n（想保留请先点「⤓ 暂存(本机)」或「⇩ 导出」）')) {
          e.stopImmediatePropagation(); e.preventDefault();
        }
      }, true);
    }
    /* 编辑类按钮收进下拉 */
    var ids = ['editBtn', 'insertBtn', 'undoBtn', 'redoBtn', 'saveBtn', 'exportBtn', 'resetBtn'];
    var btns = ids.map(q).filter(Boolean);
    if (btns.length) {
      var group = document.createElement('span');
      group.className = 'tb-group';
      var toggle = document.createElement('button');
      toggle.type = 'button'; toggle.className = 'tb-toggle';
      toggle.textContent = '✏️ 编辑 ▾';
      var panel = document.createElement('span');
      panel.className = 'tb-panel';
      btns.forEach(function (b) { panel.appendChild(b); });
      group.appendChild(toggle); group.appendChild(panel);
      var anchor = q('markBtn') || q('exportBtn') || tb.lastElementChild;
      if (anchor && anchor.parentNode === tb) tb.insertBefore(group, anchor);
      else tb.appendChild(group);
      toggle.addEventListener('click', function (e) {
        e.stopPropagation();
        group.classList.toggle('open');
      });
      document.addEventListener('click', function (e) {
        if (!group.contains(e.target)) group.classList.remove('open');
      });
      panel.addEventListener('click', function (e) {
        if (e.target.tagName === 'BUTTON') group.classList.remove('open');
      });
    }
  }
})();
