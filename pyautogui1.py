import pyautogui
import time
pyautogui.hotkey('win','r')
pyautogui.write('mspaint',interval=0.2)
pyautogui.press('enter')
time.sleep(2)
pyautogui.moveTo(400,400)
pyautogui.dragTo(600,400)
pyautogui.dragTo(600,600)
pyautogui.dragTo(400,600)
pyautogui.dragTo(400,400)

