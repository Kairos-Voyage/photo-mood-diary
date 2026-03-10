# 📸 Photo Mood Diary

为照片自动添加边框、日期和心情文字的智能工具。

## ✨ 功能特性

- 🖼️ **多种边框样式** - 拍立得、简约、彩色、日期水印
- 📅 **自动日期** - 智能添加拍摄/处理日期
- 💭 **心情配文** - AI 生成或预设模板
- 🎨 **智能配色** - 彩色边框自动匹配照片主色调

## 🚀 快速开始

### 安装

```bash
# 安装依赖
pip install Pillow

# 或使用安装脚本
bash scripts/install.sh
```

### 使用

```bash
# 基础使用（拍立得风格）
python3 scripts/add_mood_frame.py photo.jpg

# 指定样式
python3 scripts/add_mood_frame.py photo.jpg --style color

# 自定义文字
python3 scripts/add_mood_frame.py photo.jpg --text "今天真开心"
```

## 📋 边框样式

| 样式 | 说明 |
|------|------|
| `polaroid` | 拍立得风格，底部宽白边（默认） |
| `minimal` | 简约白色细边框 |
| `color` | 彩色边框（自动匹配照片色调） |
| `date_only` | 仅右下角日期水印 |

## 📦 项目结构

```
photo-mood-diary/
├── SKILL.md                 # OpenClaw 技能说明
├── README.md                # 项目说明
├── LICENSE                  # MIT License
├── scripts/
│   ├── add_mood_frame.py    # 主处理脚本
│   └── install.sh           # 安装脚本
└── output/                  # 输出目录（自动生成）
```

## 🔧 配置

可选配置项（通过环境变量）：

```bash
# OpenAI API Key（用于 AI 生成配文）
export OPENAI_API_KEY=sk-xxx

# 或使用其他兼容 API
export LLM_BASE_URL=https://api.openai.com/v1
```

## 📝 使用示例

### 日常分享

```bash
python3 scripts/add_mood_frame.py sunset.jpg --style polaroid
```

### 自定义日期格式

```bash
python3 scripts/add_mood_frame.py photo.jpg --date-format "%Y.%m.%d"
```

### 批量处理

```bash
for img in *.jpg; do
  python3 scripts/add_mood_frame.py "$img" --style minimal
done
```

## 🛠️ 开发

### 添加新边框样式

在 `add_mood_frame.py` 中的 `FRAME_STYLES` 字典添加新配置。

### 添加心情模板

在 `MOOD_TEMPLATES` 列表中添加新文字。

## 📄 许可证

MIT License - 详见 LICENSE 文件

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

**Made with ❤️ for OpenClaw**
