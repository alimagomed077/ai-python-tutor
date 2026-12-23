# 🤖 AI Screen Assistant & Python Tutor

Голосовой ИИ-помощник и личный наставник по Python для связки **Windows + WSL (Ubuntu)**.

## Что умеет:
- 📸 Делает скриншот экрана Windows прямо из Ubuntu.
- 🧠 Анализирует открытый код и ошибки в терминале с помощью Gemini AI.
- 🗣️ Отвечает живым голосом (`edge-tts`).

## Как запустить:
1. Установите зависимости:
   ```bash
   pip install google-genai pillow edge-tts
   ```
2. Укажите свой API-ключ:
   ```bash
   export GEMINI_API_KEY="ваш_ключ"
   ```
3. Запустите наставника:
   ```bash
   python3 tutor.py
   ```
