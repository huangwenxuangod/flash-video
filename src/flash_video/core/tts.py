import edge_tts
import asyncio

class TTSGenerator:
    def __init__(self, voice: str = "zh-CN-YunxiNeural"):
        self.voice = voice

    async def generate(self, text: str, output_file: str) -> None:
        """
        Generates audio from text using Edge TTS.
        
        Args:
            text: The text to convert to speech.
            output_file: The path to save the audio file.
        """
        communicate = edge_tts.Communicate(text, self.voice)
        await communicate.save(output_file)

    def generate_sync(self, text: str, output_file: str) -> None:
        """Synchronous wrapper for generate."""
        asyncio.run(self.generate(text, output_file))
