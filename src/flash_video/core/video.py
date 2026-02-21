import ffmpeg
import os
import sys

class VideoGenerator:
    def __init__(self, width: int = 1920, height: int = 1080):
        self.width = width
        self.height = height

    def generate(self, audio_path: str, srt_path: str, output_path: str):
        """
        Combines audio and subtitles into a video with a black background.
        """
        # Ensure paths are absolute and use forward slashes for FFmpeg compatibility
        audio_path = os.path.abspath(audio_path).replace("\\", "/")
        srt_path = os.path.abspath(srt_path).replace("\\", "/")
        output_path = os.path.abspath(output_path).replace("\\", "/")

        # Windows path escaping for filter: 'C:/path' -> 'C\:/path'
        # This is crucial for the subtitles filter to work on Windows
        if sys.platform == 'win32':
            try:
                # Try relative path to avoid drive letter colon issues
                # This is the safest way on Windows if files are on same drive
                cwd = os.getcwd().replace("\\", "/")
                srt_path_rel = os.path.relpath(srt_path, cwd).replace("\\", "/")
                srt_path_filter = srt_path_rel
            except ValueError:
                # Different drives, must use absolute path
                # Escape the colon
                srt_path_filter = srt_path.replace(":", "\\:")
        else:
            srt_path_filter = srt_path

        print(f"Generating video: {output_path}...")
        
        # Input audio
        audio = ffmpeg.input(audio_path)
        
        # Input video (black background)
        # s=1920x1080, r=30 (framerate), d=duration (optional, but we use shortest)
        video = ffmpeg.input(f'color=c=black:s={self.width}x{self.height}:r=30', f='lavfi')

        # Subtitle style
        style = "Fontname=Microsoft YaHei,FontSize=24,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=1,Shadow=0,Alignment=2,MarginV=20"
        
        # Apply subtitles
        video_with_subs = video.filter('subtitles', srt_path_filter, force_style=style)

        # Output
        output_args = {
            'vcodec': 'libx264',
            'acodec': 'aac',
            'shortest': None,
            'pix_fmt': 'yuv420p'
        }

        out = ffmpeg.output(
            video_with_subs, 
            audio, 
            output_path, 
            **output_args
        )
        
        try:
            # Run
            out.run(overwrite_output=True, capture_stdout=True, capture_stderr=True)
            print("Video generation complete.")
        except ffmpeg.Error as e:
            print("FFmpeg Error:")
            print(e.stderr.decode('utf8'))
            raise e

if __name__ == "__main__":
    # Test
    vg = VideoGenerator()
    # vg.generate("test.mp3", "test.srt", "output.mp4")
