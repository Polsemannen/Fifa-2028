import subprocess
import sys

subprocess.check_call([sys.executable, "-m", "pip", "install", "pyautogui"])

import pyautogui

while True:
    pyautogui.hotkey('win', 'e')
