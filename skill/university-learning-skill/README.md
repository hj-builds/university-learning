# 大学学习 Skill 2.3.0

面向不同 Agent 的大学学习与网站协作 Skill。它保留 2.2.0 的四种教学模式，并新增网站接管、旧站统一改造和跨 Agent 能力适配流程。

## 能力

- **课件课程**：按 PPT/PDF 页序讲解；英文课件同页展示原文与完整中文翻译。
- **理论课程**：按术语、机制、算法、公式、证明或综合应用动态选择讲解深度。
- **实验指导**：GUI 优先、逐步操作，并根据实际结果推进。
- **技术栈实践**：路线选择、模块讲解、动手关卡、复习和归档。
- **网站接管与维护**：检测 Agent 当前能力，扫描网站结构、页面、资源、交互和部署配置，建立网站档案。
- **网站统一改造**：统一品牌视觉和公共组件，同时保留理论阅读、实验步骤、目录和编程实践页面各自适用的布局；分批迁移并进行回归验收。
- **安全交付**：明确区分本地修改、测试、提交、推送、部署和线上验收；高影响变更需用户确认。

## 安装

将 `university-learning-skill/` 目录复制到宿主 Agent 支持的 Skill 目录，并保持 `SKILL.md`、`references/`、`assets/`、`scripts/` 和 `docs/` 的相对结构。不要只复制 `SKILL.md`，否则链接的规范、模板和脚本会缺失。

先让 Agent 读取 `SKILL.md`。网站任务从 `references/agent-capability.md` 开始；首次接管再读 `references/site-takeover.md`；旧站统一改造再读 `references/site-unification.md`、`references/site-quality.md` 和 `references/site-operations.md`。安装细节见 [`docs/INSTALL-AND-USAGE.md`](docs/INSTALL-AND-USAGE.md)。

## 重要边界

Skill 提供工作规则、模板和脚本，不会授予 Agent 文件、GitHub、浏览器、终端或部署权限。每次任务都要按当前 Agent 的实际工具与授权选择执行路径。仓库示例信息不是已核实的当前状态。

现有网站改造应先只读审计并制定分批计划。不得擅自删除或覆盖课程内容、改写路径、破坏导航/资源/交互、修改 Pages 发布配置、推送或部署。线上完成状态必须实际访问网站验证后才能报告。

## 项目文件

- `SKILL.md`：任务路由、教学底盘、网站工作流和资源索引。
- `references/`：教学规范、网站接管、设计统一、质量检查与安全操作流程。
- `assets/`：网页外壳、学习档案模板、页面模板与网站档案/审计模板。
- `scripts/`：Markdown 转换、网页构建、检查和课件解析工具。
- `docs/`：安装使用、升级说明、交付验收和文件清单。

版本升级与核对说明见 [`docs/UPGRADE-2.3.0.md`](docs/UPGRADE-2.3.0.md)；验收清单见 [`docs/ACCEPTANCE-CHECKLIST.md`](docs/ACCEPTANCE-CHECKLIST.md)。
