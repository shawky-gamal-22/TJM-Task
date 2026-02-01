import pyautogui
import pygetwindow as gw
import time
import os


class OpenNotepad:
    def __init__(self, X: int, Y: int):
        self.x = X
        self.y = Y
        self.DESKTOP_PATH = os.path.join(os.path.expanduser("~"), "Desktop")
        self.SAVE_DIR = "tjm-project"

    def open_notepad_at_position(self):
        pyautogui.doubleClick(self.x, self.y)
        time.sleep(1)

    def is_notepad_open(self, timeout=5) -> bool:
        start = time.time()

        while time.time() - start < timeout:
            windows = gw.getWindowsWithTitle("Notepad")
            if windows:
                return True
        return False

    def normalize_notepad_state(self):
        time.sleep(0.5)

        pyautogui.press("enter")
        time.sleep(0.3)

        pyautogui.hotkey("ctrl", "n")
        time.sleep(0.5)

        pyautogui.press("right")
        pyautogui.press("enter")
        time.sleep(0.5)

    def type_and_save_text(self, filename: str, content: str):
        windows = gw.getWindowsWithTitle("Notepad")
        if not windows:
            print("Notepad is not open.")
            return

        notepad_window = windows[0]
        notepad_window.activate()
        time.sleep(0.5)

        pyautogui.write(content, interval=0.02)
        time.sleep(0.5)

        pyautogui.hotkey("ctrl", "s")
        time.sleep(1)

        pyautogui.hotkey("alt", "d")
        time.sleep(0.5)

        pyautogui.write(self.SAVE_DIR)
        pyautogui.press("enter")
        time.sleep(1)

        pyautogui.press("tab", presses=7, interval=0.2)
        time.sleep(0.5)

        pyautogui.write(filename)
        pyautogui.press("enter")
        time.sleep(0.5)

        self.handle_replace_dialog()

    def close_notepad(self):

        windows = gw.getWindowsWithTitle("Notepad")

        if not windows:
            print("Notepad is not open.")
            return

        for w in windows:

            try:
                w.activate()
                time.sleep(0.5)
                w.close()
                time.sleep(0.5)

            except Exception as e:
                print(f"Error closing Notepad window: {e}")

    def handle_replace_dialog(self):
        time.sleep(0.5)
        windows = gw.getWindowsWithTitle("Confirm Save As")
        if windows:
            pyautogui.press("left")  # Replace
            pyautogui.press("enter")
            time.sleep(0.5)
