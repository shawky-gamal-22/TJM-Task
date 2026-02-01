from screenshot import ScreenshotTaker
from grounding import GroundingFinding
from automation import OpenNotepad
from fetch_from_api import APIClient
import time

if __name__ == "__main__":

    client = APIClient("https://jsonplaceholder.typicode.com")

    taker = ScreenshotTaker("my_screenshot.png")
    taker.desktop_screenshot()
    finder = GroundingFinding("assets/my_screenshot.png", "resource/notepad_icon.png")
    result = finder.find_template()
    if result is None:
        print("Template not found.")
        exit(1)

    else:
        x, y = result
        print(f"Template found at center coordinates: ({x}, {y})")
        auto = OpenNotepad(x, y)
        auto.open_notepad_at_position()
        if not auto.is_notepad_open():
            print("Failed to open Notepad.")
            exit(1)

    posts = client.fetch_data("posts", limit=10)
    for post in posts:

        auto.normalize_notepad_state()

        content = f"Title: {post['title']}\n\n{post['body']}"
        filename = f"post_{post['id']}.txt"

        auto.type_and_save_text(filename, content)

        time.sleep(2)  # Pause between posts
    auto.close_notepad()

    print("All posts have been processed.")
