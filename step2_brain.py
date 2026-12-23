import subprocess
from PIL import Image
from google import genai
from google.genai import types

import os
API_KEY = os.getenv("GEMINI_API_KEY", "ВСТАВЬ_СЮДА_СВОЙ_КЛЮЧ")
client = genai.Client(api_key=API_KEY)

def take_screenshot(filename="screen.png"):
    print("\n📸 [1/2] Делаю снимок экрана Windows...")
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
    print("🧠 [2/2] Нейросеть изучает экран и ищет решение...")
    system_prompt = (
        "Ты — умный голосовой помощник на компьютере пользователя. "
        "Твоя задача — анализировать скриншот экрана и отвечать коротко, понятно и по делу на русском языке. "
        "Если видишь ошибку, сбой или непонятное окно — сразу скажи, в чем причина и куда конкретно нужно нажать (назови кнопку, меню или угол экрана)."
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
    img = take_screenshot()
    answer = ask_ai("Помоги мне! Посмотри на мой экран, что здесь сейчас происходит и куда мне нажимать, если есть проблема?", img)
    
    print("\n" + "="*50)
    print("🤖 ОТВЕТ ПОМОЩНИКА:")
    print("="*50)
    print(answer)
    print("="*50 + "\n")
