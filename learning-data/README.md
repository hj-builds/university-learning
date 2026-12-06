# learning-data/ — 本机学习记录（不随站点发布）

本目录是 **md 真源与课程/技术栈档案** 的存放位置，属于"学习记录"，与 `courses/`、`tech/` 的**发布页面**严格分离。

## 为什么不提交进仓库

本仓库同时是 GitHub Pages 的发布源，任何被提交的文件都会被公开访问。原始笔记、课件原件路径、个人薄弱点清单不适合公开，因此：

```gitignore
learning-data/*
!learning-data/README.md
```

只有本 README 被跟踪，用于固定目录路径、让各文档里的 `learning-data/...` 引用始终可解析。**其余文件默认不进入仓库**。

> 如果哪天你决定把笔记也公开，删掉上面两行 gitignore 即可，不需要改任何规范文件。

## 目录约定

```text
learning-data/
  courses/<课程slug>/
    _course-profile.md      课程档案（断点、规范卡、薄弱点清单）
    <课件名>.md             课件线笔记（pN 格式，见 references/course-page-format.md）
  tech/<技术slug>/
    _stack-profile.md       技术栈档案（含「路线锁定」段）
    design-card.md          全景设计卡
    notes/                  技术栈线 md（mNN 格式，见 references/note-format.md）
    refs/                   书/资料原件
    assets/                 截图与素材
```

档案模板：`skill/university-learning-skill/assets/course-profile.md`、`assets/stack-profile.md`。

## 目录不存在时怎么办

新克隆的仓库里这个目录只有 README，**没有档案是正常的**。按以下规则处理：

- 要做的是**已有学习线**，但 `_course-profile.md` 不存在 → 说明本机没有该线的记录，**当作新线处理**：先建档，再开工。不要凭空猜断点，也不要把网页进度当成学习进度。
- 要做的是**新学习线** → 直接建档。
- 用户手里有旧档案 → 放进对应目录后按档案接续。

**禁止**为了让流程"看起来完整"而在没有真实记录时补写空档案——档案只记录真实发生的学习和真实的薄弱点。

## 相关规范

- 断点接续：`AGENTS.md` 任务路由表 → `skill/.../references/agent-capability.md`（能力自检）→ 对应档案
- 双轨规则（md 是唯一真源）：`skill/.../SKILL.md` 第二节第 5 条
- 笔记语法：`references/note-format.md`（技术栈）、`references/course-page-format.md`（课件）
- 隐私边界：`references/website-adapter.md` 第 7 节
