#!/usr/bin/env python3
"""
Photo Mood Diary - Add frame, date, and mood text to photos
"""

import os
import sys
import argparse
from datetime import datetime
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("❌ 需要安装 Pillow: pip install Pillow")
    sys.exit(1)

# === 配置 ===
DEFAULT_FONT_SIZE = 24
DATE_FONT_SIZE = 18
POLAROID_BOTTOM_HEIGHT = 120
BORDER_WIDTH = 20
OUTPUT_DIR = Path.home() / ".openclaw" / "workspace" / "output" / "photo-mood"

# 预设心情文字模板
MOOD_TEMPLATES = [
    "记录这一刻 ✨",
    "今日份小确幸 🌟",
    "时光静好 📸",
    "生活需要仪式感 💫",
    "定格美好瞬间 🌈",
    "平凡日子里的光 ✨",
    "今日心情：晴 ☀️",
    "慢慢即漫漫 🌸",
]

# 边框样式配置
FRAME_STYLES = {
    "polaroid": {"type": "polaroid", "color": "#FFFFFF", "text_pos": "bottom"},
    "minimal": {"type": "border", "color": "#FFFFFF", "width": 10},
    "color": {"type": "border", "color": "auto", "width": 20},
    "date_only": {"type": "overlay", "color": None},
}


def get_dominant_color(image):
    """获取图片主色调"""
    img_small = image.resize((50, 50))
    colors = img_small.getcolors(2500)
    if colors:
        dominant = max(colors, key=lambda x: x[0])[1]
        return f"#{dominant[0]:02x}{dominant[1]:02x}{dominant[2]:02x}"
    return "#4A90D9"


def generate_mood_text(image_path):
    """生成心情文字（简化版，使用预设模板）"""
    # 如果有 OpenAI API，可以调用 AI 分析图片
    # 这里使用预设模板 + 随机选择
    import random
    return random.choice(MOOD_TEMPLATES)


def get_chinese_font(size):
    """获取中文字体"""
    # 尝试常见中文字体路径
    font_paths = [
        "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/System/Library/Fonts/PingFang.ttc",
        "C:\\Windows\\Fonts\\simhei.ttf",
    ]
    
    for font_path in font_paths:
        if os.path.exists(font_path):
            try:
                return ImageFont.truetype(font_path, size)
            except:
                continue
    
    # 回退到默认字体
    try:
        return ImageFont.truetype("DejaVuSans.ttf", size)
    except:
        return ImageFont.load_default()


def add_polaroid_frame(image, date_str, mood_text):
    """添加拍立得风格边框"""
    width, height = image.size
    
    # 创建新画布（底部留白）
    new_height = height + POLAROID_BOTTOM_HEIGHT
    new_image = Image.new('RGB', (width, new_height), '#FFFFFF')
    new_image.paste(image, (0, 0))
    
    # 绘制文字
    draw = ImageDraw.Draw(new_image)
    font_mood = get_chinese_font(DEFAULT_FONT_SIZE)
    font_date = get_chinese_font(DATE_FONT_SIZE)
    
    # 计算文字位置（居中）
    mood_bbox = draw.textbbox((0, 0), mood_text, font=font_mood)
    mood_width = mood_bbox[2] - mood_bbox[0]
    mood_x = (width - mood_width) // 2
    mood_y = height + 25
    
    date_bbox = draw.textbbox((0, 0), date_str, font=font_date)
    date_width = date_bbox[2] - date_bbox[0]
    date_x = (width - date_width) // 2
    date_y = height + 65
    
    # 绘制文字
    draw.text((mood_x, mood_y), mood_text, fill='#333333', font=font_mood)
    draw.text((date_x, date_y), date_str, fill='#888888', font=font_date)
    
    return new_image


def add_border_frame(image, color, width):
    """添加简约边框"""
    orig_width, orig_height = image.size
    new_width = orig_width + (width * 2)
    new_height = orig_height + (width * 2)
    
    new_image = Image.new('RGB', (new_width, new_height), color)
    new_image.paste(image, (width, width))
    
    return new_image


def add_date_overlay(image, date_str):
    """在图片上添加日期水印"""
    draw = ImageDraw.Draw(image)
    font = get_chinese_font(DATE_FONT_SIZE)
    
    # 右下角添加日期
    padding = 10
    bbox = draw.textbbox((0, 0), date_str, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = image.width - text_width - padding
    y = image.height - text_height - padding
    
    # 添加半透明背景
    draw.rectangle([x-5, y-3, x+text_width+5, y+text_height+3], fill='#80000000')
    draw.text((x, y), date_str, fill='#FFFFFF', font=font)
    
    return image


def process_photo(input_path, style="polaroid", date_format="%Y-%m-%d", mood_text=None, output_path=None):
    """处理照片主函数"""
    
    # 加载图片
    try:
        image = Image.open(input_path)
        image = image.convert('RGB')
    except Exception as e:
        print(f"❌ 无法加载图片：{e}")
        return None
    
    # 生成日期字符串
    date_str = datetime.now().strftime(date_format)
    
    # 生成或获取心情文字
    if not mood_text:
        mood_text = generate_mood_text(input_path)
    
    # 根据样式处理
    frame_config = FRAME_STYLES.get(style, FRAME_STYLES["polaroid"])
    
    if frame_config["type"] == "polaroid":
        result = add_polaroid_frame(image, date_str, mood_text)
    elif frame_config["type"] == "border":
        color = frame_config["color"]
        if color == "auto":
            color = get_dominant_color(image)
        result = add_border_frame(image, color, frame_config["width"])
        # 在边框上添加文字
        result = add_date_overlay(result, f"{date_str} · {mood_text}")
    elif frame_config["type"] == "overlay":
        result = add_date_overlay(image, date_str)
    else:
        result = image
    
    # 保存输出
    if output_path is None:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = OUTPUT_DIR / f"mood_{timestamp}_{Path(input_path).name}"
    
    result.save(output_path, quality=95)
    print(f"✅ 已保存：{output_path}")
    
    return output_path


def main():
    parser = argparse.ArgumentParser(description="为照片添加边框、日期和心情文字")
    parser.add_argument("input", help="输入图片路径")
    parser.add_argument("--style", "-s", default="polaroid", 
                       choices=["polaroid", "minimal", "color", "date_only"],
                       help="边框样式 (默认：polaroid)")
    parser.add_argument("--date-format", "-d", default="%Y-%m-%d",
                       help="日期格式 (默认：%%Y-%%m-%%d)")
    parser.add_argument("--text", "-t", default=None,
                       help="自定义心情文字 (默认：自动生成)")
    parser.add_argument("--output", "-o", default=None,
                       help="输出路径 (默认：~/output/photo-mood/)")
    
    args = parser.parse_args()
    
    process_photo(
        args.input,
        style=args.style,
        date_format=args.date_format,
        mood_text=args.text,
        output_path=args.output
    )


if __name__ == "__main__":
    main()
