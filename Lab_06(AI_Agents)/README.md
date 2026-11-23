# Lab 06 - Parts A to D

## Objective
I explored how an LLM-based agent can select and use external tools. I completed Parts A–D of the lab, covering tool calling, SQLite memory, RAG integration and Google Calendar.

## Practical Background
I used Llama 3.2 3B through Ollama, with LangChain to connect the model to Python tools. Unlike a basic chatbot, a tool-using agent can perform actions and use the results in its replies.

## Implementation
- Part A (agent_part_a.py): Built tools for Windows Calculator, date/time, Notepad, file search, text-file creation and system information. File operations are restricted to the lab workspace/ folder.
- Part B (agent_part_b.py): Added persistent conversation memory using SQLite and a memory-search tool.
- Part C (agent_part_c.py): Connected the agent to the university handbook RAG pipeline developed in Lab 05.
- Part D (agent_part_d.py): Integrated Google Calendar using OAuth 2.0 to read events and create events after user confirmation.

agent_core.py contains the shared conversation and tool-calling logic.

## How to run
From Lab_06(AI_Agents) on Windows, activate the existing Lab 05 rag_env, install the required packages, and run one part at a time. Ollama must be running with llama3.2:3b installed.

- & "..\Lab_05(RAG_Pipeline)\Part_01_Basic_RAG\rag_env\Scripts\Activate.ps1"
python -m pip install -r requirements.txt
python -u agent_part_a.py or run agent_part_b.py, agent_part_c.py, or agent_part_d.py

Part C also requires the indexed Lab 05 handbook database. Part D requires a local Google OAuth credentials.json file and account authorisation. Type exit to stop the agent.

## Results
- Part A: Windows Calculator opened and displayed 100 for 25 × 4.
- Part B: After fixing the memory lookup, the agent recalled Alex even after restarting. Calculator also returned 60 for 12 × 5.
- Part C: The university handbook RAG tool was integrated with the agent; a screenshot of a successful retrieval should be included to document its output.
- Part D: The agent successfully read the calendar (no events were found that day) and created “Lab 06 Calendar Test” for 25 November 2026, 4:00–4:15 PM. I verified the event in Google Calendar.

## Screenshot Evidence
I organised the screenshots by part. 

screenshots/
- part_a/
- part_b/
- part_c/
- part_d/

## Challenges & Observations
Some LangChain tools initially failed because their descriptions were missing. I corrected the definitions and fixed an indentation issue in Part A. In Part B, SQLite stored the conversation, but the original keyword search failed to find the saved name; improving the lookup resolved the test. Google Calendar required API activation and OAuth authorisation. These issues showed me why agents need reliable tools and verification rather than relying only on the model's response.

## Learning outcomes
I learned to use LLM tool calling, save information with SQLite, connect an existing RAG pipeline, and authorise Google Calendar operations with OAuth 2.0. I also learned to test tool results and protect local data. OAuth credentials, tokens, SQLite memory and workspace files are excluded from GitHub using .gitignore.
