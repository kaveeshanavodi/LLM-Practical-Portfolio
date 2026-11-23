#Lab 06 Part D

from datetime import datetime, timedelta, timezone
from pathlib import Path

from langchain_core.tools import tool
from agent_core import chat_loop
from agent_part_b import HISTORY_FUNCTIONS
from agent_part_c import PART_C_TOOLS

BASE_DIR = Path(__file__).resolve().parent
CREDENTIALS_FILE = BASE_DIR / "credentials.json"
TOKEN_FILE = BASE_DIR / "token.json"
SCOPES = ["https://www.googleapis.com/auth/calendar.events"]
SRI_LANKA_TZ = timezone(timedelta(hours=5, minutes=30))


def get_calendar_service():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build

    credentials = None
    if TOKEN_FILE.exists():
        credentials = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)
    if not credentials or not credentials.valid:
        if credentials and credentials.expired and credentials.refresh_token:
            credentials.refresh(Request())
        else:
            if not CREDENTIALS_FILE.exists():
                raise FileNotFoundError(
                    "Google OAuth file missing. Save a Desktop OAuth client as "
                    "credentials.json beside agent_part_d.py."
                )
            flow = InstalledAppFlow.from_client_secrets_file(str(CREDENTIALS_FILE), SCOPES)
            credentials = flow.run_local_server(port=0)
        TOKEN_FILE.write_text(credentials.to_json(), encoding="utf-8")

    return build("calendar", "v3", credentials=credentials, cache_discovery=False)


@tool(description="Read today's events from the user's Google Calendar.")
def get_today_schedule() -> str:
    service = get_calendar_service()
    today = datetime.now(SRI_LANKA_TZ).date()
    start = datetime(today.year, today.month, today.day, tzinfo=SRI_LANKA_TZ)
    end = start + timedelta(days=1)
    result = service.events().list(
        calendarId="primary",
        timeMin=start.isoformat(),
        timeMax=end.isoformat(),
        singleEvents=True,
        orderBy="startTime",
        maxResults=25,
    ).execute()
    events = result.get("items", [])
    if not events:
        return "No events found on the primary calendar today."
    lines = []
    for event in events:
        begins = event.get("start", {}).get("dateTime", event.get("start", {}).get("date", ""))
        lines.append(f"{begins}: {event.get('summary', 'Untitled event')}")
    return "Today's schedule:\n" + "\n".join(lines)


def parse_time(iso_time):
    value = datetime.fromisoformat(iso_time)
    if value.tzinfo is None:
        value = value.replace(tzinfo=SRI_LANKA_TZ)
    return value.astimezone(SRI_LANKA_TZ)


@tool(description='Request confirmation, then create a Google Calendar event at specified times.')
def create_calendar_event(title: str, start_time: str, end_time: str) -> str:
   
    if len(title.strip()) < 2 or len(title) > 150:
        return "Please give an event title between 2 and 150 characters."
    try:
        start = parse_time(start_time)
        end = parse_time(end_time)
    except ValueError:
        return "Please use an explicit date and time, e.g. 2026-11-24T14:00:00+05:30."
    if end <= start:
        return "End time must be later than the start time."

    print("\nGOOGLE CALENDAR EVENT APPROVAL")
    print("Title:", title)
    print("Starts:", start.isoformat())
    print("Ends:", end.isoformat())
    approval = input("Type YES to create this event (anything else cancels): ").strip()
    if approval != "YES":
        return "Event creation cancelled by the user."

    service = get_calendar_service()
    event = {
        "summary": title.strip(),
        "start": {"dateTime": start.isoformat(), "timeZone": "Asia/Colombo"},
        "end": {"dateTime": end.isoformat(), "timeZone": "Asia/Colombo"},
    }
    created = service.events().insert(calendarId="primary", body=event).execute()
    return "Created calendar event: " + created.get("htmlLink", created.get("id", ""))


PART_D_TOOLS = PART_C_TOOLS + [get_today_schedule, create_calendar_event]


if __name__ == "__main__":
    chat_loop(
        "Lab 06 - Part D: AI Agent + Google Calendar",
        PART_D_TOOLS,
        "Use the calendar tools to check today's schedule or request a new event. "
        "For calendar creation, request a specific event title, date, start and end time. "
        "Never assume an event is created until the tool confirms it. "
        "Event creation requires explicit YES confirmation in the terminal. "
        "Other tools: calculator, SQLite memory search, university RAG search.",
        HISTORY_FUNCTIONS,
    )
