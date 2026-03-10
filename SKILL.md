---
name: photo-mood-diary
description: 为照片自动添加边框、日期和心情文字。支持拍立得/简约/彩色边框样式，可 AI 生成配文或使用预设模板。当用户发送照片并想要添加装饰性边框、日期水印或心情分享文字时触发此技能。
metadata:
  openclaw:
    emoji: "📸"
    requires:
      bins: ["python3"]
      pip: ["Pillow"]
---

# Photo Mood Diary - 照片心情日记

为照片自动添加边框、日期和匹配的心情文字。

## 功能

1. **接收照片** - 支持 JPG, PNG, WEBP 格式
2. **添加边框** - 多种样式可选（拍立得、简约、彩色）
3. **添加日期** - 自动获取发送日期，支持自定义格式
4. **智能配文** - 分析照片内容生成心情文字

## 安装

```bash
# 1. 安装依赖
pip install Pillow openai

# 2. 运行脚本
python3 skills/photo-mood-diary/scripts/add_mood_frame.py <图片路径>
```

## 使用示例

```bash
# 基础使用（自动分析内容）
python3 scripts/add_mood_frame.py ~/photos/sunset.jpg

# 指定边框样式
python3 scripts/add_mood_frame.py ~/photos/sunset.jpg --style polaroid

# 自定义日期格式
python3 scripts/add_mood_frame.py ~/photos/sunset.jpg --date-format "%Y.%m.%d"

# 指定心情文字（跳过 AI 生成）
python3 scripts/add_mood_frame.py ~/photos/sunset.jpg --text "美好的黄昏时光"
```

## 边框样式

| 样式 | 描述 |
|------|------|
| `polaroid` | 拍立得风格，底部宽白边 |
| `minimal` | 简约细边框，白色 |
| `color` | 彩色边框，根据照片主色调匹配 |
| `date_only` | 仅添加日期，无边框 |

## 配置

在 `.env` 文件中设置：

```bash
# 可选：用于 AI 生成配文
OPENAI_API_KEY=sk-xxx
# 或使用其他兼容的 API
LLM_BASE_URL=https://api.openai.com/v1
```

如果不设置 API Key，将使用预设的心情文字模板。
