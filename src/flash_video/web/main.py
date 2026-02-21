import asyncio
import os
from pathlib import Path
from flask import Flask, request, render_template_string

from flash_video.core.tts import TTSGenerator
from flash_video.core.subtitle import SubtitleGenerator
from flash_video.core.video import VideoGenerator

app = Flask(__name__)
tts_generator = TTSGenerator()
subtitle_generator = SubtitleGenerator()
video_generator = VideoGenerator()

def build_page(message: str = "", message_type: str = "info", text_value: str = ""):
    color = "#1E293B"
    if message_type == "success":
        color = "#16A34A"
    if message_type == "error":
        color = "#DC2626"

    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <title>AI配音字幕视频生成工具</title>
  <style>
    body {{
      margin: 0;
      font-family: "Inter", "Microsoft YaHei", sans-serif;
      background: #F8FAFC;
      color: #1E293B;
    }}
    .container {{
      max-width: 980px;
      margin: 0 auto;
      padding: 32px 20px 60px;
    }}
    .card {{
      background: #FFFFFF;
      border: 1px solid #E2E8F0;
      border-radius: 14px;
      padding: 24px;
      box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
    }}
    h1 {{
      font-size: 22px;
      margin: 0 0 16px;
    }}
    textarea {{
      width: 100%;
      height: 320px;
      padding: 14px;
      border-radius: 12px;
      border: 1px solid #CBD5F5;
      font-size: 15px;
      resize: vertical;
      outline: none;
    }}
    textarea:focus {{
      border-color: #3B82F6;
      box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.2);
    }}
    .btn {{
      display: inline-block;
      background: #F97316;
      color: #FFFFFF;
      border: none;
      padding: 12px 24px;
      border-radius: 10px;
      font-size: 15px;
      cursor: pointer;
    }}
    .btn:hover {{
      background: #EA580C;
    }}
    .status {{
      margin-top: 14px;
      font-size: 14px;
      color: {color};
    }}
    .hint {{
      color: #64748B;
      font-size: 13px;
      margin: 10px 0 0;
    }}
  </style>
</head>
<body>
  <div class="container">
    <div class="card">
      <h1>AI配音字幕视频生成工具（网页版）</h1>
      <form method="post">
        <textarea name="text" placeholder="在此粘贴你的文案...">{text_value}</textarea>
        <div style="margin-top:16px;">
          <button class="btn" type="submit">一键生成</button>
        </div>
      </form>
      <div class="status">{message}</div>
      <div class="hint">输出路径：程序同级目录（成品视频.mp4）</div>
    </div>
  </div>
</body>
</html>"""

def generate_video(text: str):
    output_dir = Path(os.getcwd())
    temp_dir = output_dir / "temp"
    temp_dir.mkdir(exist_ok=True)

    audio_path = temp_dir / "temp_audio.mp3"
    srt_path = temp_dir / "temp_subtitles.srt"
    output_video_path = output_dir / "成品视频.mp4"

    asyncio.run(tts_generator.generate(text, str(audio_path)))
    subtitle_generator.generate_srt(str(audio_path), str(srt_path))
    video_generator.generate(str(audio_path), str(srt_path), str(output_video_path))

    if audio_path.exists():
        audio_path.unlink()
    if srt_path.exists():
        srt_path.unlink()

    return str(output_video_path)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        text = request.form.get("text", "").strip()
        if not text:
            return render_template_string(build_page("请输入中文文案", "error", ""))
        try:
            path = generate_video(text)
            return render_template_string(build_page(f"生成成功：{path}", "success", text))
        except Exception as e:
            return render_template_string(build_page(f"生成失败：{str(e)}", "error", text))
    return render_template_string(build_page())

def main():
    host = "127.0.0.1"
    port = 7860
    print(f"网页已启动：http://{host}:{port}")
    app.run(host=host, port=port, debug=False, threaded=False)

if __name__ == "__main__":
    main()
