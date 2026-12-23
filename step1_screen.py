import subprocess 
from PIL import Image 

def take_screenshot(filename="screen.png"):
    print("Делаю снимок экрана Windows...")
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

if __name__ == "__main__":
    img = take_screenshot()
    print(f"Готово! Скриншот сохранен. Его размер: {img.size}")    