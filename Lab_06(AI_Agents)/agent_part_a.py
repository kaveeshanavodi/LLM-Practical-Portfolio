#Lab 06 Part A

from datetime import datetime, timedelta, timezone
from pathlib import Path
import os
import platform
import re
import subprocess
import time

import psutil
import pyautogui
import pygetwindow as gw
from langchain_core.tools import tool
from agent_core import chat_loop

BASE_DIR = Path(__file__).resolve().parent
WORKSPACE_DIR = BASE_DIR / "workspace"
WORKSPACE_DIR.mkdir(exist_ok=True)
SRI_LANKA_TIME = timezone(timedelta(hours=5, minutes=30))


@tool(description='Open Windows Calculator and type a simple mathematical expression.')
def open_calculator(expression: str) -> str:
    allowed = set("0123456789+-*/(). ")
    if not expression or not all(char in allowed for char in expression):
        return "Invalid expression. Use numbers and + - * / only."
    if platform.system() != "Windows":
        return "This GUI tool requires Windows."

    subprocess.Popen("calc.exe")
    time.sleep(3)
    windows = gw.getWindowsWithTitle("Calculator")
    if not windows:
        return "Calculator window not found."
    window = windows[0]
    if window.isMinimized:
        window.restore()
    window.activate()
    time.sleep(1)
    pyautogui.write(expression, interval=0.1)
    pyautogui.press("enter")
    return "Entered in Calculator: " + expression


@tool(description="Get today's date and current time in Sri Lanka.")
def get_date_time() -> str:
    return datetime.now(SRI_LANKA_TIME).strftime("%Y-%m-%d %I:%M %p (Sri Lanka)")


@tool(description='Open Windows Notepad and type the given short text.')
def open_notepad(text: str) -> str:
    if platform.system() != "Windows":
        return "This GUI tool requires Windows."
    if len(text) > 400:
        return "Please provide 400 characters or fewer."
    subprocess.Popen("notepad.exe")
    time.sleep(2)
    windows = gw.getWindowsWithTitle("Notepad")
    if not windows:
        return "Notepad window not found."
    window = windows[0]
    if window.isMinimized:
        window.restore()
    window.activate()
    time.sleep(1)
    pyautogui.write(text, interval=0.05)
    return "Opened Notepad and typed the text."


def safe_folder(subfolder):
    base = WORKSPACE_DIR.resolve()
    folder = (base / subfolder).resolve()
    if not folder.is_relative_to(base):
        raise ValueError("Only folders inside the Lab 06 workspace are permitted.")
    return folder


@tool(description='Find files by extension within the Lab 06 workspace.')
def search_files(extension: str, subfolder: str = ".") -> str:
    extension = extension.lower().lstrip(".")
    if not re.fullmatch(r"[a-z0-9]{1,8}", extension):
        return "Invalid extension (example: pdf or txt)."
    folder = safe_folder(subfolder)
    if not folder.is_dir():
        return "Folder not found: " + subfolder
    matches = sorted(folder.rglob("*." + extension))
    if not matches:
        return "No ." + extension + " files found."
    names = [str(path.relative_to(WORKSPACE_DIR)) for path in matches[:15]]
    return "Found " + str(len(matches)) + " file(s): " + ", ".join(names)


@tool(description='Create a new text file in the Lab 06 workspace.')
def create_text_file(filename: str, text: str) -> str:
    if not re.fullmatch(r"[\w -]{1,60}\.txt", filename, re.IGNORECASE):
        return "Use a simple .txt filename, such as test.txt."
    if len(text) > 2000:
        return "Text must be 2000 characters or fewer."
    path = WORKSPACE_DIR / filename
    try:
        with path.open("x", encoding="utf-8") as file:
            file.write(text)
    except FileExistsError:
        return "File already exists; not overwritten: " + filename
    return "Created: " + str(path)


@tool(description='Show Windows system information, processor, CPU cores and RAM.')
def get_system_information() -> str:
    total_ram = psutil.virtual_memory().total / (1024 ** 3)
    processor = platform.processor() or "Not reported"
    return (
        f"Operating system: {platform.system()} {platform.release()}; "
        f"Processor: {processor}; CPU cores: {os.cpu_count()}; "
        f"RAM: {total_ram:.1f} GB"
    )


PART_A_TOOLS = [
    open_calculator,
    get_date_time,
    open_notepad,
    search_files,
    create_text_file,
    get_system_information,
]


if __name__ == "__main__":
    chat_loop(
        "Lab 06 - Part A: Tool-Using AI Agent",
        PART_A_TOOLS,
        "Use the available tools when a task needs one. "
        "File search and creation only operate in the local Lab 06 workspace folder. "
        "Never claim to have completed an action unless a tool confirms it.",
    )
