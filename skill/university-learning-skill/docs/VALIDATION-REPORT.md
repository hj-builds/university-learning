# 2.3.0 本地验证记录

验证日期：2026-12-05（Asia/Shanghai）

## 输入基线

- 原始文件：`大学学习-Skill-2.2.0 (2).zip`，101,619 bytes。
- SHA-256：`310381E40204421307CC6E2047AF4CB3A31DE8154BB4665E514CF93D8F4D1D18`。
- ZIP 完整性：Python `ZipFile.testzip()` 返回 `None`，未发现损坏成员。
- 原 ZIP 未修改；全部升级修改都在单独的 2.3.0 工作副本内。

## 已执行并通过

- 对 4 个 Python 脚本执行 AST 语法解析：`build.py`、`extract_visuals.py`、`md2html.py`、`page_check.py`。
- 验证 README/docs Markdown 链接和 `SKILL.md` 中的本地文件引用：通过。
- 技术栈 Markdown 示例：`md2html.py` 转换成功；`build.py --kind module` 检查 2 个内容块、学术风外壳和 500 KB 上限，通过。
- 课件 Markdown 示例：`md2html.py --kind course` 转换成功；`build.py --kind course --max-kb 2500` 检查 1 个课件块和课件外壳，通过。
- `md2html.py`、`build.py`、`extract_visuals.py` 与 `page_check.py` 的 `--help` 均可运行。
- 修复 Windows 控制台无法编码勾号导致构建命令“文件生成后仍以异常退出”的问题；修复后两条转换/构建路径均正常退出。

## 未执行与原因

- `page_check.py` 浏览器实测未执行：当前环境没有 Playwright；脚本现在会明确提示缺少 Playwright/Chromium。不能把静态构建结果当作浏览器实测通过。
- `ppt2slides.sh` Bash 语法及转换未执行：当前环境未找到 Bash，也没有可用 WSL 发行版。
- `extract_visuals.py` 实际课件提取未执行：当前 Python 环境未安装 PyMuPDF；非 PDF 转换还需要 LibreOffice。
- 未扫描、修改、推送或部署用户的 GitHub 仓库/网站；未做线上验收。

## ZIP 交付检查

- 最终交付 ZIP 创建后使用 Python `ZipFile.testzip()` 检查：返回 `None`，未发现损坏成员。
- ZIP 共 45 个文件条目，均位于单一安装根目录 `university-learning-skill/` 下。
- 测试对象是交付目录中的最终 ZIP；重新打包后再次检查通过。
