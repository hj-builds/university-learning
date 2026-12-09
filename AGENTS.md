# AGENTS.md — 本仓库 Agent 指引（必读）

> 任何 AI agent 在本仓库执行学习/网页任务前，必须先读本文件并遵循所指向的规范。
> 本站：静态 HTML/CSS/JS，GitHub Pages（https://hj-builds.github.io/university-learning/）。

## 任务路由（按你接到的任务查表）

| 任务 | 第一步读什么 |
|---|---|
| 制作新学习页面 / 继续某门课 / 学新技术 | `skill/university-learning-skill/SKILL.md`（先按能力检测 `references/agent-capability.md` 自查工具权限） |
| 页面制作与登记规范（骨架/SITEMAP/目录页/体积） | `skill/university-learning-skill/references/website-adapter.md` |
| 要一份可直接改的页面骨架 / 基础样式 | `templates/page-skeleton.html` + `templates/base-style.css`（B 档手写）；能跑脚本走 A 档外壳 |
| 接续学习（断点在哪） | 先读 `learning-data/` 对应课程/技术栈的 `_course-profile.md` 或 `_stack-profile.md`；**该目录是 gitignore 的本机私有记录，新克隆仓库里只有 README 属正常**，缺档案即视为新线，按 SKILL.md 建档，不要补写空档案 |
| 修改既有页面 / 全站统一改造 | `references/site-takeover.md` → `site-unification.md` → `site-quality.md` |
| Git / 推送 / 部署 | `references/site-operations.md`（六级状态纪律：只报告实际完成的步骤） |
| 无法推送的 agent | 按 `references/agent-capability.md` 的「标准交付包」四件格式交货 |

## 红线（违反即返工）

- 只读审计先行；删除/覆盖/批量改名/改部署配置/推送，必须先获用户明确确认。
- 新页面必须：登记目录页 + `assets/js/site-nav.js` SITEMAP + 自检（缺浏览器时如实声明未执行）。
- 被新版本取代的旧页**不删、不覆盖**：用独立 `g` 分组（如 `编译原理·历史版本`）登记进 SITEMAP，并在所属目录页「历史版本」区给入口，绝不混进主线 `prev/next`。
- 不把 `spec/`、`website-adapter.md` 里的历史快照数字（页面数、SITEMAP 条数）当规范值；任何任务以现场扫描为准。
- 不擅自清理 `学习总台*.html` 存档、不改 PWA/Service Worker 发布配置（缓存版本号 `CACHE_NAME` 随公共 CSS/JS 变更递增）。
- 交付给用户的 URL 用纯文字写在正文里。

## 其他规范

- 网页视觉与结构规范见 `spec/web-page-spec.md`（v2.4.1）：全站只用学术风外壳（`templates/base-style.css` 内联 + 统一 DOM），页面底色必须纯白、禁用米黄纸张色。`spec/lesson-page-design.md` 已归档。与 skill references 冲突时，以 skill 内最新 references 为准。
- `templates/` 只放两份可复制的起点文件（骨架 + 基础样式），不放任何已发布页面。
