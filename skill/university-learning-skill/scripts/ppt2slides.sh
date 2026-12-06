#!/usr/bin/env bash
# ppt2slides.sh — PPT 高质量提取：字体映射修复 + 200DPI 渲染 + 豆腐块抽检
# 用法: ./ppt2slides.sh <input.ppt|pptx> <output_dir>
set -e
IN="$1"; OUT="$2"
[ -z "$IN" ] || [ -z "$OUT" ] && { echo "用法: ppt2slides.sh <input> <output_dir>"; exit 1; }
mkdir -p "$OUT"

# 1. 确保中文字体映射存在（宋体→思源宋体 等），缺失则写入
FC=~/.config/fontconfig/fonts.conf
mkdir -p ~/.config/fontconfig
if ! grep -q "SimSun" "$FC" 2>/dev/null; then
cat > "$FC" <<'FONTS'
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "fonts.dtd">
<fontconfig>
  <match target="pattern"><test name="family"><string>SimSun</string></test><edit name="family" mode="prepend" binding="strong"><string>Noto Serif SC</string></edit></match>
  <match target="pattern"><test name="family"><string>宋体</string></test><edit name="family" mode="prepend" binding="strong"><string>Noto Serif SC</string></edit></match>
  <match target="pattern"><test name="family"><string>NSimSun</string></test><edit name="family" mode="prepend" binding="strong"><string>Noto Serif SC</string></edit></match>
  <match target="pattern"><test name="family"><string>SimHei</string></test><edit name="family" mode="prepend" binding="strong"><string>WenQuanYi Zen Hei</string></edit></match>
  <match target="pattern"><test name="family"><string>黑体</string></test><edit name="family" mode="prepend" binding="strong"><string>WenQuanYi Zen Hei</string></edit></match>
  <match target="pattern"><test name="family"><string>Microsoft YaHei</string></test><edit name="family" mode="prepend" binding="strong"><string>WenQuanYi Zen Hei</string></edit></match>
  <match target="pattern"><test name="family"><string>KaiTi</string></test><edit name="family" mode="prepend" binding="strong"><string>LXGW WenKai</string></edit></match>
  <match target="pattern"><test name="family"><string>楷体</string></test><edit name="family" mode="prepend" binding="strong"><string>LXGW WenKai</string></edit></match>
  <match target="pattern"><test name="family"><string>FangSong</string></test><edit name="family" mode="prepend" binding="strong"><string>Noto Serif SC</string></edit></match>
  <match target="pattern"><test name="family"><string>仿宋</string></test><edit name="family" mode="prepend" binding="strong"><string>Noto Serif SC</string></edit></match>
</fontconfig>
FONTS
fc-cache -f >/dev/null 2>&1
fi

# 2. PPT → PDF（此时字体按映射替换）
TMP=$(mktemp -d)
soffice --headless --convert-to pdf "$IN" --outdir "$TMP" >/dev/null 2>&1
PDF=$(ls "$TMP"/*.pdf | head -1)
[ -z "$PDF" ] && { echo "转换失败"; exit 1; }

# 3. PDF → 200DPI PNG
pdftoppm -png -r 200 "$PDF" "$OUT/slide"
rm -rf "$TMP"

# 4. 质检：输出字体嵌入清单（应看到 Noto Serif SC / WQY 等中文字体，而非 DejaVu 兜底）
echo "== 字体嵌入清单（人工确认无 DejaVu 兜底中文字符）=="
pdffonts "$PDF" 2>/dev/null || true
echo "== 完成：$(ls "$OUT"/slide-*.png | wc -l) 页 → $OUT/ =="
