# 安装与使用指南

## 安装

1. 解压 2.3.0 ZIP。
2. 将 `university-learning-skill/` 文件夹复制到 Agent 宿主支持的 Skill 目录。宿主路径因产品而异，请遵循其 Skill 安装文档。
3. 确认 `SKILL.md`、`references/`、`assets/`、`scripts/`、`docs/` 位于同一根目录，保持相对路径不变。
4. 在宿主 Agent 中启用或刷新该 Skill，并确认 Agent 能读取 `SKILL.md`。

不要将文件夹里的单个 `SKILL.md` 独立安装；其中引用的规范、模板和脚本需要完整目录结构。

## 使用方式

### 学习任务

直接描述学习目标并提供课件或资料。Agent 应先识别课件课程、理论课程、实验指导或技术栈实践模式；技术栈路线选择和课程规范确认仍依 2.2.0 中的确认门执行。

### 首次接管网站

给出仓库/本地源码位置和网站地址，并说明本轮只做审计还是还要制定改造方案。Agent 先读取 `references/agent-capability.md` 和 `references/site-takeover.md`，执行只读扫描，输出网站档案与审计报告。首次扫描不等于修改授权。

### 统一改造已有网站

先确认页面范围、品牌方向和是否允许本地修改。Agent 应提供批次计划、保护项、回归条件与回退方法；得到高影响操作所需确认后逐批实施。参见 `references/site-unification.md`、`references/site-quality.md` 和 `references/site-operations.md`。

### 新增学习页面

沿用原有课程流程、页面模板和网站登记规则。先检查当前仓库，再复用真实的公共样式、导航和构建方式；不要把本包内某个示例项目的路径或发布配置直接当成用户现状。

## 能力限制与结果报告

Agent 必须在每次任务中按当前可用工具和权限执行。缺少 GitHub、浏览器、终端或发布权限时，可以提供适配后的指导，但必须标出未执行项目。报告应区分文件修改、测试、Git 提交、远端推送、部署和线上验收。

## 本地脚本

- `scripts/md2html.py`：Markdown 学习笔记转 HTML 内容片段。
- `scripts/build.py`：将内容片段装入 Skill 网页外壳并做静态检查。
- `scripts/page_check.py`：使用 Playwright/Chromium 做页面浏览器检查。
- `scripts/extract_visuals.py`：提取课件页面图像与文本；需要 PyMuPDF，非 PDF 转换需要 LibreOffice。
- `scripts/ppt2slides.sh`：Linux/macOS/Git Bash 环境的课件转图辅助脚本；依赖 LibreOffice、Poppler 与字体配置。仅在兼容环境实际运行，不要在 PowerShell 中直接执行。

脚本支持与依赖以脚本的 `--help`、错误信息及当前环境为准。缺少依赖时如实报告，不要跳过错误后声称成功。
