/* site-nav.js — 学习站内容页通用导航（第一轮改造 P0）
 * 用法：在内容页 </body> 前加一行 <script src="../../assets/js/site-nav.js"></script>
 * （深度不同的页面按相对层级调整 src 路径）
 * 依据 location.pathname 自动匹配 SITEMAP 注入底部导航：
 *   ‹ 上一篇 · [课程目录] · 下一篇 ›
 * 无上一篇/下一篇时不生成对应链接（不放假链接）。
 */
(function () {
  'use strict';
  /* SITEMAP：按学习顺序排列；p=页面路径（相对站点根），t=显示标题，
     idx=该学习线目录页路径（相对站点根） */
  var SITEMAP = [
    /* —— 数据库系统 —— */
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·01-概述.html', t: '01-概述' },
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·02-关系模型.html', t: '02-关系模型' },
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·03-ER建模.html', t: '03-ER建模' },
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·04-形式化语言演算.html', t: '04-形式化语言演算' },
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·05-SQL基础.html', t: '05-SQL基础' },
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·06-SQL中级.html', t: '06-SQL中级' },
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·07-SQL高级.html', t: '07-SQL高级' },
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·08-设计理论.html', t: '08-设计理论' },
    { g: '数据库系统', idx: 'courses/database/index.html', p: 'courses/database/数据库系统·Ch3-SQL用法总结.html', t: 'Ch3-SQL用法总结' },
    /* —— 编译原理 —— */
    { g: '编译原理', idx: 'courses/compile/index.html', p: 'courses/compile/LL(1)语法分析·图文精讲·可编辑版.html', t: 'LL(1) 语法分析' },
    { g: '编译原理', idx: 'courses/compile/index.html', p: 'courses/compile/递归下降法·图文精讲.html', t: '递归下降法' },
    { g: '编译原理', idx: 'courses/compile/index.html', p: 'courses/compile/自底向上语法分析概述·图文精讲.html', t: '自底向上语法分析概述' },
    { g: '编译原理', idx: 'courses/compile/index.html', p: 'courses/compile/LR(0)方法一·LRSM0状态机.html', t: 'LR(0) 方法（一）' },
    { g: '编译原理', idx: 'courses/compile/index.html', p: 'courses/compile/LR(0)方法二·分析表与驱动程序.html', t: 'LR(0) 方法（二）' },
    /* —— 微机系统与接口 —— */
    { g: '微机系统与接口', idx: 'courses/microcomputer/index.html', p: 'courses/microcomputer/微机系统与接口实验复盘总结.html', t: '实验复盘总结' },
    { g: '微机系统与接口', idx: 'courses/microcomputer/index.html', p: 'courses/microcomputer/微机系统与接口实验_选做实验代码汇总.html', t: '选做实验代码汇总' },
    /* —— IBM WebSphere —— */
    { g: 'WebSphere 实验课', idx: 'courses/websphere/index.html', p: 'courses/websphere/00-WebSphere实验课·总览与实验地图-v1.html', t: '总览与实验地图' },
    { g: 'WebSphere 实验课', idx: 'courses/websphere/index.html', p: 'courses/websphere/01-实验1·简单注册Servlet-v1.html', t: '实验1 · 简单注册 Servlet' },
    /* —— Java 开发 —— */
    { g: 'Java 开发', idx: 'tech/java/index.html', p: 'tech/java/01-M00-M02-起步与语法基础-v1.html', t: 'M00–M02 起步与语法基础' },
    { g: 'Java 开发', idx: 'tech/java/index.html', p: 'tech/java/02-M03-M04-数组方法与面向对象-v1.html', t: 'M03–M04 数组方法与面向对象' },
    { g: 'Java 开发', idx: 'tech/java/index.html', p: 'tech/java/03-M05-M06-继承多态与异常-v1.html', t: 'M05–M06 继承多态与异常' },
    /* —— Git 版本控制 —— */
    { g: 'Git 版本控制', idx: 'tech/git/index.html', p: 'tech/git/01-终局与版本控制-v1.html', t: '终局与版本控制' },
    { g: 'Git 版本控制', idx: 'tech/git/index.html', p: 'tech/git/01-M00-M01-起步-v1.html', t: 'M00–M01 起步' },
    { g: 'Git 版本控制', idx: 'tech/git/index.html', p: 'tech/git/02-M02-M05-从安装到撤销-v1.html', t: 'M02–M05 从安装到撤销' },
    { g: 'Git 版本控制', idx: 'tech/git/index.html', p: 'tech/git/03-M06-M09-分支到协作闭环-v1.html', t: 'M06–M09 分支到协作闭环' },
    { g: 'Git 版本控制', idx: 'tech/git/index.html', p: 'tech/git/00-M00-M09-全模块整合-学术风.html', t: 'M00–M09 整合（只读版）' },
    { g: 'Git 版本控制', idx: 'tech/git/index.html', p: 'tech/git/00-M00-M09-全模块整合-学术风-可编辑版.html', t: 'M00–M09 整合（可编辑版）' },
    /* —— C++ OOP × 算法 —— */
    { g: 'C++ OOP × 算法', idx: 'tech/cpp/index.html', p: 'tech/cpp/00-路线总览-v2.html', t: '路线总览 v2' },
    { g: 'C++ OOP × 算法', idx: 'tech/cpp/index.html', p: 'tech/cpp/01-M00-C++语法基础-v1.html', t: 'M00 C++ 语法基础' }
  ];

  /* 站点根定位：内容页在 courses/xxx/ 与 tech/xxx/ 两层目录 */
  var rel = decodeURIComponent(location.pathname);
  rel = rel.replace(/^.*\/university-learning\//, '').replace(/^\/+/, '');
  var root = '';
  if (rel.indexOf('university-learning/') === 0) rel = rel.slice('university-learning/'.length);
  if (/^(courses|tech)\/[^/]+\/[^/]+$/.test(rel)) root = '../../';

  function norm(p) { return decodeURIComponent(p).replace(/^\//, ''); }
  var cur = null, curIdx = -1;
  for (var i = 0; i < SITEMAP.length; i++) {
    if (norm(SITEMAP[i].p) === rel || rel.indexOf(norm(SITEMAP[i].p)) !== -1) { cur = SITEMAP[i]; curIdx = i; break; }
  }
  if (!cur) return; /* 非导航清单内页面不注入 */

  /* 上一篇/下一篇不跨学习线 */
  var prev = curIdx > 0 && SITEMAP[curIdx - 1].g === cur.g ? SITEMAP[curIdx - 1] : null;
  var next = curIdx < SITEMAP.length - 1 && SITEMAP[curIdx + 1].g === cur.g ? SITEMAP[curIdx + 1] : null;

  /* 与学术风外壳配色一致 */
  var css = document.createElement('style');
  css.textContent = [
    '.ul-nav{max-width:900px;margin:34px auto 0;padding:0 4px;font-family:var(--sans,-apple-system,"PingFang SC","Microsoft YaHei",sans-serif);}',
    '.ul-nav .bar{display:flex;align-items:stretch;gap:8px;border-top:1px solid var(--line,#dde4ec);padding-top:14px;}',
    '.ul-nav a{flex:1;display:block;padding:10px 14px;border-radius:10px;background:var(--page,#fefefe);border:1px solid var(--line,#dde4ec);color:var(--gold,#155fa0);text-decoration:none;font-size:14px;line-height:1.5;}',
    '.ul-nav a:hover{border-color:var(--gold,#155fa0);}',
    '.ul-nav a.dis{opacity:.35;pointer-events:none;}',
    '.ul-nav .lbl{font-size:11.5px;color:var(--ink3,#8b95a3);display:block;margin-bottom:2px;}',
    '.ul-nav .mid{flex:0 0 auto;display:flex;flex-direction:column;justify-content:center;padding:10px 6px;font-size:13px;white-space:nowrap;}',
    '.ul-nav .mid a{flex:none;background:none;border:none;padding:4px 8px;}',
    '@media (max-width:640px){.ul-nav .bar{flex-direction:column}.ul-nav .mid{flex-direction:row;padding:4px 0}}'
  ].join('\n');
  document.head.appendChild(css);

  var box = document.createElement('div');
  box.className = 'ul-nav';
  var h = '<div class="bar">';
  h += prev
    ? '<a href="' + root + prev.p + '"><span class="lbl">‹ 上一篇</span>' + prev.t + '</a>'
    : '<a class="dis" aria-disabled="true"><span class="lbl">‹ 上一篇</span>已是本线第一篇</a>';
  h += '<span class="mid"><a href="' + root + cur.idx + '">' + cur.g + ' · 目录</a><a href="' + root + 'index.html">站点首页</a></span>';
  h += next
    ? '<a href="' + root + next.p + '" style="text-align:right"><span class="lbl">下一篇 ›</span>' + next.t + '</a>'
    : '<a class="dis" aria-disabled="true" style="text-align:right"><span class="lbl">下一篇 ›</span>已是本线最新一篇</a>';
  h += '</div>';
  box.innerHTML = h;

  /* 插入点：footer 之前；无 footer 则追加到 body 末尾 */
  var foot = document.querySelector('footer');
  if (foot && foot.parentNode) foot.parentNode.insertBefore(box, foot);
  else document.body.appendChild(box);
})();
