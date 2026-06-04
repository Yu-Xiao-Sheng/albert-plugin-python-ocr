# Albert OCR Plugin

基于 [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) 的 [Albert Launcher](https://albertlauncher.github.io/) 插件，支持从屏幕截图、剪贴板图片或本地文件中提取文字。

## 功能

- **屏幕截图 OCR**：框选屏幕区域，自动识别文字并复制到剪贴板
- **剪贴板图片 OCR**：直接识别剪贴板中的图片文字
- **本地文件 OCR**：输入图片路径直接识别文字
- **中英文支持**：默认支持中英文混合识别，可配置其他语言
- **桌面通知**：识别完成后弹出通知预览结果

## 使用

在 Albert 输入框中输入 `ocr` 触发插件：

```
ocr                          → 显示截图和剪贴板选项
ocr /path/to/image.png       → 直接识别指定图片文件
ocr ~/Pictures/screenshot.png → 支持 ~ 路径展开
```

### 操作说明

| 选项 | 动作 | 说明 |
|------|------|------|
| OCR Screen Area | Capture & Copy | 框选区域 → 识别 → 复制到剪贴板 |
| OCR Screen Area | Capture & Paste | 框选区域 → 识别 → 自动粘贴到当前窗口 |
| OCR Clipboard Image | OCR & Copy | 识别剪贴板图片 → 复制到剪贴板 |
| OCR Clipboard Image | OCR & Paste | 识别剪贴板图片 → 自动粘贴到当前窗口 |
| 输入文件路径 | Copy / Paste | 识别指定图片 → 复制或粘贴 |

### 工作流程

```
用户输入 ocr → 选择操作
  ├─ OCR Screen Area → Albert 隐藏 → 框选区域 → Tesseract 识别 → 复制到剪贴板 → 桌面通知
  ├─ OCR Clipboard → 读取剪贴板图片 → Tesseract 识别 → 复制到剪贴板 → 桌面通知
  └─ 输入文件路径 → Tesseract 识别 → 结果显示在 Albert 中
```

## 依赖

| 依赖 | 用途 | 必需 |
|------|------|------|
| `tesseract-ocr` | OCR 引擎 | 是 |
| `tesseract-ocr-chi-sim` | 中文语言包 | 推荐 |
| `maim` + `slop` | 屏幕截图（带可视化框选） | 推荐（截图模式） |
| `scrot` | 屏幕截图（maim 不可用时回退） | 可选 |
| `xclip` | 剪贴板操作 | 是 |
| `xdotool` | 模拟粘贴 | 可选（Paste 功能需要） |

## 安装

### 1. 安装系统依赖

```bash
sudo apt install tesseract-ocr tesseract-ocr-chi-sim maim slop xclip xdotool
```

### 2. 安装插件

```bash
# 克隆仓库
git clone https://github.com/Yu-Xiao-Sheng/albert-plugin-python-ocr.git

# 创建符号链接到 Albert 插件目录
mkdir -p ~/.local/share/albert/python/plugins/
ln -s $(pwd)/albert-plugin-python-ocr ~/.local/share/albert/python/plugins/ocr
```

### 3. 启用插件

打开 Albert Settings → Plugins → 找到 **OCR** → 勾选启用。

## 配置

在 Albert 设置中选择 OCR 插件，可以配置：

- **Tesseract language**：OCR 识别语言，默认 `chi_sim+eng`（中英文）
  - 纯英文：`eng`
  - 纯中文：`chi_sim`
  - 中英混合：`chi_sim+eng`
  - 日文：`jpn`
  - 更多语言参见 [tessdata](https://github.com/tesseract-ocr/tessdata)

## License

MIT
