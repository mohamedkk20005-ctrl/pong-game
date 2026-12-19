# PONG — بينغ بونغ

![غلاف PONG](docs/cover.png)

لعبة بينغ بونغ مكتبية كاملة لـ Windows 11: قائمة، إعدادات، ثلاث صعوبات، نقاط 3/5/7/10، وإيقاف مؤقت، وتنبيه صوتي عربي عند نهاية الجولة.

**أنشأها:** Mohamed Khamis

## روابط

- المستودع: https://github.com/mohamedkk20005-ctrl/pong-game
- الإصدار التنفيذي (ويندوز): https://github.com/mohamedkk20005-ctrl/pong-game/releases/tag/v1.2.1
- APK أندرويد: https://github.com/mohamedkk20005-ctrl/pong-game/releases/tag/v1.2.2

## المميزات

- لعب ضد الكمبيوتر بثلاث صعوبات (سهل / متوسط / صعب) وسرعات كرة مختلفة.
- اختيار النقاط 3 / 5 / 7 / 10، وحفظ الإعدادات تلقائيًا.
- إيقاف مؤقت، إعادة المبارة، كتم الصوت، وتحكم بالماوس أو الكيبورد.
- كرة بفيضان وجسيمات وصدى صوتي عند التصادم.
- تنبيه صوتي عربي عند نهاية الجولة (مع بديل beep إن لم يتوفر مُولّد الصوت).
- نسخة EXE مستقلة (PyInstaller) لا تحتاج Python، ونسخة مصدر تعمل على سيرفر محلي/متصفح.
- واجهة عربية وإنجليزية مع مبدل سريع 🌐 يحفظ اختيار اللغة، والتنبيه الصوتي يتبع اللغة.
- وضع اللاعبين المحلي (لاعبان على نفس الجهاز): P1 W/S و P2 ↑/↓ أو اضغط بملفين، مع اختيار هدف الفوز من الإعدادات.
- وضع النافذة/ملء الشاشة من زر ⛶ منفصل في الشريط العلوي (مفصول عن قوائم الأزرار)، ويُحفظ الاختيار.
- شعار التطبيق وأيقونة EXE (`logo.png` / `app.ico`) بدل أيقونة بايثون، مع شعار في شريط العنوان والـfavicon.

## الحصول على اللعبة

1. نزّل `Pong.exe` من صفحة **Releases** في المستودع (أو من الملف `dist/Pong.exe` إن كان متاحًا).
2. شغّل الملف، وستفتح نافذة اللعبة مباشرة.
3. لا يحتاج التشغيل إلى Python؛ يحتاج إلى Windows 11 ومحرك WebView2 (مدمج عادة).

`install.bat` يبدأ `dist/Pong.exe` إن وُجد.

## التشغيل من المصدر (تطوير)

```bat
install_browser.bat
```

أو يدوًا:

```bat
python serve.py
python announce.py
```

ثم افتح `http://127.0.0.1:8765/`.

## التحكم

- الماوس أو اللمس: تحريك مضربك.
- `W` / `S` أو `↑` / `↓`: التحكم بالكيبورد.
- `P` أو `Esc`: إيقاف مؤقت / متابعة / قائمة حسب السياق.
- `R`: إعادة المبارة.
- `M`: كتم / إلغاء الكتم.

## اللغة

الواجهة بالعربية والإنجليزية. اضغط زر 🌐 في الأعلى للتبديل، ويُحفظ الاختيار على الجهاز. في نسخة EXE تُحفظ الإعدادات (اللغة/الوضع/الصعوبة/الهدف/الصوت/الشاشة) في ملف `settings.json` بجانب البرنامج، فتبقى بعد إعادة التشغيل. التنبيه الصوتي عند نهاية الجولة يُصدر باللغة المختارة (عربي أو إنجليزي).

## اللاعبان المحليان

من الإعدادات اختر «الوضع: لاعبان محليًا». اللاعب 1 على اليسار يستخدم <kbd>W</kbd>/<kbd>S</kbd> (أو إصبعًا)، واللاعب 2 على اليمين يستخدم <kbd>↑</kbd>/<kbd>↓</kbd> (أو إصبعًا ثانيًا). هدف الفوز هو نفسه (3/5/7/10) وصعوبة الكمبيوتر لا تُستخدم في هذا الوضع. عند النهاية يظهر فوز اللاعب 1 أو 2 ويُنطق باللغة المختارة.

## الشاشة

زر ⛶ المنفصل في الشريط العلوي (مفصول عن قوائم الأزرار بفاصل بصري) يبدّل بين وضع النافذة وملء الشاشة. لا يوجد خيار شاشة داخل الإعدادات حتى لا يتداخل مع القوائم. يُحفظ الاختيار في `settings.json` مع بقية الإعدادات ويُطبّق عند بدء التشغيل.

## أندرويد (PWA)

النسخة لأندرويد هي تطبيق ويقابل تثبيت (PWA) من صفحة GitHub Pages:

https://mohamedkk20005-ctrl.github.io/pong-game/

