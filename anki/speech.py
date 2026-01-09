import os
from gtts import gTTS, gTTSError
import time

def pronounce(text, attempts=5, delay=1):
    final_path = f"{text}.mp3"
    if not os.path.exists(final_path):
        for _ in range(attempts):
            try:
                gTTS(text=text, lang="en").save(final_path)
                return final_path
            except gTTSError as e:
                if "429" in str(e):
                    time.sleep(delay)
                    delay *= 2
                else:
                    raise
        raise RuntimeError("Échec après plusieurs tentatives.")
    else:
        print(f"Le fichier audio pour '{text}' existe déjà.")
        return final_path