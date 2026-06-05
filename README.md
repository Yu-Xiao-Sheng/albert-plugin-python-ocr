# Albert OCR Plugin

基于 [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) 的 [Albert Launcher](https://albertlauncher.github.io/) 插件，支持从屏幕截图、剪贴板图片或本地文件中提取文字。

## 功能

- **屏幕截图 OCR**：框选屏幕区域，自动识别文字并复制到剪贴板
- **剪贴板图片 OCR**：直接识别剪贴板中的图片文字
- **本地文件 OCR**：输入图片路径直接识别文字
- **中英文支持**：默认支持中英文混合识别，可配置其他语言
- **桌面通知**：识别完成后弹出通知预览结果

## 快速安装

> 适用于 Ubuntu 22.04/24.04、Linux Mint 21/22 等基于 Debian 的发行版。

### 一键安装脚本

```bash
# 克隆仓库并运行安装脚本
git clone https://github.com/Yu-Xiao-Sheng/albert-plugin-python-ocr.git
cd albert-plugin-python-ocr
chmod +x install.sh
./install.sh
```

安装完成后，打开 Albert 设置 → Plugins → 勾选 **OCR** 即可。

### 手动安装

如果你更喜欢手动操作，按以下步骤执行：

**1. 安装系统依赖**

```bash
sudo apt install tesseract-ocr tesseract-ocr-chi-sim maim slop xclip xdotool
```

**2. 克隆并链接插件**

```bash
git clone https://github.com/Yu-Xiao-Sheng/albert-plugin-python-ocr.git ~/albert-plugin-python-ocr
mkdir -p ~/.local/share/albert/python/plugins/
ln -s ~/albert-plugin-python-ocr ~/.local/share/albert/python/plugins/ocr
```

**3. 启用插件**

打开 Albert Settings → Plugins → 找到 **OCR** → 勾选启用。

## 依赖说明

| 依赖 | 用途 | 必需 |
|------|------|------|
| `tesseract-ocr` | OCR 引擎 | 是 |
| `tesseract-ocr-chi-sim` | 中文语言包 | 推荐 |
| `maim` + `slop` | 屏幕截图（带可视化框选） | 推荐 |
| `scrot` | 屏幕截图（maim 不可用时自动回退） | 可选 |
| `xclip` | 剪贴板操作 | 是 |
| `xdotool` | 模拟键盘粘贴 | 可选（Paste 功能需要） |

## 使用

在 Albert 输入框中输入 `ocr` 触发插件：

```
ocr                           → 显示截图和剪贴板选项
ocr /path/to/image.png        → 直接识别指定图片文件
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

## 配置

在 Albert 设置中选择 OCR 插件，可以配置：

- **Tesseract language**：OCR 识别语言，默认 `chi_sim+eng`（中英文）
  - 纯英文：`eng`
  - 纯中文：`chi_sim`
  - 中英混合：`chi_sim+eng`
  - 日文：`jpn`
  - 韩文：`kor`
  - 更多语言参见 [tessdata](https://github.com/tesseract-ocr/tessdata)

安装额外语言包：

```bash
# 日文
sudo apt install tesseract-ocr-jpn
# 韩文
sudo apt install tesseract-ocr-kor
# 查看所有可用语言包
apt search tesseract-ocr-
```

## 没有安装 Albert？

### 什么是 Albert？

[Albert](https://albertlauncher.github.io/) 是一个快速、灵活的键盘启动器，类似于 macOS 上的 Alfred 或 Windows 上的 Wox。按快捷键呼出输入框，输入关键词即可快速启动应用、搜索文件、计算、翻译等。

### 安装 Albert

**Ubuntu / Linux Mint：**

```bash
# 添加 Albert 官方仓库
curl -fsSL https://download.opensuse.org/repositories/home:manuelschneid3r/xUbuntu_24.04/Release.key | \
  gpg --dearmor | sudo tee /etc/apt/trusted.gpg.d/home_manuelschneid3r.gpg >/dev/null
echo "deb http://download.opensuse.org/repositories/home:/manuelschneid3r/xUbuntu_24.04/ /" | \
  sudo tee /etc/apt/sources.list.d/home:manuelschneid3r.list

# 安装
sudo apt update && sudo apt install albert
```

> Ubuntu 22.04 用户请将上述 URL 中的 `xUbuntu_24.04` 替换为 `xUbuntu_22.04`。

**Arch Linux：**

```bash
sudo pacman -S albert
```

**其他发行版：** 参见 [Albert 官方下载页面](https://albertlauncher.github.io/installing/)。

安装完成后，首次运行 `albert` 会引导你完成快捷键设置和插件选择。

## 卸载

```bash
# 移除插件链接
rm ~/.local/share/albert/python/plugins/ocr

# 如需彻底删除
rm -rf ~/albert-plugin-python-ocr
```

## License

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — 免费 for personal and open-source use, commercial use prohibited.