افتح الرابط من متصفح أندرويد ثم اختر «إضافة إلى الشاشة الرئيسية» (Add to Home screen). تعمل اللعبة دون اتصال بعد التحميل، وتدعم الوضع المحلي للاعبين واللغتين، ويُنطق التنبيه الصوتي بصوت الجهاز (Web Speech) عندما لا يوجد سيرفر. ملفات PWA: `manifest.json` و`sw.js` وأيقونات `logo-192.png` / `logo-512.png` / `maskable-512.png`.

### تطبيق APK (نسخة أصلية)

نزّل `Pong-1.2.2.apk` من إصدار **v1.2.2**:
https://github.com/mohamedkk20005-ctrl/pong-game/releases/tag/v1.2.2

افتح الملف على أندرويد واختر «التثبيت»، مع السماح بتثبيت التطبيقات من مصادر غير معروفة (Settings → Apps → Special access → Install unknown apps). التطبيق اسمه Pong (com.mohamedkhamis.pong) وشارقه مخصص، ويدعم اللاعبين المحليين واللغتين والتنبيه بصوت الجهاز عند غياب السيرفر. هذه نسخة debug موقّعة بمفتاح debug؛ للتحديث احذف النسخة القديمة أولاً (أو استخدم توقيعًا إنتاجيًا لاحقًا).

## الإعدادات

- الصعوبة: سهل / متوسط / صعب — تتحكم بسرعة الكمبيوتر ومدى دقته وسرعة الكرة.
- النقاط للفوز: 3 / 5 / 7 / 10.
- الصوت: تشغيل / كتم، ويُحفظ على الجهاز.

## بناء نسخة EXE جديدة

المتطلبات: Python 3.10+، `pyinstaller`، `pywebview`.

```bat
pyinstaller --noconfirm --onefile --windowed --name Pong --icon "app.ico" --add-data "index.html;." --add-data "logo.png;." pong_app.py
```

الملف الناتج: `dist/Pong.exe`. أو شغّل `build_exe.bat`.

## بنية المشروع

| الملف | الوظيفة |
| --- | --- |
| `index.html` | اللعبة كاملة (واجهة، قائمة، إعدادات، لعب، نتيجة) |
| `pong_app.py` | تطبيق Windows: سيرفر + WebView2 + تنبيه صوتي + build |
| `serve.py` | سيرفر متصفح محلي للنسخة التطويرية |
| `announce.py` | منشّئ التنبيه الصوتي للنسخة الشبكية |
| `install.bat` | يبدأ `dist/Pong.exe` |
| `install_browser.bat` | يشغّل السيرفر والتنبيه ويفتح المتصفح |
| `build_exe.bat` | يبني `dist/Pong.exe` بـ PyInstaller |
| `manifest.json` / `sw.js` | نسخة أندرويد PWA (التثبيت/العمل دون اتصال) |
| `logo.png` / `app.ico` / `logo-192.png` / `logo-512.png` / `maskable-512.png` | شعار التطبيق وأيقونة EXE وأيقونات PWA |
| `mobile/` | تطبيق أندرويد عبر Capacitor (`www` + `android`) و workflow بناء APK |
| `dist/Pong.exe` | النسخة التنفيذية الجاهزة |
| `docs/cover.png` | صورة الغلاف (1200×630) |
| `tools/make_cover.py` | سكربت توليد صورة الغلاف |
| `README.md` / `LICENSE` | الوثائق والترخيص |

`dist/results.jsonl` يُنشأ تلقائيًا ويحتوي سجل النتائج.

## الترخيص

MIT — راجع ملف `LICENSE`.

أنشأه Mohamed Khamis.

---

## English

PONG is a classic arcade pong game for Windows 11, built with Python and PyWebView. It includes a start menu, difficulty levels (Easy / Medium / Hard), scoring targets (3 / 5 / 7 / 10), pause, restart, mute, and a voice alert at the end of each match. The interface is available in Arabic and English: press the 🌐 button in the header to switch, and your choice is saved (in `settings.json` next to the EXE, or in the browser's local storage). It includes a local two-player mode (P1 W/S, P2 arrows or two fingers, shared target) and a standalone windowed/fullscreen toggle (header ⛶ button, separated from the menus), persisted. The app uses a custom logo/icon instead of the Python icon. The Android version is an installable PWA at https://mohamedkk20005-ctrl.github.io/pong-game/ (open it in Chrome and choose Add to Home screen; it works offline and uses the device voice when no server is available). A debug Android APK is available in release v1.2.2 (https://github.com/mohamedkk20005-ctrl/pong-game/releases/tag/v1.2.2): download `Pong-1.2.2.apk`, allow installs from unknown sources, and open it; the app is Pong (com.mohamedkhamis.pong) with the custom logo, local 2-player, Arabic/English, and the device voice fallback. The voice alert is spoken in the selected language (Arabic or English).

Download `Pong.exe` from the Releases page and run it — no Python required. The source is in this repository; build a new EXE with `build_exe.bat` (requires Python, pyinstaller, and pywebview). MIT License, created by Mohamed Khamis.
