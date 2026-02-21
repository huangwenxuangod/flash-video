import whisper
from opencc import OpenCC

class SubtitleGenerator:
    def __init__(self, model_size: str = "base"):
        self.model_size = model_size
        self.model = None
        self.converter = OpenCC("t2s")

    def load_model(self):
        if self.model is None:
            print(f"Loading Whisper model: {self.model_size}...")
            self.model = whisper.load_model(self.model_size)
            print("Model loaded.")

    def generate_srt(self, audio_path: str, output_srt_path: str):
        """
        Generates an SRT subtitle file from an audio file using Whisper.
        """
        if self.model is None:
            self.load_model()

        print(f"Transcribing audio: {audio_path}...")
        result = self.model.transcribe(audio_path, language="zh")
        segments = result["segments"]

        with open(output_srt_path, "w", encoding="utf-8") as f:
            for i, segment in enumerate(segments, start=1):
                start = self._format_timestamp(segment["start"])
                end = self._format_timestamp(segment["end"])
                text = self.converter.convert(segment["text"].strip())
                
                f.write(f"{i}\n")
                f.write(f"{start} --> {end}\n")
                f.write(f"{text}\n\n")
        
        print(f"SRT generated at: {output_srt_path}")

    @staticmethod
    def _format_timestamp(seconds: float) -> str:
        """Converts seconds to SRT timestamp format (HH:MM:SS,mmm)."""
        milliseconds = int((seconds % 1) * 1000)
        seconds = int(seconds)
        minutes = seconds // 60
        hours = minutes // 60
        minutes = minutes % 60
        seconds = seconds % 60
        return f"{hours:02d}:{minutes:02d}:{seconds:02d},{milliseconds:03d}"
