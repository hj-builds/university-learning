# 网页风格可选项：学术报告风（v1，2026-12-01 定稿）

> 来源：用户对《微机系统与接口实验复盘总结》网页明确表示"风格与效果很喜欢"，指定纳入本 skill 的风格可选项。
> 适用于：复盘总结、全模块整合页、偏"读"的资料型页面（长文+代码+表格）。课件逐页精讲页仍走原有体例。

## 何时选用
- 内容 >3000 字或跨多模块整合；结构为标题层级 + 代码块 + 表格
- 用户要求"学术一点""像 PDF 那样""整合到一页"

## 设计变量（CSS :root，直接抄用）
```css
:root{
 --bg:#ffffff;--text:#1a1a1a;--muted:#555;--primary:#0d47a1;--accent:#b71c1c;
 --border:#ddd;--hl:#f5f5f5;--code-bg:#f6f7f9;
 --font-serif:'Noto Serif SC','Songti SC','SimSun',serif;
 --font-sans:'PingFang SC','Microsoft YaHei','Hiragino Sans GB',sans-serif;
 --font-mono:'SF Mono',Consolas,Monaco,'Courier New',monospace;
}
```
正文 15px / line-height 1.9 / letter-spacing .02em；主内容宽 ≤740px。

## 布局骨架
- header：居中，`.doc-type` 红描边类型标签 → h1（衬线 26px）→ 斜体副题 → 作者行
- `.layout` flex：左侧 `nav.toc`（260px sticky，**top 必须 ≥38px**——用户手机状态栏铁律）+ 右侧 main
- **目录自适应（2026-12-03 用户定稿）**：字号/行距按条目数分档（≤6 项 15px/7px → >24 项 11.5px/3px，CSS 变量 `--toc-fs`/`--toc-gap`，JS `tocAutoSize()`）；桌面侧栏垂直位置按内容高度居中（不足则贴顶 38px，`tocPlace()`）
- **手机端（≤860px）目录为浮动按钮 + 抽屉**：左下角「☰ 目录」圆角按钮（bottom:10px,left:10px，z-index:140）→ 左侧抽屉（宽 min(300px,80vw)，头部 padding-top:44px 避让状态栏）+ 半透明遮罩；抽屉打开时隐藏浮动按钮、点链接/遮罩/✕/Esc 关闭；打开搜索面板时联动关闭抽屉；移动端工具栏 max-width 预留按钮空间（calc(100vw - 70px)），避免与目录按钮重叠
- 移动端 @media(max-width:860px)：`nav.toc` 隐藏、`.tocfab` 显示，单栏

## 元素规范
- h2 衬线 21px 底部细线；h3 蓝色 17px；h4 红色 15px
- 代码块：`--code-bg` 底 + 左侧 4px 蓝条 + 圆角 4px + 横向滚动；行内 code 浅灰底红字
- 表格：`.table-wrapper` 横向滚动；表头浅蓝底+底部 2px 蓝线；斑马纹
- 引用块：浅灰底 + 左 3px 蓝条 + 斜体
- 页脚：`— 完 —` + 署名

## 技术栈笔记专用块映射（::: 语法 → HTML）
| 笔记块 | 渲染 |
|---|---|
| `:::goal 学完你能做到` | 蓝底摘要框，标签"学完你能做到"，内为清单 |
| `:::badge xxx` | 行内灰色胶囊标签 |
| `:::gate 动手关卡` | 复选框清单卡片（浅蓝底），checkbox 纯展示 |
| `:::footer` | 页面末灰色小字块（版本锚定/后置池） |

## 交付前自检（并入 SKILL.md 第七节流程）
浏览器实测：桌面+移动截图、控制台零报错、`scrollWidth-clientWidth===0`；乱码三查照旧。
