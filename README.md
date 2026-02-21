# AI配音字幕视频生成工具 (Flash Video)

一个极简的工具，用于一键将中文文案生成「黑色背景+AI配音+同步嵌入字幕」的MP4视频。

## 功能特点

*   **一键生成**：输入文案，自动完成配音、字幕、视频合成。
*   **AI配音**：使用 Microsoft Edge TTS，自然流畅。
*   **自动字幕**：使用 OpenAI Whisper 自动识别生成精确字幕。
*   **极简设计**：无多余功能，专注核心体验。

## 环境要求

1.  **操作系统**: Windows 10/11, macOS, Linux
2.  **Python**: 3.8 或更高版本
3.  **FFmpeg**: 必须安装并添加到系统环境变量 PATH 中。

## 安装与运行

### 1. 安装 FFmpeg

*   **Windows**: 下载 [FFmpeg](https://ffmpeg.org/download.html)，解压并将 `bin` 目录添加到系统环境变量 Path 中。
*   **Mac**: `brew install ffmpeg`
*   **Linux**: `sudo apt install ffmpeg`

验证安装：在终端输入 `ffmpeg -version`，应显示版本信息。

### 2. 设置 Python 环境

在项目根目录下运行以下命令：

```bash
# 创建虚拟环境
python -m venv .venv

# 激活虚拟环境 (Windows)
.venv\Scripts\activate

# 激活虚拟环境 (Mac/Linux)
source .venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -e .
```

*注意：首次运行时，Whisper 会自动下载 AI 模型（约 140MB），请保持网络连接。*

### 4. 运行工具（网页版）

推荐直接双击 `start_web.bat` 启动。

或者使用命令行：
```bash
flash-video
```
浏览器访问 `http://127.0.0.1:7860`

或者使用命令行：
```bash
flash-video
```
或者：
```bash
python src/flash_video/main.py
```

## 使用说明

1.  运行工具后，在输入框中粘贴中文文案。
2.  点击“一键生成”按钮。
3.  等待进度条完成（首次运行可能较慢）。
4.  生成成功后，点击“打开路径”查看成品视频（`成品视频.mp4`）。

## 开发结构

*   `src/flash_video/core/`: 核心逻辑 (TTS, Subtitle, Video)
*   `src/flash_video/web/`: 网页界面逻辑
*   `pyproject.toml`: 项目依赖配置

## 许可证

MIT
