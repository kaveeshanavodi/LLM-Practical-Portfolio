#Lab 06 Part C

from pathlib import Path
import sys

from langchain_core.tools import tool
from agent_core import chat_loop
from agent_part_a import open_calculator
from agent_part_b import search_memory, HISTORY_FUNCTIONS

LAB_05 = Path(__file__).resolve().parent.parent / "Lab_05(RAG_Pipeline)" / "Part_01_Basic_RAG"


@tool(description='Search the university handbook using the existing Lab 05 RAG knowledge base.')
def search_university(question: str) -> str:
    """Search the indexed university PDF handbook using Lab 05's RAG pipeline."""
    if not (LAB_05 / "rag_pipeline.py").exists():
        return "Lab 05 Part 1 was not found at: " + str(LAB_05)
    if str(LAB_05) not in sys.path:
        sys.path.insert(0, str(LAB_05))
    try:
        from rag_pipeline import ask_university
        result = ask_university(question)
    except Exception as error:
        return "RAG search failed: " + str(error)

    sources = ", ".join(
        f"{s['document']} page {s['page']}" for s in result.get("sources", [])
    )
    return "Document answer: " + str(result["answer"]) + "\nSources: " + sources


PART_C_TOOLS = [open_calculator, search_memory, search_university]


if __name__ == "__main__":
    chat_loop(
        "Lab 06 - Part C: RAG-Powered AI Agent",
        PART_C_TOOLS,
        "Use search_university for questions about the university handbook. "
        "Use search_memory for saved conversation facts and open_calculator for maths. "
        "For university facts, do not invent information missing from the documents.",
        HISTORY_FUNCTIONS,
    )
