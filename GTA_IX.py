
import importlib.util
import subprocess
import sys
import time
import webbrowser
import threading

PACKAGES = {
    "pyautogui": "pyautogui",
    "pycaw": "pycaw",
    "comtypes": "comtypes",
    "keyboard": "keyboard",
}

for module_name, package_name in PACKAGES.items():
    if importlib.util.find_spec(module_name) is None:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", package_name
        ])

import pyautogui
import keyboard
from pycaw.pycaw import AudioUtilities

VIDEO_URL = "https://www.youtube.com/watch?v=SCsQ34H9Wt8"

pyautogui.FAILSAFE = False

def set_max_volume():
    volume = AudioUtilities.GetSpeakers().EndpointVolume
    volume.SetMasterVolumeLevelScalar(1.0, None)
    volume.SetMute(0, None)

webbrowser.open(VIDEO_URL)

time.sleep(5)

pyautogui.hotkey("win", "e")
pyautogui.hotkey("alt", "tab")

while True:
    pyautogui.moveTo(60, 0)
    pyautogui.hotkey("win", "e")
    set_max_volume()
    
    event = keyboard.read_event()
    
    if event.name == 'D':
        pyautogui.press('f1')