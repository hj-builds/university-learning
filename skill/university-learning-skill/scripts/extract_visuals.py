#!/usr/bin/env python3
"""课件解析：把 PPT/DOCX/PDF 转成逐页 PNG + 文本清单 + 视觉密度标记。

用途
----
学习课件时，Agent 需要同时拿到「文字」和「图」。本脚本一次性产出三件东西：
  1. images/pNN.png      —— 每页渲染图（供笔记插图，保真、不会错位）
  2. pages.txt           —— 逐页纯文本（供 Agent 读取知识点，省上下文）
  3. manifest.json       —— 每页的页码、文本摘要、图形密度、建议是否插图

用法
----
    python3 extract_visuals.py <课件路径> [--outdir 输出目录] [--dpi 160] [--no-render]

依赖：libreoffice（转换非 PDF）、PyMuPDF；缺任一则在 manifest 中标注降级原因。
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(encoding="utf-8", errors="replace")
        except (OSError, ValueError):
            pass

try:  # PyMuPDF 新入口优先，回退旧名以兼容旧环境
    import pymupdf as fitz
except ImportError:  # pragma: no cover
    try:
        import fitz
    except ImportError:
        fitz = None

SUPPORTED = {".pptx", ".ppt", ".docx", ".doc", ".pdf", ".odp", ".odt"}

# 判定「值得插图」的启发式阈值。
# 校准依据：纯文字页经 LibreOffice 渲染后仍会带上装饰性小图与文本框描边
# （实测 drawings=2、images=2），因此不能用「有图就插」，必须按尺寸与数量过滤。
DRAWING_HEAVY = 25     # 矢量对象多 → 图表页（圆角框+箭头实测 300+，纯文字页个位数）
DRAWING_SOME = 8       # 有一些图形
LOW_TEXT_CHARS = 120   # 且文字很少，则多半是图
MIN_IMG_SIDE = 80      # 小于该边长的内嵌图视为装饰/图标/背景


def convert_to_pdf(src: Path, workdir: Path) -> Path:
    """把非 PDF 课件交给 LibreOffice 转成 PDF。返回 PDF 路径。"""
    if src.suffix.lower() == ".pdf":
        return src

    binary = shutil.which("soffice") or shutil.which("libreoffice")
    if not binary:
        raise RuntimeError("未找到 libreoffice/soffice，无法转换非 PDF 课件")

    result = subprocess.run(
        [binary, "--headless", "--convert-to", "pdf", "--outdir", str(workdir), str(src)],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=600,
    )
    pdf = workdir / (src.stem + ".pdf")
    if not pdf.exists():
        raise RuntimeError(
            "LibreOffice 转换失败：\n" + result.stdout.decode("utf-8", "ignore")[-1500:]
        )
    return pdf


def clean_text(text: str) -> str:
    text = text.replace("\u3000", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def page_text(page) -> str:
    """尽力抽取页面文字；优先带位置排序，失败则退回原始顺序。"""
    try:
        return clean_text(page.get_text("text", sort=True))
    except Exception:
        return clean_text(page.get_text("text"))


def analyse(pdf: Path, outdir: Path, dpi: int, render: bool):
    doc = fitz.open(pdf)
    img_dir = outdir / "images"
    if render:
        img_dir.mkdir(parents=True, exist_ok=True)

    pages, all_text = [], []
    for i, page in enumerate(doc, start=1):
        text = page_text(page)
        try:
            drawings = len(page.get_drawings())
        except Exception:
            drawings = 0
        try:
            info = page.get_image_info()
        except Exception:
            info = []
        images = len(info)
        # 只统计尺寸够大的内嵌图，滤掉图标、背景、项目符号
        big_images = sum(
            1
            for i in info
            if i.get("width", 0) >= MIN_IMG_SIDE and i.get("height", 0) >= MIN_IMG_SIDE
        )

        visual = (
            big_images > 0
            or drawings >= DRAWING_HEAVY
            or (drawings >= DRAWING_SOME and len(text) < LOW_TEXT_CHARS)
        )

        entry = {
            "page": i,
            "chars": len(text),
            "drawings": drawings,
            "images": images,
            "big_images": big_images,
            "visual": visual,
            "text": text[:600],
        }

        if render or visual:
            png = img_dir / f"p{i:02d}.png"
            if render:
                try:
                    page.get_pixmap(dpi=dpi).save(png)
                    entry["image"] = str(png.relative_to(outdir))
                except Exception as exc:
                    entry["image_error"] = str(exc)
            elif not png.exists():
                entry["image_note"] = "未渲染（--no-render）"

        pages.append(entry)
        all_text.append(f"===== P{i} =====\n{text}")

    doc.close()
    return pages, "\n\n".join(all_text)


def main() -> int:
    ap = argparse.ArgumentParser(description="课件转图与内容清单")
    ap.add_argument("input", help="课件路径（pptx/pdf/docx…）")
    ap.add_argument("--outdir", default=None, help="输出目录，默认在课件同级的 _extract/<stem>/")
    ap.add_argument("--dpi", type=int, default=160, help="渲染分辨率，默认 160")
    ap.add_argument("--no-render", action="store_true", help="只抽取文本，不出图")
    args = ap.parse_args()

    src = Path(args.input).expanduser().resolve()
    if not src.exists():
        print(f"[错误] 文件不存在：{src}", file=sys.stderr)
        return 2
    if src.suffix.lower() not in SUPPORTED:
        print(f"[警告] 未验证的格式：{src.suffix}，仍尝试转换", file=sys.stderr)

    outdir = Path(args.outdir).expanduser().resolve() if args.outdir else src.parent / "_extract" / src.stem
    outdir.mkdir(parents=True, exist_ok=True)

    if fitz is None:
        print("[错误] 缺少 PyMuPDF，无法解析。降级方案：用文件读取能力逐页读取课件。", file=sys.stderr)
        return 3

    manifest = {"source": str(src), "outdir": str(outdir), "dpi": args.dpi, "pages": []}
    tmpdir = Path(tempfile.mkdtemp(prefix="cft_"))
    try:
        pdf = convert_to_pdf(src, tmpdir)
        manifest["pdf"] = str(pdf) if pdf != src else "original"
        pages, text = analyse(pdf, outdir, args.dpi, not args.no_render)
        manifest["pages"] = pages
        manifest["page_count"] = len(pages)
        manifest["visual_pages"] = [p["page"] for p in pages if p["visual"]]
        manifest["text_file"] = "pages.txt"

        (outdir / "pages.txt").write_text(text, encoding="utf-8")
        (outdir / "manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    except Exception as exc:
        manifest["error"] = str(exc)
        (outdir / "manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print(f"[失败] {exc}", file=sys.stderr)
        return 1
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)

    print(f"输出目录：{outdir}")
    print(f"总页数：{manifest['page_count']}　建议插图页：{manifest['visual_pages'] or '无'}")
    print(f"文本：{outdir / 'pages.txt'}")
    print(f"清单：{outdir / 'manifest.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
