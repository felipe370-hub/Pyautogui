import pyautogui 
import time
n=3
pyautogui.PAUSE=3

time.sleep(3)
pyautogui.click(x=601, y=151)
pyautogui.moveTo(x=65, y=365 ,duration=n)
pyautogui.click(x=65, y=365 ,duration=1)
pyautogui.moveTo(x=391, y=143 ,duration=3)
pyautogui.click(x=391, y=143 ,duration=1)

pyautogui.typewrite("tv Sansung 50 polegadas", interval=0.2)
pyautogui.press("enter")

