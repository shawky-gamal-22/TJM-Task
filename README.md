
# Vision-Based Desktop Automation with Dynamic Icon Grounding

## Project Overview

This project implements a **vision-based desktop automation system** on Windows using Python.  
The application dynamically locates the **Notepad desktop icon** using computer vision, launches it regardless of its position, writes content fetched from an external API, and saves the content into files automatically.

The key challenge addressed by this project is **robust visual grounding**: interacting with desktop UI elements **without relying on fixed screen coordinates**, making the automation resilient to icon movement and layout changes.

---

## Objectives

- Detect the Notepad desktop icon dynamically using computer vision
- Launch Notepad via desktop interaction (double-click)
- Fetch blog posts from an external API
- Write and save each post as a text file
- Handle UI edge cases and failures gracefully
- Demonstrate robustness across different icon positions

---

## System Requirements

- **Operating System:** Windows 10 / Windows 11  
- **Screen Resolution:** 1920 × 1080  
- **Prerequisite:**  
  - A **Notepad shortcut must exist on the Desktop** before running the program

---

## Tech Stack

- **Python 3.12**
- **OpenCV** – image processing and template matching
- **PyAutoGUI** – mouse and keyboard automation
- **PyGetWindow** – window-level control and validation
- **Requests** – API communication
- **NumPy** – image array handling
- **Pillow** – screenshot support
- **uv** – dependency and environment management

---

## Project Structure

```

desktop_automation/
│
├── main.py                # Entry point and orchestration
├── automation.py          # Mouse, keyboard, window handling
├── grounding.py           # Desktop icon detection logic
├── screenshot.py          # Desktop screenshot capture
├── fetch_from_api.py      # API client
│
├── assets/
│   └── notepad_icon.png   # Template image for Notepad icon
│
├── screenshots/
│   ├── detection_top_left.png
│   ├── detection_center.png
│   └── detection_bottom_right.png
│
├── pyproject.toml
├── uv.lock
└── README.md

```
---

## How the System Works

1. **Desktop Preparation**
   - Forces the system to show the Desktop (`Win + D`)
   - Captures a full-screen screenshot

2. **Visual Grounding**
   - Uses OpenCV template matching to locate the Notepad icon
   - Calculates the center `(x, y)` coordinates dynamically

3. **Application Launch**
   - Double-clicks the detected icon
   - Verifies that Notepad opened successfully

4. **State Normalization**
   - Ensures Notepad opens with a clean, empty document
   - Handles restore-state errors and dialogs deterministically

5. **Data Fetching**
   - Fetches the first 10 posts from:
     ```
     https://jsonplaceholder.typicode.com/posts
     ```

6. **Typing & Saving**
   - Writes content in the following format:
     ```
     Title: {title}

     {body}
     ```
   - Saves each post as a separate file:
     ```
     post_{id}.txt
     ```
   - Files are saved in:
     ```
     Desktop/tjm-project/
     ```

7. **Lifecycle Management**
   - Uses a single Notepad instance for all operations
   - Closes Notepad cleanly at the end

---

## Visual Grounding Proof

The following screenshots demonstrate successful detection of the Notepad icon at different desktop positions:

- **Top-left**
- **Center**
- **Bottom-right**

All screenshots are available in the `/screenshots` directory.

---

## Error Handling & Robustness

The system is designed to be resilient to common UI automation failures:

- Icon not found → skip current cycle and continue
- Notepad fails to open → skip and continue
- API failure → abort gracefully with error message
- Existing file names → handled via unique filename generation
- Save dialog state issues → explicitly normalized
- Application restore-state errors → detected and resolved

Each automation cycle is **independent**, ensuring partial failures do not crash the entire system.

---

## Installation & Execution (uv)

This project uses **uv** for dependency management.

### Setup

```bash
uv sync
````

### Run

```bash
uv run python main.py
```

---

## Limitations

* Template matching is sensitive to:

  * Icon size changes
  * Extreme desktop clutter
* Single-monitor assumption
* Fixed resolution (1920×1080)

---

## Possible Improvements

* Multi-scale template matching
* Feature-based or vision-language grounding
* Support for different resolutions
* Support for arbitrary desktop icons
* Explicit dialog detection via OCR or accessibility APIs

---


