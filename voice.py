"""Voice in and out: speech -> text (school iAI Whisper) and text -> speech (edge-tts)."""

import asyncio
import os
import re
import tempfile

import edge_tts
from openai import OpenAI
from opencc import OpenCC

TO_TRADITIONAL = OpenCC("s2twp")  # the school Asr model writes simplified Chinese
VOICES = {"zh": "zh-TW-HsiaoChenNeural", "en": "en-US-JennyNeural"}


def transcribe(path):
    """Return the words in an audio file. Call after agent.make_client(), which loads .env."""
    client = OpenAI(base_url=os.getenv("ASR_API_URL") or os.getenv("LLM_API_URL"),
                    api_key=os.getenv("ASR_API_KEY") or os.getenv("API_KEY") or "none")
    with open(path, "rb") as f:
        text = client.audio.transcriptions.create(model=os.getenv("ASR_MODEL_NAME") or "Asr", file=f).text
    return TO_TRADITIONAL.convert(text.strip())


def clean_for_speech(text):
    """Remove Markdown marks so they are not read aloud."""
    text = re.sub(r"[*_`#>|]", "", text)
    text = re.sub(r"^\s*[-•]\s*", "", text, flags=re.M)
    return text.replace("NT$", "新台幣" if re.search(r"[\u4e00-\u9fff]", text) else "NT dollars ").strip()


def speak(text):
    """Make an MP3 of the text and return its path, or None if speech fails."""
    spoken = clean_for_speech(text)
    if not spoken:
        return None
    voice = VOICES["zh" if re.search(r"[\u4e00-\u9fff]", spoken) else "en"]
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    for _ in range(2):  # edge-tts sometimes fails once
        try:
            asyncio.run(edge_tts.Communicate(spoken, voice).save(path))
            return path
        except Exception as e:
            print(f"TTS failed: {e}")
    return None
