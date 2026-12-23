import subprocess
import re
from PIL import Image
from google import genai
from google.genai import types

import os
API_KEY = os.getenv("GEMINI_API_KEY", "ВСТАВЬ_СЮДА_СВОЙ_КЛЮЧ")
client = genai.Client(api_key=API_KEY)

def speak(text):
    clean_text = re.sub(r'[*#=_`]', '', text).replace('"', '').replace("'", "")
    print(f"\n🤖 Помощник: {text}\n")
    
    ps_speak = f"""
    Add-Type -AssemblyName System.Speech
    $synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
    $synth.Speak("{clean_text}")
    """
    subprocess.run(["powershell.exe", "-Command", ps_speak], check=True)

def take_screenshot(filename="screen.png"):
    ps_command = f"""
    Add-Type -AssemblyName System.Windows.Forms,System.Drawing
    $bounds = [Windows.Forms.SystemInformation]::VirtualScreen
    $bmp = New-Object Drawing.Bitmap $bounds.width, $bounds.height
    $graphics = [Drawing.Graphics]::FromImage($bmp)
    $graphics.CopyFromScreen($bounds.Location, [Drawing.Point]::Empty, $bounds.size)
    $bmp.Save('{filename}')
    """
    subprocess.run(["powershell.exe", "-Command", ps_command], check=True)
    return Image.open(filename)

def ask_ai(question, image):
    system_prompt = (
        "Ты — умный голосовой ИИ-помощник на компьютере пользователя. "
        "Посмотри на скриншот экрана и ответь на вопрос пользователя. "
        "Отвечай коротко, дружелюбно и понятно на русском языке, так как твой ответ будет зачитан вслух. "
        "Если видишь ошибку, сбой или непонятное окно — сразу скажи, в чем причина и куда конкретно нужно нажать."
    )
    data = list((image, question))
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=data,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.3
        )
    )
    return response.text

if __name__ == "__main__":
    speak("Привет! Я готов. Напиши вопрос или просто нажми Энтер, чтобы я проверил экран.")
    while True:
        try:
            user_input = input("\n💬 Твой вопрос (или Enter для проверки экрана): ").strip()
            if not user_input:
                user_input = "Посмотри на мой экран, что тут происходит и куда нажимать, если есть проблема?"
            
            print("📸 Смотрю на экран и думаю...")
            img = take_screenshot()
            answer = ask_ai(user_input, img)
            speak(answer)
        except KeyboardInterrupt:
            print("\nВыключаюсь. До встречи!")
            break
