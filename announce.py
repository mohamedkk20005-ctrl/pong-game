import json
import os
import shutil
import subprocess
import sys
import time

BASE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(BASE, "results.jsonl")
VOICES = {"ar": "ar-SA-ZariyahNeural", "en": "en-US-GuyNeural"}


def which(name):
    return shutil.which(name)


EDGE = which("edge-tts") or r"C:\Users\MSI\AppData\Local\hermes\installs\bcd78cb13781c003\environments\73444e98f3534329b7c09171ed71d604\venv\Scripts\edge-tts"
FFPLAY = which("ffplay") or r"C:\Users\MSI\AppData\Local\hermes\tools\ffmpeg-9.0.1-win32-x64\bin\ffplay"
TMP = os.path.join(BASE, "_voice.mp3")


def speak(text, voice="ar-SA-ZariyahNeural"):
    try:
        subprocess.run(
            [EDGE, "--voice", voice, "--text", text, "--write-media", TMP],
            check=True, timeout=40,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        subprocess.run(
            [FFPLAY, "-nodisp", "-autoexit", "-loglevel", "quiet", "-volume", "100", TMP],
            check=False, timeout=40,
        )
    except Exception as e:
        print("voice failed:", e, flush=True)


def main():
    seen = 0
    print("announcer ready", flush=True)
    while True:
        try:
            if os.path.exists(LOG):
                with open(LOG, "r", encoding="utf-8") as f:
                    lines = f.readlines()
                if len(lines) < seen:  # file was reset
                    seen = 0
                while seen < len(lines):
                    line = lines[seen].strip()
                    seen += 1
                    if not line:
                        continue
                    try:
                        rec = json.loads(line)
                    except Exception:
                        continue
                    if rec.get("debug") or "winner" not in rec:
                        continue
                    p, a = rec.get("player", 0), rec.get("ai", 0)
                    lang = rec.get("lang") or "ar"
                    mode = rec.get("mode") or "1p"
                    voice = VOICES.get(lang, VOICES["ar"])
                    if lang == "en":
                        if mode == "2p":
                            if rec.get("winner") == "player":
                                msg = f"Local match: Player 1 wins {p} to {a}."
                            else:
                                msg = f"Local match: Player 2 wins {a} to {p}."
                        elif rec.get("winner") == "player":
                            msg = f"Game over. You won {p} to {a}. Well done!"
                        else:
                            msg = f"Game over. The computer won {a} to {p}. Try again."
                    else:
                        if mode == "2p":
                            if rec.get("winner") == "player":
                                msg = f"مباراة محلية: اللاعب 1 يفوز {p} على {a}."
                            else:
                                msg = f"مباراة محلية: اللاعب 2 يفوز {a} على {p}."
                        elif rec.get("winner") == "player":
                            msg = f"انتهت اللعبة. أنت كسبت {p} على {a}. مبروك!"
                        else:
                            msg = f"انتهت اللعبة. الكمبيوتر كسب {a} على {p}. حاول مرة أخرى."
                    print("RESULT", lang, rec, flush=True)
                    speak(msg, voice)
        except Exception as e:
            print("announcer error:", e, flush=True)
        time.sleep(1.0)


if __name__ == "__main__":
    main()
