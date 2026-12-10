"""بينغ بونغ — تطبيق Windows أصلي (pywebview + PyInstaller).

يشغّل سيرفرًا محليًا صغيرًا داخل البرنامج، ويفتح صفحة index.html في نافذة
متصفح مدمجة (WebView2)، ويراقب النتائج ليصدر تنبيهًا صوتيًا عربيًا عند نهاية الجولة.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

import webview

FROZEN = getattr(sys, 'frozen', False)
APP_DIR = os.path.dirname(sys.executable) if FROZEN else os.path.dirname(os.path.abspath(__file__))


def resource(name):
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, name)


INDEX = resource('index.html')
LOG_PATH = os.path.join(APP_DIR, 'results.jsonl')
SETTINGS_PATH = os.path.join(APP_DIR, 'settings.json')


class SettingsApi:
    def __init__(self, path):
        self.path = path
        self.win = None
        self._fs = False

    def get_settings(self):
        try:
            with open(self.path, encoding='utf-8') as f:
                return f.read()
        except Exception:
            return '{}'

    def save_settings(self, data):
        try:
            with open(self.path, 'w', encoding='utf-8') as f:
                f.write(data)
            return True
        except Exception:
            return False

    def set_fullscreen(self, on):
        try:
            on = bool(on)
            if not self.win:
                return False
            if on != self._fs:
                self.win.toggle_fullscreen()
                self._fs = on
            return self._fs
        except Exception:
            return False


def which_tool(name, extras=()):
    found = shutil.which(name)
    if found:
        return found
    for path in extras:
        if os.path.exists(path):
            return path
    return None


HERMES_VENV = r'C:\Users\MSI\AppData\Local\hermes\installs\bcd78cb13781c003\environments\73444e98f3534329b7c09171ed71d604\venv\Scripts\edge-tts'
HERMES_FFPLAY = r'C:\Users\MSI\AppData\Local\hermes\tools\ffmpeg-9.0.1-win32-x64\bin\ffplay'
EDGE = which_tool('edge-tts', (HERMES_VENV,))
FFPLAY = which_tool('ffplay', (HERMES_FFPLAY,))


def speak(text, voice='ar-SA-ZariyahNeural'):
    if EDGE and FFPLAY:
        mp3 = os.path.join(tempfile.gettempdir(), 'pong_announce.mp3')
        try:
            subprocess.run(
                [EDGE, '--voice', voice, '--text', text, '--write-media', mp3],
                check=True, timeout=40, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            subprocess.run(
                [FFPLAY, '-nodisp', '-autoexit', '-loglevel', 'quiet', '-volume', '100', mp3],
                check=False, timeout=40,
            )
            return True
        except Exception:
            pass
    try:
        import winsound
        winsound.MessageBeep()
    except Exception:
        pass
    return False


def announcer(stop, log_path):
    seen = 0
    while not stop.is_set():
        try:
            if os.path.exists(log_path):
                with open(log_path, encoding='utf-8') as f:
                    lines = f.readlines()
                if len(lines) < seen:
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
                    if rec.get('debug') or 'winner' not in rec:
                        continue
                    p, a = rec.get('player', 0), rec.get('ai', 0)
                    lang = rec.get('lang') or 'ar'
                    mode = rec.get('mode') or '1p'
                    if lang == 'en':
                        voice = 'en-US-GuyNeural'
                        if mode == '2p':
                            if rec['winner'] == 'player':
                                msg = f"Local match: Player 1 wins {p} to {a}."
                            else:
                                msg = f"Local match: Player 2 wins {a} to {p}."
                        elif rec['winner'] == 'player':
                            msg = f"Game over. You won {p} to {a}. Well done!"
                        else:
                            msg = f"Game over. The computer won {a} to {p}. Try again."
                    else:
                        voice = 'ar-SA-ZariyahNeural'
                        if mode == '2p':
                            if rec['winner'] == 'player':
                                msg = f'مباراة محلية: اللاعب 1 يفوز {p} على {a}.'
                            else:
                                msg = f'مباراة محلية: اللاعب 2 يفوز {a} على {p}.'
                        elif rec['winner'] == 'player':
                            msg = f'انتهت اللعبة. أنت كسبت {p} على {a}. مبروك!'
                        else:
                            msg = f'انتهت اللعبة. الكمبيوتر كسب {a} على {p}. حاول مرة أخرى.'
                    print('RESULT', rec, flush=True)
                    try:
                        announce_log = os.path.join(os.path.dirname(log_path), 'announcer.log')
                        with open(announce_log, 'a', encoding='utf-8') as lf:
                            lf.write(time.strftime('%Y-%m-%d %H:%M:%S') + '\t' + lang + '\t' + str(rec.get('winner')) + '\t' + msg + '\n')
                    except Exception:
                        pass
                    speak(msg, voice)
        except Exception as e:
            print('announcer error:', e, file=sys.stderr, flush=True)
        time.sleep(1)


def make_handler(log_path):
    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=APP_DIR, **kwargs)

        def do_GET(self):
            path = self.path.split('?')[0]
            if path in ('/', '/index.html', '/pong.html'):
                try:
                    with open(INDEX, 'rb') as f:
                        data = f.read()
                    self.send_response(200)
                    self.send_header('Content-Type', 'text/html; charset=utf-8')
                    self.send_header('Content-Length', str(len(data)))
                    self.end_headers()
                    self.wfile.write(data)
                except Exception as e:
                    self.send_response(500)
                    self.end_headers()
                    self.wfile.write(str(e).encode())
                return
            if path == '/health':
                body = b'{"ok":true}'
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
            super().do_GET()

        def do_POST(self):
            if self.path.split('?')[0] != '/result':
                self.send_response(404)
                self.end_headers()
                return
            length = int(self.headers.get('Content-Length', 0))
            raw = self.rfile.read(length) if length else b'{}'
            try:
                rec = json.loads(raw)
            except Exception:
                rec = {'raw': raw.decode('utf-8', 'ignore')}
            rec.setdefault('ts', time.time())
            rec.setdefault('serverTime', time.strftime('%Y-%m-%d %H:%M:%S'))
            with open(log_path, 'a', encoding='utf-8') as f:
                f.write(json.dumps(rec, ensure_ascii=False) + '\n')
            body = b'{"ok":true}'
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, fmt, *args):
            pass

    return Handler


def selftest():
    import urllib.request

    log_path = os.path.join(tempfile.gettempdir(), 'pong_selftest.jsonl')
    if os.path.exists(log_path):
        os.remove(log_path)

    server = ThreadingHTTPServer(('127.0.0.1', 8799), make_handler(log_path))
    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()
    time.sleep(0.4)
    ok = True

    try:
        with urllib.request.urlopen('http://127.0.0.1:8799/health', timeout=5) as r:
            ok = ok and r.status == 200 and json.loads(r.read()) == {'ok': True}
        with urllib.request.urlopen('http://127.0.0.1:8799/', timeout=5) as r:
            body = r.read().decode('utf-8')
        ok = ok and 'panelSettings' in body and 'ابدأ اللعبة' in body
        req = urllib.request.Request(
            'http://127.0.0.1:8799/result',
            data=json.dumps({'player': 3, 'ai': 1, 'winner': 'player', 'ts': 1}).encode(),
            headers={'Content-Type': 'application/json'},
            method='POST',
        )
        with urllib.request.urlopen(req, timeout=5) as r:
            ok = ok and r.status == 200
        time.sleep(0.3)
        with open(log_path, encoding='utf-8') as f:
            logged = f.read()
        ok = ok and '"winner": "player"' in logged.replace("'", '"') or 'winner' in logged
    except Exception as e:
        print('selftest error:', e, flush=True)
        ok = False
    finally:
        server.shutdown()

    print('SELFTEST OK' if ok else 'SELFTEST FAILED', flush=True)
    return 0 if ok else 1


def main():
    if '--selftest' in sys.argv:
        return selftest()

    server = ThreadingHTTPServer(('127.0.0.1', 8765), make_handler(LOG_PATH))
    threading.Thread(target=server.serve_forever, daemon=True).start()

    stop = threading.Event()
    threading.Thread(target=announcer, args=(stop, LOG_PATH), daemon=True).start()

    import ctypes
    sw = ctypes.windll.user32.GetSystemMetrics(0)
    sh = ctypes.windll.user32.GetSystemMetrics(1)
    width = min(1040, max(760, sw - 80))
    height = min(820, max(560, sh - 140))

    api = SettingsApi(SETTINGS_PATH)
    win = webview.create_window(
        'بينغ بونغ',
        url='http://127.0.0.1:8765/?app=1',
        width=width,
        height=height,
        resizable=False,
        confirm_close=True,
        js_api=api,
    )
    api.win = win
    webview.start()
    stop.set()
    server.shutdown()
    return 0


if __name__ == '__main__':
    sys.exit(main())
