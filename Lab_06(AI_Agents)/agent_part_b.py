#Lab 06 Part B

from pathlib import Path
import re
import sqlite3

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_core.tools import tool
from agent_core import chat_loop
from agent_part_a import open_calculator

BASE_DIR = Path(__file__).resolve().parent
MEMORY_DIR = BASE_DIR / "local_memory"
MEMORY_DIR.mkdir(exist_ok=True)
DB_PATH = MEMORY_DIR / "agent_memory.db"


def connect_db():
    db = sqlite3.connect(DB_PATH)
    db.execute(
        "CREATE TABLE IF NOT EXISTS messages "
        "(id INTEGER PRIMARY KEY AUTOINCREMENT, role TEXT, content TEXT)"
    )
    db.commit()
    return db


def save_message(role, content):
    with connect_db() as db:
        db.execute(
            "INSERT INTO messages (role, content) VALUES (?, ?)",
            (role, content),
        )


def saved_name():
    with connect_db() as db:
        rows = db.execute(
            "SELECT content FROM messages WHERE role = 'user' ORDER BY id DESC"
        ).fetchall()

    for (content,) in rows:
        match = re.fullmatch(
            r"\s*(?:my name is|call me|you can call me)\s+"
            r"([A-Za-z][A-Za-z .'-]{0,50})[.!?]*\s*",
            content,
            flags=re.IGNORECASE,
        )
        if match:
            name = match.group(1).strip(" .!?")
            if name:
                return name
    return None


def load_history():
    with connect_db() as db:
        rows = db.execute(
            "SELECT role, content FROM messages ORDER BY id DESC LIMIT 12"
        ).fetchall()

    history = []
    name = saved_name()
    if name:
        history.append(SystemMessage(content="Saved user name from SQLite: " + name))
    for role, content in reversed(rows):
        if role == "user":
            history.append(HumanMessage(content=content))
        elif role == "assistant":
            history.append(AIMessage(content=content))
    return history


@tool(description="Find earlier user facts saved in SQLite, such as the user's name.")
def search_memory(keyword: str) -> str:
    keyword = keyword.strip()
    if not keyword:
        return "Please provide a memory search topic."

    terms = re.findall(r"[a-z0-9]+", keyword.lower())
    name = saved_name()
    if name and ("name" in terms or "who am i" in keyword.lower()
                 or keyword.lower() == name.lower()):
        return "Saved user name in SQLite: " + name

    stop_words = {"what", "when", "where", "why", "how", "is", "are", "do",
                  "did", "my", "me", "the", "a", "an", "you", "your", "remember",
                  "tell", "please", "about", "have", "i"}
    words = [word for word in terms if word not in stop_words and len(word) > 1]
    if not words:
        return "No matching memory found."

    clause = " OR ".join("LOWER(content) LIKE ?" for _ in words)
    parameters = ["%" + word + "%" for word in words]
    with connect_db() as db:
        rows = db.execute(
            "SELECT content FROM messages WHERE role = 'user' AND (" + clause + ") "
            "ORDER BY id DESC LIMIT 5",
            parameters,
        ).fetchall()
    return ("Earlier user messages: " + " | ".join(r[0] for r in rows)
            if rows else "No matching memory found.")


def verified_memory_reply(question):
   
    statement = re.fullmatch(
        r"\s*(?:my name is|call me|you can call me)\s+"
        r"([A-Za-z][A-Za-z .'-]{0,50})[.!?]*\s*",
        question,
        flags=re.IGNORECASE,
    )
    name_question = re.fullmatch(
        r"\s*(?:what is my name|what's my name|do you remember my name|"
        r"can you tell me my name|who am i)\s*[?.!]*\s*",
        question,
        flags=re.IGNORECASE,
    )
    if not statement and not name_question:
        return None

    result = search_memory.invoke({"keyword": "name"})
    name = saved_name()
    if statement and name:
        answer = "Okay, I'll remember that your name is " + name + "."
    elif name:
        answer = "Your name is " + name + "."
    else:
        answer = "I don't have a saved name yet."
    return ("search_memory", result, answer)


PART_B_TOOLS = [open_calculator, search_memory]
HISTORY_FUNCTIONS = (load_history, save_message, verified_memory_reply)


if __name__ == "__main__":
    chat_loop(
        "Lab 06 - Part B: Calculator + SQLite Memory",
        PART_B_TOOLS,
        "Use the calculator for calculations and search_memory for user facts. "
        "If search_memory returns a saved user fact, report it accurately. "
        "Do not say a fact is unknown when the tool found it.",
        HISTORY_FUNCTIONS,
    )
