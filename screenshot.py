import pyautogui
import time


class ScreenshotTaker:
    def __init__(self, filename="screenshot.png"):
        self.filename = filename

    def take_screenshot(self):
        screenshot = pyautogui.screenshot()
        screenshot.save(f"assets/{self.filename}")
        print(f"Screenshot saved as assets/{self.filename}")

    def show_desktop(self):
        pyautogui.hotkey("win", "d")
        time.sleep(1)

    def desktop_screenshot(self):
        self.show_desktop()
        self.take_screenshot()
